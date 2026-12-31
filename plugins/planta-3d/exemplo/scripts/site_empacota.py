"""Limpa o ruído da luz, encolhe as texturas e grava tudo em site/public/casa. renders/.venv/bin/python scripts/site_empacota.py [luz|tex|sondas]..."""
import ctypes as C, json, os, sys, glob
import numpy as np, cv2, OpenEXR
from scipy import ndimage
OUT = 'site/public/casa'; K = .15; oque = sys.argv[1:] or ['luz', 'tex', 'sondas']; [os.makedirs(f'{OUT}/{d}', exist_ok=True) for d in ('luz', 'tex', 'sondas')]
cod = lambda L: np.sqrt(np.clip(L, 0, None) / (np.clip(L, 0, None) + K))
def limpa(a, tipo='RT'):
    """Filtro da Intel que vem dentro do Blender (o modo para luz gravada não vem no pacote)."""
    D = '/Applications/Blender.app/Contents/Resources/lib/'; o = C.CDLL(D + 'libOpenImageDenoise.dylib'); P = C.c_void_p; Z = C.c_size_t
    o.oidnNewDevice.restype = o.oidnNewFilter.restype = P; o.oidnNewDevice.argtypes = [C.c_int]; o.oidnCommitDevice.argtypes = o.oidnCommitFilter.argtypes = o.oidnExecuteFilter.argtypes = o.oidnReleaseFilter.argtypes = o.oidnReleaseDevice.argtypes = [P]; o.oidnNewFilter.argtypes = [P, C.c_char_p]
    o.oidnSetSharedFilterImage.argtypes = [P, C.c_char_p, P, C.c_int, Z, Z, Z, Z, Z]; o.oidnGetDeviceError.argtypes = [P, C.POINTER(C.c_char_p)]; o.oidnSetFilterBool.argtypes = [P, C.c_char_p, C.c_bool]
    a = np.ascontiguousarray(a, np.float32); b = np.empty_like(a); h, w = a.shape[:2]; d = o.oidnNewDevice(1); o.oidnCommitDevice(d); f = o.oidnNewFilter(d, tipo.encode())
    for n, x in ((b'color', a), (b'output', b)): o.oidnSetSharedFilterImage(f, n, x.ctypes.data, 3, w, h, 0, 0, 0)
    if tipo == 'RT': o.oidnSetFilterBool(f, b'hdr', True)
    o.oidnCommitFilter(f); o.oidnExecuteFilter(f); e = C.c_char_p(); assert o.oidnGetDeviceError(d, C.byref(e)) == 0, e.value; o.oidnReleaseFilter(f); o.oidnReleaseDevice(d); return b
def dilata(v, m, n=24):
    """Espalha a cor das bordas para fora de cada pedaço, para o filtro e a textura não puxarem preto."""
    v = v * m[..., None]; w = m.astype(np.float32); orig = m.copy()
    for _ in range(n):
        s = cv2.blur(v, (3, 3)); t = cv2.blur(w, (3, 3)); novo = (t > 1e-6) & (w == 0); v[novo] = s[novo] / t[novo][:, None]; w[novo] = 1
    vazio = w == 0; v[vazio] = np.median(v[orig], 0); return v
def espelha(v, m):
    """Preenche fora dos pedaços com o reflexo do que está dentro: o filtro reconhece o ruído e não o toma por desenho."""
    h, w = m.shape; _, (I, J) = ndimage.distance_transform_edt(~m, return_indices=True); y, x = np.mgrid[:h, :w]; a, b = np.clip(2 * I - y, 0, h - 1), np.clip(2 * J - x, 0, w - 1); r = np.random.default_rng(3)
    for k in range(10): z = ~m[a, b]; a[z] = np.clip(I[z] + r.integers(-7, 8, z.sum()), 0, h - 1); b[z] = np.clip(J[z] + r.integers(-7, 8, z.sum()), 0, w - 1)
    z = ~m[a, b]; a[z] = I[z]; b[z] = J[z]; return v[a, b]
