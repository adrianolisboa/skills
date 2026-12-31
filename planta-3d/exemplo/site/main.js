import * as T from 'three'
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js'
import { Reflector } from 'three/examples/jsm/objects/Reflector.js'
import planta from '../plan.json'

// Coordenadas da planta (x leste, y norte) viram x, z = -y no three.js; a altura é y.
const $ = s => document.querySelector(s), tela = $('#tela'), CASA = import.meta.env.BASE_URL + 'casa/', leve = matchMedia('(pointer: coarse)').matches || innerWidth < 800
const LUGAR = {
  hall: { nome: 'Entrada', caixa: [-2.6, 1.7, 0, 4.9], luz: 1.75, janela: [1, 0, .4] },
  sala: { nome: 'Sala', caixa: [.15, 2.75, 3.95, 6.9], luz: 2.75, janela: [0, 1, .5], de: [3.35, 3.3], para: [1.2, 6.1] },
  cozinha: { nome: 'Cozinha', caixa: [.15, .15, 3.95, 2.75], luz: 3.35, janela: [0, -1, .6], de: [3.1, 4.0], para: [1.35, .6] },
  quarto1: { nome: 'Quarto', caixa: [4.05, 4.15, 8.25, 6.75], luz: 2.8, janela: [0, 1, .5], de: [4.76, 4.55], para: [8.0, 5.7] },
  quarto2: { nome: 'Escritório', caixa: [4.05, .15, 8.25, 2.65], luz: 4.5, janela: [0, -1, .5], de: [4.62, 2.3], para: [7.2, .75] },
  banheiro: { nome: 'Banho', caixa: [5.85, 2.75, 8.25, 4.05], luz: 2.3, janela: [1, 0, .5], de: [6.05, 3.38], para: [8.1, 3.2] },
  corredor: { nome: '', caixa: [3.95, 2.75, 5.75, 4.05], luz: 2.4, janela: [-1, 0, .6] },
  varanda: { nome: 'Varanda', caixa: [.15, 6.9, 3.95, 8.1], luz: 1.7, janela: [0, 1, .6], de: [2.6, 7.25], para: [1.9, 14] },
}
const v3 = (x, y, z) => new T.Vector3(x, z, -y)
const R = new T.WebGLRenderer({ canvas: tela, antialias: true, powerPreference: 'high-performance' })
R.setPixelRatio(Math.min(devicePixelRatio, leve ? 1.75 : 2)); R.toneMapping = T.CustomToneMapping; R.outputColorSpace = T.LinearSRGBColorSpace
const cena = new T.Scene(), cam = new T.PerspectiveCamera(62, 1, .05, 80); cam.rotation.order = 'YXZ'

// ---------- cor: a mesma tabela que o Blender usa, para o site sair igual às fotos
const LUTU = { lut: { value: null }, sExp: { value: 1 } }
T.ShaderChunk.tonemapping_pars_fragment = T.ShaderChunk.tonemapping_pars_fragment.replace('vec3 CustomToneMapping( vec3 color ) { return color; }', `
uniform highp sampler3D lut;
vec3 CustomToneMapping( vec3 color ) {
  vec3 t = ( log2( max( color * toneMappingExposure, vec3( 1e-7 ) ) ) + 12.0 ) / 19.0;
  vec3 c = texture( lut, clamp( t, 0.0, 1.0 ) * ( 47.0 / 48.0 ) + 0.5 / 48.0 ).rgb;
  float n = fract( 52.9829189 * fract( dot( gl_FragCoord.xy, vec2( 0.06711056, 0.00583715 ) ) ) );
  return c + ( n - 0.5 ) / 255.0;
}`)
const DEC = `vec3 dec( vec3 e ) { e *= e; return 0.15 * e / max( 1.0 - e, 0.004 ); }\n`

