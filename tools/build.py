"""Build the web version of the manual (emkay.ai/manual/) from the Markdown.

The Markdown in README.md and docs/ is the manual; GitHub shows it as it is.
This turns it into plain HTML pages in Emkay's look, in site/:

    site/index.html          README.md (the contents)
    site/<chapter>.html      docs/<chapter>.md
    site/images/             images/, copied

Links between chapters (docs/x.md, x.md, ../README.md) become links between
the pages, and ../images/ becomes images/. Nothing is loaded from elsewhere.

    pip install markdown
    python tools/build.py            # then open site/index.html
"""

import html
import json
import re
import shutil
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

# The look of emkay.ai's own pages (kiosk/, capsule/), kept short.
CSS = """
:root { --bg:#05070a; --card:#141b24; --ink:#fff; --muted:#8a96a8; --line:#232c38;
        --accent:#22a7f0; --soft:#c7d0dc; --code:#0c1118; }
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--ink);
       font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }
a { color:var(--accent); }
.wrap { max-width:1180px; margin:0 auto; display:grid; grid-template-columns:250px 1fr; gap:40px; padding:0 22px; }
nav.toc { position:sticky; top:0; align-self:start; padding:26px 0; max-height:100vh; overflow:auto; font-size:15px; }
nav.toc .brand { display:flex; align-items:center; gap:10px; color:var(--ink); text-decoration:none;
                 letter-spacing:.25em; font-weight:300; font-size:19px; margin-bottom:18px; }
nav.toc .brand img { width:34px; height:34px; border-radius:8px; }
nav.toc ol { list-style:none; padding:0; margin:0; }
nav.toc li { margin:2px 0; }
nav.toc li a { display:block; padding:5px 10px; border-radius:8px; color:var(--soft); text-decoration:none; }
nav.toc li a:hover { background:var(--card); }
nav.toc li a.here { background:var(--card); color:var(--ink); border-left:3px solid var(--accent); }
nav.toc .back { display:block; margin-top:18px; color:var(--muted); text-decoration:none; font-size:14px; }
main { padding:26px 0 70px; min-width:0; }
h1 { font-weight:400; font-size:34px; margin:10px 0 18px; }
h2 { font-weight:500; font-size:24px; margin:42px 0 12px; padding-top:8px; border-top:1px solid var(--line); }
h3 { font-size:18px; margin:28px 0 8px; }
p, li { color:var(--soft); }
strong { color:var(--ink); }
img { max-width:100%; height:auto; border-radius:12px; vertical-align:middle; }
img[width="24"], img[width="40"], img[width="44"], img[width="48"] { border-radius:9px; }
img[align="right"] { float:right; margin:0 0 12px 18px; }
table { border-collapse:collapse; width:100%; margin:14px 0 20px; font-size:15px; display:block; overflow-x:auto; }
th, td { border-bottom:1px solid var(--line); padding:9px 10px; text-align:left; vertical-align:top; color:var(--soft); }
th { color:var(--ink); font-weight:600; }
td:first-child img { display:block; }
td img[width="40"], td img[width="44"] { width:44px; min-width:44px; height:44px; }
td:first-child:has(img) { width:64px; }
code { background:var(--code); border:1px solid var(--line); border-radius:6px; padding:1px 5px; font-size:.9em; color:#e6edf5; }
pre { background:var(--code); border:1px solid var(--line); border-radius:12px; padding:14px 16px; overflow-x:auto; line-height:1.45; }
pre code { background:none; border:0; padding:0; font-size:14px; }
blockquote { margin:18px 0; padding:12px 18px; background:#0c1a26; border-left:3px solid var(--accent); border-radius:0 12px 12px 0; }
blockquote p { margin:0; color:var(--ink); }
hr { border:0; border-top:1px solid var(--line); margin:30px 0; }
.pager { display:flex; justify-content:space-between; gap:14px; margin-top:50px; }
.pager a { flex:1; background:var(--card); border:1px solid var(--line); border-radius:14px; padding:12px 16px;
           text-decoration:none; color:var(--ink); }
.pager a small { display:block; color:var(--muted); }
.pager a.next { text-align:right; }
.langnote { background:#0c1a26; border:1px solid #1f3a52; border-radius:12px; padding:10px 14px; font-size:15px; margin:0 0 6px; }
footer { color:var(--muted); font-size:14px; margin-top:40px; }
@media (max-width:860px) {
  .wrap { grid-template-columns:1fr; gap:0; }
  nav.toc { position:static; max-height:none; padding-bottom:0; }
  nav.toc ol { display:none; }
  img[align="right"] { float:none; display:block; margin:0 0 12px; }
}
"""


