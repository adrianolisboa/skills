# Skills

[English](README.en.md)

Skills em português e inglês para o [Claude Code](https://claude.com/claude-code). Cada uma nasceu de um projeto que fiz e mostrei no [@iai.adriano](https://www.instagram.com/iai.adriano/) ou no [blog](https://www.adrianolisboa.com).

## Instalar

Dentro do Claude Code:

```
/plugin install planta-3d --marketplace adrianolisboa/skills
```

Se der erro, seu Claude Code é antigo: atualize com `claude update` no terminal. Se ele pedir, rode `/reload-plugins`.

## O que tem aqui

### planta-3d: da planta à casa em que se anda

[![Sala do apartamento em 3D](planta-3d/sala.jpg)](https://www.adrianolisboa.com/guia-planta-que-vira-casa/apartamento/)

[Ande por este apartamento](https://www.adrianolisboa.com/guia-planta-que-vira-casa/apartamento/). Ele saiu de uma planta de 52 m².

Para fazer o seu, abra o Claude Code numa pasta vazia e digite:

```
/planta-3d:comecar
```

O Claude confere o que falta instalar, pede a planta e faz uma etapa por vez. No fim de cada uma, mostra o resultado e espera o seu sim. Pode parar e voltar outro dia: o mesmo comando continua de onde parou.

| Etapa | Comando | O que sai |
|---|---|---|
| 1 | `/planta-3d:1-medidas` | a planta em números, conferida |
| 2 | `/planta-3d:2-paredes` | a casa vazia, em cinza |
| 3 | `/planta-3d:3-luz` | o sol da sua cidade, na hora que você escolher |
| 4 | `/planta-3d:4-materiais` | piso, paredes, madeira e tecido |
| 5 | `/planta-3d:5-moveis` | a casa mobiliada |
| 6 | `/planta-3d:6-filme` | um filme de uns 30 segundos |
| 7 | `/planta-3d:7-site` | a casa no navegador |
| 8 | `/planta-3d:8-passeio` | andar por ela no computador e no celular |

Os comandos das etapas servem para refazer uma parte só.

**Você precisa de** Claude Code num plano pago, [Blender](https://www.blender.org) (grátis) e um computador com 16 GB de memória. Comece por um cômodo: a casa inteira leva horas de computador ligado.

A versão para fazer à mão, pedido por pedido, está no [guia](https://www.adrianolisboa.com/guia-planta-que-vira-casa/). O código do apartamento está em [`planta-3d/exemplo`](planta-3d/exemplo).

A ideia e a ordem das etapas vêm do [vídeo do Kevin Vaghasiya](https://x.com/KevinVaghasiya5/status/2137564228500496467).

## Licença

[MIT](LICENSE). Use, mude e compartilhe.
