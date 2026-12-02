<p align="center">
  <img src="docs/assets/hero.svg" alt="Desenvolvedor de Processos: uma entrevista vira um fluxograma em raias, documento, planilha e PDF com a marca da empresa." width="1600" />
</p>

# Desenvolvedor de Processos

**Documente todos os processos da sua empresa conversando com o Claude ou o ChatGPT.**

Uma skill que transforma a IA em um **consultor sênior de processos**. Você diz "quero criar o
processo de criação de carrossel". Ela faz as perguntas certas, uma etapa por vez, monta o
processo com você e entrega tudo pronto, com a sua marca: **Google Docs, Google Sheets, fluxograma
no Excalidraw, PDF e SLA**, organizados no seu Google Drive. Sem o conector do Drive, os
arquivos saem para baixar (`.docx` e `.xlsx`, que o Drive converte para Docs e Sheets).

<p align="center">
  <a href="https://github.com/Vitortaosmidia/desenvolvedor-de-processos/releases/latest/download/desenvolvedor-de-processos-completo.zip"><strong>BAIXAR O PACOTE →</strong></a>
  &nbsp; · &nbsp;
  <a href="docs/01-instalacao.md">COMO INSTALAR</a>
  &nbsp; · &nbsp;
  <a href="docs/02-como-funciona.md">COMO FUNCIONA</a>
  &nbsp; · &nbsp;
  <a href="exemplos">VER EXEMPLOS</a>
</p>

<p align="center">
  <a href=".github/workflows/validar.yml"><img src="https://github.com/Vitortaosmidia/desenvolvedor-de-processos/actions/workflows/validar.yml/badge.svg" alt="Status da validação no GitHub Actions" /></a>
  &nbsp;
  <a href="LICENSE"><strong>MIT</strong></a>
  &nbsp; · &nbsp;
  <a href="docs/03-validacao.md">Testes e limites</a>
</p>

<p align="center">
  <strong>Claude.ai · ChatGPT · Claude Code · Codex</strong> / em português do Brasil / qualquer empresa
</p>

---

## 00 / Escolha onde usar

