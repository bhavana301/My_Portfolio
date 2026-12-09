"""Dependency-free static checks for the portfolio entry point."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.errors = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            if attrs["id"] in self.ids:
                self.errors.append("Duplicate ID: " + attrs["id"])
            self.ids.add(attrs["id"])
        for attr in ("href", "src"):
            if attr in attrs:
                self.links.append(attrs[attr])
        if tag == "img" and "alt" not in attrs:
            self.errors.append("Image missing alt text")

def main():
    parser = Page()
    parser.feed((ROOT / "index.html").read_text(encoding="utf-8"))
    required = {"main", "top", "work", "experience", "contact"}
    assert required <= parser.ids, required - parser.ids
    for link in parser.links:
        url = urlsplit(link)
        if url.scheme or url.netloc:
            assert url.scheme in ("https", "mailto"), link
            continue
        if url.path:
            target = (ROOT / unquote(url.path)).resolve()
            assert target.is_relative_to(ROOT) and target.is_file(), link
        elif url.fragment:
            assert url.fragment in parser.ids, link
    assert not parser.errors, parser.errors
    assert not any("Resume44.pdf" in x or "Praneeth_s_Resume" in x for x in parser.links)
    assert len(parser.links) >= 20
    print(f"Validated {len(parser.ids)} unique IDs and {len(parser.links)} link references.")

if __name__ == "__main__":
    main()
