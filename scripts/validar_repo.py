"""Confere os contratos do repositório que os testes da skill não cobrem.

Uso:
    python scripts/validar_repo.py

- nenhum arquivo .md ou .py passa de 350 linhas;
- as instruções do ChatGPT cabem no limite de 8.000 caracteres;
- os arquivos de conhecimento do ChatGPT não passam de 20;
- todo link local em arquivos .md aponta para um arquivo que existe;
- o SKILL.md tem name e description no cabeçalho.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / "desenvolvedor-de-processos"
LIMITE_LINHAS = 350
LIMITE_GPT = 8000
LIMITE_CONHECIMENTO = 20
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)|(?:src|href)=\"([^\"#]+)\"")


def arquivos(*sufixos):
    for f in sorted(RAIZ.rglob("*")):
        if f.is_file() and f.suffix in sufixos and not {".git", "dist", ".venv"} & set(f.parts):
            yield f


def conhecimento_do_chatgpt():
    """Mesma lista que scripts/empacotar.py manda para a pasta conhecimento/."""
    lista = [SKILL / "SKILL.md", SKILL / "assets" / "exemplo-processo.json"]
    lista += sorted((SKILL / "references").glob("*.md"))
    lista += [f for f in sorted((SKILL / "scripts").glob("*.py")) if f.name != "testar.py"]
    return lista


def main():
    erros = []
    for f in arquivos(".md", ".py"):
        n = len(f.read_text(encoding="utf-8").splitlines())
        if n > LIMITE_LINHAS:
            erros.append(f"{f.relative_to(RAIZ)}: {n} linhas (máximo {LIMITE_LINHAS})")

    gpt = len((RAIZ / "chatgpt" / "instrucoes-gpt.md").read_text(encoding="utf-8"))
    if gpt > LIMITE_GPT:
        erros.append(f"chatgpt/instrucoes-gpt.md: {gpt} caracteres (máximo {LIMITE_GPT})")

    n_conh = len(conhecimento_do_chatgpt())
    if n_conh > LIMITE_CONHECIMENTO:
        erros.append(f"conhecimento do ChatGPT: {n_conh} arquivos (máximo {LIMITE_CONHECIMENTO})")

    for f in arquivos(".md"):
        for m in LINK.finditer(f.read_text(encoding="utf-8")):
            alvo = m.group(1) or m.group(2)
            if re.match(r"^[a-z]+:", alvo):  # http:, https:, mailto:
                continue
            if not (f.parent / alvo).exists():
                erros.append(f"{f.relative_to(RAIZ)}: link quebrado -> {alvo}")

    topo = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---")[1]
    for campo in ("name:", "description:"):
        if campo not in topo:
            erros.append(f"SKILL.md sem '{campo}' no cabeçalho")

    for e in erros:
        print("ERRO:", e)
    print(f"{'OK' if not erros else 'FALHOU'}: instruções do GPT {gpt}/{LIMITE_GPT} caracteres, "
          f"{n_conh}/{LIMITE_CONHECIMENTO} arquivos de conhecimento")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
