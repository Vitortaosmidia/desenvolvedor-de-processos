# Metodologia de desenvolvimento de processos

## O que é um bom processo

Um processo está pronto quando **uma pessoa nova, no primeiro dia, consegue executá-lo sozinha e
chegar ao mesmo resultado que a pessoa mais experiente**. Todas as perguntas existem para chegar
nisso. Um bom processo tem:

- **um dono**: uma pessoa ou papel que responde pelo resultado. Se o processo tem dois donos, na
  prática não tem nenhum;
- **começo e fim claros**: o gatilho que o inicia e a entrega que o encerra;
- **passos com verbo e objeto**, por exemplo "Aprovar a arte no grupo de aprovação". Evite passos
  como "Aprovação";
- **um responsável por passo**, além de quem aprova, é consultado ou é informado;
- **critério de pronto**: como saber, sem perguntar a ninguém, que o passo ou o processo terminou
  bem;
- **prazos**, para o processo inteiro e para os passos críticos;
- **exceções**: o que fazer quando algo foge do normal;
- **indicadores**: de 1 a 3 números que mostram se o processo está saudável.

## As 4 fases da entrevista

### Fase 1 — Descoberta (o porquê e os limites)

Objetivo: entender para que o processo existe, o que dói hoje e onde ele começa e termina.

Saídas:
- nome do processo (verbo + objeto: "Criar carrossel para Instagram");
- objetivo (resultado de negócio, não tarefa);
- dor atual (o que dá errado, atrasa ou gera retrabalho);
- gatilho e fim;
- o que fica de fora do escopo;
- frequência e volume;
- AS-IS ou TO-BE (veja abaixo).

**AS-IS ou TO-BE.** Pergunte cedo: "Você quer documentar como é feito hoje ou já como deveria ser?"
- **Como é hoje (AS-IS):** bom quando o processo funciona e o objetivo é treinar gente nova.
- **Como deveria ser (TO-BE):** bom quando o processo tem problema. Mapeie rápido como é hoje (5
  minutos), aponte os gargalos e então desenhe o ideal.
- Se ela não souber, recomende: "Vamos documentar como é hoje e, no fim, eu sugiro melhorias que
  você aprova uma a uma."

### Fase 2 — Mapeamento (a visão de cima)

Objetivo: ver o processo inteiro antes de entrar no detalhe. Por dentro, isso é o SIPOC, mas não
use esse nome com ela.

Saídas:
- **fornecedores**: quem entrega algo para o processo começar (pessoa, área, cliente, sistema);
- **entradas**: o que precisa existir para começar (briefing, pedido, pagamento, dados);
- **macroetapas**: de 4 a 7 blocos grandes ("Planejar → Criar → Revisar → Aprovar → Publicar");
- **saídas**: o que o processo entrega;
- **clientes**: quem recebe a saída (cliente final ou área interna).

Valide as macroetapas antes de detalhar. É o melhor momento para pegar um erro de entendimento.

### Fase 3 — Detalhamento (o passo a passo)

Objetivo: abrir cada macroetapa em passos executáveis.

Técnica principal, a **última vez**: "Me conta a última vez que isso aconteceu, do começo ao fim.
Quem fez o quê, onde, quanto tempo levou?" Depois pergunte: "E quando dá errado, o que costuma
acontecer?"

Para cada passo, colete:
- a ação (verbo + objeto);
- o responsável (papel, não só o nome da pessoa, porque pessoas saem e papéis ficam);
- a ferramenta ou o local (onde é feito);
- a entrada e a saída do passo;
- o prazo ou a duração esperada;
- quem aprova, quem é consultado e quem precisa ser avisado.

Marque as **decisões** (pontos com "se... então..."): aprovado ou reprovado, pago ou não pago, tipo
A ou B. Cada decisão precisa dos dois caminhos definidos. Um caminho de "reprovado" que não leva a
lugar nenhum é a falha de processo mais comum.

**Nível de detalhe.** Pergunte quem vai executar:
- alguém experiente → passos médios, de 8 a 15 no total;
- alguém novo, estagiário ou terceirizado → passos finos, com o "como" em cada um (onde clicar,
  modelo a usar, exemplo pronto).
Se um processo passar de uns 25 passos, sugira dividi-lo em subprocessos (exemplo: "Produção de
carrossel" chama "Aprovação de conteúdo").

**Handoffs.** Toda vez que o trabalho passa de uma pessoa para outra, pergunte como a próxima pessoa
fica sabendo. É aí que o processo costuma quebrar: o trabalho fica parado sem ninguém saber.

### Fase 4 — Controle (qualidade, prazo e risco)

Saídas:
- **definição de pronto** do processo e dos passos críticos;
- **checklist** de qualidade (o que conferir antes de entregar);
- **SLA**: o prazo total e o de cada passo crítico, contado a partir de quê (exemplo: "do briefing
  aprovado até a publicação: 3 dias úteis"), e o escalonamento (quem é avisado quando estoura);
- **indicadores** (de 1 a 3): nome, fórmula, meta, frequência e responsável. Prefira indicadores
  que o time consegue medir sem sistema novo;
- **exceções**: urgência, ausência do responsável, cliente que não responde, ferramenta fora do ar;
- **riscos**: o que pode dar muito errado, como prevenir e o que fazer se acontecer;
- **automações sugeridas**: passos repetitivos que poderiam ser automatizados (só sugestão, para
  ela decidir depois).

## Checagem antes do rascunho

Antes de mostrar o rascunho, confira:

- [ ] Existe exatamente um dono.
- [ ] Gatilho e fim estão definidos.
- [ ] Todo passo tem verbo + objeto e um responsável.
- [ ] Toda decisão tem os dois caminhos e cada caminho leva a algum passo ou ao fim.
- [ ] Todo handoff diz como a próxima pessoa fica sabendo.
- [ ] Existe critério de pronto.
- [ ] Existe pelo menos um prazo, para o processo inteiro.
- [ ] Toda lacuna está marcada `[A DEFINIR]` e listada nas pendências.
- [ ] Os nomes de papéis e ferramentas batem com o perfil da empresa.

## Mapa inicial (quando ela não sabe por onde começar)

Comece pelos processos que **mais se repetem** e **mais custam quando dão errado**. Sugestões por
tipo de negócio:

- **Agência / prestador de serviço**: onboarding de cliente; produção e aprovação de conteúdo;
  atendimento a pedido de ajuste; relatório mensal; cobrança.
- **Infoproduto / negócio digital**: lançamento ou abertura de carrinho; criação de conteúdo;
  atendimento ao aluno e reembolso; gestão de afiliados; publicação de anúncios.
- **Comércio / e-commerce**: recebimento de pedido até a entrega; troca e devolução; reposição de
  estoque; atendimento no WhatsApp; fechamento de caixa.
- **Clínica / consultório**: agendamento e confirmação; recepção do paciente; pós-consulta e
  retorno; faturamento ou convênio; compras de insumos.
- **Restaurante / delivery**: abertura e fechamento da loja; recebimento de mercadoria; pedido do
  delivery; limpeza e higiene; fechamento de caixa.
- **Qualquer empresa**: contratação e integração de pessoa nova; contas a pagar e a receber;
  desligamento.

Mostre de 5 a 8 processos ordenados por impacto e pergunte por qual começar.
