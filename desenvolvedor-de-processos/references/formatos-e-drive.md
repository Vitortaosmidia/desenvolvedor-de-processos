# Formatos e Google Drive

## Índice
1. Detectar capacidades
2. Organização no Drive (pastas, nomes, índice)
3. Como gerar cada formato (com rota principal e rotas de reserva)
4. Modo sem Drive
5. Regras de honestidade

---

## 1. Detectar capacidades

No início, verifique quais ferramentas existem nesta conversa. Os nomes mudam entre plataformas;
procure pela função, não pelo nome exato.

| Capacidade | Como reconhecer | Plataformas típicas |
|---|---|---|
| **Drive** (buscar, criar pasta, enviar arquivo) | ferramentas de busca, criação de pasta ou upload no Google Drive | Claude.ai (conector Google Drive), ChatGPT (app Google Drive), Claude Code/Codex com MCP do Drive |
| **Google Docs nativo** | ferramenta que cria ou edita documento do Google Docs | Claude.ai (conector Google Docs), ChatGPT (ações de Docs dentro do app Google Drive) |
| **Google Sheets nativo** | ferramenta que cria ou edita planilha do Google Sheets | Claude.ai (conector Google Sheets), ChatGPT (ações de Sheets no app Google Drive) |
| **Excalidraw** | ferramentas como `create_view`, `export_to_excalidraw`, `read_me` | Claude.ai (conector Excalidraw), ChatGPT (conector personalizado `https://mcp.excalidraw.com`) |
| **Execução de código** | consegue rodar Python e criar arquivos | Claude.ai (execução de código ligada), ChatGPT (análise de dados), Claude Code, Codex |

Se o Drive não aparecer, diga uma vez:
> "Não estou vendo o Google Drive conectado. Para salvar tudo direto no seu Drive, ative o conector
> do Google Drive (no Claude: Configurações → Conectores; no ChatGPT: Configurações → Apps). Por
> enquanto, sigo e entrego os arquivos para você baixar."

E siga no **modo sem Drive** (seção 4). Não trave a conversa.

Os scripts ficam na pasta `scripts/` desta skill. No ChatGPT, eles estão nos arquivos do Projeto
ou do GPT: copie todos os `.py` para a mesma pasta do ambiente de código (por exemplo `/mnt/data`) e
rode sem o prefixo `scripts/` (por exemplo `python processo.py validar processo.json`).

## 2. Organização no Drive

```
Processos/
├── 00 - Perfil da empresa                 (Google Doc)
├── 00 - Índice de processos               (Google Sheet)
├── 00 - Identidade visual/                (logo e outros arquivos da marca)
├── <Área>/                                ex.: Marketing, Vendas, Financeiro
│   └── PRC-<SIGLA>-<NNN> - <Nome>/
│       ├── PRC-MKT-001 - Criação de carrossel - v1.0          (Google Doc)
│       ├── PRC-MKT-001 - Criação de carrossel - v1.0          (Google Sheet)
│       ├── PRC-MKT-001 - Criação de carrossel - v1.0.pdf
│       ├── PRC-MKT-001 - Criação de carrossel - v1.0.excalidraw
│       └── Versões antigas/
```

- **Código:** `PRC-<SIGLA DA ÁREA>-<NNN>`. A sigla vem do perfil. O número é o próximo livre daquela
  área no índice (001, 002...). Antes de criar, procure no índice se já existe um processo com nome
  parecido; se existir, pergunte se é uma nova versão desse processo.
- **Versão:** `vX.Y`. Ajuste de texto, prazo ou responsável sobe o Y (1.0 → 1.1). Mudança no fluxo
  (passo novo, decisão nova, troca de ordem) sobe o X (1.1 → 2.0). Ao criar uma nova versão, mova os
  arquivos anteriores para `Versões antigas/` e registre no histórico do documento.
- **Índice** (`00 - Índice de processos`), uma linha por processo, com as colunas: Código · Processo
  · Área · Dono · Versão · Vigência · Próxima revisão · Status · Link Doc · Link Planilha · Link
  Fluxograma · Link PDF. Atualize a linha (não crie outra) quando sair uma nova versão.
- **Estrutura no primeiro uso:** crie `Processos/`, as pastas das áreas do perfil,
  `00 - Identidade visual/` e o índice com o cabeçalho. Se o conector não criar pastas, salve os
  arquivos na raiz com o nome completo e avise que a organização em pastas fica com ela.

## 3. Como gerar cada formato

Monte e valide o `processo.json` antes (`python scripts/processo.py validar processo.json`).
Se não houver execução de código, siga o esquema de `esquema-processo.md` mesmo assim, como roteiro,
e produza o conteúdo direto nas ferramentas do Google.

### Google Docs (documento do processo)
1. **Rota principal:** ferramenta nativa de Google Docs. Crie o documento com o nome padrão, dentro
   da pasta do processo, seguindo `modelo-pop.md`: título, tabela de cabeçalho, seções numeradas,
   tabelas, e `[A DEFINIR]` destacado. Aplique a cor principal nos títulos e no cabeçalho das tabelas
   e a fonte do perfil, se a ferramenta permitir. Se ela só aceitar texto ou markdown, mantenha a
   estrutura e avise que as cores podem ser aplicadas depois. **Se houver logo e a ferramenta não
   conseguir inserir imagem, use a reserva abaixo**: o `.docx` sai com o logo garantido.
