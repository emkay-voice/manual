"""Build the web version of the manual (emkay.ai/manual/) from the Markdown.

The Markdown in README.md and docs/ is the manual; GitHub shows it as it is.
This turns it into plain HTML pages in Emkay's look, in site/:

    site/index.html          README.md (the contents)
    site/<chapter>.html      docs/<chapter>.md
    site/terminal-<cmd>.html docs/terminal/<cmd>.md (Emkay Terminal's man pages,
                             opened as a popup from chapter 15)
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
form.find { margin:0 0 16px; }
form.find input, .bigfind input { width:100%; background:var(--card); border:1px solid var(--line); border-radius:10px;
  color:var(--ink); padding:8px 11px; font:inherit; font-size:14px; }
form.find input:focus, .bigfind input:focus { outline:none; border-color:var(--accent); }
.bigfind input { font-size:18px; padding:11px 14px; }
.hits h2 { display:flex; justify-content:space-between; align-items:baseline; }
.hits h2 small { color:var(--muted); font-size:14px; font-weight:400; }
.hit { padding:9px 0; border-bottom:1px solid var(--line); }
.hit a { font-weight:600; text-decoration:none; }
.hit .where { color:var(--muted); font-size:13px; margin-left:8px; }
.hit p { margin:3px 0 0; font-size:15px; }
.hit mark { background:#1f3a52; color:var(--ink); border-radius:3px; padding:0 2px; }
.more { background:none; border:1px solid var(--line); color:var(--soft); border-radius:10px; padding:6px 12px; margin-top:10px; cursor:pointer; }
@media (max-width:860px) { form.find { display:block; } }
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
.ask { margin-top:34px; padding:12px 14px; border:1px solid var(--line); border-radius:12px; font-size:15px; }
dialog.man { background:var(--bg); color:var(--ink); border:1px solid var(--line); border-radius:16px;
             width:min(860px, 94vw); max-height:88vh; padding:0; overflow:hidden; }
dialog.man::backdrop { background:rgba(0,0,0,.65); }
dialog.man .bar { display:flex; justify-content:space-between; align-items:center; gap:12px;
                  padding:10px 16px; background:var(--card); border-bottom:1px solid var(--line); font-size:14px; }
dialog.man .bar button { background:none; border:0; color:var(--soft); font-size:22px; cursor:pointer; line-height:1; }
dialog.man .body { padding:4px 26px 22px; overflow:auto; max-height:calc(88vh - 48px); }
dialog.man h1 { font-size:28px; }
dialog.man h2 { font-size:15px; letter-spacing:.08em; border:0; margin:22px 0 6px; color:var(--accent); }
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


# Emkay Terminal's man pages (chapter 15) open in a popup; the page itself is
# there too, for a link, a new tab or a browser without JavaScript.
MAN_JS = """<script>
(function () {
  var box;
  function show(href) {
    fetch(href).then(function (r) { return r.text(); }).then(function (text) {
      var doc = new DOMParser().parseFromString(text, "text/html");
      var main = doc.querySelector("main");
      main.querySelectorAll("footer, .pager, .langnote, .ask, hr, hr ~ p").forEach(function (e) { e.remove(); });
      if (!box) {
        box = document.createElement("dialog");
        box.className = "man";
        box.innerHTML = '<div class="bar"><a class="page">Open as a page</a><button type="button" aria-label="Close">×</button></div><div class="body"></div>';
        box.querySelector("button").onclick = function () { box.close(); };
        box.addEventListener("click", function (e) { if (e.target === box) box.close(); });
        document.body.appendChild(box);
      }
      box.querySelector(".page").href = href;
      box.querySelector(".body").innerHTML = main.innerHTML;
      box.querySelector(".body").scrollTop = 0;
      if (!box.open) box.showModal();
    }).catch(function () { location.href = href; });
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="terminal-"]');
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button || !window.fetch || !window.HTMLDialogElement) return;
    if (a.classList.contains("page")) return;
    e.preventDefault();
    show(a.getAttribute("href"));
  });
})();
</script>"""


# ---- a little window that says more: the words of chapter 20, emkay-voice's skills and plugins (from the
# technical manual's family.json), and the first lines of another chapter or terminal command

CSS += """
.term { border-bottom:1px dotted var(--muted); cursor:help; }
.term:hover, .term:focus { border-bottom-color:var(--accent); outline:none; }
.peek { position:fixed; z-index:50; width:min(460px, 92vw); background:var(--card); border:1px solid var(--line);
        border-radius:12px; box-shadow:0 12px 40px rgba(0,0,0,.55); font-size:15px; line-height:1.5; overflow:hidden; }
