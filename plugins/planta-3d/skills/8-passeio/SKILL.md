---
name: 8-passeio
description: Etapa 8 da casa em 3D. Deixa o site fácil de andar, testa e publica se a pessoa quiser.
disable-model-invocation: true
---

# Etapa 8: passeio

`RAIZ` é `${CLAUDE_SKILL_DIR}/../..`. Precisa do site da etapa 7. Veja `RAIZ/exemplo/site/main.js` e `RAIZ/exemplo/scripts/site_chao.py`.

1. **Andar:** arrastar olha em volta; clicar ou tocar no chão anda até lá; setas também funcionam. A câmera fica na altura dos olhos.
2. **Não atravessar nada:** grave uma grade do chão livre, já descontada a largura de uma pessoa, e ache o caminho por ela.
3. **Planta no canto**, tirada do `plan.json`: mostra onde a pessoa está e leva ao cômodo tocado.
4. **Entrada pela porta da frente**, que abre, espera a câmera passar e fecha.
5. Uma frase de ajuda, que some no primeiro movimento. Aviso claro se o aparelho não abrir a casa.

Teste num navegador de verdade, em 390x844 e em 1440x900:

- a entrada, o toque no chão, o arrasto, as setas e a planta;
- o caminho de cada cômodo para todos os outros;
- o console sem erro.

Depois peça à pessoa para abrir no próprio celular, pela rede de casa, e contar o que estranhou.

**Publicar** só se ela quiser. Pergunte onde: um site que ela já tem ou um endereço novo. Ela faz o login; você nunca pede senha nem chave. Diga o peso do site e o limite de tráfego do plano escolhido, conferido na página da empresa. Depois de publicar, abra o endereço e repita o teste.

**Pronto quando** a pessoa andou pela casa no celular dela. Feche o `PROGRESSO.md` e diga como abrir, refazer e mudar a casa.
