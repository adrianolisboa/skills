---
name: 1-medidas
description: Etapa 1 da casa em 3D. Lê a planta e grava todas as medidas em plan.json.
disable-model-invocation: true
---

# Etapa 1: medidas

`RAIZ` é `${CLAUDE_SKILL_DIR}/../..`.

Só números nesta etapa. Um erro aqui aparece em todas as outras.

1. Abra a planta em tamanho cheio e liste o que dá para ler: cotas, escala, nomes dos cômodos, lado em que cada porta abre, janelas. Se for foto torta, use as cotas, não os pixels.
2. Pergunte o que faltar, tudo de uma vez e já com uma sugestão para a pessoa só confirmar:
   - altura do teto, cidade e onde fica o norte: sem sugestão, ela tem que dizer;
   - portas: 2,10 m de altura, dobradiça do lado da parede mais próxima, abrindo para dentro do cômodo;
   - janelas: do peitoril a 0,95 m até 2,15 m; no banheiro, de 1,60 m a 2,15 m;
   - posição de cada porta e janela na parede, quando a planta não mostra.

   Sem nenhuma cota na planta, peça o tamanho de uma parede e tire as outras pela proporção, avisando que são aproximadas.
3. Escreva o `plan.json`. O formato está no alto de `RAIZ/scripts/planta.py`; `RAIZ/exemplo/plan.json` é um exemplo pronto.
4. Rode `python3 RAIZ/scripts/planta.py confere` até fechar. Se a soma não bate, a diferença em m² costuma apontar a parede esquecida ou contada duas vezes. Não arredonde medida para fechar a conta: volte à planta.
5. Rode `planta.py desenha planta.png` e abra a imagem. O desenho pede o Pillow; se faltar, o script diz como instalar numa pasta do projeto. Compare com a original, cômodo por cômodo e vão por vão, com o lado em que cada porta abre. Se a pessoa descreveu a casa de cabeça, compare com cada frase dela.

**Pronto quando** a conta fecha e a pessoa viu o desenho, ao lado da planta dela se houver uma, e disse que é a mesma casa. Mostre à parte cada medida sugerida ou tirada por proporção.
