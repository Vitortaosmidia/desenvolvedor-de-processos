# Configuração inicial da empresa (primeiro uso)

Objetivo: em uns 10 minutos, juntar tudo que se repete em todos os processos, para nunca mais
perguntar. O resultado é o **Perfil da empresa**, salvo no Drive e lido no início de cada uso.

Abra assim (adapte):

> Antes do primeiro processo, preciso conhecer a empresa. São 3 blocos rápidos: a empresa, a
> identidade visual e o time. Faço isso só uma vez, e todos os processos já saem com a sua marca e
> com os nomes certos. Se quiser pular alguma coisa, é só dizer "pula" que eu uso um padrão.

Nunca mais de 3 perguntas por mensagem: um bloco pode levar 2 mensagens. Feche cada bloco com um
resumo de 2 linhas e siga para o próximo. Toda a configuração deve caber em umas 5 mensagens suas.

## Bloco 1 — A empresa

1. Qual é o nome da empresa e o que ela vende (produto ou serviço, para quem)?
2. Quantas pessoas trabalham hoje, contando sócios, CLT, PJ e freelancers fixos?
3. Como o trabalho está dividido? Quais áreas existem, mesmo que uma pessoa cuide de várias?
   *Sugira a partir do segmento*, por exemplo: Marketing, Vendas, Atendimento, Operação/Entrega,
   Financeiro, Administrativo.

Opcional, se ela tiver tempo: missão ou propósito em uma frase, e os valores que devem aparecer
nos processos (exemplo: "cliente responde em até 1h").

## Bloco 2 — Identidade visual

*Mensagem A (2 perguntas):*

1. **Logo**: peça o arquivo em **PNG** (fundo transparente é o ideal) ou JPG, ou o link dele no
   Drive. Se ela só tiver SVG ou PDF, peça para exportar em PNG (no Canva: Compartilhar → Baixar →
   PNG). Se ela enviar pela conversa, salve uma cópia em `Processos/00 - Identidade visual/` e anote
   o link. Se ela disser que tem o logo mas não enviar, peça o arquivo uma vez, na mesma mensagem
   do resumo do bloco. Se não vier, siga e marque `[A DEFINIR]`: os arquivos saem sem logo até ela
   enviar. Explique o porquê em uma linha: "o logo vai no topo de todos os documentos".
   - **WebP, GIF ou HEIC:** converta para PNG com Pillow (`Image.open(x).save("logo.png")`).
   - **Sem Drive:** peça que ela suba o logo nos **arquivos do Projeto** (Claude ou ChatGPT), para
     ele estar disponível em toda conversa nova, e anote no perfil `Logo: arquivo do Projeto`.
2. **Cores**: peça os códigos HEX (exemplo: #1A73E8). Se ela não souber:
   - com execução de código e o logo em mãos, extraia as 2 ou 3 cores dominantes do logo
     (ignorando branco, preto e transparência) e mostre para ela confirmar;
   - se ela passar o site e você conseguir navegar, use as cores do site;
   - se não der, proponha uma paleta coerente com o segmento e peça um "ok".
   Registre 3 cores: **principal** (títulos e faixas), **secundária** (destaques) e **apoio** (fundos
   claros de tabela).
*Mensagem B (até 2 perguntas):*

3. **Fontes**: qual fonte a marca usa? No Google Docs e no Sheets, use a fonte se ela existir no
   Google Fonts; se não existir, use a mais parecida e avise. No PDF, o padrão é Helvetica.
4. **Tom dos documentos**: mais formal ("O colaborador deve...") ou mais próximo ("Você vai...")?

Se ela pular o bloco inteiro, use o **padrão neutro**: principal #1F2937, secundária #2563EB,
apoio #F3F4F6, fonte Inter no Google e Helvetica no PDF, tom próximo. Avise que dá para trocar
depois com "atualizar perfil".

## Bloco 3 — Time e operação

*Mensagem A:*

1. Quem é quem? Para cada pessoa: nome, cargo/papel e o que faz. *Sugira um formato de lista.* Se o
   time for grande, peça só os papéis (exemplo: "Social Media", "Designer", "Closer") e quantas
   pessoas há em cada um.
2. Quem aprova as coisas por padrão (entregas para cliente, gastos, publicações)?
*Mensagem B:*

3. Quais ferramentas o time usa? Ajude com categorias: comunicação (WhatsApp, Slack), tarefas
   (Trello, ClickUp, Notion, Asana), arquivos (Drive), design (Canva, Figma), vendas (CRM),
   financeiro (planilha, ERP, banco), agenda.
4. Qual é o horário de trabalho (dias, horas e se feriados municipais contam)? Isso é necessário para
   calcular SLA em horas úteis.

## Salvar o perfil

Monte o documento com esta estrutura e salve como Google Doc em `Processos/00 - Perfil da empresa`.
Sem Drive, entregue como `perfil-da-empresa.md` e oriente a pessoa a subir o arquivo nos arquivos
do Projeto, para que ele esteja sempre disponível.

```
# Perfil da empresa — <Nome>
Atualizado em: <AAAA-MM-DD>

## Empresa
- Nome:
- O que vende / para quem:
- Tamanho do time:
- Missão (opcional):
- Valores que os processos devem refletir (opcional):

## Áreas e siglas
| Área | Sigla | Responsável pela área (opcional) |
(siglas padrão: ADM Administrativo · FIN Financeiro · MKT Marketing e conteúdo · VND Vendas e
comercial · ATD Atendimento e suporte · OPS Operação e entrega · RH Pessoas · CMP Compras e
estoque · TI Tecnologia · JUR Jurídico; crie outras com 2 a 4 letras se precisar)
Regra: um processo que passa por várias áreas pertence à área do **dono** do processo.

## Identidade visual
- Logo: <link do Drive ou nome do arquivo>
- Cor principal: #
- Cor secundária: #
- Cor de apoio: #
- Fonte (Google): 
- Fonte (PDF): Helvetica
- Tom dos documentos: formal | próximo

## Time
| Nome | Papel | O que faz | Área |

## Aprovador padrão
-

## Ferramentas
| Ferramenta | Para que o time usa |

## Horário de trabalho
- Dias:
- Horário:
- Feriados considerados: nacionais | nacionais + municipais

## Pendências [A DEFINIR]
-
```

Logo depois, proponha a estrutura do Drive (veja `formatos-e-drive.md`, seção "Organização no
Drive"): a pasta `Processos`, as pastas de cada área, `00 - Identidade visual` e a planilha
`00 - Índice de processos`. Antes de criar, procure se já existe uma pasta `Processos` e mostre o que
vai criar. Crie só depois do "ok" dela. Se a pasta já existir, use-a sem duplicar.

Feche a configuração assim:
- se ela já disse qual processo quer: "Pronto! A [Empresa] está configurada. Vamos ao processo de
  [nome]." e siga direto;
- se não disse: "Pronto! Qual processo vamos criar primeiro?" Se ela não souber, sugira os 3 de maior
  impacto para o segmento dela (veja "Mapa inicial" em `metodologia.md`).

## Atualizar perfil

Quando ela pedir para mudar o logo, as cores, o time ou as ferramentas:
1. leia o perfil atual;
2. mostre só o trecho que vai mudar, com o antes e o depois;
3. depois da confirmação, atualize o documento e a data "Atualizado em";
4. se mudou cor, logo ou fonte, pergunte se ela quer regerar os PDFs e fluxogramas já existentes
   (liste quais, a partir do índice). Não regere sem ela pedir.

Se uma pessoa saiu do time, procure no índice os processos em que ela é dona ou executa algum passo,
e liste esses processos para ela decidir quem assume.
