"""Autoteste dos scripts: valida o exemplo, testa erros conhecidos e gera todos os formatos.

Uso:
    python testar.py
"""
import copy
import json
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).parent
sys.path.insert(0, str(AQUI))
import processo as proc  # noqa: E402
import gerar_excalidraw  # noqa: E402

EXEMPLO = AQUI.parent / "assets" / "exemplo-processo.json"


def _erros(p):
    return proc.validar(p)[0]


def testar_validacao():
    p = proc.carregar(EXEMPLO)
    assert _erros(p) == [], _erros(p)

    q = copy.deepcopy(p)
    q["passos"][5]["nao"] = "99"  # decisão apontando para passo que não existe
    assert any("decisão" in e for e in _erros(q)), "decisão quebrada não detectada"

    q = copy.deepcopy(p)
    q["codigo"] = "MKT-1"
    assert any("codigo" in e for e in _erros(q))

    q = copy.deepcopy(p)
    q["passos"] = [s for s in q["passos"] if s["tipo"] != "fim"]
    assert any("fim" in e for e in _erros(q))

    q = copy.deepcopy(p)
    q["marca"]["cor_principal"] = "roxo"
    assert any("cor_principal" in e for e in _erros(q))

    q = copy.deepcopy(p)
    q["passos"][1]["proximo"] = "4"  # passo 2 pula o 3 → passo 3 fica inalcançável
    assert any("não é alcançado" in a for a in proc.validar(q)[1])

    assert proc.sem_emoji("ok ✅🚀 ☐") == "ok  ☐"  # ☐ do checklist precisa sobreviver
    q = copy.deepcopy(p)
    q["nome"] = "A/B: teste 🚀"
    assert proc.nome_arquivo(q, "pdf") == "PRC-MKT-001 - A-B- teste - v1.0.pdf"

    linhas = proc.raci(p)
    assert len(linhas) == 8 and linhas[2]["C"] == "Social Media"  # passo 4 consulta a Social Media
    print("ok  validação")


def _gravar(tmp, nome, dados):
    caminho = Path(tmp) / nome
    caminho.write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
    return caminho