def alisa_finos(v, m, larg=9):
    """Batente e moldura têm poucos pixels de largura e o filtro não dá conta: aqui a luz é a média ao longo da peça."""
    lab, n = ndimage.label(m); d = ndimage.distance_transform_edt(m); mx = ndimage.maximum(d, lab, np.arange(n + 1)); v = v.copy()
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        if mx[i] > larg or max(q.stop - q.start for q in s) < 6: continue
        k = (lab[s] == i).astype(np.float32); p = np.minimum(v[s], 4) * k[..., None]; g = lambda x: cv2.GaussianBlur(x, (0, 0), 7, borderType=cv2.BORDER_CONSTANT); q = g(p) / np.maximum(g(k), 1e-4)[..., None]; c = k > 0; ref = v[s]; peso = np.exp(-np.abs(np.log((ref + .01) / (q + .01))).mean(2) * 1.2)[..., None]; v[s][c] = (q * peso + ref * (1 - peso))[c]
    return v
def grava(p, a, q): cv2.imwrite(p, cv2.cvtColor(a, cv2.COLOR_RGB2BGR) if a.ndim == 3 and a.shape[2] == 3 else a, [cv2.IMWRITE_WEBP_QUALITY, q])
if 'luz' in oque:
    for fp in sorted(glob.glob('renders/site/luz/*.npy')):
        g = os.path.basename(fp)[:-4]
        if g.endswith(('_vert', '_claro')): continue
        a = np.load(fp); ilha = a[..., 3] > .5; nulo = ilha & (a[..., :3].max(2) < 2e-4); n_, l_, st_, _ = cv2.connectedComponentsWithStats(nulo.astype(np.uint8), connectivity=4); nulo &= (st_[:, 4] >= 40)[l_]; m = ilha & ~cv2.dilate(nulo.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)   # o que fica atrás de outra peça sai preto e suja o canto
        _, lab = cv2.connectedComponents(ilha.astype(np.uint8)); vivo = np.zeros(lab.max() + 1, bool); vivo[np.unique(lab[m])] = True; m |= ilha & ~vivo[lab]
        v = np.minimum(a[..., :3], 12.0); v = limpa(espelha(v, m)); v = dilata(alisa_finos(np.clip(v, 0, None), m), m)
        c = cod(v)[::-1]; c = (c * 255 + np.random.default_rng(1).random(c.shape)).astype(np.uint8); grava(f'{OUT}/luz/{g}.webp', c, 97); p = cv2.resize(c, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); grava(f'{OUT}/luz/{g}_p.webp', p, 88); print('luz', g, c.shape[0], os.path.getsize(f'{OUT}/luz/{g}.webp') // 1024, 'KB', flush=True)
lin = lambda s: np.where(s <= .04045, s / 12.92, ((s + .055) / 1.055) ** 2.4); srgb = lambda x: np.where(x <= .0031308, x * 12.92, 1.055 * np.clip(x, 0, None) ** (1 / 2.4) - .055).clip(0, 1)
def le(p, n, cor):
    if p.endswith('.exr'): f = OpenEXR.File(p); ch = f.channels(); a = (ch['RGB'].pixels if 'RGB' in ch else np.dstack([ch[k].pixels for k in 'RGB']) if 'R' in ch else list(ch.values())[0].pixels).astype(np.float32); a = np.dstack([a] * 3) if a.ndim == 2 else a[..., :3]
    else:
        a = cv2.imread(p, cv2.IMREAD_UNCHANGED); e = 65535. if a.dtype == np.uint16 else 255.; a = a.astype(np.float32) / e; a = np.dstack([a] * 3) if a.ndim == 2 else cv2.cvtColor(a[..., :3], cv2.COLOR_BGR2RGB)
    a = cv2.resize(a, (n, n), interpolation=cv2.INTER_AREA); return lin(a) if cor else a
def hsv(a, h, s, v):
    x = cv2.cvtColor(a.astype(np.float32), cv2.COLOR_RGB2HSV); x[..., 0] = (x[..., 0] + (h - .5) * 360) % 360; x[..., 1] = np.clip(x[..., 1] * s, 0, 1); x[..., 2] *= v; return cv2.cvtColor(x, cv2.COLOR_HSV2RGB)
if 'tex' in oque:
    M = json.load(open('renders/site/materiais.json')); T = json.load(open('renders/site/tex/tamanho.json')); S = {}; tot = 0
    for n, d in M.items():
        if 'cor' not in d: S[n] = {'t': n}; continue
        e = {'cor': d['cor'], 'rough': d['rough'], 'metal': d['metal'], 'spec': d['spec'] * 2, 'emit': d['emit']}; I = d.get('imagens', {}); fn = n.replace('.', '_')
        if n in T:
            for k in ('diff', 'rough', 'nor'):
                p = f'renders/site/tex/{n}_{k}.png'
                if not os.path.exists(p): continue
                a = cv2.imread(p, cv2.IMREAD_UNCHANGED); a = np.dstack([np.zeros_like(a), a, np.zeros_like(a)]) if a.ndim == 2 else cv2.cvtColor(a, cv2.COLOR_BGR2RGB); k2 = 'orm' if k == 'rough' else k; grava(f'{OUT}/tex/{fn}_{k2}.webp', a, 88); e[k2] = f'{fn}_{k2}'
            e['cor'] = [1, 1, 1]; e['rough'] = 1 if 'orm' in e else d['rough']
        elif I:
            esc = d.get('escala', [1, 1])[0]; tam = 1024 if esc != 1 or any('_2k' in p for p in I.values()) else 512; pega = lambda *ks: next((I[k] for k in I if any(q in k for q in ks)), None)
            base = pega('PRINCIPLED:Base Color', 'HUE_SAT', 'CURVE_RGB', 'MIX:A'); r = pega(':Roughness', 'MAP_RANGE'); mt = pega(':Metallic'); no = pega('NORMAL_MAP'); al = pega(':Alpha', 'MATH:Value', 'MIX_SHADER')
            if base:
                a = le(base, tam, 1)
                if 'hsv' in d: a = hsv(a, *d['hsv'])
                if 'tinta' in d: f, c = d['tinta']; a = a * (1 - f + f * np.array(c, np.float32))
                a = (srgb(a) * 255 + .5).astype(np.uint8); e['cor'] = [1, 1, 1]
                if al: a = cv2.cvtColor(np.dstack([a, (le(al, tam, 0)[..., 0] * 255).astype(np.uint8)]), cv2.COLOR_RGBA2BGRA); e['alfa'] = 1
                grava(f'{OUT}/tex/{fn}_diff.webp', a, 82); e['diff'] = f'{fn}_diff'
            if r or mt:
                q = le(r, tam // 2, 0)[..., 0] if r else np.full((tam // 2,) * 2, d['rough'], np.float32); lo, hi = d.get('faixa', [0, 1]); q = lo + q * (hi - lo); z = le(mt, tam // 2, 0)[..., 0] if mt else np.zeros_like(q)
                grava(f'{OUT}/tex/{fn}_orm.webp', (np.dstack([np.zeros_like(q), q, z]).clip(0, 1) * 255).astype(np.uint8), 82); e.update(orm=f'{fn}_orm', rough=1, metal=1 if mt else 0)
            if no: a = le(no, tam, 0); e['forca'] = d.get('relevo', 1); grava(f'{OUT}/tex/{fn}_nor.webp', (a * 255 + .5).clip(0, 255).astype(np.uint8), 84); e['nor'] = f'{fn}_nor'
        S[n] = e
    json.dump(S, open(f'{OUT}/materiais.json', 'w')); tot = sum(os.path.getsize(p) for p in glob.glob(f'{OUT}/tex/*')); print('texturas', len(glob.glob(f'{OUT}/tex/*')), tot // 1024, 'KB')
if 'sondas' in oque:
    for p in glob.glob('renders/site/sondas/*.exr'):
        n = os.path.basename(p)[:-4]; a = le(p, 512, 0) if 0 else OpenEXR.File(p).channels()['RGB'].pixels.astype(np.float32); a = np.roll(a, -a.shape[1] // 4, 1); c = (cod(np.minimum(a, 60)) * 255 + .5).astype(np.uint8); fora = n == 'fora'; grava(f'{OUT}/sondas/{n}.webp', c, 86 if fora else 90); print('sonda', n, c.shape, os.path.getsize(f'{OUT}/sondas/{n}.webp') // 1024, 'KB')
        if fora: grava(f'{OUT}/sondas/{n}_p.webp', cv2.resize(c, (4096, 2048), interpolation=cv2.INTER_AREA), 84)
    a = cv2.cvtColor(cv2.imread('renders/site/sondas/lut.png', cv2.IMREAD_UNCHANGED), cv2.COLOR_BGR2RGB)[::-1]; assert a.dtype == np.uint16; (a >> 8).astype(np.uint8).tofile(f'{OUT}/lut.bin'); print('lut', a.shape)