.peek .head { padding:5px 14px; color:var(--muted); font-size:12px; letter-spacing:.06em; text-transform:uppercase;
              border-bottom:1px solid var(--line); }
.peek .card { padding:10px 14px 12px; color:var(--soft); }
.peek .card b { color:var(--ink); font-weight:600; }
.peek .row { display:flex; gap:12px; align-items:flex-start; }
.peek .row img { width:44px; height:44px; border-radius:9px; flex:none; }
.peek .say { margin-top:8px; } .peek .say i { color:var(--ink); }
.peek .sets ul { margin:4px 0 0; padding-left:18px; font-size:14px; }
.peek .meta { color:var(--muted); font-size:13px; }
.peek .pmore { margin-top:8px; font-size:14px; }
.peek .wait { padding:10px 14px; color:var(--muted); }
.peek pre.syn { margin:6px 0; padding:6px 9px; font-size:12.5px; white-space:pre-wrap; background:var(--code); border-radius:7px; }
"""

POP_JS = r"""<script>
(function () {
  // A little window that says more, without leaving the page:
  //   a word from chapter 20 (Words)                         – what it means
  //   a skill or plugin of emkay-voice                       – what it is, what you can say, its settings
  //   a link to another chapter, or to a terminal command    – the first lines there
  // Hover with a mouse. On a phone a tap on a word or a skill shows it, and a second tap on a skill opens it.
  var hover = window.matchMedia && matchMedia("(hover: hover)").matches;
  var REPO = /^https:\/\/github\.com\/emkay-voice\/([A-Za-z0-9._-]+)\/?$/;
  var LOCAL = /(?:^|\/)((?:\d\d-[a-z0-9-]+|terminal-[a-z0-9_+-]+)\.html)(#[^#]*)?$/;
  var cache = {}, box = null, showT = 0, hideT = 0, current = null, armed = null;

  function esc(t) { return String(t == null ? "" : t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function json(url) { return cache[url] || (cache[url] = fetch(url).then(function (r) { if (!r.ok) throw r.status; return r.json(); })); }
  var words = json("words.json"), search = null, family = null;
  function card(h) { return '<div class="card">' + h + "</div>"; }

  // ---- the words of chapter 20, marked where they are first used on a page
  var here = location.pathname.split("/").pop();
  words.then(function (w) {
    if (here === "20-words.html") return;
    var keys = Object.keys(w).sort(function (a, b) { return b.length - a.length; });
    var seen = {}, main = document.querySelector("main");
    if (!main || !keys.length) return;
    var re = new RegExp("(^|[^\\w-])(" + keys.map(function (k) { return k.replace(/[.*+?^${}()|[\]\\\/]/g, "\\$&"); }).join("|") + ")(?=$|[^\\w-])", "gi");
    var walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT, { acceptNode: function (n) {
      var p = n.parentElement;
      return p.closest("a, code, pre, h1, h2, h3, h4, .peek, .term, footer, .ask, .pager, .langnote") ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT;
    } });
    var nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (n) {
      var text = n.nodeValue, m, last = 0, frag = null;
      re.lastIndex = 0;
      while ((m = re.exec(text))) {
        var found = m[2], key = keyOf(w, found);
        if (!key || seen[key]) continue;
        if (/[A-Z]/.test(key) && found !== key && keyOf(w, found, true) !== key) continue;   // OCP, PHAL: as written
        seen[key] = 1;
        frag = frag || document.createDocumentFragment();
        var at = m.index + m[1].length;
        frag.appendChild(document.createTextNode(text.slice(last, at)));
        var s = document.createElement("span");
        s.className = "term"; s.dataset.w = key; s.textContent = found; s.tabIndex = 0;
        frag.appendChild(s);
        last = at + found.length;
      }
      if (frag) { frag.appendChild(document.createTextNode(text.slice(last))); n.parentNode.replaceChild(frag, n); }
    });
  });
  function keyOf(w, found, exact) {
    if (w[found]) return found;
    if (exact) return null;
    var l = found.toLowerCase();
    for (var k in w) if (k.toLowerCase() === l) return k;
    return null;
  }

  // ---- what each thing shows
  function word(key) {
    return { head: "word", body: words.then(function (w) {
      var x = w[key]; if (!x) return null;
      return card("<b>" + esc(key) + "</b> – " + esc(x) + '<div class="pmore"><a href="20-words.html">All the words →</a></div>');
    }) };
  }
  function repo(name, a) {
    family = family || json("../technical-manual/family.json");
    return { head: "emkay-voice · " + name, body: family.then(function (f) {
      var x = f.c[name]; if (!x) return null;
      var sets = Object.keys(f.s).filter(function (k) { return k.split("/")[0] === name; }).slice(0, 6).map(function (k) {
        var s = f.s[k];
        return "<li><b>" + esc(s.l || k.split("/")[1]) + "</b>" + (s.h ? " – " + esc(s.h) : "") +
               (s.v != null && s.v !== "" ? ' <span class="meta">(' + esc(typeof s.v === "boolean" ? (s.v ? "on" : "off") : s.v) + ")</span>" : "") + "</li>";
      });
      return card('<div class="row">' + (x.i ? '<img alt="" ' + "src" + '="../technical-manual/' + esc(x.i) + '">' : "") +
        "<div><b>" + esc(name) + "</b><br>" + esc(x.d) + "</div></div>" +
        (x.e && x.e.length ? '<div class="say">Say: ' + x.e.slice(0, 3).map(function (e) { return "<i>“" + esc(e) + "”</i>"; }).join(" · ") + "</div>" : "") +
        (sets.length ? '<div class="sets"><span class="meta">In the control panel</span><ul>' + sets.join("") + "</ul></div>" : "") +
        '<div class="pmore">' + (!hover ? '<a ' + 'href' + '="' + esc(a.href) + '">Open it on GitHub →</a> · ' : "") +
        '<a href="../technical-manual/c-' + esc(name) + '.html">In the technical manual →</a></div>');
    }, function () { return null; }) };
  }
  function local(page, hash, label) {
    search = search || json("search.json");
    return { head: label, body: search.then(function (all) {
      var want = page + (hash || ""), hit = null;
      for (var i = 0; i < all.length; i++) if (all[i].u === want) { hit = all[i]; break; }
      if (!hit) for (i = 0; i < all.length; i++) if (all[i].u === page) { hit = all[i]; break; }
      if (!hit) return null;
      var bare = function (t) { return t.replace(/^\s*\d+\.\s*/, "").trim(); };
      var text = bare(hit.x);
      if (text.indexOf(bare(hit.t)) === 0) text = text.slice(bare(hit.t).length);
      if (text.trim().length < 40) {          // a chapter that starts with a section: its first one
        for (var j = i + 1; j < all.length; j++) if (all[j].u.indexOf(page + "#") === 0) { text = all[j].t + ": " + all[j].x; break; }
      }
      var man = hit.w === "command" && /–\s*(.*?)\s*SYNOPSIS\s*(.*?)\s*DESCRIPTION\s*(.*)$/.exec(hit.x + (hit.k || ""));
      if (man) return card("<b>" + esc(hit.t) + "</b> – " + esc(man[1]) + '<pre class="syn">' + esc(man[2]) + "</pre>" +
        esc(man[3].replace(/\s*(EXAMPLES|SEE ALSO|OPTIONS)\b.*$/, "").slice(0, 220)) + (man[3].length > 220 ? "…" : ""));
      return card("<b>" + esc(hit.g === hit.t ? hit.t : hit.g + " · " + hit.t) + "</b><br>" +
        esc(text.trim().slice(0, 260)) + (text.length > 260 ? "…" : ""));
    }) };
  }

  // ---- what is under the mouse (or the finger)
  function what(el) {
    var t = el.closest && el.closest(".term");
    if (t) return { key: "w:" + t.dataset.w, el: t, tap: true, make: function () { return word(t.dataset.w); } };
    var a = el.closest && el.closest("a[href]"), m;
    if (!a || a.closest("nav, .pager, .peek, footer, .ask")) return null;
    if ((m = REPO.exec(a.href))) return { key: "r:" + m[1], el: a, tap: true, link: true, make: function () { return repo(m[1], a); } };
    if (a.origin === location.origin && a.pathname.indexOf("/technical-manual/") < 0 &&
        (m = LOCAL.exec(a.pathname + a.hash)) && m[1] !== here)
      return { key: "l:" + m[1] + (m[2] || ""), el: a, make: function () {
        return local(m[1], m[2], /^terminal-/.test(m[1]) ? "Emkay Terminal" : "chapter"); } };
    return null;
  }
  function place(el) {
    var r = el.getBoundingClientRect(), w = box.offsetWidth, h = box.offsetHeight;
    box.style.left = Math.min(Math.max(8, r.left), innerWidth - w - 8) + "px";
    box.style.top = (r.bottom + 6 + h > innerHeight ? Math.max(8, r.top - h - 6) : r.bottom + 6) + "px";
  }
  function hide() { if (box) { box.remove(); box = null; current = null; armed = null; } }
  function show(t) {
    var p = t.make();
    hide(); current = t.key;
    box = document.createElement("div"); box.className = "peek";
    box.innerHTML = '<div class="head">' + esc(p.head) + '</div><div class="wait">…</div>';
    box.style.visibility = "hidden";
    box.addEventListener("mouseenter", function () { clearTimeout(hideT); });
    box.addEventListener("mouseleave", function () { hideT = setTimeout(hide, 250); });
    document.body.appendChild(box);
    var mine = box;
    p.body.then(function (html) {
      if (box !== mine) return;
      if (html == null) { hide(); return; }
      box.querySelector(".wait").outerHTML = html; box.style.visibility = ""; place(t.el);
    }, function () { if (box === mine) hide(); });
  }
  if (hover) {
    document.addEventListener("mouseover", function (e) {
      var t = what(e.target); if (!t) return;
      clearTimeout(hideT);
      if (t.key === current) return;
      clearTimeout(showT); showT = setTimeout(function () { show(t); }, 350);
    });
    document.addEventListener("mouseout", function (e) {
      var t = what(e.target); if (!t) return;
      if (e.relatedTarget && t.el.contains(e.relatedTarget)) return;
      clearTimeout(showT);
      if (t.key === current) hideT = setTimeout(hide, 250);
    });
  }
  // a tap: a word or a skill shows its window; a second tap on a skill opens it
  document.addEventListener("click", function (e) {
    if (box && box.contains(e.target)) return;
    var t = what(e.target);
    if (!t || !t.tap || (hover && t.link)) { if (!hover) hide(); return; }
    if (t.link && armed === t.key) return;          // the second tap: follow the link
    e.preventDefault();
    show(t); armed = t.key;
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") hide();
    if (e.key === "Enter" && e.target.classList && e.target.classList.contains("term")) show(what(e.target));
  });
  addEventListener("scroll", hide, { passive: true });
})();
</script>"""


WORD_STOP = {"emkay", "skill", "plugin", "a message", "the screen", "the house", "the home", "profile", "offer", "brand",
             "expression", "template", "badge", "lend", "borrow", "read", "control", "admin", "the store", "qr code",
             "satellite", "/boot"}


def words():
    """Chapter 20's words and what they mean (words.json): {word: meaning}."""
    path = ROOT / "docs" / "20-words.md"
    out = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 2 or not cells[0].startswith("**"):
            continue
        meaning = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cells[1])
        meaning = re.sub(r"[*`]", "", meaning).strip()
        meaning = re.sub(r"\s*\((?:chapter \d+)\)\s*$", "", meaning)
        for term in re.findall(r"\*\*([^*]+)\*\*", cells[0]):
            for t in re.split(r"\s*/\s*", term.strip("`").strip()):
                if t and "`" not in term and t.lower() not in WORD_STOP and len(t) > 1:
                    out[t] = meaning
    return out


