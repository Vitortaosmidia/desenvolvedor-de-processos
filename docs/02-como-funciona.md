# Como funciona

A skill transforma o Claude ou o ChatGPT em um **consultor sênior de processos**. A dona da empresa
diz "quero criar o processo de criação de carrossel" e a skill:

1. conduz a entrevista que um consultor experiente faria, uma etapa por vez;
2. devolve um rascunho para validação;
3. gera o processo no formato escolhido, com a identidade visual da empresa;
4. salva tudo organizado no Google Drive.

O valor está nas perguntas certas (o que ela não pensaria sozinha) e na consistência entre os
processos: todos seguem o mesmo modelo, a mesma codificação e a mesma marca.

## Fluxo

```
Acionou → existe "00 - Perfil da empresa" no Drive?
   não → CONFIGURAÇÃO INICIAL (uma vez) → salva perfil + cria pastas + índice
   sim → lê o perfil
→ Qual modo? [Criar novo | Revisar existente | Atualizar perfil]
→ CRIAR: Descoberta → Mapeamento → Detalhamento → Controle → Rascunho para validação
        → Escolha de formato(s) → Geração → Salvar no Drive → Atualizar índice → Links
→ REVISAR: lê o processo → nota por critério → melhorias priorizadas → nova versão (se aprovada)
```

### Configuração inicial (primeiro uso)

Três blocos curtos, que podem ser pulados e preenchidos depois
([detalhes](../desenvolvedor-de-processos/references/configuracao-inicial.md)):

1. **Empresa**: nome, o que vende, tamanho do time e áreas.
2. **Identidade visual**: logo (PNG ou JPG), cores em HEX (extraídas do logo ou do site quando ela
   não souber), fonte e tom dos documentos (formal ou próximo).
3. **Time e operação**: papéis, aprovador padrão, ferramentas e horário de trabalho (para SLA em
   horas úteis).

O perfil fica no Drive (`Processos/00 - Perfil da empresa`) porque é o único lugar que Claude,
ChatGPT, Claude Code e Codex enxergam igual. Se ela trocar de ferramenta, o perfil vai junto.

### Entrevista (modo Criar)

| Fase | Pergunta central | Saída |
|---|---|---|
| Descoberta | Por que esse processo existe e o que dá errado hoje? | objetivo, dor, escopo |
| Mapeamento | Quem fornece o quê, quem recebe o quê? | SIPOC |
| Detalhamento | Me conta a última vez que isso aconteceu, passo a passo | passos, decisões, RACI |
| Controle | Como você sabe que ficou bom e no prazo? | pronto, checklist, SLA, indicadores, riscos |

Regras de condução ([metodologia](../desenvolvedor-de-processos/references/metodologia.md) e
[banco de perguntas](../desenvolvedor-de-processos/references/banco-de-perguntas.md)):

- no máximo 3 perguntas por mensagem, cada uma com uma sugestão pronta;
- perguntas ancoradas em caso real ("a última vez que vocês fizeram...");
- pacotes de perguntas por área: marketing, vendas, atendimento, operação, financeiro, RH,
  compras, administrativo, TI e jurídico;
- a partir do Detalhamento, ela propõe o passo a passo e a dona só corrige;
- nada inventado: o que ela não sabe vira `[A DEFINIR]` e entra na lista de pendências;
- quando ela diz "decide você", a proposta entra no processo e na lista "Sugestões a validar".

### Modo Revisar

Lê o processo existente (Drive ou arquivo enviado), dá nota de 0 a 2 em 10 critérios e devolve
os 3 maiores problemas, as melhorias priorizadas e os pontos de automação
([detalhes](../desenvolvedor-de-processos/references/modo-revisao.md)). Com a aprovação dela, gera
a nova versão no padrão.

## Formatos

Todos saem de uma fonte única, o `processo.json`
([esquema](../desenvolvedor-de-processos/references/esquema-processo.md)). Por isso documento,
planilha, fluxograma e PDF nunca se contradizem.