# The manual is in English (design: guide/docs.md). A visitor whose browser
# speaks another of Emkay's languages gets one short note, in that language,
# saying so and that the browser can translate the page.
LANG_NOTE = {
    "da": "Manualen er på engelsk. Din browser kan oversætte siden – vælg “Oversæt” i browserens menu.",
    "de": "Das Handbuch ist auf Englisch. Dein Browser kann die Seite übersetzen – wähle „Übersetzen“ im Menü des Browsers.",
    "nl": "De handleiding is in het Engels. Je browser kan de pagina vertalen – kies ‘Vertalen’ in het menu van de browser.",
    "fr": "Le manuel est en anglais. Votre navigateur peut traduire la page – choisissez « Traduire » dans son menu.",
    "es": "El manual está en inglés. Tu navegador puede traducir la página: elige «Traducir» en su menú.",
    "ca": "El manual és en anglès. El navegador pot traduir la pàgina: tria «Tradueix» al seu menú.",
    "gl": "O manual está en inglés. O navegador pode traducir a páxina: escolle «Traducir» no seu menú.",
    "eu": "Eskuliburua ingelesez dago. Nabigatzaileak orria itzul dezake: aukeratu «Itzuli» bere menuan.",
    "it": "Il manuale è in inglese. Il browser può tradurre la pagina: scegli «Traduci» nel suo menu.",
    "pt": "O manual está em inglês. O navegador pode traduzir a página – escolha «Traduzir» no menu do navegador.",
}
NOTE_JS = """<script>
(function () {
  var notes = %s;
  var l = (navigator.language || "en").slice(0, 2).toLowerCase();
  var t = notes[l];
  if (!t) return;
  var p = document.createElement("p");
  p.className = "langnote"; p.lang = l; p.textContent = t;
  var m = document.querySelector("main");
  m.insertBefore(p, m.firstChild);
})();
</script>"""


def chapters():
    """The chapters in order: (markdown path, page name, title)."""
    out = []
    for path in sorted((ROOT / "docs").glob("*.md")):
        title = path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        out.append((path, path.stem + ".html", title))
    return out


def fix_links(text):
    """Make the Markdown's links work between the built pages."""
    text = text.replace("../images/", "images/")
    text = re.sub(r"\]\((?:\.\./)?README\.md(#[^)]*)?\)", r"](index.html\1)", text)
    text = re.sub(r'(\]\(|href=")(?:docs/)?(\d\d-[a-z0-9-]+)\.md', r"\1\2.html", text)
    return text


def page(title, body, here, pages, prev=None, nxt=None):
    toc = "\n".join(
        f'<li><a href="{name}"{" class=\"here\"" if name == here else ""}>{html.escape(t)}</a></li>'
        for _, name, t in pages)
    pager = ""
    if prev or nxt:
        pager = '<div class="pager">'
        pager += (f'<a href="{prev[1]}"><small>Previous</small>{html.escape(prev[2])}</a>' if prev else "<span></span>")
        pager += (f'<a class="next" href="{nxt[1]}"><small>Next</small>{html.escape(nxt[2])}</a>' if nxt else "<span></span>")
        pager += "</div>"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} – The Emkay manual</title>
<meta name="description" content="The Emkay family – a technical manual you can read from the start: the idea, how the parts fit together, and every skill and plugin.">
<meta name="theme-color" content="#05070a">
<link rel="icon" href="images/icons/emkay.png">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<nav class="toc">
  <a class="brand" href="index.html"><img src="images/icons/emkay.png" alt="">MANUAL</a>
  <ol>{toc}</ol>
  <a class="back" href="../">← emkay.ai</a>
</nav>
<main>
{body}
{pager}
<footer>Apache-2.0 · made by <a href="https://github.com/emkay-voice">emkay-voice</a> ·
<a href="https://github.com/emkay-voice/manual">edit on GitHub</a></footer>
</main>
</div>
{NOTE_JS % json.dumps(LANG_NOTE, ensure_ascii=False)}
</body>
</html>
"""


def render(text):
    body = markdown.markdown(fix_links(text), extensions=["tables", "fenced_code", "toc", "md_in_html"],
                             extension_configs={"toc": {"permalink": False}})
    # Message names, keys and code must stay as they are when a browser translates the page.
    return body.replace("<pre>", '<pre translate="no">').replace("<code>", '<code translate="no">')


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir()
    shutil.copytree(ROOT / "images", SITE / "images")
    pages = chapters()
    nav = [(None, "index.html", "Contents")] + pages

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    (SITE / "index.html").write_text(
        page("The Emkay family", render(readme), "index.html", nav, None, pages[0]), encoding="utf-8")
    for i, (path, name, title) in enumerate(pages):
        prev = nav[i]
        nxt = pages[i + 1] if i + 1 < len(pages) else None
        body = render(path.read_text(encoding="utf-8"))
        (SITE / name).write_text(page(title, body, name, nav, prev, nxt), encoding="utf-8")

    # Every local link and picture must exist.
    missing = []
    for f in SITE.glob("*.html"):
        for ref in re.findall(r'(?:href|src)="([^"#:]+)(?:#[^"]*)?"', f.read_text(encoding="utf-8")):
            if ref.startswith("../") or ref.startswith("//"):
                continue
            if not (SITE / ref).exists():
                missing.append(f"{f.name}: {ref}")
    if missing:
        print("Missing:\n  " + "\n  ".join(missing))
        sys.exit(1)
    print(f"Built {len(pages) + 1} pages in {SITE}")


if __name__ == "__main__":
    main()
