# Esquema do `processo.json`

O `processo.json` é a fonte única do processo. Todos os formatos (Docs, Sheets, PDF e Excalidraw)
saem dele, e por isso nunca se contradizem. Monte este arquivo depois que ela aprovar o rascunho.

Valide sempre antes de gerar:

```bash
python scripts/processo.py validar processo.json
```

Erros impedem a geração. Avisos aparecem na tela, mas não impedem.

Um exemplo completo está em `assets/exemplo-processo.json`.

## Campos

```jsonc
{
  "marca": {                       // copiado do Perfil da empresa
    "empresa": "Studio Aurora",
    "cor_principal": "#1F2937",    // HEX com 6 dígitos
    "cor_secundaria": "#2563EB",
    "cor_apoio": "#F3F4F6",
    "fonte_google": "Inter",       // usada no Docs/Sheets
    "logo": "logo.png",            // caminho LOCAL do arquivo (opcional). PNG ou JPG.
    "tom": "proximo"               // "formal" | "proximo"
  },
  "codigo": "PRC-MKT-001",          // PRC-<SIGLA>-<NNN>
  "nome": "Criação de carrossel para Instagram",
  "area": "Marketing",
  "dono": "Social Media",
  "aprovador": "Fundadora",
  "versao": "1.0",
  "vigencia": "2026-12-02",         // AAAA-MM-DD
  "proxima_revisao": "2027-06-02",
  "status": "Aprovado",             // Rascunho | Em validação | Aprovado | Em revisão | Obsoleto
  "objetivo": "…",
  "escopo": { "inicio": "…", "fim": "…", "nao_inclui": ["…"] },
  "quando": { "gatilho": "…", "frequencia": "…", "volume": "…" },
  "papeis": [ { "papel": "Social Media", "pessoas": "Ana", "responsabilidade": "…" } ],
  "sipoc": {
    "fornecedores": ["…"], "entradas": ["…"], "saidas": ["…"], "clientes": ["…"]
  },
  "macroetapas": ["Pauta", "Produção", "Aprovação", "Publicação"],
  "passos": [
    {
      "id": "1",                    // texto único; use "1", "2", "3a"…
      "tipo": "inicio",             // inicio | tarefa | decisao | fim
      "acao": "Pauta do mês aprovada",
      "responsavel": "Social Media" // papel; define a raia no fluxograma
    },
    {
      "id": "2", "tipo": "tarefa",
      "acao": "Escrever o roteiro dos slides",
      "responsavel": "Social Media",
      "aprova": "Fundadora",        // A do RACI (opcional; se ausente, usa o responsavel)
      "consulta": ["Designer"],      // C (opcional)
      "informa": [],                  // I (opcional)
      "ferramenta": "Google Docs",
      "prazo": "1 dia útil",
      "resultado": "Roteiro com texto de cada slide",
      "como": "Use o modelo de roteiro…",   // opcional: detalhe do passo
      "proximo": "3"                // opcional: padrão = passo seguinte da lista
    },
    {
      "id": "5", "tipo": "decisao",
      "acao": "Arte aprovada?",
      "responsavel": "Fundadora",
      "sim": "6", "nao": "3"         // obrigatórios em decisão
    },
    { "id": "9", "tipo": "fim", "acao": "Carrossel publicado", "responsavel": "Social Media" }
  ],
  "definicao_de_pronto": ["…"],
  "checklist": [ { "etapa": "Revisão", "item": "Texto sem erro de português" } ],
  "sla_base": "Horas úteis, seg a sex, 9h às 18h",
  "sla": [ { "trecho": "Processo inteiro", "prazo": "3 dias úteis",
             "de": "Pauta aprovada", "ate": "Publicação", "escalonamento": "Fundadora" } ],
  "indicadores": [ { "nome": "…", "calculo": "…", "meta": "…",
                     "frequencia": "Mensal", "responsavel": "…" } ],
  "excecoes": [ { "situacao": "…", "o_que_fazer": "…", "quem_decide": "…" } ],
  "riscos": [ { "risco": "…", "prevencao": "…", "contingencia": "…" } ],
  "melhorias": ["…"],
  "links": [ { "nome": "Modelo de roteiro", "url": "https://…" } ],
  "glossario": [ { "termo": "…", "definicao": "…" } ],
  "historico": [ { "versao": "1.0", "data": "2026-12-02", "autor": "…", "mudanca": "Criação" } ],
  "pendencias": [ { "item": "…", "quem": "…", "prazo": "…" } ],
  "sugestoes": ["Prazo de aprovação em 4h úteis (proposto pelo consultor)"]  // aceitas sem confirmar
}
```

## Regras que o validador confere

Antes de validar, o carregador corrige sozinho erros comuns: `null` em listas vira lista vazia,
texto solto onde se espera lista vira lista de um item, números viram texto e caracteres de controle
de texto colado são removidos. Use sempre texto entre aspas em `versao` ("1.10" é diferente de 1.1).

- `codigo` no formato `PRC-XXX-000`; `versao` no formato `1.0`.
- Cores em HEX com 6 dígitos.
- `passos` tem pelo menos 1 `inicio` e 1 `fim`; os `id` não se repetem.
- Toda `decisao` tem `sim` e `nao`, e eles apontam para `id`s que existem.
- Todo `proximo` aponta para um `id` que existe.
- `tarefa` e `decisao` têm `responsavel`.
- O fluxo chega a pelo menos um `fim` a partir do `inicio` (senão é erro).
- Avisos (não bloqueiam): tarefa sem prazo, passo inalcançável a partir do início, mais de 25
  passos, mais lacunas `[A DEFINIR]` do que itens em `pendencias`, desvio de decisão sem `proximo`
  (cairia no passo seguinte da lista), `fim` com `proximo`, logo não encontrado ou em formato não aceito (PNG/JPG).

## Dicas

- A ordem dos `passos` é a ordem de leitura. Coloque o caminho principal (o "feliz") em sequência e
  os desvios logo depois da decisão que os origina.
- `responsavel` deve usar exatamente o mesmo nome de papel em todos os passos. "Social Media" e
  "social media" viram duas raias diferentes.
- Lacunas: escreva `"[A DEFINIR]"` no campo e acrescente uma pendência em `pendencias` para cada uma.
- Desvios: um passo que só acontece num ramo de decisão (por exemplo, "Ajustar a arte") precisa de
  `proximo` explícito, senão o fluxo segue para o passo seguinte da lista.
- Logo: `marca.logo` é um **arquivo local** PNG ou JPG. Se o logo estiver no Drive, baixe-o para a
  pasta do `processo.json` antes de gerar. Se não der, gere sem logo e avise.
- O RACI é calculado a partir dos passos (`responsavel`, `aprova`, `consulta`, `informa`); não é
  preciso escrevê-lo à parte.