// ---------- arquivos
let total = 0, feito = 0; const texl = new T.TextureLoader(), gl = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder), aniso = Math.min(8, R.capabilities.getMaxAnisotropy())
const conta = f => { total++; const vai = n => f().catch(e => { if (n > 3) throw e; return new Promise(r => setTimeout(r, n * 700)).then(() => vai(n + 1)) }); return vai(1).then(r => { feito++; mostra(); return r }) }   // sinal ruim: tenta até quatro vezes
const T_ = {}, tex = (u, cor, rep = true) => T_[u] ??= conta(() => texl.loadAsync(CASA + u + '.webp')).then(t => { t.flipY = false; t.colorSpace = cor ? T.SRGBColorSpace : T.NoColorSpace; t.wrapS = t.wrapT = rep ? T.RepeatWrapping : T.ClampToEdgeWrapping; t.anisotropy = aniso; return t })
const pm = new T.PMREMGenerator(R), S_ = {}
const sonda = n => S_[n] ??= conta(() => texl.loadAsync(`${CASA}sondas/${n}.webp`)).then(t => {   // desfaz a compressão da luz e prepara o reflexo borrado
  const c = document.createElement('canvas'); c.width = t.image.width; c.height = t.image.height; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(t.image, 0, 0); const d = x.getImageData(0, 0, c.width, c.height).data, f = new Uint16Array(d.length), tab = new Uint16Array(256)
  for (let i = 0; i < 256; i++) { const e = (i / 255) ** 2; tab[i] = T.DataUtils.toHalfFloat(Math.min(60, .15 * e / Math.max(1 - e, .002))) }
  for (let y = 0; y < c.height; y++) for (let i = 0, a = y * c.width * 4, b = (c.height - 1 - y) * c.width * 4; i < c.width * 4; i += 4) { f[b + i] = tab[d[a + i]]; f[b + i + 1] = tab[d[a + i + 1]]; f[b + i + 2] = tab[d[a + i + 2]]; f[b + i + 3] = 15360 }
  const h = new T.DataTexture(f, c.width, c.height, T.RGBAFormat, T.HalfFloatType); h.mapping = T.EquirectangularReflectionMapping; h.minFilter = h.magFilter = T.LinearFilter; h.needsUpdate = true; const r = pm.fromEquirectangular(h).texture; h.dispose(); t.dispose(); return r
})
const PONTO = { sala: [2.3, 4.4, 1.35], cozinha: [2.6, 2.1, 1.35], quarto1: [5.6, 4.9, 1.4], quarto2: [5.6, 1.9, 1.4], banheiro: [6.9, 3.4, 1.45], corredor: [4.9, 3.4, 1.4], hall: [-1.2, 3.2, 1.4], varanda: [2, 7.4, 1.4] }
const CX = { sala: [.15, .15, 3.95, 6.75], cozinha: [.15, .15, 3.95, 6.75] }

