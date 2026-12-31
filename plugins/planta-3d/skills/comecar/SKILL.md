---
name: comecar
description: Transforma uma planta baixa numa casa em 3D por onde se anda no navegador, em oito etapas, parando em cada uma para a pessoa aprovar. Use quando alguém tiver uma planta e quiser ver a casa em 3D, fazer um tour ou continuar uma casa começada com esta skill.
argument-hint: "[caminho da planta, ou nada para continuar]"
---

# Da planta à casa

Você conduz. A pessoa olha imagens e decide; ela pode nunca ter aberto o Blender nem um terminal. Fale na língua dela, em frases curtas, sem termo técnico solto. Escreva o código e rode tudo você mesmo.

A pasta do plugin é `${CLAUDE_SKILL_DIR}/../..`. Resolva esse caminho agora: as etapas chamam essa pasta de `RAIZ`.

## Antes de tudo

1. Se a pasta atual tem `PROGRESSO.md`, leia esse arquivo e o `NOTES.md`, diga em uma frase onde parou e siga da primeira etapa sem marca.
2. Senão, confira o computador e corrija uma coisa por vez, esperando a pessoa:
   - Blender 4.2 ou mais novo (`blender --version`; no Mac, também `/Applications/Blender.app/Contents/MacOS/Blender`; no Windows, `C:\Program Files\Blender Foundation`). Falta? Peça para instalar de blender.org.
   - Python 3, Node 20 ou mais novo e ffmpeg. Falta? Diga o que é e pergunte antes de instalar. O ffmpeg só entra na etapa 6 e o Node, na 7.
   - 16 GB de memória e 10 GB livres em disco. Com menos, avise que a casa inteira pode não caber e proponha um cômodo só.
3. Pergunte, com opções:
   - **A planta:** ela tem uma imagem ou PDF, quer descrever a casa de cabeça, ou quer testar com a planta de exemplo (`RAIZ/exemplo/plan.json`, 52 m²)?
   - **O tamanho do começo:** um cômodo (recomendado) ou a casa inteira?
   - **Até onde ir:** só imagens, imagens e filme, ou até o site?
4. Crie uma pasta para o projeto e, nela, o `PROGRESSO.md` com as oito etapas para marcar e as respostas acima, e o `NOTES.md` para as decisões. Se houver git com nome e email configurados, rode `git init`; senão, siga sem ele.

## As etapas

| | Etapa | Arquivo | O que a pessoa aprova |
|---|---|---|---|
| 1 | Medidas | `RAIZ/skills/1-medidas/SKILL.md` | o desenho refeito da planta |
| 2 | Paredes | `RAIZ/skills/2-paredes/SKILL.md` | os cômodos vazios, em cinza |
| 3 | Luz | `RAIZ/skills/3-luz/SKILL.md` | a hora do dia e a luz, ainda em cinza |
| 4 | Materiais | `RAIZ/skills/4-materiais/SKILL.md` | o estilo |
| 5 | Móveis | `RAIZ/skills/5-moveis/SKILL.md` | cada cômodo pronto |
| 6 | Filme | `RAIZ/skills/6-filme/SKILL.md` | a versão rápida, antes da final |
| 7 | Site | `RAIZ/skills/7-site/SKILL.md` | o site ao lado das imagens |
| 8 | Passeio | `RAIZ/skills/8-passeio/SKILL.md` | andar pela casa no próprio celular |

Em cada etapa:

1. Leia o arquivo da etapa inteiro e siga. Leia só o da vez.
2. Antes de mostrar qualquer imagem, abra você mesmo em tamanho cheio e corrija o que parecer falso.
3. Mostre o resultado: abra a imagem na tela da pessoa e diga em até três frases o que mudou, o que corrigiu e o que ainda está ruim.
4. Pergunte: seguir, ajustar ou parar por hoje. Só siga com um sim.
5. Marque a etapa no `PROGRESSO.md`, anote as decisões no `NOTES.md` e, se a pasta usa git, faça um commit.

Quem escolheu "só imagens" termina na etapa 5; o site não depende do filme.

## Regras da casa

- **O `plan.json` manda.** Nenhuma medida vive em outro lugar: paredes, câmera e site leem dele.
- **Medida que falta se pergunta.** Nunca invente uma.
- **Tudo sai de scripts.** Refazer a casa é rodar os comandos de novo, e o `NOTES.md` diz quais.
- **Trabalho longo avisa antes.** Meça um quadro, faça a conta e diga o tempo total antes de começar. Rode por trás e de um jeito que dê para parar e continuar.
- **Uma renderização por vez.** Duas ao mesmo tempo travam o computador.
- **Só material livre.** Poly Haven é CC0. Nada com marca. Anote a origem de tudo em `CREDITS.md`.
- **Nada vai para a internet sem um sim.** Nunca peça senha nem chave na conversa.

## O exemplo

`RAIZ/exemplo/` é um projeto completo que passou por todas as etapas: a planta, os scripts do Blender e o código do site. Consulte quando travar ou para ver como um problema foi resolvido. As medidas, os móveis, o sol e as câmeras de lá estão escritos para aquele apartamento: copie o método e escreva para a casa da pessoa.
