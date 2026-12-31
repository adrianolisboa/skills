---
name: 5-moveis
description: Etapa 5 da casa em 3D. Mobilia um cômodo por vez, com sinais de que alguém mora ali.
disable-model-invocation: true
---

# Etapa 5: móveis

`RAIZ` é `${CLAUDE_SKILL_DIR}/../..`. Precisa dos materiais da etapa 4. Um cômodo por vez, cada um aprovado antes do próximo.

1. Pergunte quem mora ali e o que não pode faltar. Liste os móveis com medida e lugar, e mostre a lista antes de montar.
2. Modelos prontos vêm do Poly Haven (`https://api.polyhaven.com/assets?t=models`): `assets.json`, depois `python3 RAIZ/scripts/baixa.py`. O que não existir lá, construa.
3. Almofada, manta e lençol passam por simulação de tecido. Pressão alta demais vira balão: baixe e ponha molas internas. Salve o resultado, para não simular de novo a cada montagem.
4. Sinais de uso: livro aberto, caneca, cadeira um pouco torta, manta caída de um lado.
5. Do lado de fora de cada janela tem que haver algo: árvore, prédio, telhado. Céu puro parece cenário.
6. Rode uma conferência por script: nenhum objeto atravessa parede, piso ou outro objeto. Folha de planta é a que mais escapa.
7. Olhe em tamanho cheio e procure:
   - capa de livro ou revista com nome de marca (troque ou vire);
   - lombada de livro virada para a parede;
   - objeto flutuando ou enterrado;
   - almofada na frente de um vaso, que parece uma coisa só;
   - quadro com a frente para a parede.

**Pronto quando** a pessoa aprovou cada cômodo e o caminho entre as portas tem 60 cm livres, porque as etapas 6 e 8 andam por ele.