// ---------- materiais
let MATS; const FEITOS = {}
async function material(nome, sala, tipo, luz) {
  const k = [nome, sala, tipo, luz].join('|'); if (FEITOS[k]) return FEITOS[k]
  return FEITOS[k] = (async () => {
    const d = MATS[nome] ?? { cor: [.7, .7, .7], rough: .6, metal: 0, spec: 1, emit: [0, 0, 0] }, cfg = { side: T.DoubleSide }
    const vidro = ['vidro', 'copo', 'standing_picture_frame_01_glass'].includes(nome)
    if (vidro) Object.assign(cfg, { color: 0, roughness: .02, metalness: 0, transparent: true, depthWrite: false })
    else if (nome === 'voal') Object.assign(cfg, { color: new T.Color(.93, .91, .87), roughness: 1, transparent: true, opacity: .74, depthWrite: false })
    else {
      Object.assign(cfg, { color: new T.Color(...d.cor), roughness: d.rough, metalness: d.metal, emissive: new T.Color(...d.emit) })
      const [a, b, c] = await Promise.all([d.diff && tex('tex/' + d.diff, true), d.orm && tex('tex/' + d.orm), d.nor && tex('tex/' + d.nor)])
      if (a) cfg.map = a; if (b) { cfg.roughnessMap = b; if (d.metal) cfg.metalnessMap = b } if (c) { cfg.normalMap = c; cfg.normalScale = new T.Vector2(d.forca ?? 1, -(d.forca ?? 1)) }
      if (d.alfa) cfg.alphaTest = .45
    }
    const m = new T.MeshStandardMaterial(cfg); m.envMap = await sonda(sala); if (tipo === 'luz') { m.lightMap = await tex('luz/' + luz + (leve ? '_p' : ''), false, false); m.lightMap.channel = 1 }
    const p = v3(...PONTO[sala]), c = CX[sala] ?? LUGAR[sala].caixa, j = LUGAR[sala].janela, u = { ...LUTU, sPos: { value: p }, sMin: { value: v3(c[0], c[3], 0) }, sMax: { value: v3(c[2], c[1], 2.6) }, sJan: { value: v3(...j).normalize() }, sSpec: { value: d.spec ?? 1 } }
    m.onBeforeCompile = s => {
      Object.assign(s.uniforms, u)
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 _luz; varying vec4 vC; varying vec3 vM;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvC = _luz; vM = ( modelMatrix * vec4( position, 1.0 ) ).xyz;')
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec4 vC; varying vec3 vM; uniform vec3 sPos, sMin, sMax, sJan; uniform float sSpec, sExp;\n' + DEC)
        .replace('#include <map_fragment>', '#include <map_fragment>\ndiffuseColor.rgb *= vC.a * 2.0;')
        .replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\nmaterial.specularColor *= sSpec; material.specularColorBlended *= mix( sSpec, 1.0, metalnessFactor );')
        .replace('#include <envmap_physical_pars_fragment>', T.ShaderChunk.envmap_physical_pars_fragment.replace('vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec', `
          vec3 a_ = ( sMax - vM ) / reflectVec, b_ = ( sMin - vM ) / reflectVec, c_ = max( a_, b_ ); float t_ = min( min( c_.x, c_.y ), c_.z );
          vec3 dir_ = vM + reflectVec * max( t_, 0.0 ) - sPos; reflectVec = mix( normalize( dir_ ), reflectVec, step( t_, 0.0 ) );
          vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec`))
        .replace('#include <lights_fragment_maps>', `
          ${tipo === 'luz' ? 'vec3 L_ = dec( texture2D( lightMap, vLightMapUv ).rgb );' : 'vec3 L_ = dec( vC.rgb );'}
          vec3 jan_ = normalize( ( viewMatrix * vec4( sJan, 0.0 ) ).xyz ); float rel_ = clamp( 1.0 + 0.55 * ( dot( geometryNormal, jan_ ) - dot( nonPerturbedNormal, jan_ ) ), 0.35, 1.6 );
          irradiance += L_ * PI * rel_; float lum_ = dot( L_, vec3( 0.2126, 0.7152, 0.0722 ) );
          radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness ) * mix( clamp( lum_ * sExp * 1.6, 0.12, 1.0 ), 1.0, max( metalnessFactor, 0.4 * ( 1.0 - material.roughness ) ) );${nome === 'inox' ? ' radiance = mix( vec3( dot( radiance, vec3( 0.2126, 0.7152, 0.0722 ) ) ) * vec3( 1.02, 1.0, 0.96 ), radiance, 0.35 );' : ''}`)
        .replace('#include <opaque_fragment>', vidro ? 'float nv_ = abs( dot( normal, geometryViewDir ) ); gl_FragColor = vec4( getIBLRadiance( geometryViewDir, normal, 0.0 ), 0.04 + 0.96 * pow( 1.0 - nv_, 5.0 ) );' : '#include <opaque_fragment>')
    }
    m.customProgramCacheKey = () => tipo + (vidro ? 'v' : '') + (nome === 'inox' ? 'i' : ''); return m
  })()
}

