"""Gera .docx (vira Google Docs) e .xlsx (vira Google Sheets) a partir do processo.json.

Use quando o conector do Google Docs/Sheets não conseguir criar o arquivo nativo: suba o arquivo
gerado no Drive com conversão para o formato Google.

Uso:
    python gerar_office.py docx    processo.json [pasta_saida]
    python gerar_office.py xlsx    processo.json [pasta_saida]
    python gerar_office.py indice  processo.json [pasta_saida]   # planilha "00 - Índice de processos"

Requer: python-docx e openpyxl (já vêm no ambiente de código do Claude e do ChatGPT).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import processo as proc  # noqa: E402
from secoes import secoes  # noqa: E402

INDICE_CAB = ["Código", "Processo", "Área", "Dono", "Versão", "Vigência", "Próxima revisão",
              "Status", "Link Doc", "Link Planilha", "Link Fluxograma", "Link PDF"]


# ---------------------------------------------------------------- Word (.docx)

def _sombra(celula, hexcor):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcor.lstrip("#"))
    celula._tc.get_or_add_tcPr().append(shd)


def _texto_rico(par, texto, cor=None, tamanho=None, negrito=False):
    from docx.shared import Pt, RGBColor
    partes = re.split(r"(\*\*.+?\*\*)", str(texto or ""))
    for parte in partes:
        if not parte:
            continue
        forte = parte.startswith("**") and parte.endswith("**")
        run = par.add_run(parte[2:-2] if forte else parte)
        run.bold = negrito or forte
        if proc.PENDENTE in parte:
            run.font.color.rgb = RGBColor.from_string("B45309")
            run.bold = True
        elif cor:
            run.font.color.rgb = RGBColor.from_string(cor.lstrip("#"))
        if tamanho:
            run.font.size = Pt(tamanho)


def _tabela_docx(doc, m, cab, linhas, pesos):
    from docx.shared import Cm
    t = doc.add_table(rows=1, cols=len(cab))
    t.style = "Table Grid"
    total, largura = sum(pesos), 17.0
    for i, titulo in enumerate(cab):
        c = t.rows[0].cells[i]
        _sombra(c, m["cor_principal"])
        _texto_rico(c.paragraphs[0], titulo, proc.texto_sobre(m["cor_principal"]), 9, True)
    for n, linha in enumerate(linhas):
        cells = t.add_row().cells
        for i, valor in enumerate(linha):
            if n % 2 == 1:
                _sombra(cells[i], m["cor_apoio"])
            _texto_rico(cells[i].paragraphs[0], valor, tamanho=9)
    for linha in t.rows:
        for i, c in enumerate(linha.cells):
            c.width = Cm(largura * pesos[i] / total)
    doc.add_paragraph()


def gerar_docx(p, destino):
    from docx import Document
    from docx.shared import Cm, Pt
    m = p["marca"]
    doc = Document()
    estilo = doc.styles["Normal"]
    estilo.font.name = m.get("fonte_google") or "Arial"
    estilo.font.size = Pt(10)
    for s in doc.sections:
        s.left_margin = s.right_margin = Cm(2)
        s.top_margin = s.bottom_margin = Cm(1.8)
        rod = s.footer.paragraphs[0]
        _texto_rico(rod, f"{p['codigo']} · {p['nome']} · v{p['versao']} · {m.get('empresa', '')} · "
                         "Documento controlado", "#6B7280", 8)

    faixa = doc.add_table(rows=1, cols=2)
    esq, dir_ = faixa.rows[0].cells
    for c in (esq,) if m.get("logo") else (esq, dir_):
        _sombra(c, m["cor_principal"])  # logo fica no branco: logo escuro sumiria na cor principal
    sobre = proc.texto_sobre(m["cor_principal"])
    _texto_rico(esq.paragraphs[0], p["nome"], sobre, 18, True)
    _texto_rico(esq.add_paragraph(), f"{p['codigo']} · {p.get('area', '')} · v{p['versao']}", sobre, 10)
    if m.get("logo"):
        dir_.paragraphs[0].add_run().add_picture(m["logo"], height=Cm(1.8))
    esq.width, dir_.width = Cm(13), Cm(4)
    doc.add_paragraph()

    meta = [["Dono do processo", p.get("dono", ""), "Aprovado por", p.get("aprovador", "")],
            ["Vigência desde", proc.data_br(p.get("vigencia")), "Próxima revisão",
             proc.data_br(p.get("proxima_revisao"))],
            ["Status", p.get("status", ""), "Empresa", m.get("empresa", "")]]
    t = doc.add_table(rows=0, cols=4)
    t.style = "Table Grid"
    for linha in meta:
        cells = t.add_row().cells
        for i, v in enumerate(linha):
            if i in (0, 2):
                _sombra(cells[i], m["cor_apoio"])
            _texto_rico(cells[i].paragraphs[0], v, tamanho=9, negrito=i in (0, 2))

    for titulo, blocos in secoes(p):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(12)
        _texto_rico(h, titulo, m["cor_principal"], 13, True)
        for b in blocos:
            if b[0] == "texto":
                _texto_rico(doc.add_paragraph(), b[1])
            elif b[0] == "lista":
                for item in b[1]:
                    _texto_rico(doc.add_paragraph(style="List Bullet"), item)
            elif b[0] == "tabela":
                _tabela_docx(doc, m, *b[1:])
            elif b[0] == "fluxo":
                _texto_rico(doc.add_paragraph(), "Veja o fluxograma no arquivo do Excalidraw ou no "
                                                 f"anexo do PDF deste processo ({p['codigo']}).")
    doc.save(destino)
    return destino


# ---------------------------------------------------------------- Excel (.xlsx)

def _celula(ws, linha, coluna, valor):
    cel = ws.cell(linha, coluna, valor)
    if isinstance(valor, str) and valor[:1] in ("=", "+", "-", "@"):
        cel.data_type = "s"  # texto começando com "=" não pode virar fórmula
    return cel


def _aba(wb, nome, cab, linhas, larguras, m, titulo=None, logo=""):
    from openpyxl.styles import Alignment, Font, PatternFill
    ws = wb.create_sheet(nome)
    fonte = m.get("fonte_google") or "Arial"
    linha0 = 1
    if titulo:
        _celula(ws, 1, 1, titulo).font = Font(name=fonte, bold=True, size=13,
                                               color=m["cor_principal"].lstrip("#"))
        linha0 = 3
    cab_fill = PatternFill("solid", fgColor=m["cor_principal"].lstrip("#"))
    zebra = PatternFill("solid", fgColor=m["cor_apoio"].lstrip("#"))
    for i, c in enumerate(cab, 1):
        cel = _celula(ws, linha0, i, c)
        cel.font = Font(name=fonte, bold=True, color=proc.texto_sobre(m["cor_principal"]).lstrip("#"))
        cel.fill = cab_fill
        cel.alignment = Alignment(vertical="center", wrap_text=True)
    for n, linha in enumerate(linhas, 1):
        for i, v in enumerate(linha, 1):
            cel = _celula(ws, linha0 + n, i, v)
            cel.font = Font(name=fonte)
            cel.alignment = Alignment(vertical="top", wrap_text=True)
            if n % 2 == 0:
                cel.fill = zebra
    for i, w in enumerate(larguras, 1):
        ws.column_dimensions[chr(64 + i)].width = w
    ws.freeze_panes = ws.cell(linha0 + 1, 1)
    if titulo and logo:
        from openpyxl.drawing.image import Image
        img = Image(logo)
        escala = min(40 / img.height, 160 / img.width)
        img.width, img.height = img.width * escala, img.height * escala
        ws.row_dimensions[1].height = 34
        ws.add_image(img, f"{chr(64 + len(cab))}1")
    return ws, linha0


def _logo_xlsx(m):
    """O logo na planilha precisa do Pillow; sem ele, a planilha sai sem logo e avisa uma vez."""
    if not m.get("logo"):
        return ""
    try:
        import PIL  # noqa: F401
    except ImportError:
        print("AVISO: a planilha saiu sem logo (falta a biblioteca Pillow: pip install pillow)")
        return ""
    return m["logo"]


def _sim_nao(ws, intervalo):
    from openpyxl.worksheet.datavalidation import DataValidation
    dv = DataValidation(type="list", formula1='"Sim,Não"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(intervalo)


def gerar_xlsx(p, destino):
    from openpyxl import Workbook
    m = p["marca"]
    wb = Workbook()
    wb.remove(wb.active)
    titulo = f"{p['codigo']} · {p['nome']} · v{p['versao']}"
    lg = _logo_xlsx(m)

    def aba(*args):
        return _aba(*args, logo=lg)

    passos = [x for x in p["passos"] if x["tipo"] in ("tarefa", "decisao")]
    aba(wb, "Passo a passo", ["Nº", "Passo", "Responsável", "Ferramenta / onde", "Prazo",
                               "Resultado", "Como fazer"],
         [[x["id"], x["acao"] + (f" (Sim → {x['sim']} · Não → {x['nao']})" if x["tipo"] == "decisao"
                                 else ""), x.get("responsavel"), x.get("ferramenta"), x.get("prazo"),
           x.get("resultado"), x.get("como")] for x in passos],
         [6, 40, 18, 24, 16, 34, 44], m, titulo)
    ws, l0 = aba(wb, "Checklist", ["Etapa", "Item de conferência", "Conferido?", "Observação"],
                  [[x.get("etapa"), x.get("item"), "", ""] for x in p["checklist"]],
                  [18, 56, 14, 40], m, titulo)
    _sim_nao(ws, f"C{l0 + 1}:C{l0 + max(len(p['checklist']), 1)}")
    ws, l0 = aba(wb, "RACI", ["Passo", "R · Executa", "A · Aprova", "C · Consultado", "I · Informado"],
                  [[r["passo"], r["R"], r["A"], r["C"], r["I"]] for r in proc.raci(p)],
                  [46, 18, 18, 22, 22], m, titulo)
    ws.cell(l0 + len(proc.raci(p)) + 2, 1,
            "R executa · A responde pelo resultado (um só) · C opina antes · I é avisado depois.")
    ws, l0 = aba(wb, "SLA e indicadores", ["Trecho", "Prazo", "A partir de", "Até", "Se estourar, avisar"],
                  [[x.get(k) for k in ("trecho", "prazo", "de", "ate", "escalonamento")] for x in p["sla"]],
                  [30, 26, 26, 26, 30], m, f"SLA — {p.get('sla_base', '')}")
    base = l0 + len(p["sla"]) + 3
    from openpyxl.styles import Font, PatternFill
    for i, c in enumerate(["Indicador", "Como calcular", "Meta", "Frequência", "Responsável"], 1):
        cel = _celula(ws, base, i, c)
        cel.font = Font(bold=True, color=proc.texto_sobre(m["cor_principal"]).lstrip("#"))
        cel.fill = PatternFill("solid", fgColor=m["cor_principal"].lstrip("#"))
    for n, x in enumerate(p["indicadores"], 1):
        for i, k in enumerate(("nome", "calculo", "meta", "frequencia", "responsavel"), 1):
            _celula(ws, base + n, i, x.get(k))
    ws, l0 = aba(wb, "Registro de execuções", ["Data de início", "Data de entrega", "Responsável",
                                                "No prazo?", "Checklist completo?", "Observações"],
                  [], [16, 16, 20, 12, 18, 50], m, f"Registro de execuções — {p['codigo']}")
    _sim_nao(ws, f"D{l0 + 1}:E{l0 + 500}")
    aba(wb, "Histórico e pendências", ["Versão", "Data", "Autor", "O que mudou"],
         [[x.get("versao"), proc.data_br(x.get("data")), x.get("autor"), x.get("mudanca")]
          for x in p["historico"]] + [[], ["Pendências", "Quem responde", "Prazo"]] +
         [[x.get("item"), x.get("quem"), x.get("prazo")] for x in p["pendencias"]],
         [40, 20, 24, 50], m, titulo)
    wb.save(destino)
    return destino


def gerar_indice(p, destino):
    """Cria o índice ou, se ele já existir, atualiza a linha do processo (pelo código) ou acrescenta."""
    from openpyxl import Workbook, load_workbook
    linha = [p["codigo"], p["nome"], p.get("area"), p.get("dono"), p["versao"],
             proc.data_br(p.get("vigencia")), proc.data_br(p.get("proxima_revisao")), p.get("status")]
    if Path(destino).exists():
        wb = load_workbook(destino)
        ws = wb["Índice"]
        alvo = next((r for r in range(4, ws.max_row + 1) if ws.cell(r, 1).value == p["codigo"]),
                    ws.max_row + 1)
        for i, v in enumerate(linha, 1):  # links (colunas 9+) ficam como estão
            _celula(ws, alvo, i, v)
    else:
        wb = Workbook()
        wb.remove(wb.active)
        _aba(wb, "Índice", INDICE_CAB, [linha + ["", "", "", ""]],
             [14, 40, 16, 18, 8, 12, 14, 14, 30, 30, 30, 30], p["marca"],
             f"Índice de processos — {p['marca'].get('empresa', '')}")
    wb.save(destino)
    return destino


def main(argv):
    if len(argv) < 3 or argv[1] not in ("docx", "xlsx", "indice"):
        print(__doc__)
        return 2
    p = proc.carregar(argv[2])
    erros, avisos = proc.validar(p)
    for a in avisos:
        print(f"AVISO: {a}")
    if erros:
        print("Corrija o processo.json antes:\n- " + "\n- ".join(erros))
        return 1
    saida = Path(argv[3] if len(argv) > 3 else ".")
    saida.mkdir(parents=True, exist_ok=True)
    try:
        if argv[1] == "docx":
            print(gerar_docx(p, saida / proc.nome_arquivo(p, "docx")))
        elif argv[1] == "xlsx":
            print(gerar_xlsx(p, saida / proc.nome_arquivo(p, "xlsx")))
        else:
            print(gerar_indice(p, saida / "00 - Índice de processos.xlsx"))
    except ImportError as e:
        print(f"Falta biblioteca: {e.name}. Instale com: pip install python-docx openpyxl")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
