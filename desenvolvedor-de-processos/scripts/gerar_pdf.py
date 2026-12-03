"""Gera o PDF do processo (POP) com a identidade visual da empresa.

Uso:
    python gerar_pdf.py processo.json [pasta_saida]

Requer: reportlab (já vem no ambiente de código do Claude e do ChatGPT; localmente: pip install reportlab).
O fluxograma vai como anexo, em páginas paisagem de até 10 passos cada.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import processo as proc  # noqa: E402
from secoes import secoes  # noqa: E402

try:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import mm
    from reportlab.platypus import (BaseDocTemplate, Frame, Image, NextPageTemplate, PageBreak,
                                    PageTemplate, Paragraph, Spacer, Table, TableStyle)
    from reportlab.platypus.flowables import Flowable
except ImportError:
    sys.exit("Falta a biblioteca reportlab. Instale com: pip install reportlab")

POR_PAGINA = 10  # passos por página do fluxograma
CINZA = colors.HexColor("#D1D5DB")


class Estilos:
    def __init__(self, m):
        base = getSampleStyleSheet()
        self.m = m
        self.principal = colors.HexColor(m["cor_principal"])
        self.secundaria = colors.HexColor(m["cor_secundaria"])
        self.destaque = colors.HexColor(proc.cor_de_linha(m))
        self.apoio = colors.HexColor(m["cor_apoio"])
        self.sobre_principal = colors.HexColor(proc.texto_sobre(m["cor_principal"]))
        self.corpo = ParagraphStyle("corpo", parent=base["BodyText"], fontName="Helvetica",
                                    fontSize=9.5, leading=13)
        self.celula = ParagraphStyle("celula", parent=self.corpo, fontSize=8.5, leading=11)
        self.cab = ParagraphStyle("cab", parent=self.celula, fontName="Helvetica-Bold",
                                  textColor=self.sobre_principal)
        self.h1 = ParagraphStyle("h1", parent=self.corpo, fontName="Helvetica-Bold", fontSize=13,
                                 leading=17, textColor=self.principal, spaceBefore=10, spaceAfter=5)
        self.titulo = ParagraphStyle("titulo", parent=self.corpo, fontName="Helvetica-Bold",
                                     fontSize=20, leading=24, textColor=self.sobre_principal)
        self.sub = ParagraphStyle("sub", parent=self.corpo, textColor=self.sobre_principal, fontSize=10)
        self.no = ParagraphStyle("no", parent=self.celula, alignment=TA_CENTER, fontSize=7.5,
                                 leading=9)


def _p(texto, estilo):
    texto = proc.sem_emoji(str(texto if texto is not None else ""))
    seguro = texto.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    seguro = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", seguro)  # **negrito** vira <b>
    # destaque da lacuna DEPOIS do negrito, para as tags não se cruzarem
    seguro = seguro.replace(proc.PENDENTE, f'<font color="#B45309"><b>{proc.PENDENTE}</b></font>')
    seguro = seguro.replace("☐", '<font name="ZapfDingbats">o</font>')  # Helvetica não tem ☐
    return Paragraph(seguro.replace("\n", "<br/>"), estilo)


def _tabela(e, cabecalho, linhas, larguras):
    dados = [[_p(c, e.cab) for c in cabecalho]] + [[_p(c, e.celula) for c in li] for li in linhas]
    t = Table(dados, colWidths=larguras, repeatRows=1, splitInRow=1)  # célula enorme quebra de página
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), e.principal),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, e.apoio]),
        ("GRID", (0, 0), (-1, -1), 0.4, CINZA), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


class Fluxo(Flowable):
    """Fluxograma em raias desenhado no PDF, com o mesmo roteamento do Excalidraw."""

    def __init__(self, p, e, largura, altura, ini, fim):
        super().__init__()
        self.p, self.e, self.width = p, e, largura
        self.raias, nos, self.arestas = proc.layout(p)
        self.ncols = fim - ini
        self.nos = [dict(n, coluna=n["coluna"] - ini) for n in nos if ini <= n["coluna"] < fim]
        self.lane_h = min(altura / max(len(self.raias), 1), 45 * mm)
        self.height = self.lane_h * len(self.raias)  # altura real usada
        self.rot_w = 28 * mm
        self.col_w = (largura - self.rot_w) / max(self.ncols, 1)

    def _meia(self, tipo):
        w = .38
        return w, {"decisao": .3, "inicio": .2, "fim": .2}.get(tipo, .24)

    def _xy(self, x, y):
        return self.rot_w + x * self.col_w, self.height - y * self.lane_h

    def draw(self):
        c, e = self.canv, self.e
        for i, nome in enumerate(self.raias):
            y = self.height - (i + 1) * self.lane_h
            c.setFillColor(e.apoio if i % 2 == 0 else colors.white)
            c.setStrokeColor(CINZA)
            c.rect(0, y, self.width, self.lane_h, fill=1, stroke=1)
            c.setFillColor(e.principal)
            c.rect(0, y, self.rot_w, self.lane_h, fill=1, stroke=0)
            par = _p(nome, ParagraphStyle("r", parent=e.no, textColor=e.sobre_principal, fontSize=8))
            _, ph = par.wrap(self.rot_w - 6, self.lane_h)
            par.drawOn(c, 3, y + (self.lane_h - ph) / 2)
        pos = {n["id"]: (n["coluna"], n["linha"], n["tipo"]) for n in self.nos}
        c.setLineWidth(0.9)
        fora = {}
        for k, (de, para, rotulo) in enumerate(self.arestas):
            if de in pos and para in pos:
                self._seta(*proc.rota(pos[de], pos[para], rotulo, k, self._meia), rotulo)
            elif de in pos:
                fora.setdefault((de, "sai"), []).append(f"{rotulo + ': ' if rotulo else ''}passo {para}")
            elif para in pos:
                fora.setdefault((para, "chega"), []).append(f"do passo {de}")
        for n in self.nos:
            self._no(n)
        c.setFont("Helvetica-Oblique", 6.5)
        c.setFillColor(e.destaque)
        for (nid, lado), textos in fora.items():
            col, lin, tipo = pos[nid]
            w, h = self._meia(tipo)
            if lado == "sai":
                x, y = self._xy(col + .5 - w, lin + .5 + h + .1)
                c.drawString(x, y, "continua → " + "; ".join(textos))
            else:
                x, y = self._xy(col + .5 - w, lin + .5 - h - .04)
                c.drawString(x, y, "vem " + ", ".join(textos))

    def _seta(self, pontos, ancora, rotulo):
        c, e = self.canv, self.e
        cor = e.destaque if rotulo == "Não" else colors.HexColor("#374151")
        c.setStrokeColor(cor)
        pts = [self._xy(x, y) for x, y in pontos]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            c.line(x1, y1, x2, y2)
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        c.setFillColor(cor)
        caminho = c.beginPath()
        if abs(x2 - x1) >= abs(y2 - y1):
            d = 1 if x2 > x1 else -1
            caminho.moveTo(x2, y2); caminho.lineTo(x2 - 4 * d, y2 + 2.5); caminho.lineTo(x2 - 4 * d, y2 - 2.5)
        else:
            d = 1 if y2 > y1 else -1
            caminho.moveTo(x2, y2); caminho.lineTo(x2 - 2.5, y2 - 4 * d); caminho.lineTo(x2 + 2.5, y2 - 4 * d)
        caminho.close()
        c.drawPath(caminho, fill=1, stroke=0)
        if rotulo:
            c.setFont("Helvetica-Bold", 7)
            c.drawString(*self._xy(*ancora), rotulo)

    def _no(self, n):
        c, e = self.canv, self.e
        w, h = self._meia(n["tipo"])
        cx, cy = self._xy(n["coluna"] + .5, n["linha"] + .5)
        bw, bh = 2 * w * self.col_w, 2 * h * self.lane_h
        texto = n["texto"] if n["tipo"] in ("inicio", "fim") else f"{n['id']}. {n['texto']}"
        cor_txt = colors.black
        if n["tipo"] in ("inicio", "fim"):
            fundo = e.m["cor_secundaria"] if n["tipo"] == "inicio" else e.m["cor_principal"]
            c.setFillColor(colors.HexColor(fundo))
            c.ellipse(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2, fill=1, stroke=0)
            cor_txt = colors.HexColor(proc.texto_sobre(fundo))
        elif n["tipo"] == "decisao":
            c.setFillColor(colors.white)
            c.setStrokeColor(e.destaque)
            caminho = c.beginPath()
            caminho.moveTo(cx, cy + bh / 2); caminho.lineTo(cx + bw / 2, cy)
            caminho.lineTo(cx, cy - bh / 2); caminho.lineTo(cx - bw / 2, cy); caminho.close()
            c.drawPath(caminho, fill=1, stroke=1)
        else:
            c.setFillColor(colors.white)
            c.setStrokeColor(e.principal)
            c.roundRect(cx - bw / 2, cy - bh / 2, bw, bh, 4, fill=1, stroke=1)
        largura = bw * (0.7 if n["tipo"] == "decisao" else 0.92)
        par = _p(texto, ParagraphStyle("n", parent=e.no, textColor=cor_txt,
                                       fontSize=6.5 if n["tipo"] == "decisao" or len(texto) > 60 else 7.5))
        _, ph = par.wrap(largura, bh * 1.2)
        par.drawOn(c, cx - largura / 2, cy - ph / 2)


def _rodape(p, e):
    def desenhar(c, doc):
        c.saveState()
        w = c._pagesize[0]  # muda entre retrato e paisagem
        c.setStrokeColor(e.principal)
        c.line(15 * mm, 12 * mm, w - 15 * mm, 12 * mm)
        c.setFont("Helvetica", 7.5)
        c.setFillColor(colors.HexColor("#6B7280"))
        c.drawString(15 * mm, 8 * mm, proc.sem_emoji(f"{p['codigo']} · {p['nome']} · v{p['versao']} · "
                                                   f"{p['marca'].get('empresa', '')} · Documento controlado"))
        c.drawRightString(w - 15 * mm, 8 * mm, f"Página {doc.page}")
        c.restoreState()
    return desenhar


def _capa(p, e, largura):
    m = p["marca"]
    esquerda = [_p(p["nome"], e.titulo), Spacer(1, 3),
                _p(f"{p['codigo']} · {p.get('area', '')} · v{p['versao']}", e.sub)]
    direita = ""
    if m.get("logo"):
        img = Image(m["logo"])
        escala = min(38 * mm / img.imageWidth, 22 * mm / img.imageHeight)
        img.drawWidth, img.drawHeight = img.imageWidth * escala, img.imageHeight * escala
        direita = img
    faixa = Table([[esquerda, direita]], colWidths=[largura - 45 * mm, 45 * mm])
    faixa.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), e.principal), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (1, 0), (1, 0), "RIGHT"), ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 14), ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
    ] + ([("BACKGROUND", (1, 0), (1, 0), colors.white),  # logo escuro sumiria na cor principal
          ("BOX", (0, 0), (-1, -1), 0.8, e.principal), ("ALIGN", (1, 0), (1, 0), "CENTER")]
       if direita else [])))
    meta = [["Dono do processo", p.get("dono"), "Aprovado por", p.get("aprovador")],
            ["Vigência desde", proc.data_br(p.get("vigencia")), "Próxima revisão",
             proc.data_br(p.get("proxima_revisao"))],
            ["Status", p.get("status"), "Empresa", m.get("empresa")]]
    tab = Table([[_p(c, e.celula) for c in li] for li in meta],
                colWidths=[largura * 0.2, largura * 0.3, largura * 0.2, largura * 0.3])
    tab.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, CINZA),
                             ("BACKGROUND", (0, 0), (0, -1), e.apoio),
                             ("BACKGROUND", (2, 0), (2, -1), e.apoio)]))
    return [faixa, Spacer(1, 6), tab]


def _corpo(p, e, largura):
    saida = []
    for titulo, blocos in secoes(p):
        saida.append(_p(titulo, e.h1))
        for b in blocos:
            if b[0] == "texto":
                saida.append(_p(b[1], e.corpo))
            elif b[0] == "lista":
                saida += [_p(f"• {x}", e.corpo) for x in b[1]]
            elif b[0] == "tabela":
                _, cab, linhas, pesos = b
                saida.append(_tabela(e, cab, linhas, [largura * w / sum(pesos) for w in pesos]))
            elif b[0] == "fluxo":
                saida.append(_p("Veja o **Anexo — Fluxograma**, nas últimas páginas.", e.corpo))
    return saida


def gerar(p, destino):
    e = Estilos(p["marca"])
    retrato, paisagem, margem = A4, landscape(A4), 15 * mm
    doc = BaseDocTemplate(str(destino), pagesize=retrato, title=proc.sem_emoji(f"{p['codigo']} - {p['nome']}"),
                          author=p["marca"].get("empresa", ""), leftMargin=margem,
                          rightMargin=margem, topMargin=margem, bottomMargin=18 * mm)
    fr = Frame(margem, 18 * mm, retrato[0] - 2 * margem, retrato[1] - margem - 18 * mm, id="r")
    fp = Frame(margem, 18 * mm, paisagem[0] - 2 * margem, paisagem[1] - margem - 18 * mm, id="p")
    rod = _rodape(p, e)
    doc.addPageTemplates([PageTemplate("retrato", [fr], onPage=rod, pagesize=retrato),
                          PageTemplate("paisagem", [fp], onPage=rod, pagesize=paisagem)])
    historia = _capa(p, e, fr._width) + _corpo(p, e, fr._width) + [NextPageTemplate("paisagem")]
    total = len(p["passos"])
    partes = list(range(0, total, POR_PAGINA))
    for k, ini in enumerate(partes, 1):
        parte = f" (parte {k} de {len(partes)})" if len(partes) > 1 else ""
        historia += [PageBreak(), _p(f"Anexo — Fluxograma{parte} · {p['codigo']} · {p['nome']}", e.h1),
                     Spacer(1, 4), Fluxo(p, e, fp._width, fp._height - 30 * mm, ini,
                                         min(ini + POR_PAGINA, total))]
    doc.build(historia)
    return destino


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
    print(gerar(p, saida / proc.nome_arquivo(p, "pdf")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
