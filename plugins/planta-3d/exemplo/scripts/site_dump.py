"""Lê os materiais usados no site e grava renders/site/materiais.json (valores, imagens e escala da UV)."""
import bpy, json, os
out = {}
for m in {s.material for o in bpy.data.objects if o.get('tipo') for s in o.material_slots if s.material}:
    t = m.node_tree; bs = [n for n in t.nodes if n.type == 'BSDF_PRINCIPLED']; d = {'tipos': [n.type for n in t.nodes if 'BSDF' in n.type]}
    if bs:
        b = bs[0]; I = b.inputs; d.update(cor=list(I['Base Color'].default_value)[:3], rough=I['Roughness'].default_value, metal=I['Metallic'].default_value, spec=I['Specular IOR Level'].default_value, emit=[c * I['Emission Strength'].default_value for c in list(I['Emission Color'].default_value)[:3]], sheen=I['Sheen Weight'].default_value, coat=I['Coat Weight'].default_value)
        ims = {}
        for n in t.nodes:
            if n.type == 'TEX_IMAGE' and n.image and n.name != 'LUZ':
                for l in n.outputs[0].links:
                    k = l.to_socket.name; ims.setdefault(l.to_node.type + ':' + k, bpy.path.abspath(n.image.filepath, library=n.image.library))
                for l in n.outputs['Alpha'].links: ims.setdefault('ALFA_DE:' + l.to_socket.name, bpy.path.abspath(n.image.filepath, library=n.image.library))
        d['imagens'] = ims
        for n in t.nodes:
            if n.type == 'MAPPING': d['escala'] = list(n.inputs['Scale'].default_value)[:2]
            if n.type == 'HUE_SAT': d['hsv'] = [n.inputs[k].default_value for k in ('Hue', 'Saturation', 'Value')]
            if n.type == 'MIX' and n.blend_type == 'MULTIPLY': d['tinta'] = [n.inputs[0].default_value, list(n.inputs[7].default_value)[:3]]
            if n.type == 'MAP_RANGE' and any(l.to_socket.name == 'Roughness' for l in n.outputs[0].links): d['faixa'] = [n.inputs['To Min'].default_value, n.inputs['To Max'].default_value]
            if n.type == 'NORMAL_MAP': d['relevo'] = n.inputs['Strength'].default_value
    d['oculta'] = [n.name for n in t.nodes if n.type == 'EMISSION']; out[m.name] = d
json.dump(out, open('renders/site/materiais.json', 'w'), indent=1, default=str)
for m in bpy.data.materials:   # imagem embutida no arquivo do móvel: grava em disco
    if m.name in out and any(v == '' for v in out[m.name].get('imagens', {}).values()):
        n = next(n for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image and not n.image.filepath and n.name != 'LUZ'); p = f'{os.getcwd()}/renders/site/tex/{m.name}_embutida.png'; n.image.save(filepath=p) if n.image.packed_file or n.image.has_data else None; print('EMBUTIDA', m.name, [o.name for o in bpy.data.objects if m.name in o.material_slots], os.path.exists(p))
        out[m.name]['imagens'] = {k: (v or p) for k, v in out[m.name]['imagens'].items()}
json.dump(out, open('renders/site/materiais.json', 'w'), indent=1, default=str)
