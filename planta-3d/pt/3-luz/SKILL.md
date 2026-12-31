---
name: 3-luz
description: Etapa 3 da casa em 3D. Põe o sol no lugar certo e acerta a exposição de cada cômodo, com a casa ainda cinza.
disable-model-invocation: true
---

# Etapa 3: luz

`RAIZ` é `${CLAUDE_SKILL_DIR}/../..`. Precisa da casa vazia da etapa 2.

A casa segue cinza: com cor, o erro de luz se esconde.

1. Pergunte o clima que a pessoa quer (manhã, fim de tarde, dia nublado) e proponha data e hora.
2. Rode `python3 RAIZ/scripts/sol.py <latitude> <data> <hora>`. Some o `norte` da planta à direção e diga em quais janelas o sol entra. Se não entra em nenhuma, proponha outra data. No sul do planeta o sol do meio dia fica ao norte, menos no verão perto do trópico, quando passa para o sul.
3. Rode `python3 RAIZ/scripts/ceus.py <altura>`: ele lista os céus do Poly Haven com o sol mais perto dessa altura, já medidos. Aceite até 1 grau de diferença; se nenhum serve, ande com a hora até casar com um. Ponha o nome em `assets.json` (`{"ceus": {"nome": "4k"}}`) e baixe com `python3 RAIZ/scripts/baixa.py`, rodando da pasta do projeto.
4. Gire o céu até o sol cair na direção calculada. Confira na vista de cima da etapa 2, com o teto invisível só para a câmera: a mancha de sol sai da janela para o lado oposto ao do sol. Não confie no número do ângulo, porque o lado em que o Blender conta costuma enganar.
5. Dê a cada câmera a sua exposição, como um fotógrafo. Um quarto do lado da sombra pode pedir quatro vezes mais que um do lado do sol. Com uma exposição só, algum cômodo sai preto. Cômodo que só vê céu fica azulado: ajuste o branco da câmera dele.
6. Cor pela conversão AgX. Luminária fica apagada de dia, salvo se a pessoa pedir.

**Pronto quando** todo cômodo se lê bem em cinza, a mancha de sol cai onde a conta diz, a janela não é um retângulo branco e a pessoa gostou da hora do dia. Anote data, hora, céu e exposições no `NOTES.md`.
