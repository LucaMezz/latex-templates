#!/usr/bin/env python3
"""Generate an HTML index of compiled PDF templates for GitHub Pages."""
from pathlib import Path


def build_sections():
    pdfs = sorted(Path("gh-pages").rglob("*.pdf"))

    categories: dict[str, list[tuple[str, str]]] = {}
    for pdf in pdfs:
        parts = list(pdf.relative_to("gh-pages").parts)
        if len(parts) < 2:
            continue
        category = parts[0].replace("-", " ").title()
        name = " ".join(p.replace("-", " ").title() for p in parts[1:-1])
        href = str(pdf.relative_to("gh-pages"))
        categories.setdefault(category, []).append((name, href))

    html_parts = []
    for cat, items in sorted(categories.items()):
        links = "\n".join(
            f'      <li><a href="{href}">{name}</a></li>' for name, href in items
        )
        html_parts.append(f"    <h2>{cat}</h2>\n    <ul>\n{links}\n    </ul>")
    return "\n".join(html_parts)


print(
    f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>LaTeX Templates</title>
  <style>
    body {{
      font-family: system-ui, -apple-system, sans-serif;
      max-width: 820px;
      margin: 3rem auto;
      padding: 0 1.5rem;
      color: #1a1a1a;
      line-height: 1.6;
    }}
    h1 {{ border-bottom: 3px solid #2E4057; padding-bottom: 0.5rem; margin-bottom: 0.25rem; }}
    h2 {{ color: #2E4057; margin-top: 2rem; margin-bottom: 0.5rem; }}
    ul {{ margin: 0; padding-left: 1.5rem; }}
    li {{ margin: 0.35rem 0; }}
    a {{ color: #0066cc; text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    .subtitle {{ color: #555; margin-top: 0; }}
    footer {{
      margin-top: 3rem;
      font-size: 0.85rem;
      color: #666;
      border-top: 1px solid #ddd;
      padding-top: 1rem;
    }}
  </style>
</head>
<body>
  <h1>LaTeX Templates</h1>
  <p class="subtitle">
    Open-source LaTeX templates for academic, professional, and technical writing.
    View the source on <a href="https://github.com/lucamezzavilla/latex-templates">GitHub</a>.
  </p>
{build_sections()}
  <footer>
    Built automatically by GitHub Actions on every push to <code>main</code>.
    Click any link to open the PDF preview in your browser.
  </footer>
</body>
</html>"""
)
