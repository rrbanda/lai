"""Fail the build on banned phrases or broken links in the published site."""

import posixpath
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
DOCS = ROOT / "docs"
PREFIX = "/lai/"

BANNED = [
    re.compile(r"altoguarda", re.I),
    re.compile(r"alt-agi", re.I),
    re.compile(r"alto[\s-]?guarda", re.I),
    re.compile(r"github\.com/rrbanda/teachai", re.I),
    re.compile(r"github\.com/users/rrbanda/projects", re.I),
    re.compile(r"\bissues/\d+\b", re.I),
    re.compile(r"\bissue\s+#\d+\b", re.I),
]


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style"}:
            self.skip += 1
        attrs = dict(attrs)
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])

    def handle_endtag(self, tag):
        if tag in {"script", "style"} and self.skip:
            self.skip -= 1


def text_files():
    files = list(DOCS.rglob("*.md"))
    if SITE.exists():
        files.extend(SITE.rglob("*.html"))
    return files


def denylist():
    failures = []
    for path in text_files():
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix == ".html":
            text = re.sub(r"<script[\s\S]*?</script>", " ", text, flags=re.I)
            text = re.sub(r"<style[\s\S]*?</style>", " ", text, flags=re.I)
        for pattern in BANNED:
            if pattern.search(text):
                failures.append(f"{path.relative_to(ROOT)} matches {pattern.pattern}")
    return failures


def internal_path(url):
    bare = url.split("#", 1)[0].split("?", 1)[0]
    if not bare.startswith("/"):
        return None
    norm = posixpath.normpath(bare)
    root = PREFIX.rstrip("/")
    if norm != root and not norm.startswith(root + "/"):
        return None
    rel = norm[len(root):].lstrip("/")
    if rel == "":
        return SITE / "index.html"
    if bare.endswith("/") or not Path(rel).suffix:
        return SITE / rel / "index.html"
    return SITE / rel


def links():
    failures = []
    external = []
    seen = set()
    if not SITE.exists():
        return ["site/ is missing. Run mkdocs build first."]
    for path in SITE.rglob("*.html"):
        parser = LinkParser()
        parser.feed(path.read_text(encoding="utf-8", errors="replace"))
        for url in parser.links:
            if url.startswith(("#", "mailto:", "data:")):
                continue
            local = internal_path(url)
            if local is not None:
                if not local.is_file():
                    failures.append(f"{path.relative_to(ROOT)} → missing {url}")
                continue
    for path in DOCS.rglob("*.md"):
        for url in re.findall(r"\[[^\]]+\]\((https?://[^)\s]+)\)", path.read_text(encoding="utf-8")):
            if url not in seen:
                seen.add(url)
                external.append(url)
    for url in external:
        request = urllib.request.Request(url, headers={"User-Agent": "lai-link-check"})
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                if response.status >= 400:
                    failures.append(f"{response.status} {url}")
        except urllib.error.HTTPError as error:
            if error.code not in {403, 405}:
                failures.append(f"{error.code} {url}")
        except Exception as error:  # noqa: BLE001 — report the URL and keep checking
            failures.append(f"{type(error).__name__} {url}")
    return failures


def main():
    failures = denylist() + links()
    if failures:
        print("\n".join(failures), file=sys.stderr)
        sys.exit(1)
    print("check ok")


if __name__ == "__main__":
    main()
