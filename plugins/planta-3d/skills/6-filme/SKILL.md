---
name: 6-filme
description: Etapa 6 da casa em 3D. Faz o filme que sai da planta e passeia pela casa.
disable-model-invocation: true
---

# Etapa 6: filme

`RAIZ` é `${CLAUDE_SKILL_DIR}/../..`. Precisa dos cômodos aprovados na etapa 5. Pode ser pulada: o site não depende dela.

1. Combine o formato (em pé, deitado ou quadrado), a duração (30 segundos bastam) e o caminho. Um que funciona: a planta vista de cima, as paredes sobem, a câmera entra pela porta e termina na varanda.
2. Divida em planos curtos, um por cômodo, cada um com a sua exposição. Veja `RAIZ/exemplo/scripts/film.py`.
3. Câmera a 1,35 m, devagar, sem giro brusco, passando no meio dos vãos. Na planta que sobe, a câmera fica na vertical até o fim.
4. Faça uma versão rápida, em 480 px e poucas amostras, e mostre. Só siga com o caminho aprovado.
5. Renderize um quadro final e multiplique: diga à pessoa quantas horas vai levar. Os 34 segundos do exemplo levaram umas 7 horas num MacBook Air M5.
6. Grave quadro por quadro em PNG, um plano por vez, pulando os que já existem. Assim, se parar, continua de onde estava. Computador na tomada e sem dormir.
7. Confira o tremor: o filtro de ruído erra diferente em cada quadro e a parede lisa parece ferver. `RAIZ/exemplo/scripts/mede_mancha.py` mede e `estabiliza.py` resolve, alinhando os quadros vizinhos pela câmera e pela profundidade e tirando a média. Para isso, grave também a profundidade.
8. Junte com ffmpeg a partir da sequência numerada (`-framerate 24 -i %04d.png`). Lista com duração por quadro perde alguns. Conte os quadros do arquivo final.

**Pronto quando** o número de quadros bate, nada pisca nas paredes e a pessoa viu o filme inteiro.
