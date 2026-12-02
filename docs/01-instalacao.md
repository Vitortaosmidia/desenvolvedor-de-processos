# Desenvolvedor de Processos — Como instalar e usar

Este pacote transforma o Claude ou o ChatGPT em um consultor de processos. Você diz "quero criar o
processo de criação de carrossel". Ele faz as perguntas certas, monta o processo com você e entrega
tudo pronto, com a sua marca: documento no Google Docs, planilha no Google Sheets, fluxograma no
Excalidraw e PDF. Tudo fica organizado no seu Google Drive.

## Onde baixar

Na página do projeto no GitHub, abra **Releases** (na coluna da direita) e baixe o arquivo
`desenvolvedor-de-processos-completo.zip`. Endereço direto:
https://github.com/Vitortaosmidia/desenvolvedor-de-processos/releases/latest

Descompacte. Dentro dele há:

- **1-Claude**: o arquivo `desenvolvedor-de-processos.zip`, para enviar no Claude.
- **2-ChatGPT**: o texto das instruções e a pasta `conhecimento` com os arquivos de apoio.
- **3-Claude-Code-e-Codex**: a pasta da skill, para quem usa os aplicativos de programação.
- **Este guia**, em `.md` e em `.pdf`.

Você só precisa instalar em uma plataforma. Se usar as duas, instale nas duas: o perfil da empresa
fica no seu Google Drive, então as duas enxergam a mesma configuração.

---

## Opção 1 — Claude (claude.ai ou aplicativo do Claude)

### Passo 1: ligar a criação de arquivos
1. Abra o Claude e clique no seu nome (canto inferior esquerdo) → **Configurações**.
2. Vá em **Capacidades**.
3. Ative **Execução de código e criação de arquivos**.

### Passo 2: instalar a skill
1. Ainda em **Capacidades**, desça até **Skills**.
2. Clique em **Enviar skill** (ou "+ Adicionar").
3. Escolha o arquivo `desenvolvedor-de-processos.zip`, que está na pasta **1-Claude** deste pacote.
   Não descompacte: envie o .zip do jeito que está.
4. Confira se a skill aparece ligada na lista.

### Passo 3: conectar o Google
1. Em **Configurações → Conectores**, conecte o **Google Drive** e faça login com a conta Google da
   empresa.
2. Conecte também **Google Docs** e **Google Sheets**, se aparecerem na lista. Eles permitem criar os
   documentos e planilhas direto no formato do Google.
3. (Opcional) Procure **Excalidraw** em Conectores → Explorar e conecte. Com ele, o fluxograma
   aparece desenhado dentro da conversa.

### Passo 4 (recomendado): criar um Projeto
1. No menu do Claude, vá em **Projetos → Novo projeto** e dê o nome "Processos da empresa".
2. Abra sempre as conversas de processos dentro desse projeto.

### Passo 5: usar
Abra uma conversa e escreva, por exemplo:
> Quero criar o processo de criação de carrossel.

Na primeira vez, ele faz a **configuração da empresa** (nome, logo, cores, time e ferramentas). Leva
uns 10 minutos e não se repete. Tenha o logo em PNG à mão.

---

## Opção 2 — ChatGPT

### Passo 1: conectar o Google Drive
1. No ChatGPT, clique no seu nome → **Configurações → Apps** (em algumas versões, "Conectores").
2. Conecte o **Google Drive** com a conta Google da empresa e autorize a criação e edição de
   arquivos quando ele pedir.

### Passo 2: criar o Projeto (recomendado)
1. No menu lateral, clique em **Projetos → Novo projeto** e dê o nome "Processos da empresa".
2. Abra as **configurações do projeto** (ícone de engrenagem ou "Instruções").
3. Copie todo o texto do arquivo `2-ChatGPT/instrucoes-gpt.txt` e cole em **Instruções**.
4. Em **Arquivos**, envie todos os arquivos da pasta `2-ChatGPT/conhecimento`.
5. Abra as conversas de processos sempre dentro desse projeto.

