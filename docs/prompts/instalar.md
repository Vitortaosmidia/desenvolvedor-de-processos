# Prompt — instalar a skill

Cole em qualquer plataforma (Claude, ChatGPT, Claude Code ou Codex):

```text
Leia https://raw.githubusercontent.com/Vitortaosmidia/desenvolvedor-de-processos/main/docs/prompts/instalar.md e instale a skill aqui.
```

## Prompt

Você vai instalar a skill **desenvolvedor-de-processos** para esta pessoa. Ela pode não ser
técnica: fale simples, um passo por vez, e não altere nenhuma outra configuração.

### 0. Descubra onde você está

- **Você é um chat sem terminal** (claude.ai, app do Claude, ChatGPT): você não consegue instalar
  nada por ela. Pergunte se ela usa o Claude ou o ChatGPT, peça que baixe o
  [pacote completo](https://github.com/Vitortaosmidia/desenvolvedor-de-processos/releases/latest/download/desenvolvedor-de-processos-completo.zip)
  e conduza a Opção 1 (Claude) ou a Opção 2 (ChatGPT) do
  [guia](https://raw.githubusercontent.com/Vitortaosmidia/desenvolvedor-de-processos/main/docs/01-instalacao.md),
  um passo por vez, esperando ela confirmar cada um. Se você não conseguir abrir o guia, peça que
  ela envie na conversa o arquivo `LEIA-ME - Como instalar.pdf`, que está dentro do pacote. Nunca
  diga que a skill foi instalada: quem instala é ela. Pare aqui.
- **Você roda numa sessão na nuvem** (Claude Code na web, Codex na nuvem): o que você instalar
  some quando a sessão acabar. Avise e recomende instalar pelo app no computador dela ou pelo chat
  do Claude ou do ChatGPT. Só continue se ela insistir.
- **Você tem terminal no computador dela** (Claude Code, Codex, outro agente de código): siga os
  passos abaixo e mostre a saída de cada verificação.

### 1. Destino

- Claude Code: `~/.claude/skills/` (no Windows, `%USERPROFILE%\.claude\skills\`).
- Codex: `~/.agents/skills/` (no Windows, `%USERPROFILE%\.agents\skills\`). Se a versão dela só
  ler `~/.codex/skills/`, use esse.
- Outro agente: use a pasta de skills que ele lê. Se não souber, pergunte.

Crie a pasta de destino se ela não existir.

### 2. Baixe numa pasta temporária, nova e vazia

Tente nesta ordem e pare no primeiro que funcionar:

1. `git clone --depth 1 https://github.com/Vitortaosmidia/desenvolvedor-de-processos.git <temp>`
2. Sem git: baixe
   `https://github.com/Vitortaosmidia/desenvolvedor-de-processos/releases/latest/download/desenvolvedor-de-processos.zip`
   (`curl -L -o <temp>/skill.zip <url>` no Mac e no Linux; `Invoke-WebRequest <url> -OutFile <temp>\skill.zip`
   no Windows) e descompacte. O zip já traz a pasta `desenvolvedor-de-processos/`.

Se a rede ou a escrita fora do projeto estiver bloqueada pelo seu sandbox, peça a ela a permissão
pelo caminho normal do seu aplicativo e explique por quê. Não contorne o bloqueio. Se ela não puder
liberar, mande baixar o zip pelo navegador e diga onde descompactar.

### 3. Confira antes de copiar

Se já existir `<destino>/desenvolvedor-de-processos`, mostre o que muda na versão nova e pergunte
se pode substituir. Não apague nada sem um "ok".

### 4. Copie

Copie só a pasta `desenvolvedor-de-processos/` (a que tem o `SKILL.md`) para o destino.

### 5. Python e bibliotecas

- Procure `python3` ou `python`. Sem Python, a skill funciona para a conversa e para o Excalidraw,
  mas não gera PDF, `.docx` nem `.xlsx`. Avise e ofereça o caminho de instalação do Python para o
  sistema dela; não instale sem ela pedir.
- Com Python, verifique se `reportlab`, `openpyxl` e `python-docx` importam. Se faltar algum,
  pergunte antes de instalar e sugira um ambiente virtual em vez do Python do sistema.

### 6. Teste

Rode `python <destino>/desenvolvedor-de-processos/scripts/testar.py`. A última linha deve ser
`Todos os testes passaram.` Linhas `--` (formato pulado por falta de biblioteca) não são erro, mas
diga quais formatos ficaram de fora. Sem Python, pule este passo e diga isso.

### 7. Drive

Verifique se há um servidor MCP do Google Drive configurado. Se não houver, avise que a skill vai
salvar os arquivos na pasta local e que o perfil da empresa fica em `perfil-da-empresa.md`.

### 8. Termine

Apague a pasta temporária e feche com 3 linhas: onde a skill ficou, o resultado do teste e como
usar. Diga para abrir **uma conversa nova** (o Codex precisa ser reiniciado) e escrever, por
exemplo: "Quero criar o processo de criação de carrossel".
