---
name: 4-materiais
description: Etapa 4 da casa em 3D. Escolhe o estilo com a pessoa e aplica pisos, paredes, madeiras e tecidos.
disable-model-invocation: true
---

# Etapa 4: materiais

`RAIZ` é `${CLAUDE_SKILL_DIR}/../..`. Precisa da luz aprovada na etapa 3.

1. Ofereça três estilos, uma frase cada, ligados à cidade e à casa da pessoa: piso, madeira, cor principal, uma cor de apoio. Espere a escolha e anote no `NOTES.md`.
2. Escolha as texturas no Poly Haven (`https://api.polyhaven.com/assets?t=textures`), ponha em `assets.json` no formato de `RAIZ/exemplo/assets.json` e baixe com `python3 RAIZ/scripts/baixa.py`.
3. Para cada textura, antes de usar:
   - **Tamanho real.** A API diz quantos milímetros ela cobre (`dimensions`). Anote em `texturas.json` e use para a escala.
   - **Cor média.** Meça a imagem. O nome engana: um linho que parecia cru era azul. Fugiu do estilo? Corrija no material ou troque.
4. O veio da madeira segue o comprimento da peça: tábua, porta, pé de mesa.
5. Azulejo, granilite e ripado saem melhor feitos por conta, com uma variação pequena de tom em cada peça.
6. Parede branca é tinta: um pouco abaixo do branco puro, e nunca lisa como plástico.
7. Duas peças iguais lado a lado não mostram o mesmo pedaço da textura: desloque uma delas.

**Pronto quando** nenhuma textura se repete a olho nu, a escala parece certa ao lado de uma porta (2,10 m) e a pessoa aprovou o estilo em dois cômodos, ou no único, se o projeto é de um cômodo só.
