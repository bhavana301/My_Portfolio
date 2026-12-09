# Bhavana Peruri — Engineering portfolio

A small, dependency-free static portfolio that points to public code, measured experiments and historical industry/research case studies.

## Preview locally

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000. No framework, JavaScript build, CDN fonts or credentials are required.

## Validate

```sh
python3 tests/check_site.py
```

The check validates unique HTML IDs, same-page anchors, local asset paths and expected content sections. The site is responsive and honors reduced-motion and system color preferences. External destinations are not checked by this script.

The current page links to verified public source and evidence instead of an outdated résumé. Historical assets remain in the repository, unused by the current page. GitHub Pages is not configured.

[GitHub profile](https://github.com/bhavana301)
