# Prompt — instalar a skill no Claude Code ou no Codex

Cole no Claude Code ou no Codex, com acesso ao terminal:

```text
Leia https://raw.githubusercontent.com/Vitortaosmidia/desenvolvedor-de-processos/main/docs/prompts/instalar.md e instale a skill nesta máquina.
```

## Prompt

Você vai instalar a skill **desenvolvedor-de-processos** nesta máquina. Siga os passos em ordem e
mostre a saída de cada verificação. Não altere nenhuma outra configuração.

1. **Descubra o cliente.** Se você é o Claude Code, o destino é `~/.claude/skills/`. Se você é o
   Codex, o destino é `~/.agents/skills/` (se a sua versão só ler `~/.codex/skills/`, use esse).
2. **Baixe o repositório** numa pasta temporária, nova e vazia:
   `git clone --depth 1 https://github.com/Vitortaosmidia/desenvolvedor-de-processos.git <pasta-temporária>`.
3. **Confira antes de copiar.** Se já existir `<destino>/desenvolvedor-de-processos`, mostre a
   diferença para a versão nova e pergunte se pode substituir. Não apague nada sem um "ok".
4. **Copie** a pasta `desenvolvedor-de-processos/` do repositório (só ela) para o destino.
5. **Dependências Python.** Verifique se `reportlab`, `openpyxl` e `python-docx` importam. Se faltar
   algum, pergunte antes de instalar e sugira um ambiente virtual em vez do Python do sistema.
6. **Teste.** Rode `python <destino>/desenvolvedor-de-processos/scripts/testar.py` e mostre o
   resultado. A última linha deve ser `Todos os testes passaram.` Linhas `--` (formato pulado por
   falta de biblioteca) não são erro, mas avise quais formatos ficaram de fora.
7. **Drive.** Verifique se existe um servidor MCP do Google Drive configurado. Se não existir, avise
   que a skill vai salvar os arquivos na pasta local e que o perfil da empresa fica em
   `perfil-da-empresa.md`.
8. **Limpe** a pasta temporária e termine com um resumo de 3 linhas: onde a skill ficou, o
   resultado do teste e como usar ("Quero criar o processo de ...").