// ---------- casa
const GR = {}, porta = new T.Group(), dobra = v3(.075, 2.75, 0); porta.position.copy(dobra); cena.add(porta)
async function grupo(g, t, sala) {
  const { scene } = await conta(() => gl.loadAsync(`${CASA}glb/${g}__${t}.glb`)), ms = []; scene.updateMatrixWorld(true); scene.traverse(o => o.isMesh && ms.push(o))
  await Promise.all(ms.map(async o => {
    const nome = o.material.name
    if (nome === 'espelho' && !leve && espelho(o)) return
    const q = new T.Mesh(o.geometry, await material(nome, sala, t, g)); q.matrixAutoUpdate = false; q.matrix.copy(o.matrixWorld); q.renderOrder = nome === 'vidro' ? 3 : nome === 'voal' ? 2 : 0
    if (g === 'porta') { q.matrix.premultiply(new T.Matrix4().makeTranslation(-dobra.x, 0, -dobra.z)); porta.add(q) } else cena.add(q)
    q.updateMatrixWorld(true); await R.compileAsync(q, cam, cena).catch(() => 0)
  }))
}
function espelho(o) {   // espelho de verdade: a cena é desenhada de novo do outro lado
  const b = new T.Box3().setFromObject(o), s = b.getSize(new T.Vector3()), c = b.getCenter(new T.Vector3()); if (s.y < .3) return false
  const r = new Reflector(new T.CircleGeometry(s.y / 2, 64), { textureWidth: 1024, textureHeight: 1024, clipBias: .002 }); r.position.copy(c); const norte = c.z < -3.4   // encostado na parede norte ou sul do banheiro
  if (s.z < s.x) { r.position.z = norte ? b.max.z + .002 : b.min.z - .002; r.rotation.y = norte ? 0 : Math.PI } else { r.position.x = c.x > 7 ? b.min.x - .002 : b.max.x + .002; r.rotation.y = c.x > 7 ? -Math.PI / 2 : Math.PI / 2 }
  r.material.toneMapped = true; Object.assign(r.material.uniforms, LUTU); r.scale.set(s.z < s.x ? s.x / s.y : s.z / s.y, 1, 1); cena.add(r); GR.espelho = r; return true
}
async function fora() {
  const t = await tex('sondas/fora' + (leve ? '_p' : ''), false); t.minFilter = T.LinearFilter; t.generateMipmaps = false; t.wrapT = T.ClampToEdgeWrapping; t.needsUpdate = true
  const m = new T.Mesh(new T.SphereGeometry(24, 48, 32), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, uniforms: { ...LUTU, t: { value: t } }, vertexShader: 'varying vec3 d; void main() { d = position; gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 ); }', fragmentShader: `uniform sampler2D t; varying vec3 d; ${DEC} void main() { vec3 n = normalize( d ); vec2 u = vec2( atan( n.z, n.x ) / 6.2831853 + 0.5, 0.5 - asin( n.y ) / 3.14159265 ); gl_FragColor = vec4( dec( texture2D( t, u ).rgb ), 1.0 );\n#include <tonemapping_fragment>\n}` })); m.position.copy(v3(4, 4.5, 1.6)); m.renderOrder = -1; cena.add(m)
}

