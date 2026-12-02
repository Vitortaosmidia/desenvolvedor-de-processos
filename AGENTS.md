# Desenvolvedor de Processos

Este repositório distribui uma skill (instruções, referências e scripts Python) para Claude.ai,
ChatGPT, Claude Code e Codex. Não é um aplicativo: não há servidor nem build.

## Fontes e escopo

- A skill vive em `desenvolvedor-de-processos/`. `SKILL.md` é a entrada; as `references/` são lidas
  por etapa. O `name` do cabeçalho do `SKILL.md` é o identificador da skill.
- O ChatGPT usa `chatgpt/instrucoes-gpt.md` (até 8.000 caracteres) e os arquivos que
  `scripts/empacotar.py` copia para `conhecimento/` (até 20).
- `processo.json` é a fonte única de todos os formatos. Mudou o esquema? Atualize juntos
  `references/esquema-processo.md`, `processo.py`, os geradores, `assets/exemplo-processo.json` e
  `testar.py`.
- Português do Brasil em tudo: instruções, documentação, mensagens dos scripts e commits.

## Mudanças e validação

- Menor mudança completa. Sem dependência nova: os scripts só usam a biblioteca padrão, reportlab,
  openpyxl e python-docx, que já existem no ambiente de código do Claude e do ChatGPT.
- Nenhum arquivo `.md` ou `.py` passa de 350 linhas.
- Antes de concluir, rode e leia a saída de:
  - `python desenvolvedor-de-processos/scripts/testar.py`
  - `python scripts/validar_repo.py`
  - `python scripts/empacotar.py`
- Mudou um gerador? Regere os arquivos de `exemplos/` e as prévias em `docs/assets/` (página 1 e a
  página do fluxograma do PDF).
- Não coloque dado de empresa ou pessoa real em exemplos, nem credenciais em lugar nenhum.
- Publicar, dar push ou criar release só com pedido explícito.

## Release

1. Escreva as notas da release: o que mudou para quem usa a skill.
2. `python scripts/empacotar.py`
3. `gh release create vX.Y.Z dist/desenvolvedor-de-processos-completo.zip dist/desenvolvedor-de-processos.zip`
   Os links do README apontam para `releases/latest/download/`, então não mudam.
