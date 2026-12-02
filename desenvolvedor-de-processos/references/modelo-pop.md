# Modelo do documento de processo (POP)

Todo processo segue esta estrutura, na mesma ordem. Os scripts já montam isso a partir do
`processo.json` e numeram as seções sozinhos.

- **Seções obrigatórias** (Objetivo, Escopo, Quando acontece, Papéis, Fluxograma, Passo a passo,
  RACI, Critérios de qualidade, Prazos e SLA, Indicadores, Exceções, Riscos, Histórico) aparecem
  sempre. Sem informação, mostram `[A DEFINIR]`: o buraco visível é o que faz alguém preenchê-lo.
- **Seções opcionais** (SIPOC, Melhorias, Links, Glossário) só aparecem quando têm conteúdo.
- No fim, quando existirem: **Sugestões a validar** e **Pendências [A DEFINIR]**.
- No PDF, o fluxograma vai como anexo nas últimas páginas.

## Cabeçalho (bloco no topo, com a faixa na cor principal e o logo)

| Campo | Exemplo |
|---|---|
| Código | PRC-MKT-001 |
| Processo | Criação de carrossel para Instagram |
| Área | Marketing |
| Dono do processo | Social Media (Ana) |
| Aprovado por | Fundadora (Carla) |
| Versão | 1.0 |
| Vigência desde | 02/12/2026 |
| Próxima revisão | 02/06/2027 |
| Status | Rascunho · Em validação · **Aprovado** · Em revisão · Obsoleto |

## 1. Objetivo
Uma ou duas frases sobre o resultado de negócio. "Publicar carrosséis que geram salvamentos e
leads, no padrão da marca, sem atraso." Não descreva a tarefa.

## 2. Escopo
- **Começa quando:** gatilho.
- **Termina quando:** entrega final.
- **Não inclui:** o que pertence a outros processos (com o código, se já existir).

## 3. Quando acontece
Gatilho, frequência e volume esperado.

## 4. Papéis e responsabilidades
| Papel | Pessoa(s) atual(is) | Responsabilidade neste processo |
Use papéis. O nome da pessoa entra só como referência atual.

## 5. Visão geral (SIPOC)
| Fornecedores | Entradas | Processo (macroetapas) | Saídas | Clientes |
Uma linha de texto em cada célula; as macroetapas ficam separadas por "→".

## 6. Fluxograma
Imagem do fluxo ou link para o arquivo do Excalidraw. Se não houver fluxograma, escreva as
macroetapas em sequência.

## 7. Passo a passo
Tabela numerada. O passo 1 é o início (o gatilho) e aparece só no fluxograma, por isso a tabela
começa no 2. A numeração é a mesma do rascunho e do fluxograma.
| Nº | Passo (verbo + objeto) | Responsável | Ferramenta / onde | Prazo | Resultado do passo |

Abaixo da tabela, detalhe só os passos que pedem explicação, no formato:

**Passo 4 — Revisar a arte com o checklist de marca**
Como fazer: ...
Modelo ou exemplo: link
Atenção: o erro mais comum aqui é ...

**Decisões** aparecem como passo com "?" ("A arte foi aprovada?"), com os dois caminhos:
"Sim → passo 6. Não → volta ao passo 3 (máximo de 2 rodadas; na terceira, chamar a Fundadora)".

## 8. Matriz de responsabilidades (RACI)
| Passo | R — Executa | A — Aprova/responde | C — Consultado | I — Informado |
Logo abaixo, a legenda em linguagem simples:
- **R (Responsável)**: quem executa o passo.
- **A (Aprovador)**: quem responde pelo resultado. Só um por passo.
- **C (Consultado)**: quem dá opinião antes.
- **I (Informado)**: quem só precisa saber depois.

## 9. Critérios de qualidade
- **Definição de pronto:** lista curta de itens que precisam ser verdade para o processo acabar.
- **Checklist de conferência:** itens marcáveis, agrupados por etapa.

## 10. Prazos e SLA
| Etapa / trecho | Prazo | Conta a partir de | Até | Se estourar, avisar |
Diga se o prazo é em horas úteis ou corridas e qual é o horário de trabalho (do perfil).

## 11. Indicadores
| Indicador | Como calcular | Meta | Frequência | Responsável |

## 12. Exceções
| Situação | O que fazer | Quem decide |
Inclua sempre: urgência, ausência do responsável, falta de resposta da outra parte e ferramenta
fora do ar.

## 13. Riscos
| Risco | Como prevenir | O que fazer se acontecer |

## 14. Melhorias e automações sugeridas
Lista do que pode melhorar, com impacto estimado. Deixe claro que são sugestões, não regra.

## 15. Documentos e links relacionados
Modelos, pastas, guias de marca e processos vizinhos (com o código).

## 16. Glossário
Termos internos ou técnicos que uma pessoa nova não conheceria.

## 17. Histórico de versões
| Versão | Data | Autor | O que mudou |

## Sugestões a validar
Lista do que você propôs e ela aceitou sem confirmar com o time ("decide você"). Ela vem do campo
`sugestoes` do `processo.json`.

## Pendências [A DEFINIR]
| Item | Quem deve responder | Prazo sugerido |
Mantenha esta seção sempre no fim, enquanto houver pendência.

---

## Regras de escrita

- Passo começa com verbo no infinitivo: "Enviar", "Aprovar", "Conferir".
- Frases curtas, no máximo 20 palavras por frase nos passos.
- Uma ação por passo. Se aparecer "e" ligando duas ações, avalie se são dois passos.
- Números exatos: "24 horas úteis", não "rápido".
- Tom definido no perfil (formal ou próximo), igual em todo o documento.
- Nada de senha, token, CPF ou dado pessoal de cliente. Aponte onde isso fica guardado. Isso vale
  também para o **desenho** do processo: não crie passo que mande registrar dado de saúde, documento
  ou cartão numa planilha ou grupo aberto. Use o sistema próprio (prontuário, CRM, banco) e registre
  só uma referência (número do atendimento, por exemplo).

## Versão de bolso (para o rascunho na conversa)

Para validar na conversa, mostre só isto. A numeração é a mesma do arquivo final: o início é o
passo 1, e decisões também contam como passo.

```
PRC-MKT-001 · Criação de carrossel · Dono: Social Media
Objetivo: ...
Começa: ... | Termina: ...
1. Passo — Responsável — Prazo
2. ...
   ❓ Aprovado? Sim → 6 · Não → volta ao 3
...
Prazo total: ...
Pendências [A DEFINIR]: ...
```
