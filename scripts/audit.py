#!/usr/bin/env python3
"""Site audit for DryRestorians: run after build.py. Exits 1 if any check fails.

Checks: internal links resolve, unique titles/metas/H1s, length limits, one H1,
no skipped heading levels, image alt + width/height + WebP + size, banned wording,
single phone number, valid JSON-LD, unreplaced template tokens, page weight.
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
SITE = json.loads((ROOT / "src" / "site.json").read_text())

# Own-business site: 24/7 and years in business are approved claims. Everything else stays banned.
BANNED = ["certified", "iicrc-certified", "licensed technician", "insured and bonded", "5-star", "five-star",
          "award-winning", "minutes away", "60 minutes", "free estimate", "based in", "home base",
          "placeholder", "lorem", "coming soon", "example.com", "[placeholder]", "guaranteed arrival"]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.imgs, self.heads, self.ld = [], [], [], []
        self.title, self.meta, self._in, self._buf, self.text = "", "", None, "", []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "img":
            self.imgs.append(a)
        if tag == "meta" and a.get("name") == "description":
            self.meta = a.get("content", "")
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.heads.append(int(tag[1]))
        if tag == "title":
            self._in = "title"
        if tag == "script" and a.get("type") == "application/ld+json":
            self._in, self._buf = "ld", ""
        if tag in ("script", "style"):
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._skip -= 1
        if self._in == "ld" and tag == "script":
            self.ld.append(self._buf)
        if tag in ("title", "script"):
            self._in = None

    def handle_data(self, data):
        if self._in == "title":
            self.title += data
        elif self._in == "ld":
            self._buf += data
        elif not self._skip:
            self.text.append(data)


WORDS = {}


def seo_targets(problems):
    """Per-page content targets (owner rule 2026-12-11): length is set page by page from the top-ranking
    competitors and the related terms the topic needs, not by one fixed range. A page with an "seo" block in its
    front matter must (1) have at least as many body + FAQ words as the strongest competitor checked and
    (2) use every listed related term somewhere in its text."""
    out = []
    for f in sorted((ROOT / "src" / "pages").rglob("*.html")):
        m = re.match(r"^---\n(.*?)\n---\n", f.read_text(), re.S)
        if not m:
            continue
        meta = json.loads(m.group(1))
        seo = meta.get("seo")
        if not seo:
            continue
        built = PUB / meta["path"].strip("/") / "index.html"
        if not built.exists():
            continue
        raw = built.read_text()
        main = re.search(r'<div class="content[^"]*">(.*?)</div>\s*<aside class="sidebar"', raw, re.S)
        body = main.group(1) if main else ""
        cut = body.find("<h2>Related water damage services</h2>")
        body = body[:cut] if cut > 0 else body
        body = re.sub(r'<aside class="cta-box".*?</aside>', " ", body, flags=re.S)
        hero = re.search(r'<section class="(?:hero|post-head).*?</section>', raw, re.S)
        text = re.sub(r"<[^>]+>", " ", (hero.group(0) if hero else "") + body)
        words = len(text.split())
        low = re.sub(r"\s+", " ", text.lower())
        need = seo.get("competitor_words", 0)
        if words < need:
            problems.append((meta["path"], f"body + FAQ {words} words, below top competitor {need} ({seo.get('competitor', '')})"))
        missing = [t for t in seo.get("terms", []) if t.lower() not in low]
        if missing:
            problems.append((meta["path"], f"related terms not covered: {missing}"))
        out.append((meta["path"], words, need, len(seo.get("terms", [])) - len(missing), len(seo.get("terms", []))))
    return out


def main():
    global photo_use
    photo_use = {}
    # Pages scheduled for a later build (see STATUS.md). Links to them are reported, not failed.
    pending_file = ROOT / "docs" / "pending-pages.txt"
    pending = {l.strip() for l in pending_file.read_text().splitlines() if l.strip() and not l.startswith("#")} \
        if pending_file.exists() else set()
    pending_hits = set()
    problems, titles, metas, h1s = [], {}, {}, {}
    files = sorted(PUB.rglob("*.html"))
    for f in files:
        rel = "/" + str(f.relative_to(PUB)).replace("index.html", "")
        raw = f.read_text()
        p = Page()
        p.feed(raw)
        text = " ".join(p.text)
        low = (text + " | " + " | ".join(i.get("alt", "") for i in p.imgs)).lower()
        is404 = rel == "/404.html"

        if "{{" in raw:
            problems.append((rel, "unreplaced template token"))
        if len(p.title) > 60:
            problems.append((rel, f"title {len(p.title)} chars > 60"))
        if not 70 <= len(p.meta) <= 155:
            problems.append((rel, f"meta description {len(p.meta)} chars (want 70-155)"))
        titles.setdefault(p.title, []).append(rel)
        metas.setdefault(p.meta, []).append(rel)
        if p.heads.count(1) != 1:
            problems.append((rel, f"{p.heads.count(1)} H1 tags"))
        for a, b in zip(p.heads, p.heads[1:]):
            if b > a + 1:
                problems.append((rel, f"heading jumps h{a} -> h{b}"))
        h1 = re.search(r"<h1>(.*?)</h1>", raw, re.S)
        if h1:
            h1s.setdefault(h1.group(1), []).append(rel)
        for href in p.links:
            if href.startswith(("http", "tel:", "mailto:", "#")):
                if href.startswith("tel:") and href != "tel:" + SITE["phone_e164"]:
                    problems.append((rel, f"unexpected phone link {href}"))
                continue
            path = href.split("#")[0]
            target = PUB / path.lstrip("/")
            if not (target.is_file() or (target / "index.html").is_file()):
                if path in pending:
                    pending_hits.add(path)
                else:
                    problems.append((rel, f"broken link {href}"))
        for img in p.imgs:
            if not img.get("alt"):
                problems.append((rel, f"img missing alt {img.get('src')}"))
            if not (img.get("width") and img.get("height")):
                problems.append((rel, f"img missing width/height {img.get('src')}"))
            src = img.get("src", "").split("?")[0]
            if not (src.endswith(".webp") or src.startswith("/img/brand/") and src.endswith(".svg")):
                problems.append((rel, f"img not WebP (or brand SVG) {src}"))
            imgf = PUB / src.lstrip("/")
            if not imgf.is_file():
                problems.append((rel, f"img file missing {src}"))
            elif imgf.stat().st_size > 200_000:
                problems.append((rel, f"img over 200 KB {src}"))
            if not src.startswith(("/img/brand/", "/img/blog/")):  # blog cards reuse each guide's own branded graphic
                photo_use.setdefault(re.sub(r"-800(?=\.webp$)", "", src), set()).add(rel)
        for word in BANNED:
            if word in low:
                problems.append((rel, f"banned wording: '{word}'"))
        phones = set(re.findall(r"1-\d{3}-\d{3}-\d{4}|\(\d{3}\) ?\d{3}-\d{4}", text))
        if phones - {SITE["phone_display"]}:
            problems.append((rel, f"other phone numbers {phones}"))
        for block in p.ld:
            try:
                json.loads(block)
            except json.JSONDecodeError as e:
                problems.append((rel, f"invalid JSON-LD {e}"))
        main = re.search(r'<div class="content[^"]*">(.*?)</div>\s*<aside class="sidebar"', raw, re.S)
        hero = re.search(r'<section class="(?:hero|post-head).*?</section>', raw, re.S)
        words = len(re.sub(r"<[^>]+>", " ", (hero.group(0) if hero else "") + (main.group(1) if main else "")).split())
        kind = re.search(r'<meta name="x-page-type" content="(\w+)">', raw)
        kind = kind.group(1) if kind else "other"
        # Sanity band only. The real length target is per page (seo_targets): competitor depth + related terms.
        limits = {"home": (1200, 1800), "service": (1000, 2800), "hub": (300, 1200), "state": (800, 1400), "post": (1000, 2300), "city": (800, 1400)}
        if kind in limits and not limits[kind][0] <= words <= limits[kind][1]:
            problems.append((rel, f"{kind} page has {words} words (want {limits[kind][0]}-{limits[kind][1]})"))
        WORDS[rel] = (kind, words)
        if len(raw.encode()) > 100_000:
            problems.append((rel, f"HTML {len(raw)//1024} KB > 100 KB"))
        if not is404 and 'rel="canonical"' not in raw:
            problems.append((rel, "missing canonical"))

    # Every photo appears on one page only (owner rule: do not repeat photos)
    for src, where in sorted(photo_use.items()):
        if len(where) > 1:
            problems.append((sorted(where)[0], f"photo repeated on {len(where)} pages: {src} also on {sorted(where)[1:4]}"))
    # Same picture under a different file name (or a color/B&W copy): compare image content
    try:
        import imagehash
        from PIL import Image
        hashes = []
        for src, where in photo_use.items():
            f = ROOT / "public" / src.lstrip("/")
            if f.exists():
                hashes.append((src, sorted(where)[0], imagehash.phash(Image.open(f).convert("RGB"))))
        for i in range(len(hashes)):
            for j in range(i + 1, len(hashes)):
                if hashes[i][2] - hashes[j][2] <= 10:
                    problems.append((hashes[i][1], f"photo looks the same as one on {hashes[j][1]}: {hashes[i][0]} ~ {hashes[j][0]}"))
    except ImportError:
        print("note: imagehash not installed; skipping look-alike photo check (pip install imagehash)")
    for label, d in (("title", titles), ("meta", metas), ("H1", h1s)):
        for k, v in d.items():
            if len(v) > 1:
                problems.append((", ".join(v), f"duplicate {label}"))

    targets = seo_targets(problems)
    print(f"Audited {len(files)} pages")
    for path, w, need, hit, total in targets:
        print(f"  target   {path}: {w} words (competitor {need}), terms {hit}/{total}")
    for r, (k, w) in sorted(WORDS.items()):
        if k in ("home", "service", "hub", "state", "post", "city"):
            print(f"  words {w:5d}  {k:8s} {r}")
    for path in sorted(pending_hits):
        print(f"PENDING link target (scheduled in a later build): {path}")
    for where, what in problems:
        print(f"FAIL {where}: {what}")
    if problems:
        sys.exit(1)
    print("PASS: 0 issues")


if __name__ == "__main__":
    main()
