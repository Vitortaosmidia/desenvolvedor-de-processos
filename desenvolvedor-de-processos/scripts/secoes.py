"""Conteúdo do documento do processo (POP), igual no PDF e no Word.

Cada seção é (titulo, blocos). Bloco: ("texto", str) | ("lista", [str]) |
("tabela", cabecalho, linhas, pesos) | ("fluxo",). **negrito** é aceito no texto.
Seções obrigatórias sem conteúdo aparecem com [A DEFINIR]; opcionais vazias somem, e a numeração
se ajusta sozinha.
"""
from processo import PENDENTE, data_br, raci


def _tab(cab, campos, itens, pesos):
    return ("tabela", cab, [[x.get(c) for c in campos] for x in itens], pesos)


def secoes(p):
    S = []
    esc, q, sp = p["escopo"], p["quando"], p["sipoc"]
    S.append(("Objetivo", [("texto", p.get("objetivo") or PENDENTE)]))
    b = [("texto", f"**Começa quando:** {esc.get('inicio') or PENDENTE}"),
         ("texto", f"**Termina quando:** {esc.get('fim') or PENDENTE}")]
    if esc["nao_inclui"]:
        b.append(("texto", "**Não inclui:** " + "; ".join(esc["nao_inclui"])))
    S.append(("Escopo", b))
    S.append(("Quando acontece", [("texto", f"**Gatilho:** {q.get('gatilho') or PENDENTE} · "
                                           f"**Frequência:** {q.get('frequencia') or PENDENTE} · "
                                           f"**Volume:** {q.get('volume') or PENDENTE}")]))
    S.append(("Papéis e responsabilidades", [
        _tab(["Papel", "Pessoa(s)", "Responsabilidade"], ["papel", "pessoas", "responsabilidade"],
             p["papeis"], [22, 18, 60]) if p["papeis"] else ("texto", PENDENTE)]))
    if any(sp.values()) or p["macroetapas"]:
        S.append(("Visão geral (SIPOC)", [("tabela", ["Fornecedores", "Entradas", "Processo", "Saídas",
                  "Clientes"], [["\n".join(sp["fornecedores"]), "\n".join(sp["entradas"]),
                  " → ".join(p["macroetapas"]), "\n".join(sp["saidas"]),
                  "\n".join(sp["clientes"])]], [20] * 5)]))
    S.append(("Fluxograma", [("fluxo",)]))
    passos = [x for x in p["passos"] if x["tipo"] in ("tarefa", "decisao")]
    linhas = []
    for x in passos:
        acao = x["acao"] + (f"\nSim → {x['sim']} · Não → {x['nao']}" if x["tipo"] == "decisao" else "")
        linhas.append([x["id"], acao, x.get("responsavel"), x.get("ferramenta"), x.get("prazo"),
                       x.get("resultado")])
    b = [("tabela", ["Nº", "Passo", "Responsável", "Ferramenta / onde", "Prazo", "Resultado"], linhas,
          [6, 28, 15, 17, 14, 20])]
    b += [("texto", f"**Passo {x['id']} — {x['acao']}.** {x['como']}") for x in passos if x.get("como")]
    S.append(("Passo a passo", b))
    S.append(("Matriz de responsabilidades (RACI)", [
        ("tabela", ["Passo", "R · Executa", "A · Aprova", "C · Consultado", "I · Informado"],
         [[r["passo"], r["R"], r["A"], r["C"], r["I"]] for r in raci(p)], [36, 16, 16, 16, 16]),
        ("texto", "R executa · A responde pelo resultado (um só) · C opina antes · I é avisado depois.")]))
    b = [("texto", "**Definição de pronto**"), ("lista", p["definicao_de_pronto"] or [PENDENTE])]
    if p["checklist"]:
        b.append(("tabela", ["☐", "Etapa", "Item de conferência"],
                  [["☐", x.get("etapa"), x.get("item")] for x in p["checklist"]], [6, 20, 74]))
    S.append(("Critérios de qualidade", b))
    obrigatorias = [
        ("Prazos e SLA", "sla", ["Trecho", "Prazo", "A partir de", "Até", "Se estourar, avisar"],
         ["trecho", "prazo", "de", "ate", "escalonamento"], [20] * 5),
        ("Indicadores", "indicadores", ["Indicador", "Como calcular", "Meta", "Frequência",
         "Responsável"], ["nome", "calculo", "meta", "frequencia", "responsavel"], [20, 34, 14, 14, 18]),
        ("Exceções", "excecoes", ["Situação", "O que fazer", "Quem decide"],
         ["situacao", "o_que_fazer", "quem_decide"], [32, 48, 20]),
        ("Riscos", "riscos", ["Risco", "Como prevenir", "Se acontecer"],
         ["risco", "prevencao", "contingencia"], [34, 33, 33]),
    ]
    for titulo, chave, cab, campos, pesos in obrigatorias:
        b = [("texto", f"**Base:** {p.get('sla_base') or PENDENTE}")] if chave == "sla" else []
        b.append(_tab(cab, campos, p[chave], pesos) if p[chave] else ("texto", PENDENTE))
        S.append((titulo, b))
    if p["melhorias"]:
        S.append(("Melhorias e automações sugeridas", [("lista", p["melhorias"])]))
    if p["links"]:
        S.append(("Documentos e links relacionados",
                  [("lista", [f"{x.get('nome')}: {x.get('url')}" for x in p["links"]])]))
    if p["glossario"]:
        S.append(("Glossário", [_tab(["Termo", "Definição"], ["termo", "definicao"], p["glossario"],
                                     [25, 75])]))
    S.append(("Histórico de versões", [("tabela", ["Versão", "Data", "Autor", "O que mudou"],
              [[x.get("versao"), data_br(x.get("data")), x.get("autor"), x.get("mudanca")]
               for x in p["historico"]], [12, 15, 25, 48])]))
    numeradas = [(f"{i}. {t}", b) for i, (t, b) in enumerate(S, 1)]
    if p.get("sugestoes"):
        numeradas.append(("Sugestões a validar", [
            ("texto", "Itens propostos pelo consultor e aceitos sem confirmação do time. "
                      "Confirme ou ajuste na próxima revisão."), ("lista", p["sugestoes"])]))
    if p["pendencias"]:
        numeradas.append((f"Pendências {PENDENTE}", [_tab(["Item", "Quem responde", "Prazo"],
                          ["item", "quem", "prazo"], p["pendencias"], [50, 25, 25])]))
    return numeradas