// ---------- andar: um mapa do chão livre, de 5 em 5 cm
let CH; const livre = (x, y) => { const i = Math.floor((x - CH.x0) / CH.p), j = Math.floor((y - CH.y0) / CH.p); return i >= 0 && j >= 0 && i < CH.w && j < CH.h && CH.d[j * CH.w + i] === 1 }
const eu = { x: -1.95, y: 3.2, g: -Math.PI / 2, a: -.03, z: 1.52 }, alvo = { g: eu.g, a: eu.a }, vel = { x: 0, y: 0 }; let caminho = null, passeio = null, dentro = false, ev = 1.75, passo = 0
function rota(x, y) {   // caminho mais curto pelo chão livre (busca em largura com peso)
  const W = CH.w, idx = (x, y) => Math.floor((y - CH.y0) / CH.p) * W + Math.floor((x - CH.x0) / CH.p), xy = i => [CH.x0 + (i % W + .5) * CH.p, CH.y0 + (Math.floor(i / W) + .5) * CH.p]
  let fim = -1, md = .8; for (let j = -16; j <= 16; j++) for (let i = -16; i <= 16; i++) { const a = x + i * CH.p, b = y + j * CH.p, q = Math.hypot(i, j) * CH.p; if (q < md && livre(a, b)) { md = q; fim = idx(a, b) } }
  let ini = idx(eu.x, eu.y); if (fim < 0) return null; if (CH.d[ini] !== 1) { let m = 1; for (let j = -10; j <= 10; j++) for (let i = -10; i <= 10; i++) { const q = Math.hypot(i, j) * CH.p; if (q < m && livre(eu.x + i * CH.p, eu.y + j * CH.p)) { m = q; ini = idx(eu.x + i * CH.p, eu.y + j * CH.p) } } } const D = new Float32Array(CH.d.length).fill(1e9), V = new Int32Array(CH.d.length).fill(-1), B = [[ini]]; D[ini] = 0
  for (let k = 0; k < B.length && D[fim] >= k - 1; k++) for (const i of B[k] ?? []) { if (Math.floor(D[i] * 2) !== k) continue; for (const [s, c] of [[1, 1], [-1, 1], [W, 1], [-W, 1], [W + 1, 1.41], [W - 1, 1.41], [-W + 1, 1.41], [-W - 1, 1.41]]) { const n = i + s; if (CH.d[n] !== 1) continue; const q = D[i] + c; if (q < D[n] - 1e-4) { D[n] = q; V[n] = i; (B[Math.floor(q * 2)] ??= []).push(n) } } }
  if (V[fim] < 0) return null; let P = []; for (let i = fim; i >= 0; i = V[i]) P.unshift(xy(i)); const o = [P[0]]; let a = 0
  const reta = (p, q) => { const n = Math.ceil(Math.hypot(q[0] - p[0], q[1] - p[1]) / .03); for (let t = 0; t <= n; t++) if (!livre(p[0] + (q[0] - p[0]) * t / n, p[1] + (q[1] - p[1]) * t / n)) return false; return true }
  while (a < P.length - 1) { let b = P.length - 1; while (b > a + 1 && !reta(P[a], P[b])) b--; o.push(P[b]); a = b } return o.slice(1)
}
const raio = new T.Raycaster(), marca = new T.Mesh(new T.RingGeometry(.10, .13, 40), new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); marca.rotation.x = -Math.PI / 2; marca.renderOrder = 5; cena.add(marca)
function toca(e) {
  if (!dentro || passeio) return; raio.setFromCamera(new T.Vector2(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2), cam); const o = raio.ray.origin, d = raio.ray.direction; if (d.y > -.04) return
  const t = -o.y / d.y; let x = o.x + d.x * t, y = -(o.z + d.z * t); const p = rota(x, y); if (!p) return
  caminho = p; const f = p[p.length - 1]; marca.position.copy(v3(f[0], f[1], .012)); marca.material.opacity = .85
}
let pega = null; const pts = new Map()
tela.addEventListener('pointerdown', e => { tela.setPointerCapture(e.pointerId); pts.set(e.pointerId, 1); if (pts.size > 1) { pega = null; return } pega = { x: e.clientX, y: e.clientY, m: 0 }; tela.classList.add('puxando') })
tela.addEventListener('pointermove', e => { if (!pega || !dentro) return; const dx = e.clientX - pega.x, dy = e.clientY - pega.y; pega.m += Math.abs(dx) + Math.abs(dy); pega.x = e.clientX; pega.y = e.clientY; if (passeio) return; const k = cam.fov * Math.PI / 180 / innerHeight * 1.15; alvo.g += dx * k; alvo.a = Math.max(-1.2, Math.min(1.1, alvo.a + dy * k)) })
const solta = e => { pts.delete(e.pointerId); tela.classList.remove('puxando'); if (pega && pega.m < 8 && e.type === 'pointerup') toca(e); pega = null }
tela.addEventListener('pointerup', solta); tela.addEventListener('pointercancel', solta)
const tec = {}; const T2 = { ArrowUp: 'f', KeyW: 'f', ArrowDown: 't', KeyS: 't', KeyA: 'e', KeyD: 'd', ArrowLeft: 'ge', ArrowRight: 'gd' }
addEventListener('keydown', e => { if (T2[e.code] && dentro && !e.metaKey && !e.ctrlKey) { tec[T2[e.code]] = 1; e.preventDefault(); caminho = null; some() } }); addEventListener('keyup', e => { delete tec[T2[e.code]] }); addEventListener('blur', () => { for (const k in tec) delete tec[k] })

