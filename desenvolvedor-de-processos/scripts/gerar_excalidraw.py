"""Gera um fluxograma em raias (.excalidraw) a partir do processo.json.

Uso:
    python gerar_excalidraw.py processo.json [pasta_saida]

O arquivo abre em https://excalidraw.com (menu > Abrir, ou arrastando o arquivo para a página).
"""
import json
import sys
import textwrap
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import processo as proc  # noqa: E402

COL_W, LANE_H, LABEL_W, TOPO = 250, 200, 190, 120
TAM = {"tarefa": (180, 90), "decisao": (150, 120), "inicio": (160, 70), "fim": (160, 70)}
FORMA = {"tarefa": "rectangle", "decisao": "diamond", "inicio": "ellipse", "fim": "ellipse"}
FONTE, FONTE_TAM = 5, 16  # 5 = Excalifont (padrão atual do excalidraw.com)
ESCURO = "#1e1e1e"


def _seed(texto):
    return zlib.crc32(texto.encode()) & 0x7FFFFFFF


def _base(eid, tipo, x, y, w, h, **extra):
    el = {
        "id": eid, "type": tipo, "x": round(x, 2), "y": round(y, 2),
        "width": round(w, 2), "height": round(h, 2), "angle": 0,
        "strokeColor": ESCURO, "backgroundColor": "transparent", "fillStyle": "solid",
        "strokeWidth": 2, "strokeStyle": "solid", "roughness": 1, "opacity": 100,
        "groupIds": [], "frameId": None, "roundness": None, "seed": _seed(eid),
        "version": 1, "versionNonce": _seed(eid + "n"), "isDeleted": False,
        "boundElements": [], "updated": 1, "link": None, "locked": False,
    }
    el.update(extra)
    return el


def _texto(eid, conteudo, x, y, largura_max_chars=22, tam=FONTE_TAM, cor=ESCURO,
           container=None, alinhar="center"):
    linhas = textwrap.wrap(conteudo, largura_max_chars) or [""]
    w = max(len(li) for li in linhas) * tam * 0.55
    h = len(linhas) * tam * 1.25
    return _base(eid, "text", x - (w / 2 if alinhar == "center" else 0), y - h / 2, w, h,
                 strokeColor=cor, text="\n".join(linhas), originalText=conteudo,
                 fontSize=tam, fontFamily=FONTE, textAlign=alinhar, verticalAlign="middle",
                 containerId=container, lineHeight=1.25, autoResize=True)


def _meia(tipo):
    w, h = TAM[tipo]
    return w / 2 / COL_W, h / 2 / LANE_H


