---
name: 7-site
description: Etapa 7 da casa em 3D. Leva a casa para o navegador com a luz do Blender já gravada.
disable-model-invocation: true
---

# Etapa 7: site

`RAIZ` é `${CLAUDE_SKILL_DIR}/../..`. Precisa dos cômodos aprovados na etapa 5.

O navegador não calcula a luz como o Blender. Por isso ela vai pronta, gravada nas superfícies. O caminho inteiro está em `RAIZ/exemplo/scripts/site_*.py` (a ordem, em `site.sh`) e em `RAIZ/exemplo/site/main.js`.

1. **Prepare.** Junte as peças por cômodo e por material. Tire o que ninguém vê: costas de armário, face de fora das paredes, miolo de estofado. Procure o que atravessa parede: a sombra ficaria gravada do outro lado.
2. **Grave a luz** no Cycles, direta e indireta, sem a cor. Parede, piso e peça grande recebem uma imagem por cômodo. Tecido, planta e miudeza recebem a luz em cada vértice, num atributo com nome próprio começado por `_`: o exportador põe uma cor branca na frente se você usar a cor de vértice comum.
3. **Limpe o ruído** da imagem gravada. Preencha a sobra em volta de cada peça com o espelho da borda; borda esticada vira risco.
4. **Reflexos:** uma imagem em 360 graus por cômodo. **Janelas:** uma imagem da vista.
5. **Monte com three.js.** Cor da textura vezes a luz gravada, mais o reflexo. Nenhuma lâmpada. O reflexo não ilumina de novo: se o site está mais claro que a foto, a luz entrou duas vezes.
6. **Cor:** a mesma tabela AgX do Blender, exportada para um arquivo, com a exposição de cada cômodo.
7. **Comprima:** meshopt e WebP. Use a mesma grade de posições para todas as peças, senão aparecem frestas pontilhadas entre elas. O que carrega antes de entrar fica abaixo de 10 MB.
8. Se um arquivo falhar no caminho, tente de novo antes de mostrar erro: celular com sinal ruim é o caso comum.

**Pronto quando** três vistas do Blender e do site, na mesma câmera e lado a lado, parecem a mesma foto. Mostre os pares à pessoa e diga o que ainda difere.