def man_pages():
    """Emkay Terminal's man pages: (markdown path, page name, title)."""
    folder = ROOT / "docs" / "terminal"
    return [(p, f"terminal-{p.stem}.html", p.stem) for p in sorted(folder.glob("*.md"))] if folder.exists() else []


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
    text = re.sub(r"\]\((?:docs/)?terminal/([a-z0-9_+-]+)\.md\)", r"](terminal-\1.html)", text)
    return text


def fix_man_links(text):
    """A man page's links: to the others beside it, and back to its chapter."""
    text = re.sub(r"\]\(\.\./(\d\d-terminal)\.md\)", r"](\1.html)", text)
    return re.sub(r"\]\(([a-z0-9_+-]+)\.md\)", r"](terminal-\1.html)", text)


# Under each chapter: where to ask about it – the discussion category that fits.
DISCUSSIONS = "https://github.com/orgs/emkay-voice/discussions"
ASK = {
    "08-": ("emkay-home-help", "Emkay Home Help"),
    "09-": ("emkay-home-help", "Emkay Home Help"),
    "10-": ("smart-home", "Smart home"),
    "12-": ("teachers", "Teachers"),
    "13-": ("store-skills", "Store &amp; Skills"),
    "14-": ("plugins-voices", "Plugins &amp; Voices"),
    "15-": ("emkay-dev", "Emkay Dev"),
    "16-": ("emkay-dev", "Emkay Dev"),
}