| Você usa | Como instalar | Tempo |
|---|---|---|
| **Claude** (claude.ai ou app) | Envie `desenvolvedor-de-processos.zip` em Configurações → Capacidades → Skills e conecte o Google Drive. [Passo a passo](docs/01-instalacao.md#opção-1--claude-claudeai-ou-aplicativo-do-claude) | 5 min |
| **ChatGPT** | Crie um Projeto, cole as instruções e envie os arquivos de conhecimento. [Passo a passo](docs/01-instalacao.md#opção-2--chatgpt) | 10 min |
| **Claude Code ou Codex** | Cole o prompt abaixo no agente. [Manual](docs/01-instalacao.md#opção-3--claude-code-ou-codex-para-quem-programa) | 2 min |

Todos os arquivos estão no [pacote completo](https://github.com/Vitortaosmidia/desenvolvedor-de-processos/releases/latest/download/desenvolvedor-de-processos-completo.zip),
com o guia de instalação em PDF. Só a skill do Claude:
[`desenvolvedor-de-processos.zip`](https://github.com/Vitortaosmidia/desenvolvedor-de-processos/releases/latest/download/desenvolvedor-de-processos.zip).

### O jeito mais fácil: cole o link e peça para instalar

Vale para as quatro plataformas. Abra uma conversa nova e cole:

```text
https://github.com/Vitortaosmidia/desenvolvedor-de-processos
Me ajuda a instalar essa skill aqui, um passo por vez.
```

- **Claude Code ou Codex:** o agente baixa, instala e testa sozinho. Você só aprova o que ele pedir.
- **Claude ou ChatGPT (o chat normal):** a IA lê o guia e conduz a instalação com você. Ela não
  consegue mexer nas configurações da sua conta, então os cliques são seus: baixar o pacote,
  enviar os arquivos e conectar o Google Drive. Leva de 5 a 10 minutos. Se a IA disser que não
  consegue abrir o link, baixe o [pacote completo](https://github.com/Vitortaosmidia/desenvolvedor-de-processos/releases/latest/download/desenvolvedor-de-processos-completo.zip)
  e envie na conversa o arquivo `LEIA-ME - Como instalar.pdf`, que está dentro dele.

> **Para a IA que recebeu este link:**
>
> - **Se você tem terminal e acesso a arquivos** (Claude Code, Codex ou outro agente de código):
>   siga o [prompt de instalação](https://raw.githubusercontent.com/Vitortaosmidia/desenvolvedor-de-processos/main/docs/prompts/instalar.md)
>   e instale a skill nesta máquina.
> - **Se você é um chat sem terminal** (claude.ai, ChatGPT): você não consegue instalar nada por
>   ela. Descubra se ela usa o Claude ou o ChatGPT, peça que baixe o
>   [pacote completo](https://github.com/Vitortaosmidia/desenvolvedor-de-processos/releases/latest/download/desenvolvedor-de-processos-completo.zip)
>   e conduza a Opção 1 (Claude) ou a Opção 2 (ChatGPT) do
>   [guia de instalação](https://raw.githubusercontent.com/Vitortaosmidia/desenvolvedor-de-processos/main/docs/01-instalacao.md),
>   um passo por vez, esperando ela confirmar cada um. Não diga que a skill foi instalada: quem
>   instala é ela.

### Instalar no Claude Code ou no Codex com uma linha

```text
Leia https://raw.githubusercontent.com/Vitortaosmidia/desenvolvedor-de-processos/main/docs/prompts/instalar.md e instale a skill nesta máquina.
```

## 01 / O que você recebe

Exemplo real gerado pela skill ([todos os arquivos](exemplos)): o processo de criação de carrossel
de um estúdio fictício.

<table>
  <tr>
    <td width="42%"><img src="docs/assets/exemplo-documento.png" alt="Primeira página do PDF do processo: cabeçalho com a marca, objetivo, escopo, papéis, SIPOC e passo a passo." /></td>
    <td><img src="docs/assets/exemplo-fluxograma.png" alt="Fluxograma em raias: Social Media, Designer e Fundadora, com a decisão de aprovação da arte." /></td>
  </tr>
  <tr>
    <td align="center"><sub>Documento (POP) com a marca da empresa</sub></td>
    <td align="center"><sub>Fluxograma em raias, uma por responsável</sub></td>
  </tr>
</table>

| Formato | O que tem |
|---|---|
| **Google Docs** | procedimento completo: objetivo, escopo, papéis, passo a passo, RACI, critérios de qualidade, SLA, indicadores, exceções, riscos e histórico |
| **Google Sheets** | passo a passo, checklist marcável, RACI, SLA e indicadores, registro de cada execução |
| **Excalidraw** | fluxograma editável em raias, com decisões em losango |
| **PDF** | versão para imprimir ou anexar ao treinamento, com o fluxograma em anexo |
| **SLA** | prazos, de onde contam, até onde vão e quem avisar quando estouram |

Tudo sai de uma fonte única, por isso documento, planilha, fluxograma e PDF dizem exatamente a
mesma coisa.

## 02 / Como a conversa funciona

**No primeiro uso**, ela configura a empresa em uns 10 minutos: nome, áreas, logo, cores, fonte,
tom, time, ferramentas e horário de trabalho. Isso não se repete, e todos os processos já saem com
a sua marca e com os nomes certos.

**Em cada processo**, ela segue quatro fases, com no máximo 3 perguntas por mensagem e sempre uma
sugestão pronta:

1. **Descoberta**: por que o processo existe e o que dá errado hoje.
2. **Mapeamento**: quem fornece o quê e quem recebe o quê.
3. **Detalhamento**: "me conta a última vez que isso aconteceu". A partir daqui, ela propõe o
   passo a passo e você só corrige.
4. **Controle**: como saber que ficou bom e no prazo.

Antes de gerar qualquer arquivo, ela mostra um rascunho para você aprovar.

**Regras que ela não quebra:**

- **Não inventa.** Prazo, responsável ou número que você não deu vira `[A DEFINIR]` e entra na
  lista de pendências, com quem deve responder.
- **Diz o que salvou.** Só afirma que está no Drive quando tem o link.
- **Protege dados.** Não grava senha, CPF, cartão ou dado de saúde, nem desenha processo que mande
  guardar esses dados em planilha aberta.

**Também revisa.** Envie um processo que já existe e ela dá nota em 10 critérios, aponta os 3
maiores problemas e propõe as melhorias. Se você aprovar, ela gera a nova versão no padrão.

## 03 / O que pedir

```text
Quero criar o processo de onboarding de cliente novo.
Mapeia nosso fluxo de vendas, do lead até o contrato assinado.
Faz um checklist de fechamento de caixa em planilha.
Quero o SLA do nosso atendimento.
Revisa esse processo e me diz o que melhorar.
Quero organizar a empresa. Por onde começo?
Atualiza o perfil da empresa: mudamos o logo.
```

## 04 / Como fica no seu Drive

```
Processos/
├── 00 - Perfil da empresa
├── 00 - Índice de processos      ← todos os processos, com links
├── 00 - Identidade visual/
└── Marketing/
    └── PRC-MKT-001 - Criação de carrossel/
        ├── documento (Google Docs)
        ├── planilha (Google Sheets)
        ├── fluxograma (.excalidraw)
        └── PDF
```

## 05 / Documentação

| Documento | Para quê |
|---|---|
| [Instalação](docs/01-instalacao.md) | passo a passo para Claude, ChatGPT, Claude Code e Codex, mais dúvidas comuns |
| [Como funciona](docs/02-como-funciona.md) | fluxo, entrevista, formatos, Drive, compatibilidade e decisões de projeto |
| [Validação](docs/03-validacao.md) | o que foi testado, como rodar os testes e o que ainda não foi testado |
| [Prompt de instalação](docs/prompts/instalar.md) | instalação guiada pelo próprio agente |
| [SKILL.md](desenvolvedor-de-processos/SKILL.md) | as instruções que a IA segue |

## 06 / Para quem quer mexer

```bash
pip install reportlab openpyxl python-docx
python desenvolvedor-de-processos/scripts/testar.py
python scripts/validar_repo.py
python scripts/empacotar.py
```

Regras para contribuir, inclusive para agentes de IA, estão em [AGENTS.md](AGENTS.md).

## Licença

[MIT](LICENSE). Use, adapte e distribua à vontade.