// ---------- planta: mostra onde se está e leva a cada cômodo
const NS = 'http://www.w3.org/2000/svg', svg = document.createElementNS(NS, 'svg'), PRONTO = new Set(), el = (n, a, p = svg) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); p.append(e); return e }; let bola
function desenha() {
  svg.setAttribute('viewBox', '0 -8.2 8.4 8.2'); const vao = planta.vaos
  for (const [k, l] of Object.entries(LUGAR)) if (l.nome && l.de) { const [a, b, c, d] = l.caixa, r = el('rect', { x: a, y: -d, width: c - a, height: d - b, class: 'c falta', id: 'm-' + k, tabindex: 0, role: 'button', 'aria-label': 'Ir para: ' + l.nome }); r.onclick = () => pula(k); r.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pula(k) } } }
  for (const w of planta.paredes) { const h = w.x1 - w.x0 > w.y1 - w.y0, A = h ? w.x0 : w.y0, B = h ? w.x1 : w.y1; let c = A; const seg = (a, b) => b > a && el('rect', { class: 'p', ...(h ? { x: a, y: -w.y1, width: b - a, height: w.y1 - w.y0 } : { x: w.x0, y: -b, width: w.x1 - w.x0, height: b - a }) }); for (const v of vao.filter(v => v.parede === w.id).sort((a, b) => a.ini - b.ini)) { seg(c, v.ini); c = v.fim; if (v.tipo === 'janela') el('rect', { class: 'p', opacity: .35, ...(h ? { x: v.ini, y: -(w.y0 + w.y1) / 2 - .02, width: v.fim - v.ini, height: .04 } : { x: (w.x0 + w.x1) / 2 - .02, y: -v.fim, width: .04, height: v.fim - v.ini }) }) } seg(c, B) }
  for (const s of [[.08, 6.9, .04, 1.2], [3.98, 6.9, .04, 1.2], [.08, 8.08, 3.94, .04]]) el('rect', { class: 'p', x: s[0], y: -s[1] - s[3], width: s[2], height: s[3] })
  for (const [k, l] of Object.entries(LUGAR)) if (l.nome && l.de) { const [a, b, c, d] = l.caixa; el('text', { x: (a + c) / 2, y: -(b + d) / 2, id: 't-' + k, class: 'falta' }).textContent = l.nome }
  bola = el('g', {}); el('path', { d: 'M0,0 L-.42,-.9 A1,1 0 0 1 .42,-.9 Z', fill: '#b9552f', opacity: .35 }, bola); el('circle', { r: .17, fill: '#b9552f', stroke: '#efe9dd', 'stroke-width': .05 }, bola); $('#mapa').append(svg)
}
const libera = k => { PRONTO.add(k); for (const p of 'mt') document.getElementById(`${p}-${k}`)?.classList.remove('falta') }
const onde = (x = eu.x, y = eu.y) => { for (const [k, l] of Object.entries(LUGAR)) { const c = l.caixa; if (x >= c[0] - .08 && x <= c[2] + .08 && y >= c[1] - .08 && y <= c[3] + .08) return k } return x < 0 ? 'hall' : 'sala' }
const giro = (a, b) => Math.atan2(-(b[0] - a[0]), b[1] - a[1])
function pula(k) { const l = LUGAR[k]; if (!PRONTO.has(k) || passeio) return; some(); $('#escuro').classList.add('on'); setTimeout(() => { caminho = null; marca.material.opacity = 0;[eu.x, eu.y] = l.de; eu.g = alvo.g = giro(l.de, l.para); eu.a = alvo.a = k === 'varanda' ? -.08 : -.12; ev = l.luz; $('#escuro').classList.remove('on') }, 230) }
const some = () => { $('#dica').hidden = true }
function mostra() { const f = Math.min(1, feito / Math.max(total, 60)); if (!pronto) $('#barra').style.width = f * 100 + '%' }

