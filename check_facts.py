#!/usr/bin/env python3
"""check_facts.py — KatchaSteak (Kalamazoo MI) facts gate.
- Every email on client-facing pages must be in the grounded set (shop email only;
  lane fallbacks listed to keep server.js defaults honest).
- No tel: links at all — no phone is published for this shop.
- No stray area-code-shaped digit runs (7-10 digits) that aren't years/zip codes.
- No builder/preview/identity tokens anywhere in public/ (comments stripped) or in
  the server-served 502 string.
- grounding.json claims all carry sources; grounding text has no builder token.
- JSON-LD blocks in every page parse. HTML tag-balance check.
Exit 1 on any failure.
"""
import glob, html.parser, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")

ALLOWED_TEL = set()  # no phone published — any tel: link is a fail
ALLOWED_EMAILS = {"info@katchasteak.com", "jarvis@onsmalltalk.com",
                  "jarvis+websites@onsmalltalk.com", "rleon@onsmalltalk.com"}

FORBIDDEN = ["jarvis", "preview", "websites lane", "websites-lane", "builder", "built-first",
             "no website", "no-site", "claim your", "coming soon", "comingsoon", "studio ",
             "footline-studio", "demo ", "-demo</", "onsmalltalk"]
fails = []

files = sorted(glob.glob(os.path.join(PUB, "*.html"))) + [
    os.path.join(PUB, "robots.txt"), os.path.join(PUB, "sitemap.xml"),
    os.path.join(HERE, "server.js")]
for f in files:
    text = open(f, encoding="utf-8").read()
    low = text.lower()
    for em in re.findall(r"[a-z0-9._+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)+", low):
        if em not in ALLOWED_EMAILS:
            fails.append(f"{os.path.basename(f)}: ungrounded email {em}")
    for tel in re.findall(r'href="(tel:[^"]+)"', low):
        fails.append(f"{os.path.basename(f)}: unexpected tel link {tel}")
    if f.endswith("server.js"):
        m502 = re.search(r"res\.end\('<!doctype html>.*?</html>'\);", text, re.S)
        body = m502.group(0) if m502 else ""
    else:
        body = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    bl = body.lower()
    for tok in FORBIDDEN:
        if tok in bl:
            fails.append(f"{os.path.basename(f)}: forbidden token '{tok}'")
    for run in re.findall(r"(?<![\d.@-])(\d{7,10})(?![\d.@-])", body):
        if run == "49001":
            continue
        fails.append(f"{os.path.basename(f)}: unexplained digit run {run}")
    if f.endswith(".html"):
        for m in re.finditer(r'<script type="application/ld\+json">\n(.*?)\n</script>', text, re.S):
            try:
                json.loads(m.group(1))
            except json.JSONDecodeError as e:
                fails.append(f"{os.path.basename(f)}: JSON-LD parse error: {e}")

VOID = {"meta", "link", "img", "br", "hr", "input", "area", "source", "track", "wbr",
        "circle", "path", "rect", "ellipse"}
class Checker(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.bad = []
    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append(tag)
    def handle_startendtag(self, tag, attrs):
        pass
    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        else:
            while self.stack and self.stack[-1] != tag:
                self.bad.append("unclosed " + self.stack.pop())
            if self.stack:
                self.stack.pop()
            else:
                self.bad.append("stray </" + tag + ">")
for f in sorted(glob.glob(os.path.join(PUB, "*.html"))):
    c = Checker()
    c.feed(open(f, encoding="utf-8").read())
    if c.bad or c.stack:
        fails.append(f"{os.path.basename(f)}: markup errors {c.bad} leftover={c.stack}")

# nav/CTA presence: every page links the contact page above the fold via nav or CTA band
for f in sorted(glob.glob(os.path.join(PUB, "*.html"))):
    text = open(f, encoding="utf-8").read()
    headseg = text.split("</header>", 1)[0]
    if 'href="/contact"' not in headseg and "<header" in text:
        fails.append(f"{os.path.basename(f)}: no contact link above the fold")

g = json.load(open(os.path.join(HERE, "grounding.json")))
assert g["claims"], "no claims"
for cl in g["claims"]:
    if not cl.get("source"):
        fails.append(f"claim without source: {cl['fact'][:60]}")
ground_txt = json.dumps(g).lower()
if "jarvis" in ground_txt:
    fails.append("grounding text carries builder token jarvis")

if fails:
    print("CHECK FACTS FAIL")
    for x in fails:
        print(" -", x)
    sys.exit(1)
print("CHECK FACTS OK —", len(files), "files scanned; grounded email only; zero tel links; markup clean")