# Pages that moved (a chapter was put in before them): the old address still works, and goes on to the new one.
MOVED = {
    "04-menus.html": "05-menus.html", "05-control-panel.html": "06-control-panel.html",
    "06-together.html": "07-together.html", "07-emkay-home.html": "08-emkay-home.html",
    "08-sharing-and-lending.html": "09-sharing-and-lending.html", "09-the-home.html": "10-the-home.html",
    "10-privacy.html": "11-privacy.html", "11-learning.html": "12-learning.html", "12-skills.html": "13-skills.html",
    "13-plugins.html": "14-plugins.html", "14-making-skills.html": "15-making-skills.html",
    "15-terminal.html": "16-terminal.html", "16-profiles.html": "17-profiles.html",
    "17-on-a-device.html": "18-on-a-device.html", "17-words.html": "20-words.html", "18-words.html": "20-words.html",
    "18-thanks.html": "21-thanks.html", "19-thanks.html": "21-thanks.html",
    "19-words.html": "20-words.html", "20-thanks.html": "21-thanks.html",
}


def moved(to):
    """A page that only sends the reader on to where a chapter is now (and keeps the #section)."""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Moved – The Emkay manual</title>
<link rel="canonical" href="{to}"><meta http-equiv="refresh" content="0; url={to}">
<script>location.replace("{to}" + location.hash)</script></head>
<body><p>This chapter has moved: <a href="{to}">{to}</a></p></body></html>
"""


TECH = "../technical-manual/"
#: a chapter with a twin in the technical manual: where to go deeper (the same page for chapters that share one)
DEEPER = {
    "02-": ("bus.html", "every message on the bus"),
    "03-": ("03-emkay-in-the-browser.html", "Emkay in the browser"),
    "06-": ("settings.html", "every setting"),
    "07-": ("05-together.html", "Emkays together"),
    "08-": ("04-emkay-home.html", "Emkay Home"),
    "09-": ("05-together.html", "Emkays together"),
    "10-": ("06-the-home.html", "the home"),
    "11-": ("07-network-and-privacy.html", "the network and privacy"),
    "13-": ("components.html", "every component"),
    "14-": ("components.html", "every component"),
    "15-": ("08-emkay-dev.html", "Emkay Dev"),
    "16-": ("08-emkay-dev.html", "Emkay Dev"),
}


def ask(here):
    """A line under a chapter: where to ask about it (none on the contents)."""
    if not here or here == "index.html":
        return ""
    slug, name = ASK.get(here[:3], ("emkay-help", "Emkay Help"))
    return (f'<p class="ask">Questions about this chapter, or an idea? Ask in '
            f'<a href="{DISCUSSIONS}/categories/{slug}">{name}</a> in Emkay\'s discussions '
            f'– reading needs no account.</p>' + deeper(here))


def deeper(here):
    """For the reader who wants it all: the technical manual's twin of this chapter."""
    page, what = DEEPER.get(here[:3], (None, None)) if here else (None, None)
    if not page:
        return ""
    return (f'<p class="ask">Deeper: <a href="{TECH}{page}">the technical manual on {what}</a> – '
            f'every component, message and setting, made from the code.</p>')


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
  <form class="find" action="search.html" role="search"><input name="q" type="search" placeholder="Search the manual…" aria-label="Search the manual"></form>
  <ol>{toc}</ol>
  <a class="back" href="../technical-manual/">→ the technical manual</a>
  <a class="back" href="../">← emkay.ai</a>