def gerar(p):
    m = p["marca"]
    destaque = proc.cor_de_linha(m)
    raias, nos, arestas = proc.layout(p)
    largura = LABEL_W + len(nos) * COL_W + 40
    els = [_texto("titulo", f"{p['codigo']} · {p['nome']} · v{p['versao']}", 0, 30,
                  largura_max_chars=120, tam=28, cor=m["cor_principal"], alinhar="left"),
           _texto("subtitulo", f"{m.get('empresa', '')} · Dono: {p.get('dono', '')} · "
                               f"Status: {p.get('status') or ''}", 0, 72, 140, 16, alinhar="left")]

    for i, nome in enumerate(raias):
        y = TOPO + i * LANE_H
        fundo = m["cor_apoio"] if i % 2 == 0 else "#ffffff"
        els.append(_base(f"raia{i}", "rectangle", 0, y, largura, LANE_H, backgroundColor=fundo,
                         strokeColor="#c8c8c8", strokeWidth=1, roughness=0))
        rot = f"raia{i}-rotulo"
        els.append(_base(rot, "rectangle", 0, y, LABEL_W, LANE_H, backgroundColor=m["cor_principal"],
                         strokeColor=m["cor_principal"], roughness=0,
                         boundElements=[{"type": "text", "id": rot + "-t"}]))
        els.append(_texto(rot + "-t", nome, LABEL_W / 2, y + LANE_H / 2, 16, 18,
                          proc.texto_sobre(m["cor_principal"]), rot))

    pos = {}
    for n in nos:
        w, h = TAM[n["tipo"]]
        cx = LABEL_W + n["coluna"] * COL_W + COL_W / 2
        cy = TOPO + n["linha"] * LANE_H + LANE_H / 2
        pos[n["id"]] = (n["coluna"], n["linha"], n["tipo"])
        if n["tipo"] in ("inicio", "fim"):
            fundo = m["cor_secundaria"] if n["tipo"] == "inicio" else m["cor_principal"]
            traco, cor_txt = fundo, proc.texto_sobre(fundo)
        else:
            fundo, cor_txt = "#ffffff", ESCURO
            traco = destaque if n["tipo"] == "decisao" else m["cor_principal"]
        sid = f"no-{n['id']}"
        rotulo = n["texto"] if n["tipo"] in ("inicio", "fim") else f"{n['id']}. {n['texto']}"
        els.append(_base(sid, FORMA[n["tipo"]], cx - w / 2, cy - h / 2, w, h,
                         backgroundColor=fundo, strokeColor=traco,
                         roundness={"type": 3} if n["tipo"] == "tarefa" else None,
                         boundElements=[{"type": "text", "id": sid + "-t"}]))
        els.append(_texto(sid + "-t", rotulo, cx, cy, 14 if n["tipo"] == "decisao" else 20, 14,
                          cor_txt, sid))

    for k, (de, para, rotulo) in enumerate(arestas):
        pts, ancora = proc.rota(pos[de], pos[para], rotulo, k, _meia)
        px = [(LABEL_W + x * COL_W, TOPO + y * LANE_H) for x, y in pts]
        x0, y0 = px[0]
        rel = [[round(a - x0, 2), round(b - y0, 2)] for a, b in px]
        xs, ys = [r[0] for r in rel], [r[1] for r in rel]
        cor = destaque if rotulo == "Não" else ESCURO
        aid = f"seta{k}"
        els.append(_base(aid, "arrow", x0, y0, max(xs) - min(xs), max(ys) - min(ys), points=rel,
                         strokeColor=cor, lastCommittedPoint=None,
                         startBinding={"elementId": f"no-{de}", "focus": 0, "gap": 4},
                         endBinding={"elementId": f"no-{para}", "focus": 0, "gap": 4},
                         startArrowhead=None, endArrowhead="arrow", elbowed=False))
        if rotulo:
            lx, ly = LABEL_W + ancora[0] * COL_W, TOPO + ancora[1] * LANE_H
            els.append(_texto(aid + "-rot", rotulo, lx, ly, 10, 14, cor, alinhar="left"))

    return {"type": "excalidraw", "version": 2, "source": "desenvolvedor-de-processos",
            "elements": els, "appState": {"viewBackgroundColor": "#ffffff", "gridSize": None},
            "files": {}}


def vincular(doc):
    """Registra as setas no boundElements das formas (o Excalidraw usa isso ao arrastar)."""
    por_id = {e["id"]: e for e in doc["elements"]}
    for e in doc["elements"]:
        if e["type"] == "arrow":
            for lado in ("startBinding", "endBinding"):
                por_id[e[lado]["elementId"]]["boundElements"].append({"type": "arrow", "id": e["id"]})
    return doc


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    p = proc.carregar(argv[1])
    erros, avisos = proc.validar(p)
    for a in avisos:
        print(f"AVISO: {a}")
    if erros:
        print("Corrija o processo.json antes:\n- " + "\n- ".join(erros))
        return 1
    saida = Path(argv[2] if len(argv) > 2 else ".")
    saida.mkdir(parents=True, exist_ok=True)
    arquivo = saida / proc.nome_arquivo(p, "excalidraw")
    arquivo.write_text(json.dumps(vincular(gerar(p)), ensure_ascii=False, indent=1), encoding="utf-8")
    print(arquivo)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