2. **Reserva:** `python scripts/gerar_office.py docx processo.json saida/` e envie o `.docx` para o
   Drive **com conversão para Google Docs** (opção de converter do upload, ou `mimeType` de destino
   Google Docs). O arquivo já sai com cores, logo e tabelas.
3. **Última reserva:** entregue o `.docx` para baixar e explique: "Arraste para a pasta no Drive,
   clique com o botão direito → Abrir com → Google Docs."

### Google Sheets (planilha do processo)
Abas: Passo a passo · Checklist (com lista Sim/Não) · RACI · SLA e indicadores · Registro de
execuções (uma linha por vez que o processo roda) · Histórico e pendências.
1. **Rota principal:** ferramenta nativa de Sheets, criando as mesmas abas e colunas. Se houver
   logo e a ferramenta não inserir imagem, use a reserva: o `.xlsx` traz o logo no topo de cada aba.
2. **Reserva:** `python scripts/gerar_office.py xlsx processo.json saida/` e envie com conversão para
   Google Sheets.
3. **Última reserva:** `.xlsx` para baixar, com a mesma instrução de "Abrir com → Google Planilhas".

Para o índice sem ferramenta nativa: `python scripts/gerar_office.py indice processo.json saida/`.
Se `saida/00 - Índice de processos.xlsx` já existir (ela reenviou o arquivo), o script atualiza a
linha do processo pelo código ou acrescenta uma linha nova, sem apagar as outras.

### Fluxograma (Excalidraw)
1. **Rota principal com conector:** chame `read_me` do conector primeiro e siga o formato que ele
   pedir. Desenhe o fluxo em raias, com o mesmo layout do script: uma raia por responsável, passos
   da esquerda para a direita, retângulo para tarefa, losango para decisão, elipse para início e fim,
   cores da marca. Gere os elementos com `scripts/gerar_excalidraw.py` e reaproveite-os, ou recrie-os
   no formato do conector. `export_to_excalidraw` publica o desenho num link do excalidraw.com que
   qualquer pessoa com o link pode abrir. Use só depois de um "ok" dela, avisando disso. Com o ok,
   coloque o link no índice.
2. **Rota com código (sempre funciona):** `python scripts/gerar_excalidraw.py processo.json saida/`
   gera o `.excalidraw`. Salve no Drive. Para abrir: excalidraw.com → menu → Abrir → escolher o
   arquivo (ou arrastar o arquivo para a página).
3. **Sem código e sem conector:** descreva o fluxo em texto, por raias, e diga que o desenho fica
   disponível quando a execução de código ou o conector do Excalidraw estiver ligado.

Mais de 25 passos: sugira dividir em subprocessos antes de desenhar. Um fluxo gigante não é lido
por ninguém.

### PDF
`python scripts/gerar_pdf.py processo.json saida/`: capa com faixa na cor principal e o logo, todas
as seções do POP, o fluxograma em página paisagem (acima de 10 passos, continua nas páginas seguintes com
marcadores "continua no passo X") e rodapé com
código, versão e página. Salve no Drive na pasta do processo.
Para o logo, coloque o arquivo ao lado do `processo.json` e informe o nome em `marca.logo`. Use PNG
ou JPG. Se ele estiver no Drive, baixe antes. Se o script avisar que o logo foi ignorado ou não foi
encontrado, diga isso a ela: o arquivo saiu sem logo.
O PDF usa Helvetica, porque fontes da marca nem sempre estão disponíveis no ambiente. A identidade
aparece nas cores e no logo. Docs e Sheets usam a fonte do perfil.
Sem execução de código: crie o Google Doc e diga como exportar (Arquivo → Fazer download → PDF).

### SLA
Se ela pedir **só o SLA**, gere um documento curto (Google Docs) com: objetivo do acordo · partes
(quem presta, quem recebe) · base de cálculo (horas úteis ou corridas, horário, feriados) · tabela de
prazos por etapa ou por tipo de pedido · o que conta como início e fim de cada prazo · escalonamento
· exceções e o que não está coberto · como e quando os números são medidos e revisados. Se for SLA
com cliente externo, use tom contratual e recomende revisão jurídica.
No pacote completo, o SLA já está na seção 10 do documento e na aba "SLA e indicadores".

### Pacote completo
Gere na ordem: Doc → Planilha → Fluxograma → PDF. Depois atualize o índice com os 4 links.

## 4. Modo sem Drive

- Gere os arquivos (`.docx`, `.xlsx`, `.pdf`, `.excalidraw`) e entregue-os para baixar.
- O perfil vira `perfil-da-empresa.md`. Oriente a pessoa: "Suba este arquivo nos arquivos do seu
  Projeto. Assim, toda conversa nova já começa sabendo quem é a empresa."
- O índice vira `00 - Índice de processos.xlsx`. Peça que ela o reenvie quando for criar o próximo
  processo, para o código continuar a sequência.
- Sem execução de código e sem Drive: entregue o conteúdo completo em markdown na conversa, pronto
  para colar num Google Doc, e diga o que ficou de fora (planilha, PDF e desenho).

## 5. Regras de honestidade

- Só diga "salvei" quando a ferramenta devolver o link ou o ID do arquivo. Mostre o link.
- Se uma etapa falhar (permissão negada, ferramenta inexistente, erro), diga qual etapa falhou e
  qual reserva você usou. Nunca esconda a falha.
- Nunca grave senha, token, CPF, cartão ou dado de saúde de cliente nos documentos.
- Antes de sobrescrever ou mover um arquivo existente no Drive, avise o que vai fazer e peça um
  "ok". Prefira criar uma versão nova a apagar.