</nav>
<main>
{body}
{ask(here) if body and not title.endswith("– Emkay Terminal") else ""}
{pager}
<footer>Apache-2.0 · made by <a href="https://github.com/emkay-voice">emkay-voice</a> ·
<a href="https://github.com/emkay-voice/manual">edit on GitHub</a></footer>
</main>
</div>
{NOTE_JS % json.dumps(LANG_NOTE, ensure_ascii=False)}
{MAN_JS}
{POP_JS}
</body>
</html>
"""


def render(text):
    body = markdown.markdown(fix_links(text), extensions=["tables", "fenced_code", "toc", "md_in_html"],
                             extension_configs={"toc": {"permalink": False}})
    # Message names, keys and code must stay as they are when a browser translates the page.
    return body.replace("<pre>", '<pre translate="no">').replace("<code>", '<code translate="no">')


# ---- search: one box on every page, the hits grouped by the chapter they are in

def plain(htm):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", htm))).strip()


def search_index(pages, man):
    """Every section of every chapter (and each terminal command): g is the chapter it is in."""
    out = []
    for path, name, title in [(ROOT / "README.md", "index.html", "Contents")] + list(pages):
        body = render(path.read_text(encoding="utf-8"))
        parts = re.split(r'<h[23] id="([^"]+)">(.*?)</h[23]>', body)
        out.append({"g": title, "t": title, "u": name, "w": "", "x": plain(parts[0])[:220]})
        for i in range(1, len(parts) - 2, 3):
            text = plain(parts[i + 2])
            out.append({"g": title, "t": plain(parts[i + 1]), "u": f"{name}#{parts[i]}", "w": "",
                        "x": text[:220], "k": text[220:1500]})
    for path, name, cmd in man:
        text = plain(render(fix_man_links(path.read_text(encoding="utf-8"))))
        out.append({"g": "Emkay Terminal", "t": cmd, "u": name, "w": "command", "x": text[:220], "k": text[220:1500]})
    return out


SEARCH_JS = """<script>
(function () {
  var groups = %s, q = new URLSearchParams(location.search).get("q") || "";
  var box = document.getElementById("q"), out = document.getElementById("hits");
  box.value = q;
  document.querySelectorAll("form.find input").forEach(function (i) { i.value = q; });
  function esc(s) { return String(s || "").replace(/[&<>"]/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]; }); }
  function mark(s, terms) {
    s = esc(s);
    terms.forEach(function (t) { if (t) s = s.replace(new RegExp("(" + t.replace(/[.*+?^${}()|[\\]\\\\]/g, "\\\\$&") + ")", "ig"), "<mark>$1</mark>"); });
    return s;
  }
  function score(e, terms) {
    var t = e.t.toLowerCase(), all = (e.t + " " + e.w + " " + e.x + " " + (e.k || "")).toLowerCase(), n = 0;
    for (var i = 0; i < terms.length; i++) {
      var w = terms[i];
      if (all.indexOf(w) < 0) return 0;
      n += t === w ? 100 : t.indexOf(w) === 0 ? 40 : t.indexOf(w) >= 0 ? 20 : (e.x || "").toLowerCase().indexOf(w) >= 0 ? 5 : 1;
    }
    return n - t.length / 100;
  }
  function show(index) {
    var terms = q.toLowerCase().split(/\\s+/).filter(Boolean);
    if (!terms.length) { out.innerHTML = "<p>Type a message, a repo, a setting or a word.</p>"; return; }
    var by = {}, total = 0;
    index.forEach(function (e) { var s = score(e, terms); if (s > 0) { (by[e.g] = by[e.g] || []).push([s, e]); total++; } });
    if (!total) { out.innerHTML = "<p>Nothing found for <b>" + esc(q) + "</b>.</p>"; return; }
    // the group with the best hit first: a message name finds Bus messages before the chapters
    var order = groups.filter(function (g) { return by[g]; }).map(function (g) {
      by[g].sort(function (a, b) { return b[0] - a[0]; });
      return [by[g][0][0], g];
    }).sort(function (a, b) { return b[0] - a[0]; }).map(function (x) { return x[1]; });
    var html = "<p class='meta'>" + total + " found, by chapter: " + order.map(function (g) {
      return "<a href='#g-" + g.replace(/ /g, "-") + "'>" + esc(g) + " (" + by[g].length + ")</a>";
    }).join(" · ") + "</p>";
    order.forEach(function (g) {
      var hits = by[g];
      html += "<section class='hits' id='g-" + g.replace(/ /g, "-") + "'><h2>" + esc(g) + " <small>" + hits.length + "</small></h2>";
      hits.forEach(function (h, i) {
        var e = h[1];
        html += "<div class='hit'" + (i >= 8 ? " hidden" : "") + "><a href='" + esc(e.u) + "' translate='no'>" + mark(e.t, terms) +
                "</a><span class='where'>" + esc(e.w) + "</span><p>" + mark(e.x, terms) + "</p></div>";
      });
      if (hits.length > 8) html += "<button class='more' type='button'>Show all " + hits.length + "</button>";
      html += "</section>";
    });
    out.innerHTML = html;
    out.querySelectorAll(".more").forEach(function (b) {
      b.onclick = function () { b.parentNode.querySelectorAll(".hit[hidden]").forEach(function (h) { h.hidden = false; }); b.remove(); };
    });
  }
  fetch("search.json").then(function (r) { return r.json(); }).then(show)
    .catch(function () { out.innerHTML = "<p>The search index couldn't be loaded.</p>"; });
})();
</script>"""




def search_page(groups):
    return ('<h1>Search</h1><form class="bigfind" action="search.html" role="search">'
            '<input id="q" name="q" type="search" autofocus placeholder="A word, a skill, a setting…"></form>'
            '<div id="hits"></div>' + SEARCH_JS % json.dumps(groups, ensure_ascii=False))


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
    terminal = next((n for _, n, _ in pages if n.endswith("-terminal.html")), None)
    man = man_pages()
    for path, name, cmd in man:
        body = render(fix_man_links(path.read_text(encoding="utf-8")))
        (SITE / name).write_text(page(f"{cmd} – Emkay Terminal", body, terminal, nav), encoding="utf-8")

    groups = ["Contents"] + [t for _, _, t in pages] + ["Emkay Terminal"]
    (SITE / "search.html").write_text(page("Search", search_page(groups), None, nav), encoding="utf-8")
    (SITE / "words.json").write_text(json.dumps(words(), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (SITE / "search.json").write_text(json.dumps(search_index(pages, man), ensure_ascii=False, separators=(",", ":")),
                                      encoding="utf-8")

    for old, new in MOVED.items():
        if not (SITE / old).exists():
            (SITE / old).write_text(moved(new), encoding="utf-8")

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
    print(f"Built {len(pages) + 1} pages and {len(man)} man pages in {SITE}")


if __name__ == "__main__":
    main()