// ---------- quadro a quadro
const rel = new T.Timer(), liso = t => t * t * (3 - 2 * t); let pronto = false, quadros = 0
function mede() { const w = innerWidth, h = innerHeight; R.setSize(w, h, false); cam.aspect = w / h; cam.fov = w > h ? 58 : 74; cam.updateProjectionMatrix() } addEventListener('resize', mede); mede()
const lim = v => Math.min(1, Math.max(0, v)); let tp = -1
function anda(dt) {
  if (tp >= 0) { tp += dt; porta.rotation.y = -1.25 * (liso(lim(tp / 1.7)) - liso(lim((tp - 4) / 1.5))); if (tp > 5.6) tp = -1 }   // abre, espera a câmera passar e fecha
  if (passeio) {   // entrada: a porta abre e a câmera passa por ela
    passeio.t += dt; const t = passeio.t, K = passeio.k, f = Math.min(1, Math.max(0, (t - .7) / 4.2)), u = liso(f) * (K.length - 1), i = Math.min(K.length - 2, Math.floor(u)), s = u - i, g = c => { const p = K[Math.max(0, i - 1)][c], a = K[i][c], b = K[i + 1][c], q = K[Math.min(K.length - 1, i + 2)][c]; return .5 * (2 * a + (b - p) * s + (2 * p - 5 * a + 4 * b - q) * s * s + (3 * a - p - 3 * b + q) * s * s * s) }
    eu.x = g(0); eu.y = g(1); eu.g = alvo.g = g(2); eu.a = alvo.a = g(3); if (f >= 1) { passeio = null; $('#mapa').hidden = false; const d = $('#dica'); d.textContent = leve ? 'Arraste para olhar. Toque no chão para andar.' : 'Arraste para olhar. Clique no chão ou use as setas para andar.'; d.hidden = false; setTimeout(some, 9000) } return
  }
  if (!dentro) return; let fx = 0, fy = 0; const s = Math.sin(eu.g), c = Math.cos(eu.g), fr = (tec.f || 0) - (tec.t || 0), la = (tec.d || 0) - (tec.e || 0); alvo.g += ((tec.ge || 0) - (tec.gd || 0)) * 1.7 * dt
  if (fr || la) { const n = Math.hypot(fr, la); fx = (-s * fr + c * la) / n * 1.5; fy = (c * fr + s * la) / n * 1.5 }
  else if (caminho) { const p = caminho[0], dx = p[0] - eu.x, dy = p[1] - eu.y, q = Math.hypot(dx, dy); if (q < (caminho.length > 1 ? .12 : .04)) { caminho.shift(); if (!caminho.length) { caminho = null; some() } } else { const v = Math.min(1.7, caminho.length > 1 ? 1.7 : q * 3.2 + .15); fx = dx / q * v; fy = dy / q * v } }
  const k = 1 - Math.exp(-dt * 9); vel.x += (fx - vel.x) * k; vel.y += (fy - vel.y) * k; const nx = eu.x + vel.x * dt, ny = eu.y + vel.y * dt; if (livre(nx, eu.y)) eu.x = nx; else vel.x = 0; if (livre(eu.x, ny)) eu.y = ny; else vel.y = 0
  marca.material.opacity = Math.max(0, marca.material.opacity - dt * (caminho ? .25 : 2.5)); const m = 1 - Math.exp(-dt * 16); eu.g += (alvo.g - eu.g) * m; eu.a += (alvo.a - eu.a) * m
}
function quadro(now) {
  rel.update(now); const dt = Math.min(.05, rel.getDelta()); anda(dt); cam.position.copy(v3(eu.x, eu.y, eu.z)); cam.rotation.set(eu.a, eu.g, 0)
  const k = onde(); ev += (LUGAR[k].luz - ev) * (1 - Math.exp(-dt * 2.2)); R.toneMappingExposure = LUTU.sExp.value = 2 ** (window.__ev ?? ev); if (GR.espelho) GR.espelho.visible = eu.x > 5.0 && eu.y > 2.7 && eu.y < 4.1
  if (bola) { bola.setAttribute('transform', `translate(${eu.x} ${-eu.y}) rotate(${-eu.g * 180 / Math.PI})`); if (k !== quadro.k) { document.querySelector('#mapa .aqui')?.classList.remove('aqui'); document.getElementById('m-' + k)?.classList.add('aqui'); quadro.k = k } }
  R.render(cena, cam); quadros++
}

