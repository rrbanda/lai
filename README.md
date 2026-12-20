# lai

Short tutorials on how modern AI systems work. One idea, one example, and the place it breaks.

The site uses [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

## Preview

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Open http://127.0.0.1:8000/lai/

`mkdocs build --strict && python scripts/check.py` writes `site/` and checks links and banned phrases.
