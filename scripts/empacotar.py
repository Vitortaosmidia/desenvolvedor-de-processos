"""Monta os pacotes de entrega que vão para a página de Releases.

Uso:
    python scripts/empacotar.py

Gera em dist/:
- desenvolvedor-de-processos.zip  -> a skill, pronta para enviar no Claude.ai;
- desenvolvedor-de-processos-completo.zip -> pacote completo (Claude, ChatGPT, Claude Code/Codex e guia).

Requer reportlab (para o guia em PDF).
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / "desenvolvedor-de-processos"
DIST = RAIZ / "dist"
PACOTE = DIST / "Desenvolvedor-de-Processos"
IGNORAR = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")


def zipar(origem, destino, prefixo, extras=()):
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(origem.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts and f.name != ".DS_Store":
                z.write(f, Path(prefixo) / f.relative_to(origem))
        for f in extras:
            z.write(f, Path(prefixo) / f.name)


def leia_me_pdf(md, destino):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import mm
    from reportlab.platypus import Paragraph, Preformatted, SimpleDocTemplate, Spacer
    base = getSampleStyleSheet()
    cor = colors.HexColor("#1F2937")
    st = {
        "h1": ParagraphStyle("h1", parent=base["Title"], fontSize=18, textColor=cor, alignment=0),
        "h2": ParagraphStyle("h2", parent=base["Heading2"], textColor=colors.HexColor("#2563EB")),
        "h3": ParagraphStyle("h3", parent=base["Heading3"], textColor=cor),
        "p": ParagraphStyle("p", parent=base["BodyText"], fontSize=10, leading=14),
        "li": ParagraphStyle("li", parent=base["BodyText"], fontSize=10, leading=14, leftIndent=12),
        "q": ParagraphStyle("q", parent=base["BodyText"], fontSize=10, leading=14, leftIndent=12,
                            textColor=colors.HexColor("#374151"), fontName="Helvetica-Oblique"),
    }

    def inline(t):
        t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
        return re.sub(r"`(.+?)`", r'<font name="Courier">\1</font>', t)

    hist, bloco, em_codigo = [], [], False
    for linha in md.read_text(encoding="utf-8").splitlines():
        if linha.startswith("```"):
            if em_codigo:
                hist.append(Preformatted("\n".join(bloco), ParagraphStyle(
                    "c", fontName="Courier", fontSize=8.5, leading=11, leftIndent=8)))
                bloco = []
            em_codigo = not em_codigo
            continue
        if em_codigo:
            bloco.append(linha)
        elif linha.startswith("# "):
            hist.append(Paragraph(inline(linha[2:]), st["h1"]))
        elif linha.startswith("## "):
            hist.append(Paragraph(inline(linha[3:]), st["h2"]))
        elif linha.startswith("### "):
            hist.append(Paragraph(inline(linha[4:]), st["h3"]))
        elif linha.startswith("> "):
            hist.append(Paragraph(inline(linha[2:]), st["q"]))
        elif re.match(r"^(\d+\.|-) ", linha.strip()):
            marca = re.match(r"^(\d+\.|-) ", linha.strip()).group(1)
            texto = linha.strip()[len(marca) + 1:]
            hist.append(Paragraph(f"{'•' if marca == '-' else marca} {inline(texto)}", st["li"]))
        elif linha.startswith("  ") and hist and linha.strip():
            hist.append(Paragraph(inline(linha.strip()), st["li"]))
        elif linha.strip() == "---":
            hist.append(Spacer(1, 6))
        elif linha.strip():
            hist.append(Paragraph(inline(linha), st["p"]))
        else:
            hist.append(Spacer(1, 4))
    SimpleDocTemplate(str(destino), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                      topMargin=16 * mm, bottomMargin=16 * mm,
                      title="Desenvolvedor de Processos — Como instalar").build(hist)


def main():
    if PACOTE.exists():
        shutil.rmtree(PACOTE)
    (PACOTE / "1-Claude").mkdir(parents=True)
    zipar(SKILL, PACOTE / "1-Claude" / "desenvolvedor-de-processos.zip", "desenvolvedor-de-processos",
          [RAIZ / "LICENSE"])

    gpt = PACOTE / "2-ChatGPT"
    conhecimento = gpt / "conhecimento"
    conhecimento.mkdir(parents=True)
    shutil.copy(RAIZ / "chatgpt" / "instrucoes-gpt.md", gpt / "instrucoes-gpt.txt")
    shutil.copy(SKILL / "SKILL.md", conhecimento / "SKILL.md")
    for f in sorted((SKILL / "references").glob("*.md")):
        shutil.copy(f, conhecimento / f.name)
    for f in sorted((SKILL / "scripts").glob("*.py")):
        if f.name != "testar.py":
            shutil.copy(f, conhecimento / f.name)
    shutil.copy(SKILL / "assets" / "exemplo-processo.json", conhecimento / "exemplo-processo.json")

    shutil.copytree(SKILL, PACOTE / "3-Claude-Code-e-Codex" / "desenvolvedor-de-processos", ignore=IGNORAR)
    shutil.copy(RAIZ / "LICENSE", PACOTE / "3-Claude-Code-e-Codex" / "desenvolvedor-de-processos" / "LICENSE")
    shutil.copy(RAIZ / "LICENSE", PACOTE / "LICENSE")
    shutil.copy(RAIZ / "docs" / "01-instalacao.md", PACOTE / "LEIA-ME - Como instalar.md")
    leia_me_pdf(RAIZ / "docs" / "01-instalacao.md", PACOTE / "LEIA-ME - Como instalar.pdf")

    shutil.copy(PACOTE / "1-Claude" / "desenvolvedor-de-processos.zip", DIST / "desenvolvedor-de-processos.zip")
    final = DIST / "desenvolvedor-de-processos-completo.zip"  # nome não pode diferir só na caixa
    zipar(PACOTE, final, "Desenvolvedor-de-Processos")
    n = len(list(conhecimento.iterdir()))
    for z, membro in ((final, "Desenvolvedor-de-Processos/LICENSE"),
                      (DIST / "desenvolvedor-de-processos.zip", "desenvolvedor-de-processos/SKILL.md")):
        assert membro in zipfile.ZipFile(z).namelist(), f"{z.name} sem {membro}"
    print(f"{final} ({final.stat().st_size // 1024} KB) · arquivos de conhecimento do ChatGPT: {n}")
    return 0 if n <= 20 else 1


if __name__ == "__main__":
    sys.exit(main())