// ---------- começo: primeiro o que se vê da porta, depois o resto
async function comeca() {
  desenha(); const pega = (u, k) => conta(() => fetch(CASA + u).then(r => { if (!r.ok) throw new Error(u + ' ' + r.status); return r[k]() })), [m, l, c] = await Promise.all([pega('materiais.json', 'json'), pega('lut.bin', 'arrayBuffer'), pega('chao.json', 'json')]); MATS = m; CH = { ...c, d: Uint8Array.from(atob(c.d), x => x.charCodeAt(0)) }
  { const b = new Uint8Array(l), n = 48, q = new Uint8Array(n ** 3 * 4); for (let i = 0; i < n ** 3; i++) { q[i * 4] = b[i * 3]; q[i * 4 + 1] = b[i * 3 + 1]; q[i * 4 + 2] = b[i * 3 + 2]; q[i * 4 + 3] = 255 } const t = new T.Data3DTexture(q, n, n, n); t.minFilter = t.magFilter = T.LinearFilter; t.needsUpdate = true; LUTU.lut.value = t }
  const G = (...a) => Promise.all(a.map(([g, t, s]) => grupo(g, t, s)))
  await Promise.all([G(['hall', 'luz', 'hall'], ['hall', 'vert', 'hall'], ['casca_hall', 'luz', 'hall'], ['porta', 'luz', 'hall'], ['casca_sala', 'luz', 'sala'], ['sala', 'luz', 'sala'], ['sala', 'vert', 'sala'], ['sala', 'claro', 'sala'], ['varanda', 'claro', 'varanda'], ['casca_corredor', 'luz', 'corredor']), fora()])
  pronto = true; $('#barra').style.width = '100%'; $('#rotulo').textContent = 'Entrar'; const b = $('#entrar'); b.disabled = false; b.focus({ preventScroll: true }); libera('sala'); R.setAnimationLoop(quadro)
  b.onclick = () => { $('#entrada').classList.add('sai'); setTimeout(() => $('#entrada').remove(), 450); dentro = true; tp = 0; tela.focus(); const g = -Math.PI / 2; passeio = { t: 0, k: [[-1.95, 3.2, g, -.03], [-.9, 3.2, g, -.04], [.4, 3.2, g + .12, -.06], [1.35, 3.28, g + .75, -.09], [2.2, 3.55, .42, -.11]] } }
  await G(['cozinha', 'luz', 'cozinha'], ['cozinha', 'vert', 'cozinha'], ['cozinha', 'claro', 'cozinha']); libera('cozinha')
  await G(['casca_varanda', 'luz', 'varanda'], ['varanda', 'luz', 'varanda'], ['varanda', 'vert', 'varanda']); libera('varanda')
  await G(['corredor', 'luz', 'corredor'], ['corredor', 'vert', 'corredor'], ['casca_quarto1', 'luz', 'quarto1'], ['quarto1', 'luz', 'quarto1'], ['quarto1', 'vert', 'quarto1'], ['quarto1', 'claro', 'quarto1']); libera('quarto1')
  await G(['casca_banheiro', 'luz', 'banheiro'], ['banheiro', 'luz', 'banheiro'], ['banheiro', 'vert', 'banheiro'], ['banheiro', 'claro', 'banheiro']); libera('banheiro')
  await G(['casca_quarto2', 'luz', 'quarto2'], ['quarto2', 'luz', 'quarto2'], ['quarto2', 'vert', 'quarto2'], ['quarto2', 'claro', 'quarto2']); libera('quarto2'); window.__tudo = true
}
window.__casa = { T, eu, alvo, pula, R, cena, cam, rota, get quadros() { return quadros }, vai(x, y, g, a) { caminho = null; dentro = true; passeio = null; Object.assign(eu, { x, y, g, a }); Object.assign(alvo, { g, a }) } }
comeca().catch(e => { console.error(e); const a = $('#aviso'); a.textContent = navigator.onLine ? 'Não deu para abrir a casa neste aparelho. Tente no computador ou atualize a página.' : 'Sem internet. Conecte e atualize a página.'; a.hidden = false })
