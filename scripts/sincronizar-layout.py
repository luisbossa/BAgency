"""
Copia el header y el footer de index.html a todas las demás páginas .html.

Uso (desde la raíz del proyecto):
    python scripts/sincronizar-layout.py

Edita la navegación o el pie solo en index.html, entre los comentarios
<!-- layout:header ... --> / <!-- /layout:header --> y
<!-- layout:footer ... --> / <!-- /layout:footer -->, y ejecuta este script.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCKS = ("header", "footer")


def extract(html, name):
    pattern = rf"<!-- layout:{name}\b.*?<!-- /layout:{name} -->"
    match = re.search(pattern, html, flags=re.S)
    if not match:
        raise SystemExit(f"No se encontró el bloque '{name}' en index.html")
    return pattern, match.group(0)


def main():
    source = (ROOT / "index.html").read_text(encoding="utf-8")
    blocks = {name: extract(source, name) for name in BLOCKS}

    for page in sorted(ROOT.glob("*.html")):
        if page.name == "index.html":
            continue

        html = page.read_text(encoding="utf-8")
        updated = html

        for pattern, block in blocks.values():
            updated = re.sub(pattern, lambda _: block, updated, count=1, flags=re.S)

        if updated != html:
            page.write_text(updated, encoding="utf-8", newline="\n")
            print(f"actualizado  {page.name}")
        else:
            print(f"sin cambios  {page.name}")


if __name__ == "__main__":
    main()
