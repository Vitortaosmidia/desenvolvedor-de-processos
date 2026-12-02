# Validação: o que foi testado e o que não foi

## Testes automáticos

Rodam em toda alteração pelo GitHub Actions ([workflow](../.github/workflows/validar.yml)):

| Comando | O que confere |
|---|---|
| `python desenvolvedor-de-processos/scripts/testar.py` | validador do `processo.json` (código, versão, cores, ids, decisões, fluxo que chega ao fim); entradas ruins (nulos, texto no lugar de lista, caracteres de controle, fórmula em célula, logo SVG, versão numérica) sem quebrar; 300 fluxos sorteados sem nenhuma seta cruzando uma caixa; geração de PDF, Excalidraw, `.docx`, `.xlsx` e índice |
| `python scripts/validar_repo.py` | arquivos com até 350 linhas, instruções do GPT com até 8.000 caracteres, até 20 arquivos de conhecimento, links locais e cabeçalho do `SKILL.md` |
| `python scripts/empacotar.py` | monta os dois zips da release do zero |

O `testar.py` também roda sem as bibliotecas instaladas: os formatos que dependem delas aparecem
como pulados (`--`), e o restante é testado.

## Testes feitos durante a construção

- **Entrevista simulada de primeiro uso**: um agente no papel da dona de um estúdio fez a
  configuração inicial e criou um processo do zero. Medido: nenhuma mensagem com mais de 3
  perguntas, numeração do rascunho igual à do arquivo final e modo "proponho, você corrige"
  oferecido sem ela pedir.
- **Revisão simulada**: um processo informal de triagem de clínica passou pelo modo Revisar até
  virar versão 1.0.
- **Auditoria adversarial**: 39 casos de entrada maliciosa ou malformada, com 0 quebras depois das
  correções.
- **Excalidraw**: os arquivos gerados abriram no excalidraw.com com setas ligadas às caixas.
- **Instalação limpa**: o zip foi descompactado numa pasta nova e o autoteste passou.
- **Semgrep** (`semgrep --config auto`): 0 achados.

## O que ainda não foi testado

- **Conta real do Claude.ai ou do ChatGPT com o Google Drive conectado.** Os caminhos de cada
  conector seguem a documentação das plataformas, mas não foram exercidos numa conta de verdade.
- **Se o app do Google Drive no ChatGPT cria Docs e Sheets nativos.** Se não criar, a skill cai no
  plano B (`.docx`/`.xlsx` convertidos no Drive).
- **Conector do Excalidraw no ChatGPT**, que depende do plano permitir conectores personalizados.

Encontrou um problema? Abra uma *issue* com a plataforma, o que você pediu e o que aconteceu.