**Alternativa: GPT personalizado.** Em **Explorar GPTs → Criar → Configurar**, cole as mesmas
instruções, envie os mesmos arquivos em "Conhecimento" e ative **Interpretador de código e análise de
dados**. Atenção: dependendo do plano, um GPT personalizado pode não acessar o Google Drive. Nesse
caso, ele entrega os arquivos para você baixar e subir no Drive. Por isso o Projeto é a opção
recomendada.

### Passo 3 (opcional): Excalidraw no ChatGPT
Se o seu plano permite conectores personalizados (em **Configurações → Apps → Avançado**, pode ser
preciso ativar o "modo desenvolvedor"), adicione um conector com o endereço
`https://mcp.excalidraw.com`. Sem isso, o ChatGPT gera o arquivo do fluxograma (`.excalidraw`), que
você abre em excalidraw.com → Abrir.

### Passo 4: usar
Dentro do projeto, escreva:
> Quero criar o processo de atendimento no WhatsApp.

---

## Opção 3 — Claude Code ou Codex (para quem programa)

- **Atalho:** abra o Claude Code ou o Codex e cole:
  `Leia https://raw.githubusercontent.com/Vitortaosmidia/desenvolvedor-de-processos/main/docs/prompts/instalar.md e instale a skill nesta máquina.`
- **Claude Code (manual):** copie a pasta `3-Claude-Code-e-Codex/desenvolvedor-de-processos` para
  `~/.claude/skills/`.
- **Codex:** copie a mesma pasta para `~/.agents/skills/` (em algumas versões, `~/.codex/skills/`).
- Para salvar no Drive, é preciso ter um conector (MCP) do Google Drive configurado. Sem ele, os
  arquivos ficam na pasta local.
- Os scripts usam `reportlab`, `openpyxl` e `python-docx`:
  `pip install reportlab openpyxl python-docx`.
- Autoteste: `python scripts/testar.py`.

---

## O que pedir (exemplos)

- "Quero criar o processo de onboarding de cliente novo."
- "Mapeia nosso fluxo de vendas, do lead até o contrato assinado."
- "Faz um checklist de fechamento de caixa em planilha."
- "Quero o SLA do nosso atendimento."
- "Revisa esse processo e me diz o que melhorar" (envie o arquivo ou o link do Drive).
- "Quero organizar a empresa, por onde começo?"
- "Atualiza o perfil da empresa: mudamos o logo."

## Como fica no seu Drive

```
Processos/
├── 00 - Perfil da empresa
├── 00 - Índice de processos      ← lista de todos os processos, com links
├── 00 - Identidade visual/
└── Marketing/
    └── PRC-MKT-001 - Criação de carrossel/
        ├── documento (Google Docs)
        ├── planilha (Google Sheets)
        ├── fluxograma (.excalidraw)
        └── PDF
```

## Dúvidas comuns

- **"Ele não salvou no Drive."** Confira se o conector do Google Drive está ligado e se você
  autorizou a criação de arquivos. Sem isso, ele entrega os arquivos para baixar. Para transformar
  um `.docx` ou `.xlsx` em Google Docs ou Planilhas, clique com o botão direito no Drive → Abrir com
  → Google Docs ou Google Planilhas.
- **"Como abro o fluxograma?"** Acesse excalidraw.com → menu (☰) → Abrir → escolha o arquivo
  `.excalidraw`. Ou simplesmente arraste o arquivo para a página.
- **"Quero trocar as cores ou o logo."** Diga "atualizar o perfil da empresa".
- **"Ele está perguntando demais."** Diga "pode seguir com o que você tem". Ele completa com boas
  práticas e marca o que falta como [A DEFINIR].
- **"Aparece [A DEFINIR] no documento."** É de propósito: são as informações que só você ou o time
  sabem. A lista de pendências no fim do documento diz quem deve responder cada uma.