| Formato | Conteúdo | Como é gerado (ordem de preferência) |
|---|---|---|
| **Google Docs** | procedimento completo (POP) | conector Docs → `.docx` convertido no Drive → `.docx` para baixar |
| **Google Sheets** | passo a passo, checklist, RACI, SLA, indicadores, registro de execuções | conector Sheets → `.xlsx` convertido → `.xlsx` para baixar |
| **Excalidraw** | fluxograma em raias, decisões em losango | conector Excalidraw → arquivo `.excalidraw` |
| **PDF** | versão para imprimir e treinar, com a marca | script com reportlab |
| **SLA** | prazos e níveis de serviço | seção do documento e aba da planilha |

Exemplos prontos de cada formato estão em [`exemplos/`](../exemplos).

## Organização no Drive

```
Processos/
├── 00 - Perfil da empresa        (Docs)
├── 00 - Índice de processos      (Sheets: código, nome, área, dono, versão, status, links)
├── 00 - Identidade visual/       (logo)
└── Marketing/
    └── PRC-MKT-001 - Criação de carrossel/
        ├── PRC-MKT-001 - Criação de carrossel - v1.0   (Docs)
        └── ... (Sheets, PDF, .excalidraw)
```

Código `PRC-<SIGLA>-<NNN>` e versão `vX.Y` (Y = ajuste, X = mudança no fluxo). A sigla da área
vem do perfil (MKT, VND, ATD, OPS, FIN...).

## Compatibilidade entre plataformas

| | Claude.ai | ChatGPT | Claude Code | Codex |
|---|---|---|---|---|
| Instalação | upload do zip em Skills | Projeto (ou GPT) com instruções + arquivos | `~/.claude/skills/` | `~/.agents/skills/` |
| Drive | conectores Google Drive, Docs e Sheets | app Google Drive | MCP do Drive, se houver | idem |
| Excalidraw | conector oficial | conector personalizado `https://mcp.excalidraw.com` | arquivo `.excalidraw` | arquivo `.excalidraw` |
| Scripts | execução de código | interpretador de código | Python local | Python local |

A skill detecta no início o que está disponível e diz com clareza o caminho que vai usar. Ela só
afirma que salvou no Drive quando tem o link devolvido pela ferramenta.

## Estrutura do repositório

```
desenvolvedor-de-processos/        ← a skill (Claude.ai, Claude Code, Codex)
├── SKILL.md                         instruções principais
├── references/                      metodologia, perguntas, modelo, esquema, formatos, revisão
├── scripts/                         geradores de PDF, Excalidraw, .docx/.xlsx e autoteste
└── assets/exemplo-processo.json     exemplo completo
chatgpt/instrucoes-gpt.md          ← instruções do Projeto/GPT (até 8.000 caracteres)
docs/                              ← instalação, funcionamento, validação e prompts
exemplos/                          ← arquivos gerados a partir do exemplo
scripts/                           ← empacotamento das releases e validação do repositório
```

## Decisões de projeto

- **Perfil e índice no Drive** funcionam como memória comum a todas as plataformas.
- **Fonte única** (`processo.json`) para todos os formatos.
- **Três perguntas por mensagem**, no máximo: um interrogatório de 40 perguntas faz a pessoa desistir.
- **Plano B honesto**: sem conector de Docs/Sheets, sai `.docx`/`.xlsx` para converter no Drive.
  Sem Drive gravável, os arquivos saem para baixar e o perfil vira `perfil-da-empresa.md`, que se
  sobe nos arquivos do Projeto.
- **Sem identidade visual**: padrão neutro (#1F2937, #2563EB, #F3F4F6, fonte Inter), trocável
  depois com "atualizar perfil".
- **Um usuário por vez**: o próximo código sai do índice; não há trava de concorrência.
- **Fora do escopo**: a skill não automatiza o processo (não cria Zap nem fluxo no n8n) e não
  gerencia a execução diária. Ela pode sugerir pontos de automação.