def testar_entradas_ruins():
    """Erros comuns de quem monta o JSON (modelo ou pessoa) não podem derrubar os scripts."""
    base = json.loads(EXEMPLO.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as tmp:
        q = copy.deepcopy(base)
        q["passos"][3]["consulta"] = None
        q["passos"][2]["informa"] = "Designer"          # texto solto em vez de lista
        q["escopo"] = None
        q["checklist"] = None
        q["definicao_de_pronto"] = "Publicado"
        q["passos"][2]["acao"] = "Escrever o roteiro [A DEFINIR]"  # lacuna + campo 'como'
        q["objetivo"] = "Texto colado\x0bcom controle e =HYPERLINK(\"x\")"
        q["marca"]["logo"] = "logo.svg"
        p = proc.carregar(_gravar(tmp, "ruim.json", q))
        erros, avisos = proc.validar(p)
        assert erros == [], erros
        assert any("SVG" in a for a in avisos)
        assert p["passos"][2]["informa"] == ["Designer"] and p["definicao_de_pronto"] == ["Publicado"]
        arquivos = _gerar_todos(p, tmp)
        if "xlsx" in arquivos:
            from openpyxl import load_workbook
            ws = load_workbook(arquivos["xlsx"])["Passo a passo"]
            assert all(c.data_type != "f" for linha in ws.iter_rows() for c in linha)

        q = copy.deepcopy(base)
        q["versao"] = 1.10
        assert any("versao" in e for e in proc.validar(proc.carregar(_gravar(tmp, "v.json", q)))[0])

        q = copy.deepcopy(base)
        q["passos"][5]["sim"] = "2"   # decisão com os dois ramos para trás: nunca chega ao fim
        q["passos"][5]["nao"] = "3"
        assert any("nunca chega" in e for e in proc.validar(proc.carregar(_gravar(tmp, "f.json", q)))[0])

        assert any("objeto" in e for e in proc.validar(proc.carregar(_gravar(tmp, "l.json", [])))[0])
        q = copy.deepcopy(base)
        q["passos"][1]["id"] = []     # JSON válido, estrutura errada
        assert any("'id' deve ser texto" in e for e in proc.validar(proc.carregar(_gravar(tmp, "i.json", q)))[0])
    print("ok  entradas ruins")


def _gerar_todos(p, tmp):
    feitos = {}
    try:
        import gerar_pdf
        feitos["pdf"] = gerar_pdf.gerar(p, Path(tmp) / "x.pdf")
    except SystemExit:
        pass
    try:
        import gerar_office
        feitos["docx"] = gerar_office.gerar_docx(p, Path(tmp) / "x.docx")
        feitos["xlsx"] = gerar_office.gerar_xlsx(p, Path(tmp) / "x.xlsx")
    except ImportError:
        pass
    gerar_excalidraw.gerar(p)
    return feitos


def testar_excalidraw():
    p = proc.carregar(EXEMPLO)
    doc = gerar_excalidraw.vincular(gerar_excalidraw.gerar(p))
    els = {e["id"]: e for e in doc["elements"]}
    setas = [e for e in doc["elements"] if e["type"] == "arrow"]
    assert len(setas) == len(proc.proximos(p))
    for s in setas:
        for lado in ("startBinding", "endBinding"):
            alvo = els[s[lado]["elementId"]]
            assert {"type": "arrow", "id": s["id"]} in alvo["boundElements"]
    for e in doc["elements"]:
        if e["type"] == "text" and e.get("containerId"):
            assert {"type": "text", "id": e["id"]} in els[e["containerId"]]["boundElements"]
    json.dumps(doc)
    print("ok  excalidraw")


def testar_arquivos():
    p = proc.carregar(EXEMPLO)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        try:
            import gerar_pdf
            pdf = gerar_pdf.gerar(p, tmp / "x.pdf")
            assert pdf.stat().st_size > 5000
            print("ok  pdf")
        except SystemExit:
            print("--  pdf pulado (falta reportlab)")
        try:
            import gerar_office
            from docx import Document
            from openpyxl import load_workbook
            d = gerar_office.gerar_docx(p, tmp / "x.docx")
            texto = "\n".join(par.text for par in Document(d).paragraphs)
            assert "7. Passo a passo" in texto and "**" not in texto
            x = gerar_office.gerar_xlsx(p, tmp / "x.xlsx")
            abas = load_workbook(x).sheetnames
            assert abas[0] == "Passo a passo" and "Registro de execuções" in abas
            try:
                from PIL import Image as Pil
                Pil.new("RGBA", (300, 100), (59, 42, 99, 255)).save(tmp / "logo.png")
                q = copy.deepcopy(p)
                q["marca"]["logo"] = str(tmp / "logo.png")
                assert len(Document(gerar_office.gerar_docx(q, tmp / "l.docx")).inline_shapes) == 1
                assert load_workbook(gerar_office.gerar_xlsx(q, tmp / "l.xlsx"))["Passo a passo"]._images
                if "gerar_pdf" in sys.modules:
                    sys.modules["gerar_pdf"].gerar(q, tmp / "l.pdf")
                print("ok  logo no docx, xlsx e pdf")
            except ImportError:
                print("--  logo pulado (falta Pillow)")
            i = gerar_office.gerar_indice(p, tmp / "i.xlsx")
            assert load_workbook(i)["Índice"]["A4"].value == "PRC-MKT-001"
            q = copy.deepcopy(p)
            q["codigo"], q["versao"] = "PRC-MKT-002", "1.0"
            gerar_office.gerar_indice(q, i)          # segundo processo: acrescenta
            p2 = copy.deepcopy(p)
            p2["versao"] = "1.1"
            gerar_office.gerar_indice(p2, i)         # nova versão do primeiro: atualiza
            ws = load_workbook(i)["Índice"]
            assert [ws.cell(r, 1).value for r in (4, 5)] == ["PRC-MKT-001", "PRC-MKT-002"]
            assert ws["E4"].value == "1.1" and ws.max_row == 5
            print("ok  docx / xlsx / índice")
        except ImportError:
            print("--  docx/xlsx pulados (falta python-docx ou openpyxl)")


def _cruza(seg, caixa, folga=.005):
    (x1, y1), (x2, y2) = seg
    cx0, cy0, cx1, cy1 = caixa
    return (min(x1, x2) < cx1 - folga and max(x1, x2) > cx0 + folga
            and min(y1, y2) < cy1 - folga and max(y1, y2) > cy0 + folga)


def testar_rotas():
    """Nenhuma seta passa por dentro de uma caixa que não seja a origem ou o destino dela."""
    import random
    meia = lambda t: (.38, {"decisao": .3, "inicio": .2, "fim": .2}.get(t, .24))  # noqa: E731 (medidas do PDF)
    casos = [json.loads(EXEMPLO.read_text(encoding="utf-8"))]
    sorteio = random.Random(7)
    for _ in range(300):
        n = sorteio.randint(4, 12)
        papeis = ["A", "B", "C", "D"][:sorteio.randint(1, 4)]
        passos = [{"id": "1", "tipo": "inicio", "acao": "x", "responsavel": sorteio.choice(papeis)}]
        for i in range(2, n):
            s = {"id": str(i), "tipo": "tarefa", "acao": "x", "responsavel": sorteio.choice(papeis)}
            if sorteio.random() < .3:
                s.update(tipo="decisao", sim=str(sorteio.randint(i + 1, n)), nao=str(sorteio.randint(2, n)))
            elif sorteio.random() < .2:
                s["proximo"] = str(sorteio.randint(2, n))
            passos.append(s)
        passos.append({"id": str(n), "tipo": "fim", "acao": "x", "responsavel": sorteio.choice(papeis)})
        casos.append({"passos": passos, "papeis": [], "dono": papeis[0]})
    for p in casos:
        _, nos, arestas = proc.layout(p)
        pos = {n["id"]: (n["coluna"], n["linha"], n["tipo"]) for n in nos}
        caixas = {}
        for nid, (c, l, t) in pos.items():
            w, h = meia(t)
            caixas[nid] = (c + .5 - w, l + .5 - h, c + .5 + w, l + .5 + h)
        for k, (de, para, rotulo) in enumerate(arestas):
            pts, _ = proc.rota(pos[de], pos[para], rotulo, k, meia)
            for seg in zip(pts, pts[1:]):
                for nid, caixa in caixas.items():
                    assert nid in (de, para) or not _cruza(seg, caixa), (de, para, rotulo, nid, seg)
    print(f"ok  setas não cruzam caixas ({len(casos)} fluxos)")


if __name__ == "__main__":
    testar_validacao()
    testar_excalidraw()
    testar_rotas()
    testar_entradas_ruins()
    testar_arquivos()
    print("Todos os testes passaram.")
