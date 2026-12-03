"""Núcleo compartilhado: carregar, validar e derivar dados de um processo.json.

Uso:
    python processo.py validar processo.json
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

TIPOS = {"inicio", "tarefa", "decisao", "fim"}
PENDENTE = "[A DEFINIR]"
# o ☐ (U+2610) do checklist fica de fora da faixa
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-☏☑-➿️‍]")
CONTROLE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
LISTAS = ("passos", "checklist", "sla", "indicadores", "excecoes", "riscos", "melhorias", "links",
          "glossario", "historico", "pendencias", "papeis", "macroetapas", "definicao_de_pronto",
          "sugestoes")
DICTS = ("marca", "escopo", "quando", "sipoc")
LOGO_OK = (".png", ".jpg", ".jpeg")


def sem_emoji(texto):
    """Fontes padrão do PDF não têm emoji (viram quadrado preto); nomes de arquivo também ficam limpos."""
    return EMOJI.sub("", texto)


def _limpar(v):
    """Texto colado traz caractere de controle, que quebra .docx e .xlsx; números viram texto."""
    if isinstance(v, str):
        return CONTROLE.sub(" ", v)
    if isinstance(v, bool) or v is None:
        return v
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, list):
        return [_limpar(x) for x in v]
    if isinstance(v, dict):
        return {k: _limpar(x) for k, x in v.items()}
    return v


def _lista(v):
    """null vira [], texto solto vira [texto] (modelos costumam errar isso)."""
    if v is None or v == "":
        return []
    return v if isinstance(v, list) else [v]


def carregar(caminho):
    with open(caminho, encoding="utf-8") as f:
        bruto = json.load(f)
    problemas = []
    if not isinstance(bruto, dict):
        problemas.append("o processo.json deve ser um objeto {...}, não uma lista ou um valor solto")
        bruto = {"versao": "0.0"}
    if not isinstance(bruto.get("versao"), str):
        problemas.append("versao deve ser texto entre aspas (ex.: \"1.10\"), não número")
    p = _limpar(bruto)
    p["_erros_carga"], p["_avisos_carga"] = problemas, []
    for k in DICTS:
        if not isinstance(p.get(k), dict):
            p[k] = {}
    for k in LISTAS:
        p[k] = _lista(p.get(k))
    for k in ("nao_inclui",):
        p["escopo"][k] = _lista(p["escopo"].get(k))
    for k in ("fornecedores", "entradas", "saidas", "clientes"):
        p["sipoc"][k] = _lista(p["sipoc"].get(k))
    for s in p["passos"]:
        if isinstance(s, dict):
            for k in ("consulta", "informa"):
                s[k] = _lista(s.get(k))
            for k in ("id", "tipo", "acao", "responsavel", "aprova", "proximo", "sim", "nao"):
                if isinstance(s.get(k), (list, dict)):
                    problemas.append(f"passo {s.get('id') if k != 'id' else '?'}: '{k}' deve ser texto")
                    s[k] = ""
    m = p["marca"]
    padrao = {"empresa": "", "cor_principal": "#1F2937", "cor_secundaria": "#2563EB",
              "cor_apoio": "#F3F4F6"}
    for k, v in padrao.items():
        if not m.get(k):
            m[k] = v
    logo = m.get("logo")
    if logo:
        caminho_logo = Path(logo) if Path(logo).is_absolute() else Path(caminho).parent / logo
        if not caminho_logo.suffix.lower() in LOGO_OK:
            p["_avisos_carga"].append(f"logo '{logo}' ignorado: use PNG ou JPG (SVG/PDF não funcionam). "
                                      "WebP, GIF ou HEIC: converta com Pillow; SVG ou PDF: peça um PNG")
            m["logo"] = ""
        elif not caminho_logo.exists():
            p["_avisos_carga"].append(f"logo '{logo}' não encontrado: os arquivos sairão SEM logo")
            m["logo"] = ""
        else:
            m["logo"] = str(caminho_logo.resolve())
    else:
        p["_avisos_carga"].append("sem logo: peça à pessoa o logo em PNG ou JPG antes de gerar; "
                                  "sem ele os arquivos saem sem a marca")
    return p


def proximos(p):
    """Lista de arestas (de, para, rótulo) do fluxo."""
    passos = p["passos"]
    arestas = []
    for i, s in enumerate(passos):
        if s.get("tipo") == "fim":
            continue
        if s.get("tipo") == "decisao":
            arestas.append((s["id"], s.get("sim"), "Sim"))
            arestas.append((s["id"], s.get("nao"), "Não"))
            continue
        destino = s.get("proximo")
        if destino is None and i + 1 < len(passos):
            destino = passos[i + 1]["id"]
        if destino:
            arestas.append((s["id"], destino, ""))
    return arestas


def validar(p):
    erros, avisos = list(p.get("_erros_carga", [])), list(p.get("_avisos_carga", []))
    if not re.fullmatch(r"PRC-[A-Z]{2,4}-\d{3}", str(p.get("codigo") or "")):
        erros.append("codigo deve seguir PRC-SIGLA-000, com a sigla da área (ex.: PRC-MKT-001)")
    if not re.fullmatch(r"\d+\.\d+", str(p.get("versao") or "")):
        erros.append("versao deve seguir X.Y (ex.: 1.0)")
    for campo in ("nome", "area", "dono", "objetivo"):
        if not p.get(campo):
            erros.append(f"campo obrigatório vazio: {campo}")
    for cor in ("cor_principal", "cor_secundaria", "cor_apoio"):
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(p["marca"].get(cor) or "")):
            erros.append(f"marca.{cor} deve ser HEX de 6 dígitos (ex.: #1A73E8)")
    if not all(isinstance(s, dict) for s in p["passos"]):
        return erros + ["cada item de 'passos' deve ser um objeto {...}"], avisos

    passos = p["passos"]
    ids = [s.get("id") for s in passos]
    if len(ids) != len(set(ids)):
        erros.append("há ids de passo repetidos")
    if any(not i for i in ids):
        erros.append("todo passo precisa de id")
    conjunto = set(ids)
    tipos = [s.get("tipo") for s in passos]
    if "inicio" not in tipos:
        erros.append("falta um passo do tipo 'inicio'")
    if "fim" not in tipos:
        erros.append("falta um passo do tipo 'fim'")
    alvos_de_decisao = {s.get(r) for s in passos if s.get("tipo") == "decisao" for r in ("sim", "nao")}
    for i, s in enumerate(passos):
        rot = f"passo {s.get('id')}"
        if s.get("tipo") not in TIPOS:
            erros.append(f"{rot}: tipo inválido '{s.get('tipo')}' (use {sorted(TIPOS)})")
        if not s.get("acao"):
            erros.append(f"{rot}: falta 'acao'")
        if s.get("tipo") in ("tarefa", "decisao") and not s.get("responsavel"):
            erros.append(f"{rot}: falta 'responsavel'")
        if s.get("tipo") == "decisao":
            for ramo in ("sim", "nao"):
                if s.get(ramo) not in conjunto:
                    erros.append(f"{rot}: decisão com '{ramo}' ausente ou apontando para id inexistente")
        if s.get("proximo") and s["proximo"] not in conjunto:
            erros.append(f"{rot}: 'proximo' aponta para id inexistente '{s['proximo']}'")
        if s.get("tipo") == "fim" and s.get("proximo"):
            avisos.append(f"{rot}: 'fim' não tem próximo; o campo 'proximo' foi ignorado")
        if s.get("tipo") == "tarefa" and not s.get("prazo"):
            avisos.append(f"{rot}: tarefa sem prazo")
        anterior = passos[i - 1] if i else {}
        if (s.get("tipo") == "tarefa" and s.get("id") in alvos_de_decisao and not s.get("proximo")
                and anterior.get("tipo") != "decisao" and i + 1 < len(passos)
                and passos[i + 1].get("id") in alvos_de_decisao):
            avisos.append(f"{rot}: é um desvio de decisão sem 'proximo' e vai cair no passo "
                          f"{passos[i + 1]['id']}; confira se é isso mesmo")

    if len(passos) > 25:
        avisos.append(f"{len(passos)} passos: considere dividir em subprocessos")
    if not erros:
        alcancados = _alcancaveis(p)
        for s in passos:
            if s["id"] not in alcancados:
                avisos.append(f"passo {s['id']} não é alcançado a partir do início")
        if not any(s["tipo"] == "fim" and s["id"] in alcancados for s in passos):
            erros.append("o fluxo nunca chega a um passo 'fim' (confira 'sim', 'nao' e 'proximo')")
    sem_lista = {k: v for k, v in p.items() if k not in ("pendencias",) and not k.startswith("_")}
    lacunas = json.dumps(sem_lista, ensure_ascii=False).count(PENDENTE)
    if lacunas > len(p["pendencias"]):
        avisos.append(f"{lacunas} campos com '{PENDENTE}' e só {len(p['pendencias'])} itens em "
                      "'pendencias': confira se todas as lacunas estão na lista")
    return erros, avisos


def _alcancaveis(p):
    inicio = [s["id"] for s in p["passos"] if s.get("tipo") == "inicio"]
    vizinhos = {}
    for de, para, _ in proximos(p):
        vizinhos.setdefault(de, []).append(para)
    vistos, fila = set(inicio), list(inicio)
    while fila:
        for nxt in vizinhos.get(fila.pop(), []):
            if nxt not in vistos:
                vistos.add(nxt)
                fila.append(nxt)
    return vistos


def raci(p):
    """Linhas da matriz RACI derivadas dos passos (só tarefas e decisões)."""
    linhas = []
    for s in p["passos"]:
        if s.get("tipo") not in ("tarefa", "decisao"):
            continue
        linhas.append({
            "passo": f"{s['id']}. {s['acao']}",
            "R": s.get("responsavel") or "",
            "A": s.get("aprova") or s.get("responsavel") or "",
            "C": ", ".join(s["consulta"]),
            "I": ", ".join(s["informa"]),
        })
    return linhas


def raias(p):
    """Papéis na ordem em que aparecem; início/fim sem responsável herdam a raia vizinha."""
    ordem = []
    for s in p["passos"]:
        r = s.get("responsavel")
        if r and r not in ordem:
            ordem.append(r)
    return ordem or [p.get("dono") or "Processo"]


def raia_do_passo(p, indice):
    passos = p["passos"]
    s = passos[indice]
    if s.get("responsavel"):
        return s["responsavel"]
    vizinho = passos[indice + 1] if s.get("tipo") == "inicio" and indice + 1 < len(passos) else (
        passos[indice - 1] if indice > 0 else None)
    return (vizinho or {}).get("responsavel") or raias(p)[0]


def layout(p):
    """Posições abstratas: cada passo numa coluna (ordem da lista), na linha da sua raia."""
    lista = raias(p)
    nos = []
    for i, s in enumerate(p["passos"]):
        nos.append({"id": s["id"], "tipo": s["tipo"], "texto": s["acao"],
                    "coluna": i, "linha": lista.index(raia_do_passo(p, i))})
    return lista, nos, proximos(p)


def rota(origem, destino, rotulo, k, meia):
    """Caminho de uma seta em unidades de grade (x = colunas, y = raias, y cresce para baixo).

    origem/destino: (coluna, raia, tipo). meia(tipo) -> (meia largura, meia altura) em unidades.
    Saltos longos andam por "corredores" (faixa livre no topo ou no pé da raia) e descem no vão
    entre colunas, para nunca passar por trás de outra caixa. Devolve (pontos, ponto_do_rotulo).
    """
    (cs, ls, ts), (ct, lt, tt) = origem, destino
    (ws, hs), (wt, ht) = meia(ts), meia(tt)
    sx, sy, tx, ty = cs + .5, ls + .5, ct + .5, lt + .5
    passo = .04 * (k % 4)  # afasta setas do mesmo corredor; máx .12 mantém o corredor fora do losango (.2 a .8)
    if ct == cs + 1 and rotulo != "Não":
        if ls == lt:
            pts = [(sx + ws, sy), (tx - wt, ty)]
        else:
            pts = [(sx + ws, sy), (ct, sy), (ct, ty), (tx - wt, ty)]
        return pts, (sx + ws + .03, sy - .07)
    gx = ct - .02 - passo / 3  # vão logo antes da coluna de destino (caixas do PDF: .12 a .88)
    if ct > cs and rotulo == "Não":  # "não" sai pelo topo/base, o "sim" fica com a direita
        por_cima = lt < ls
        inicio = (sx, sy - hs) if por_cima else (sx, sy + hs)
        cy = ls + .07 + passo if por_cima else ls + .93 - passo
        pts = [inicio, (sx, cy), (gx, cy), (gx, ty), (tx - wt, ty)]
        return pts, (sx + .08, cy + (.1 if por_cima else -.04))
    if ct > cs:  # salto longo: sai pela direita e anda no corredor do topo da raia de destino
        x1 = cs + 1.02 + passo / 3  # vão logo depois da coluna de origem
        cy = lt + .07 + passo
        pts = [(sx + ws, sy), (x1, sy), (x1, cy), (gx, cy), (gx, ty), (tx - wt, ty)]
        return pts, (sx + ws + .03, sy - .07)
    base = max(ls, lt) + .95 - passo  # laço de volta: passa pelo pé da raia mais baixa
    pts = [(sx, sy + hs), (sx, base), (tx, base), (tx, ty + ht)]
    return pts, (sx + .03, base - .03)


def _luminancia(hexcor):
    r, g, b = (int(hexcor.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4))
    lin = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in (r, g, b)]
    return .2126 * lin[0] + .7152 * lin[1] + .0722 * lin[2]


def texto_sobre(hexcor):
    """Cor de texto legível sobre um fundo (branco em fundo escuro, grafite em fundo claro)."""
    return "#FFFFFF" if _luminancia(hexcor) < .4 else "#1F2937"


def cor_de_linha(m):
    """Cor de destaque para setas e bordas: a secundária, ou a principal se a secundária for clara demais."""
    return m["cor_secundaria"] if _luminancia(m["cor_secundaria"]) < .45 else m["cor_principal"]


def data_br(iso):
    try:
        return date.fromisoformat(iso).strftime("%d/%m/%Y")
    except (TypeError, ValueError):
        return iso or ""


def nome_arquivo(p, extensao):
    base = sem_emoji(f"{p['codigo']} - {p['nome']} - v{p['versao']}")
    base = re.sub(r'[\\/:*?"<>|]', "-", base)
    base = re.sub(r"\s+", " ", base).strip(" .")[:120].strip(" .")
    return f"{base}.{extensao}"


def main(argv):
    if len(argv) != 3 or argv[1] != "validar":
        print(__doc__)
        return 2
    p = carregar(argv[2])
    erros, avisos = validar(p)
    for a in avisos:
        print(f"AVISO: {a}")
    for e in erros:
        print(f"ERRO: {e}")
    if erros:
        return 1
    print(f"OK: {p['codigo']} - {p['nome']} ({len(p['passos'])} passos, {len(raias(p))} raias)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
