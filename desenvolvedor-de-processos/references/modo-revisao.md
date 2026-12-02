# Modo revisão (melhorar um processo existente)

Use quando ela pedir para revisar, auditar, melhorar, atualizar ou "dar uma olhada" num processo
que já existe: um Google Doc no Drive, um arquivo enviado, um print, um áudio transcrito ou até uma
descrição solta na conversa.

## 1. Ler

- Se estiver no Drive, busque pelo nome ou pelo código no índice e leia o documento inteiro.
- Se vier fora do padrão (texto solto, lista, print), extraia o processo para a estrutura do
  `esquema-processo.md` antes de avaliar. Diga que fez isso.
- Pergunte só uma coisa antes de avaliar: "O que te incomoda nesse processo hoje?" A resposta define
  onde aprofundar.

## 2. Diagnosticar

Dê uma nota de 0 a 2 em cada critério: **0** = não existe; **1** = existe, mas vago ou incompleto
(alguém de fora teria que perguntar); **2** = claro e verificável por alguém de fora, sem perguntar.

| # | Critério | O que conferir |
|---|---|---|
| 1 | Objetivo | Diz qual resultado de negócio o processo entrega? |
| 2 | Começo e fim | O gatilho e a entrega final estão claros? |
| 3 | Dono | Há exatamente um dono? |
| 4 | Passos | Cada passo tem verbo + objeto, um responsável e ferramenta? |
| 5 | Decisões | Toda decisão tem os dois caminhos e um limite de voltas? |
| 6 | Passagens | Cada handoff diz como a próxima pessoa fica sabendo? |
| 7 | Prazos e SLA | Existe prazo total e prazo nos passos críticos? |
| 8 | Qualidade | Existe definição de pronto ou checklist? |
| 9 | Exceções e riscos | Urgência, ausência e falta de resposta estão previstas? |
| 10 | Medição e atualização | Tem indicador, versão e data de revisão? |

Nota final = soma (de 0 a 20). Leitura: **0–8** frágil (depende de quem executa) · **9–14**
funcional (funciona, mas quebra na exceção) · **15–20** maduro.

Procure também os sinais clássicos de desperdício:
- **gargalo:** muitos passos ou aprovações dependem de uma pessoa só, normalmente a dona;
- **retrabalho:** voltas frequentes (ajustes, devoluções);
- **espera:** trabalho parado entre um handoff e outro;
- **duplicidade:** a mesma informação digitada em dois lugares;
- **controle excessivo:** aprovação em coisa de baixo risco;
- **dependência de memória:** "a Ana sabe como faz".

## 3. Devolver

Formato da resposta (curto, na conversa):

```
Diagnóstico — <Processo> · nota X/20 (<leitura>)

O que já funciona: 2 ou 3 pontos.

Top 3 problemas:
1. <problema> → <efeito no negócio>
2. ...
3. ...

Melhorias sugeridas (por prioridade):
| Melhoria | Impacto | Esforço | Resolve |
| ... | Alto/Médio/Baixo | Alto/Médio/Baixo | problema 1 |

Pontos para automatizar (opcional): ...

Quais melhorias você aprova? Depois eu te mostro a nova versão para conferir antes de gerar os
arquivos.
```

Ordene as melhorias por impacto alto e esforço baixo primeiro. Não proponha mais de 7. Ela precisa
conseguir decidir.

## 4. Aplicar

- Aplique só as melhorias que ela aprovar.
- Se as melhorias criaram passos novos, faça só as perguntas de detalhe que faltam (responsável,
  prazo, ferramenta), no máximo 3 por mensagem, propondo valores.
- Mostre o rascunho da nova versão (a versão de bolso de `modelo-pop.md`), destacando o que mudou.
  Só gere arquivos depois da aprovação dela.
- **Processo informal, fora do padrão e fora do índice:** dê a ele um código novo (próximo número
  livre da área no índice, ou 001 se não houver índice). Registre o original como v0.1 no histórico
  ("versão informal anterior") e a nova versão como v1.0.
- Defina a nova versão: mudança no fluxo sobe o número antes do ponto; ajuste fino sobe o número
  depois do ponto.
- Registre no histórico de versões o que mudou e por quê.
- Pergunte os formatos (Passo 5 do SKILL.md). Se o processo já estava no índice, sugira os mesmos
  formatos que ele tinha. Mova as versões antigas para `Versões antigas/` (com o "ok" dela) e atualize
  a linha do índice.
