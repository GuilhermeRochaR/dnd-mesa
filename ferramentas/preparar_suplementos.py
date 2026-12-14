#!/usr/bin/env python3
"""
Gera o texto pesquisável (com "=== PÁGINA N ===") de cada livro extra da mesa: regras/livro-*.pdf -> regras/livro-*.txt.
O livro principal (regras/livro.pdf -> livro.txt) é do preparar_livro.py, que é do motor; este usa o mesmo leitor.

Ponha os PDFs dos suplementos que você tem em regras/ com nomes começando por "livro-"
(ex.: regras/livro-codex.pdf, regras/livro-heroi.pdf). Os nomes que o Narrador conhece estão no CLAUDE.md.

Uso:
  py -3.12 ferramentas/preparar_suplementos.py            # só os que ainda não têm .txt
  py -3.12 ferramentas/preparar_suplementos.py --forcar   # todos de novo
"""
import pathlib
import sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import preparar_livro as leitor  # noqa: E402

REGRAS = AQUI.parent / "regras"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    forcar = "--forcar" in sys.argv
    pdfs = sorted(REGRAS.glob("livro-*.pdf"))
    if not pdfs:
        print("Nenhum suplemento (regras/livro-*.pdf).")
        return
    for pdf in pdfs:
        txt = pdf.with_suffix(".txt")
        if txt.exists() and not forcar:
            continue
        leitor.PDF = pdf
        try:
            partes = leitor.com_pymupdf()
        except ImportError:
            partes = leitor.com_pypdf()
        txt.write_text("\n".join(partes), encoding="utf-8")
        print(f"{txt.name}: {len(partes)} páginas")


if __name__ == "__main__":
    main()
