# CodingNotes

CodingNotes is a Sphinx and Jupyter Book documentation site containing practical notes on command-line tools, HPC, Python, molecular simulation, and scientific software.

Published site: <https://van-richard.github.io/CodingNotes/>

## Local Setup

Clone the repository:

```bash
git clone https://github.com/van-richard/CodingNotes.git
cd CodingNotes
```

### Conda

```bash
conda create --name webdev python pip
conda activate webdev
python -m pip install --upgrade pip
```

### venv

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

## Install Requirements

```bash
python -m pip install -r requirements.txt
```

To deploy with `build.sh`, also install `ghp-import`:

```bash
python -m pip install ghp-import
```

## Build

Build the HTML documentation locally and open `_build/html/index.html` to preview it.

```bash
bash sync-amberassist.sh
sphinx-build . _build/html
```

### AmberAssist examples

The first command clones [AmberAssist](https://github.com/van-richard/amberassist) into the ignored `_external/amberassist` directory or fast-forwards a clean `main` checkout. Both the Pages workflow and `build.sh` run this step before building. It never updates a separate working copy outside CodingNotes.

For an offline rebuild, run just `sphinx-build . _build/html` with the checkout in place. Sphinx embeds the local scripts using `literalinclude`. Without a checkout it still builds the lessons and source links.

The Analysis pages also check the public script text on `main` when opened. An updated script appears as plain text, with no need to republish the site. A failed request leaves the saved copy visible. These updates apply only to the selected templates. The surrounding lessons and worked examples are authored here.

To include another example, use the path relative to the AmberAssist repository root.

````md
```{amberassist} ambertools/pytraj/rmsd.py
:language: python
:linenos:
```
````

## Deploy

The live site is published from the root of `gh-pages`. After reviewing the changes and pushing the source to `main`, run these commands from the repository root with `main` checked out.

```bash
conda activate webdev
bash build.sh
```

**This publishes to GitHub.** Use the [local build](#build) for a preview. The script refreshes AmberAssist, builds the current working tree in a temporary directory, and stops on Sphinx warnings. It keeps the preview and build caches separate. The Pages commit records the source and AmberAssist revisions.

Keep `gh-pages` out of checked-out worktrees. If GitHub has a new Pages revision, run `git fetch origin` and review the change before publishing again. If you have unpublished local Pages commits, compare them with `git log --oneline --left-right gh-pages...origin/gh-pages` before reconciling them. The script uses a normal push.

After publishing, check the [live homepage](https://van-richard.github.io/CodingNotes/) and the Python notebook links. Colab reads the notebooks from `gh-pages/_static/python/`. The separate workflow in `.github/workflows/pages.yml` can also attempt a deployment when `main` changes.

## Repository Layout

- `index.md`: site landing page
- `notebooks/`: authored Markdown pages and Jupyter notebooks
- `static/` and `_static/`: images, videos, scripts, styles, and other static resources
- `assets/`: custom CSS, JavaScript, and HTML theme templates
- `_toc.yml`: external table-of-contents configuration
- `conf.py`: Sphinx configuration
- `requirements.txt`: Python documentation dependencies
- `build.sh`: clean release build and GitHub Pages deployment
- `.github/workflows/pages.yml`: automated documentation build and Pages deployment
- `_build/`: generated documentation output
- `jupyter_execute/`: generated notebook execution artifacts

## Maintenance Notes

- Keep authored content and source assets tracked in Git.
- Do not commit `_build/`, `jupyter_execute/`, doctrees, notebook checkpoints, or local virtual environments.
- Update `_toc.yml` when adding, moving, or removing documentation pages.
- Run a clean local build before deployment and review all Sphinx warnings.
- Check the AmberAssist source links and saved copies after moving or renaming a template.
