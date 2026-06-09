# LaTeX Templates

A curated collection of LaTeX templates for academic, professional, and technical
writing — built for a computer science and pure mathematics background.

**Preview compiled PDFs →** see the GitHub Pages link in the repo description (set
up after the first successful CI run).

---

## Templates

### Professional

| Template | Description |
|---|---|
| [`resume/`](templates/professional/resume/) | Clean single-page résumé with icon contact details |
| [`cover-letter/`](templates/professional/cover-letter/) | Formal cover letter with annotated guidance |

### Academic

| Template | Description |
|---|---|
| [`notes/`](templates/academic/notes/) | Lecture/study notes with colour-coded theorem, definition, and example boxes |
| [`homework/`](templates/academic/homework/) | Problem set with ruled problem blocks and solution environments |
| [`cheatsheet/`](templates/academic/cheatsheet/) | Dense four-column reference card (algorithms & complexity example) |
| [`research-paper/`](templates/academic/research-paper/) | Academic paper with `biblatex` bibliography and `cleveref` cross-references |

### Technical

| Template | Description |
|---|---|
| [`algorithm-doc/`](templates/technical/algorithm-doc/) | Full algorithm writeup: pseudocode, correctness proof, complexity analysis (Merge Sort example) |
| [`technical-report/`](templates/technical/technical-report/) | Multi-chapter report with tables, algorithms, and IEEE-style bibliography |

### Presentations

| Template | Description |
|---|---|
| [`beamer/`](templates/presentations/beamer/) | 16:9 Beamer slides with two-column layout and algorithm block |

---

## Building Locally

### Prerequisites

Install TeX Live with the required packages. On **Ubuntu / Debian**:

```bash
sudo apt-get install \
  texlive-latex-base texlive-latex-recommended texlive-latex-extra \
  texlive-fonts-recommended texlive-fonts-extra \
  texlive-science texlive-bibtex-extra \
  biber latexmk make
```

On **macOS** (with [MacTeX](https://www.tug.org/mactex/)):

```bash
brew install --cask mactex
brew install make
```

On **Arch Linux**:

```bash
sudo pacman -S texlive biber make
```

### Commands

```bash
# Build all templates
make all

# Build a single template
make templates/professional/resume/resume.pdf

# Remove all build artifacts (including PDFs)
make clean
```

PDFs are excluded from version control (`.gitignore`).  The CI builds them
on every push to `main` and publishes them to GitHub Pages.

---

## CI / GitHub Pages Preview

The [GitHub Actions workflow](.github/workflows/build.yml) runs on every push
to `main`:

1. Installs TeX Live.
2. Runs `make all` to compile every template.
3. Collects the PDFs and generates an HTML index page.
4. Deploys to the `gh-pages` branch via
   [`peaceiris/actions-gh-pages`](https://github.com/peaceiris/actions-gh-pages).

---

## Repository Structure

```
latex-templates/
├── Makefile                        # Root build entry point
├── .github/
│   ├── workflows/build.yml         # CI: build + deploy to GitHub Pages
│   └── scripts/generate_index.py  # Generates the Pages index.html
└── templates/
    ├── professional/
    │   ├── resume/
    │   └── cover-letter/
    ├── academic/
    │   ├── notes/
    │   ├── homework/
    │   ├── cheatsheet/
    │   └── research-paper/
    ├── technical/
    │   ├── algorithm-doc/
    │   └── technical-report/
    └── presentations/
        └── beamer/
```

---

## License

[MIT](LICENSE) — free to use, modify, and distribute.
