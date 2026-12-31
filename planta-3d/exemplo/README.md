# Exemplo: apartamento de 52 m²

O código da casa que está em [adrianolisboa.com](https://www.adrianolisboa.com/guia-planta-que-vira-casa/apartamento/). Os móveis, as câmeras e as posições são deste apartamento. Modelos, texturas e imagens prontas não estão aqui, porque pesam: o primeiro comando baixa os livres.

Sol de 21 de junho, 10h (hora do sol), latitude 19,5 sul: altura de 38 graus, direção de 35,6 graus a partir do norte.

## Refazer

Da pasta `exemplo`, com `blender` no terminal:

1. `python3 scripts/fetch.py` baixa os materiais (686 MB).
2. `python3 scripts/arte.py` faz o quadro da sala.
3. `blender -b --factory-startup -P scripts/soft.py` simula os tecidos.
4. `blender -b --factory-startup -P scripts/build.py` monta a casa.
5. `scripts/preview.sh <versão> <largura> <amostras> <câmeras>` tira as fotos.
6. `scripts/filme.sh` faz o filme (umas 7 horas num MacBook Air M5).
7. `scripts/site.sh` prepara o site; depois, `cd site && npm install && npx vite`.

Os passos 6 e 7 usam um Python próprio: `python3 -m venv renders/.venv && renders/.venv/bin/pip install pillow numpy scipy opencv-python OpenEXR`. O passo 2 usa o Pillow no Python comum.

## Erros que custaram tempo

- A textura de linho era azul. Meça a cor média antes de usar.
- Uma exposição só deixa a cozinha preta. Cada vista tem a sua.
- Almofada com pressão alta vira balão. Molas internas seguram a forma.
- O vidro mostrava uma mancha preta curva: a luz se perdia dentro da folha. Deixar passar direto na face de trás resolveu.
- Os livros da estante estavam com a lombada para a parede.
- Na planta que sobe, a câmera inclinada pega o chão de fora. Mantenha na vertical.
- Desfoque de movimento com corte rente ao papel mancha a planta.
- O filtro de ruído erra diferente em cada quadro e a parede treme. `estabiliza.py` corrige e `mede_mancha.py` mede.
- Lista de quadros com duração, no ffmpeg, perdeu dois deles. Sequência numerada mantém todos.
- O exportador do Blender põe uma cor branca na frente da luz do vértice. Ela vai no atributo `_LUZ`.
- O filtro de ruído toma a borda esticada da textura por desenho. A borda é um espelho.
- Frestas entre peças somem quando todas usam a mesma grade de posições.
- Porta aberta a 83 graus entrava na bancada. Ficou em 72 e fecha depois que a câmera passa.
