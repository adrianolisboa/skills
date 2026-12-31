---
name: 2-paredes
description: Etapa 2 da casa em 3D. Levanta a casa vazia no Blender a partir do plan.json.
disable-model-invocation: true
---

# Etapa 2: paredes

`RAIZ` é `${CLAUDE_SKILL_DIR}/../..`. Precisa do `plan.json` da etapa 1.

Escreva `scripts/build.py`, que lê o `plan.json`, monta tudo do zero e salva `renders/casa.blend`. Rode com `blender -b --factory-startup -P scripts/build.py`. O `build.py` e o `lib.py` de `RAIZ/exemplo/scripts` mostram como fazer o vidro, a porta e a parede com vão, mas as posições de lá são daquele apartamento: não copie o arquivo inteiro.

- Tamanho de verdade em tudo: grossura das paredes, vãos, folha da porta, trilho, caixilho, vidro.
- Parede com vão vira pedaços (dos lados, em cima e embaixo do vão). É mais seguro que recortar um buraco.
- Rodapé, batente, peitoril, soleira e teto. Quina arredondada em 2 mm: aresta viva denuncia o 3D.
- Vidro com espessura. Na face de trás, deixe a luz passar direto, senão aparece uma mancha preta curva na janela.
- Portas internas abertas em `aberta` graus (anote no `plan.json`), sem encostar em parede nem em móvel que virá.
- Tudo em cinza claro por enquanto, com um céu branco liso de luz provisória e a exposição alta o bastante para enxergar os cantos. A luz de verdade vem na etapa 3.
- Uma câmera por cômodo, a 1,35 m do chão, na vertical, lente entre 20 e 28 mm, dentro do cômodo.

Escreva também `scripts/shot.py`, que renderiza uma câmera com largura e amostras escolhidas. Imagem de conferência: 960 px e poucas amostras. Faça também uma vista de cima, com o teto e as paredes acima de 1,20 m invisíveis só para a câmera: é nela que se confere a posição das portas agora e do sol na etapa 3.

**Teste de fresta:** tampe portas e janelas por fora, suba a exposição em 6 pontos e renderize cada cômodo. Tem que sair preto. Risco claro numa quina é parede que não encosta.

**Pronto quando** cada cômodo tem uma imagem, passou no teste de fresta e a pessoa reconheceu a casa.
