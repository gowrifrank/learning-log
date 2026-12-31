"""Build the big study books (A4 + phone PDF) from the markdown chapters in this folder.

    ~/.local/bin/uv run --with markdown --with pygments --with pikepdf python books/build_books.py [robotics|python] [--quick]

Pipeline: markdown -> HTML -> headless Chrome -> PDF, with cover, parts, contents with page numbers and bookmarks.
Chapters are books/<book>/NN-name.md. The list of parts is in BOOKS below. books/<book>/CHANGES.md becomes the page "What's new".
Wishes for better or new topics: books/TOPICS.md. How to change a chapter: books/README.md.

Extra building blocks for the chapters:
  ::: story|try|warn|nv|job|can|say|key|fun  Title     a coloured box, closed by a line with only :::
  ::: quiz                                             lines "Q: ..." and "A: ..."; the answers go to the end of the book
  ```python   code that check_books.py runs            ```out   what that code prints (compared by check_books.py)
  ```py       code that is only shown                  ```sh    terminal commands
  ```flow     "Title | small text" per line, "~ text" = the way back (a loop)
  ```layers   "Title | small text" per line, drawn as a stack
  ```array    "3 7 1 | 0,2 | a=0 b=2"  numbers | cells to colour | pointers under the cells (or a few words)
  ```tree     level order, "_" = no child: "8 3 10 1 6 _ 14 | 6,14"
  ```bars     "label | number | text"
  ```formula  a formula in large letters               ```svg    a drawing, put in as it is
"""
import datetime
import html
import pathlib
import re
import subprocess
import sys
import tempfile

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "pdf"
CHROME = "google-chrome"
TODAY = datetime.date.today().strftime("%d %b %Y")
COLOURS = ["green", "cyan", "violet", "amber", "pink", "lime", "blue", "orange", "teal", "red"]

BOOKS = {
    "robotics": dict(
        stem="Robotics-Physical-AI-Zero-to-Expert", title="Robots From Zero", sub="Robotics &amp; Physical AI, from the first day to expert",
        tag="HUMANOIDS · ROBOT DOGS · SPIDERS · DRONES · ARMS · ROVERS · PHYSICAL AI",
        blurb="Start with a toy car made of a shoebox. End with walking humanoids, robot dogs, six-legged spiders, flying drones, world models "
              "and a policy that you trained in simulation. Every idea starts as a story, becomes a picture, then a little maths, then code that runs.",
        parts=[("Start here", 0, 0, "How to read this book"),
               ("What is a robot?", 1, 5, "Level 1 · Curious"),
               ("The maths you really need", 6, 10, "Level 2 · Builder"),
               ("Moving well", 11, 21, "Level 3 · Engineer"),
               ("Seeing and knowing where you are", 22, 25, "Level 3 · Engineer"),
               ("Robot software", 26, 28, "Level 3 · Engineer"),
               ("Robots that learn", 29, 35, "Level 4 · Specialist"),
               ("The NVIDIA world", 36, 51, "Level 4 · Specialist"),
               ("Robots of every shape", 52, 69, "Level 4 · Specialist"),
               ("Thinking like an expert", 70, 77, "Level 5 · Expert")]),
    "python": dict(
        stem="Python-Zero-to-DSA-Expert", title="Python From Zero", sub="From “what is Python?” to high-level data structures and algorithms",
        tag="PYTHON · CLEAN CODE · DATA STRUCTURES · ALGORITHMS",
        blurb="No knowledge needed. You start by telling a computer to say hello. You end by solving hard algorithm questions, writing fast "
              "numeric code and explaining both in an interview. Short stories, pictures, and code that was run before it was printed.",
        parts=[("Start here", 0, 0, "How to read this book"),
               ("First steps", 1, 9, "Level 1 · Curious"),
               ("Boxes for data, and your own tools", 10, 20, "Level 2 · Builder"),
               ("Real Python", 21, 30, "Level 3 · Engineer"),
               ("Expert Python", 31, 38, "Level 4 · Specialist"),
               ("Data structures and algorithms: the base", 39, 51, "Level 3 · Engineer"),
               ("Data structures and algorithms: the middle", 52, 60, "Level 4 · Specialist"),
               ("Data structures and algorithms: high level", 61, 71, "Level 5 · Expert"),
               ("Thinking like an expert", 72, 76, "Level 5 · Expert")]),
}
NOTE = ("An independent study book. It is not made, checked or supported by NVIDIA. NVIDIA, Isaac, Omniverse, Jetson, CUDA, Cosmos and other names "
        "belong to their owners. Written with the help of an AI (Claude); facts about products are as of December 2026, so check the linked page before you rely on one.")

BOXES = {  # kind: (icon, default title, colour)
    "story": ("📖", "Story", "amber"), "try": ("🛠️", "Try it", "cyan"), "warn": ("⚠️", "Watch out", "red"),
    "nv": ("🟩", "In the NVIDIA world", "green"), "job": ("💼", "In the interview", "violet"), "can": ("✅", "I can…", "lime"),
    "say": ("🗣️", "Say it out loud", "pink"), "key": ("🔑", "Remember this", "green"), "fun": ("🎈", "Fun fact", "orange"),
    "tip": ("💡", "Tip", "teal"),
    "quiz": ("❓", "Check yourself", "blue"),
}

CSS = """
:root{--bg:#0a0c0a;--panel:#131713;--panel2:#1b211a;--line:#2c352a;--text:#e9efe6;--muted:#9fab99;
 --green:#76b900;--lime:#b6e34b;--cyan:#38d5e8;--violet:#b197fc;--amber:#ffc53d;--pink:#f783ac;--blue:#6aa9ff;--orange:#ff9a4d;--teal:#2dd4a7;--red:#ff6b6b}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4;margin:15mm 15mm 17mm;background:#0a0c0a;
 @bottom-left{content:"BOOKTITLE";font:7.5pt Ubuntu,sans-serif;color:#74806e}
 @bottom-right{content:counter(page);font:bold 9pt Ubuntu,sans-serif;color:#76b900}}
@page full{margin:0;@bottom-left{content:none}@bottom-right{content:none}}
html{background:var(--bg)}
body{margin:0;color:var(--text);background:var(--bg);font:10.4pt/1.6 Ubuntu,"DejaVu Sans","Noto Color Emoji",sans-serif}
a{color:var(--cyan);text-decoration:none}
h1,h2,h3,h4{line-height:1.22;break-after:avoid;margin:0}
p{margin:0 0 2.6mm;orphans:3;widows:3}
.tight{line-height:1.53}.tight p{margin-bottom:2.2mm}.tight li{margin-bottom:.7mm}.tight .box,.tight pre{margin-bottom:3mm}
.box.quiz li:nth-last-child(-n+2){break-before:avoid}
ul,ol{margin:0 0 3mm;padding-left:6mm}li{margin-bottom:1.1mm}li>p{margin:0}
strong{color:#fff}em{color:#d9f0b0}
code{font-family:"Ubuntu Mono","DejaVu Sans Mono",monospace;font-size:.96em;background:#20281d;color:#cdf27a;padding:0 1.1mm;border-radius:1mm;overflow-wrap:anywhere}
pre{font-family:"Ubuntu Mono","DejaVu Sans Mono",monospace;font-size:9.3pt;line-height:1.42;margin:0 0 3mm;padding:3mm 3.6mm;background:#0f130e;border:1px solid var(--line);
 border-left:3px solid var(--c);border-radius:2mm;white-space:pre-wrap;overflow-wrap:anywhere;break-inside:avoid;color:#dfe8d9}
pre.long{break-inside:auto}
pre code{background:none;color:inherit;padding:0;font-size:inherit}
pre.out{background:#050605;border-left-color:#59634f;color:#a9d86a;margin-top:-2mm}
pre.out:before{content:"prints";float:right;font:7pt Ubuntu;color:#6d7a66;letter-spacing:.5px}
pre.sh{border-left-color:var(--amber)}pre.sh:before{content:"terminal";float:right;font:7pt Ubuntu;color:#8d7a45}
table{width:100%;border-collapse:collapse;margin:0 0 3.6mm;font-size:9.2pt;line-height:1.45}
tr{break-inside:avoid}thead{display:table-header-group}
th{text-align:left;background:var(--panel2);color:var(--c);padding:1.7mm 2.4mm;border-bottom:1.5px solid var(--c)}
td{padding:1.6mm 2.4mm;border-bottom:1px solid var(--line);vertical-align:top}
tr:nth-child(even) td{background:#0f130e}
blockquote{margin:0 0 4mm;padding:0;color:var(--muted);font-size:11.5pt}
hr{border:0;border-top:1px solid var(--line);margin:4mm 0}
.cover{page:full;height:296.5mm;padding:24mm 20mm 11mm;display:flex;flex-direction:column;justify-content:space-between;break-after:page;overflow:hidden;position:relative;
 background:#070907}
.cover .tag{color:var(--green);letter-spacing:2.6px;font-size:9.5pt;font-weight:700}
.cover h1{font-size:50pt;font-weight:700;color:#fff;margin:5mm 0 3mm;letter-spacing:-1px}
.cover h2{font-size:17pt;font-weight:400;color:var(--lime);max-width:150mm}
.cover .blurb{font-size:12.5pt;color:#c5d0bf;max-width:150mm;margin-top:8mm}
.cover .facts{display:flex;gap:9mm;flex-wrap:wrap;align-items:baseline}
.cover .facts b{font-size:15pt;color:var(--green);margin-right:1.4mm}.cover .facts span{font-size:9pt;color:#c5d0bf}
.cover .note{font-size:7.4pt;line-height:1.45;color:#87927f;max-width:170mm;margin:3mm 0 0}
.cover img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0}.cover>div{position:relative;z-index:2}
.cover:after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,#050705e8 0,#050705c4 24%,#05070500 42%,#05070500 82%,#050705d8 90%,#050705f2 100%)}
.cover.low{padding-top:15mm}.cover.low h2{max-width:none;font-size:15.5pt}.cover.low .blurb{max-width:none;font-size:11.6pt;margin-top:4mm}
.cover.low:after{background:linear-gradient(180deg,#050705 0,#050705f0 25%,#05070500 40%,#05070500 82%,#050705d8 90%,#050705f2 100%)}
.toc{break-after:page}.toc h2{font-size:22pt;color:var(--green);margin-bottom:4mm}
.toc h3{break-after:avoid;font-size:11.5pt;color:var(--c);margin:4.5mm 0 1.4mm;border-bottom:1px solid var(--line);padding-bottom:1mm}
.toc h3 small{color:var(--muted);font-weight:400;float:right;font-size:8.5pt}
.toc a{display:flex;color:var(--text);font-size:9.8pt;padding:.65mm 0;break-inside:avoid}
.toc a b{color:var(--c);width:9mm;flex:none}.toc a i{flex:1;border-bottom:1px dotted #3b4637;margin:0 2mm 1.6mm}.toc a u{text-decoration:none;color:var(--muted)}
.news h2{margin-top:0}.news h2+p{color:var(--muted)}.news div h2,.news>h2:not(:first-child){font-size:13pt;color:var(--lime);margin:5mm 0 1.5mm}
.part{page:full;height:296.5mm;break-before:page;break-after:page;padding:0 22mm;display:flex;flex-direction:column;justify-content:center;
 background:radial-gradient(circle at 85% 80%,color-mix(in srgb,var(--c) 26%,transparent) 0,transparent 52%),#070907}
.part .no{font-size:13pt;color:var(--c);font-weight:700;letter-spacing:3px}.part h1{font-size:38pt;color:#fff;margin:3mm 0}
.part p{font-size:13pt;color:var(--muted)}.part ol{list-style:none;padding:0;margin-top:9mm;font-size:12pt;color:#d5decf}
.part ol li{margin-bottom:2mm}.part ol b{color:var(--c);display:inline-block;width:11mm}
.chap{break-before:page}
.chap .no{color:var(--c);font-weight:700;letter-spacing:2px;font-size:9.5pt}
.chap>h1{font-size:25pt;color:#fff;margin:1mm 0 2.4mm}
.chap h2{font-size:15pt;color:var(--c);margin:6mm 0 2mm}.chap h3{font-size:12pt;color:#fff;margin:4mm 0 1.4mm}
.chap .top{border-bottom:2px solid var(--c);margin-bottom:5mm}
.box{border:1px solid color-mix(in srgb,var(--b) 38%,transparent);border-left:4px solid var(--b);border-radius:2.2mm;padding:3mm 4.4mm 1.2mm;margin:0 0 4mm;break-inside:avoid;
 background:color-mix(in srgb,var(--b) 7%,#0c0f0b)}
.box.long{break-inside:auto}
.box .t{color:var(--b);font-weight:700;margin-bottom:1.4mm;break-after:avoid}
.box.can,.box.quiz{break-inside:auto}.box li{break-inside:avoid}
.box.story{font-size:10.8pt}.box.can ul,.box.quiz ol{margin-bottom:2mm}
.box.can ul{list-style:none;padding-left:0}.box.can li:before{content:"☐ ";color:var(--b);font-family:"DejaVu Sans"}
.quizlink{font-size:8.6pt;color:var(--muted);break-after:avoid}
.formula{font:500 15pt/1.5 Ubuntu,"DejaVu Sans",sans-serif;text-align:center;color:#fff;background:var(--panel);border-radius:2mm;padding:3.5mm;margin:0 0 3mm;white-space:pre-wrap;break-inside:avoid;
 border-top:1px solid var(--c);border-bottom:1px solid var(--c)}
.flow{display:flex;align-items:stretch;gap:1.4mm;margin:0 0 3.5mm;break-inside:avoid;flex-wrap:wrap}
.flow>div{flex:1 1 24mm;background:var(--panel2);border:1px solid color-mix(in srgb,var(--c) 55%,transparent);border-radius:2mm;padding:2.4mm 2.6mm;text-align:center;font-weight:700;color:#fff;font-size:9.8pt;line-height:1.32}
.flow small,.layers small{display:block;font-weight:400;color:var(--muted);font-size:8.3pt;margin-top:.7mm}
.flow>span{align-self:center;color:var(--c);font-size:13pt;font-weight:700}
.back{border:1.5px dashed var(--c);border-top:0;border-radius:0 0 2mm 2mm;margin:-2.4mm 6mm 4mm;padding:1.6mm;text-align:center;font-size:8.8pt;color:var(--c);break-before:avoid;break-inside:avoid}
.layers{margin:0 0 4mm;break-inside:avoid}.layers div{background:var(--panel2);border-left:4px solid var(--b);border-radius:1.4mm;padding:2mm 4mm;margin-bottom:1mm;font-weight:700;color:#fff}
.arr{margin:0 0 4mm;break-inside:avoid;overflow:hidden}.arr .r{display:flex;justify-content:center}
.arr .r span{width:11mm;text-align:center;font-size:8pt;color:var(--muted);min-height:4mm}.arr .v span{border:1px solid #46533f;background:var(--panel2);color:#fff;font:700 11pt/9mm "Ubuntu Mono",monospace;margin-right:-1px}
.arr .v span.h{background:var(--c);color:#0a0c0a}.arr .p span{color:var(--c);font-weight:700;font-size:8.6pt}.arr .cap{text-align:center;color:var(--c);font-weight:700;font-size:8.6pt}
.bars{margin:0 0 4mm;break-inside:avoid;font-size:9.2pt}.bars div{display:flex;align-items:center;margin-bottom:1.2mm}
.bars b{width:46mm;flex:none;font-weight:400;color:var(--text);padding-right:3mm;text-align:right}.bars i{display:block;height:4.6mm;background:var(--c);border-radius:0 1mm 1mm 0}.bars i{flex:none}.bars u{text-decoration:none;color:var(--muted);margin-left:2mm;flex:1;line-height:1.25}
.fig{margin:0 0 4mm;text-align:center;break-inside:avoid}.fig svg{max-width:100%;height:auto}.fig text{font-family:Ubuntu,sans-serif}
img{max-width:100%}
.ans h3{color:var(--c);margin:3.4mm 0 1mm;font-size:10.6pt}.ans ol{font-size:9.4pt;color:#cbd5c5;margin-bottom:1mm}.ans li{margin-bottom:.6mm}
"""
PHONE = """
.tight{line-height:1.47}.tight p{margin-bottom:1.9mm}.tight li{margin-bottom:.5mm}.tight .box,.tight pre{margin-bottom:2.4mm}
@page{size:100mm 200mm;margin:7mm 6mm 10mm}
body{font-size:10.6pt;line-height:1.55}.cover,.part{height:199.5mm;padding:12mm 9mm}.cover h1{font-size:30pt}.cover h2{font-size:13pt}.cover .blurb{font-size:10pt;margin-top:4mm}
.cover{padding-bottom:7mm}.cover .facts{gap:1mm 5mm}.cover .facts b{font-size:11pt}.cover .facts span{font-size:7.4pt}.cover .note{font-size:5.8pt;margin-top:2mm}
.cover.low{padding-top:10mm}.cover.low .tag{font-size:6.2pt;letter-spacing:1.4px}.cover.low h1{font-size:25pt;margin:3mm 0 2mm}.cover.low h2{font-size:11.5pt}.cover.low .blurb{font-size:8.8pt;margin-top:3mm}.cover img{top:auto;bottom:0;height:62%}.cover:after,.cover.low:after{background:linear-gradient(180deg,#050705 0,#050705 38.5%,#05070500 56%,#05070500 74%,#050705d8 84%,#050705f2 100%)}
.cover.low img{height:56%;bottom:12%}.cover.low:after{background:linear-gradient(180deg,#050705 0,#050705 32%,#05070500 44%,#05070500 78%,#050705 87%,#050705 100%)}
.part h1{font-size:25pt}.part ol{font-size:9.6pt;margin-top:4mm}.part ol li{margin-bottom:1mm}.part p{font-size:11pt}
.chap>h1{font-size:19pt}.chap h2{font-size:13.5pt}pre{font-size:8.5pt;padding:2.4mm 2.6mm}table{font-size:8.3pt}th,td{padding:1.1mm 1.3mm;overflow-wrap:anywhere}
.flow{flex-direction:column}.flow>div{flex:none}.flow>span{transform:rotate(90deg);line-height:1}.back{margin-top:0;border-top:1.5px dashed var(--c);border-radius:2mm}
.box{padding:2.4mm 3mm .8mm}.formula{font-size:11.5pt}.bars b{width:29mm;font-size:8pt}.arr .r span{width:8mm}.arr .v span{font-size:9.5pt;line-height:7.4mm}.toc h3 small{float:none;display:block}
"""

ART = {"robotics": ("robot.jpg", "50% 100%"), "python": ("blocks.jpg", "46% 100%")}  # cover pictures, made by art/robot.py and art/blocks.py: file, and which part the narrow phone page shows


WIDTH = {"room": 172.5, "biggest": 9.3, "code": 8.2, "out": 7.4}  # A4: mm for one code line, normal and smallest letters in points; page() sets it


def fit(text: str, kind: str) -> tuple[str, str]:
    """Make long code lines fit: smaller letters down to a limit, and a comment at the end of a still longer line moves above it."""
    chars = lambda size: int(WIDTH["room"] / 25.4 * 72 / (size / 2)) - 1
    if kind == "code":
        lines = []
        for line in text.split("\n"):
            m = re.match(r"(\s*)(\S.*?)\s{2,}(# .*)$", line)
            if m and len(line) > chars(WIDTH["code"]) and m[2].count('"') % 2 == 0:
                lines += [m[1] + m[3], m[1] + m[2]]
            else:
                lines.append(line)
        text = "\n".join(lines)
    longest = max(map(len, text.split("\n")))
    size = WIDTH["biggest"]
    while size > WIDTH[kind] and longest > chars(size):
        size = round(size - .1, 1)
    return text, "" if size == WIDTH["biggest"] else f' style="font-size:{size}pt"'


def code(text: str, lang: str) -> str:
    text, small = fit(text, "code")
    lexer = {"python": "python", "py": "python", "sh": "bash", "cpp": "cpp", "yaml": "yaml", "json": "json", "usda": "text", "docker": "docker", "c": "c", "xml": "xml"}.get(lang, "text")
    body = highlight(text, get_lexer_by_name(lexer), HtmlFormatter(nowrap=True)).rstrip("\n")
    cls = "sh" if lang == "sh" else "code"
    return f'<pre class="{cls}{" long" if text.count(chr(10)) > 42 else ""}"{small}>{body}</pre>'


def flow(text: str) -> str:
    items, back = [], ""
    for line in text.strip().splitlines():
        if line.startswith("~"):
            back = f'<div class="back">↺ {inline(line[1:].strip())}</div>'
            continue
        t, _, s = line.partition("|")
        items.append(f"<div>{inline(t.strip())}<small>{inline(s.strip())}</small></div>")
    return f'<div class="flow">{"<span>→</span>".join(items)}</div>{back}'


def layers(text: str) -> str:
    out = []
    for i, line in enumerate(text.strip().splitlines()):
        t, _, s = line.partition("|")
        out.append(f'<div style="--b:var(--{COLOURS[i % len(COLOURS)]})">{inline(t.strip())}<small>{inline(s.strip())}</small></div>')
    return f'<div class="layers">{"".join(out)}</div>'


def array(text: str) -> str:
    out = []
    for line in text.strip().splitlines():
        cells, hot, ptr = ([p.strip() for p in line.split("|")] + ["", ""])[:3]
        vals = cells.split()
        hi = {int(h) for h in hot.replace(" ", "").split(",") if h}
        under = {}
        words = [p for p in ptr.split() if "=" not in p]
        for p in ptr.split():
            name, _, i = p.partition("=")
            if i:
                under.setdefault(int(i), []).append(name)
        row = lambda cls, f: f'<div class="r {cls}">' + "".join(f(i) for i in range(len(vals))) + "</div>"
        out.append('<div class="arr">' + row("", lambda i: f"<span>{i}</span>")
                   + row("v", lambda i: f'<span class="{"h" if i in hi else ""}">{html.escape(vals[i])}</span>')
                   + (row("p", lambda i: f"<span>{'↑' + ','.join(under[i]) if i in under else ''}</span>") if under else "")
                   + (f'<div class="cap">{html.escape(" ".join(words))}</div>' if words else "") + "</div>")
    return "".join(out)


def tree(text: str) -> str:
    spec, _, hot = text.strip().partition("|")
    vals, hi = spec.split(), {h.strip() for h in hot.split(",")}
    depth = len(vals).bit_length()
    w, dy = max(460, 34 * 2 ** (depth - 1)), 46
    pos = {}
    for i in range(len(vals)):
        lvl = (i + 1).bit_length() - 1
        n = 2 ** lvl
        pos[i] = (w * ((i + 1 - n) + .5) / n, 22 + lvl * dy)
    lines = "".join(f'<line x1="{pos[(i - 1) // 2][0]:.0f}" y1="{pos[(i - 1) // 2][1]}" x2="{pos[i][0]:.0f}" y2="{pos[i][1]}" stroke="#59684f" stroke-width="2"/>'
                    for i in range(1, len(vals)) if vals[i] != "_")
    dots = "".join(f'<circle cx="{pos[i][0]:.0f}" cy="{pos[i][1]}" r="15" fill="{"var(--c)" if v in hi else "#1b211a"}" stroke="var(--c)" stroke-width="2"/>'
                   f'<text x="{pos[i][0]:.0f}" y="{pos[i][1] + 4.5}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{"#0a0c0a" if v in hi else "#fff"}">{html.escape(v)}</text>'
                   for i, v in enumerate(vals) if v != "_")
    return f'<div class="fig"><svg viewBox="0 0 {w} {22 + (depth - 1) * dy + 22}" width="{w}">{lines}{dots}</svg></div>'


def bars(text: str) -> str:
    rows = [([p.strip() for p in line.split("|")] + ["", ""])[:3] for line in text.strip().splitlines()]
    top = max(float(r[1]) for r in rows)
    return '<div class="bars">' + "".join(
        f'<div><b>{inline(a)}</b><i style="width:{46 * float(v) / top:.1f}%"></i><u>{inline(t or v)}</u></div>' for a, v, t in rows) + "</div>"


def inline(text: str) -> str:
    out = markdown.markdown(re.sub(r"^(\d+)\. ", r"\1\\. ", text))  # an answer such as "4. Because" is no list
    return re.sub(r"^<p>|</p>$", "", out)


FENCES = {"flow": flow, "layers": layers, "array": array, "tree": tree, "bars": bars,
          "formula": lambda t: f'<div class="formula">{html.escape(t.strip(), quote=False)}</div>',
          "svg": lambda t: f'<div class="fig">{t}</div>',
          "out": lambda t: f'<pre class="out"{fit(t, "out")[1]}>{html.escape(t, quote=False)}</pre>'}


def parse_quiz(text: str) -> list[tuple[str, str]]:
    pairs, cur = [], None
    for line in text.strip().splitlines():
        if line.startswith("Q:"):
            cur = [line[2:].strip(), ""]
            pairs.append(cur)
        elif line.startswith("A:"):
            cur[1] = line[2:].strip()
        elif line.strip():
            i = 1 if cur[1] else 0
            cur[i] += " " + line.strip()
    assert all(q and a for q, a in pairs), pairs
    return [(q, a) for q, a in pairs]


def render(text: str, answers: list | None = None, anchor: str = "") -> str:
    """Markdown with our extra blocks -> HTML."""
    stash: list[str] = []

    def keep(h: str) -> str:
        stash.append(h)
        return f"\n\nSTASH{len(stash) - 1}HSATS\n\n"

    def fence(m: re.Match) -> str:
        lang, body = m.group(1).strip(), m.group(2)
        return keep(FENCES[lang](body) if lang in FENCES else code(body, lang or "text"))

    text = re.sub(r"^```([^\n]*)\n(.*?)\n?^```\s*$", fence, text, flags=re.S | re.M)

    def box(m: re.Match) -> str:
        kind, title, body = m.group(1), m.group(2).strip(), m.group(3)
        icon, default, colour = BOXES[kind]
        if kind == "quiz":
            pairs = parse_quiz(body)
            answers.append((anchor, pairs))
            inner = f'<p class="quizlink">Answer first, then <a href="#ans-{anchor}">look at the answers at the end of the book</a>.</p><ol>' + "".join(f"<li>{inline(q)}</li>" for q, _ in pairs) + "</ol>"
        else:
            inner = markdown.markdown(body, extensions=["tables", "sane_lists"])
        big = " long" if len(body) > 1500 else ""
        return keep(f'<div class="box {kind}{big}" style="--b:var(--{colour})"><div class="t">{icon} {inline(title or default)}</div>{inner}</div>')

    text = re.sub(r"^::: *(\w+)([^\n]*)\n(.*?)^:::\s*$", box, text, flags=re.S | re.M)
    out = markdown.markdown(text, extensions=["tables", "sane_lists"])
    for _ in range(3):  # a box may hold a stashed fence
        out = re.sub(r"<p>\s*STASH(\d+)HSATS\s*</p>|STASH(\d+)HSATS", lambda m: stash[int(m.group(1) or m.group(2))], out)
    assert "STASH" not in out
    return re.sub(r"<t[dh][^>]*>.*?</t[dh]>", lambda m: m.group(0).replace(r"\|", "|"), out, flags=re.S)


def chapters(book: str) -> list[dict]:
    out = []
    for f in sorted((HERE / book).glob("[0-9]*.md")):
        text = f.read_text(encoding="utf-8")
        m = re.match(r"# (.+?)\n+> (.+?)\n(.*)", text, flags=re.S)
        assert m, f"{f.name}: needs '# title' and '> one line'"
        out.append(dict(no=int(f.name[:2]), id=f"c{f.name[:2]}", title=m.group(1).strip(), line=m.group(2).strip(), text=m.group(3), words=len(text.split())))
    return out


def news(book: str) -> str:
    """The page "What's new": the newest entries of books/<book>/CHANGES.md."""
    f = HERE / book / "CHANGES.md"
    if not f.exists():
        return ""
    entries = re.split(r"^(?=## )", f.read_text(encoding="utf-8"), flags=re.M)[1:]
    return (f'<section class="toc news"><h2>What’s new in this book</h2><p>This book grows. Every improvement gets a line here, newest first. '
            f'A topic is missing, too short or hard to follow? It goes on the wish list <b>books/TOPICS.md</b>, and into the next edition.</p>'
            + "".join(render(e) for e in entries[:12]) + "</section>")


def page(book: str, pages: dict, phone: bool, tight: frozenset = frozenset()) -> tuple[str, list]:
    b, chs, answers, body, toc = BOOKS[book], chapters(book), [], [], []
    WIDTH.update({"room": 82, "biggest": 8.5, "code": 6.8, "out": 5.6} if phone else {"room": 172, "biggest": 9.3, "code": 8.2, "out": 7.4})
    for i, (name, lo, hi, level) in enumerate(b["parts"]):
        mine = [c for c in chs if lo <= c["no"] <= hi]
        if not mine:
            continue
        col = f"--c:var(--{COLOURS[i % len(COLOURS)]})"
        toc.append(f'<div style="{col}"><h3>{name}<small>{level}</small></h3>' + "".join(
            f'<a href="#{c["id"]}"><b>{c["no"]}</b>{inline(c["title"])}<i></i><u>{pages.get(c["id"], "")}</u></a>' for c in mine) + "</div>")
        if i:
            body.append(f'<section class="part" style="{col}"><div class="no">PART {i}</div><h1>{name}</h1><p>{level}</p><ol>'
                        + "".join(f'<li><b>{c["no"]}</b>{inline(c["title"])}</li>' for c in mine) + "</ol></section>")
        for c in mine:
            body.append(f'<section class="chap{" tight" if c["id"] in tight else ""}" id="{c["id"]}" style="{col}"><div class="no">CHAPTER {c["no"]}</div><h1>{inline(c["title"])}</h1>'
                        f'<div class="top"><blockquote>{inline(c["line"])}</blockquote></div>{render(c["text"], answers, c["id"])}</section>')
    names = {c["id"]: c for c in chs}
    body.append('<section class="chap ans" id="answers" style="--c:var(--blue)"><div class="no">THE END OF THE BOOK</div><h1>Answers to all quizzes</h1><div class="top"></div>' + "".join(
        f'<h3 id="ans-{a}"><a href="#{a}" style="color:inherit">Chapter {names[a]["no"]} · {inline(names[a]["title"])}</a></h3><ol>' + "".join(f"<li>{inline(x)}</li>" for _, x in p) + "</ol>"
        for a, p in answers) + "</section>")
    toc.append(f'<div style="--c:var(--blue)"><h3>At the end</h3><a href="#answers"><b>✓</b>Answers to all quizzes<i></i><u>{pages.get("answers", "")}</u></a></div>')
    words = sum(c["words"] for c in chs)
    quiz = sum(len(p) for _, p in answers)
    css = CSS.replace("BOOKTITLE", b["title"] + " · " + TODAY) + HtmlFormatter(style="monokai", nobackground=True).get_style_defs("pre") + (PHONE if phone else "")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{b["title"]}</title><style>{css}</style></head><body>
<section class="cover{' low' if book == "python" else ''}"><img src="{(HERE / "art" / ART[book][0]).as_uri()}" style="object-position:{ART[book][1]}"><div><div class="tag">{b["tag"]}</div><h1>{b["title"]}</h1><h2>{b["sub"]}</h2><p class="blurb">{b["blurb"]}</p></div>
<div><div class="facts"><div><b>{len(chs)}</b><span>chapters</span></div><div><b>{round(words / 1000)}k</b><span>words</span></div><div><b>{quiz}</b><span>quiz questions</span></div><div><b>{TODAY}</b><span>this edition</span></div></div>
<p class="note">{NOTE}</p></div></section>
<nav class="toc" id="toc"><h2>Contents</h2>{"".join(toc)}</nav>{news(book)}{"".join(body)}</body></html>""", chs


def to_pdf(doc: str, out: pathlib.Path, tmp: str) -> None:
    f = pathlib.Path(tmp) / (out.stem + ".html")
    f.write_text(doc, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--user-data-dir={tmp}/profile-{out.stem}",
                    f"--print-to-pdf={out}", f.as_uri()], check=True, capture_output=True, timeout=600)


def find_pages(pdf: pathlib.Path, chs: list[dict]) -> dict:
    text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout.split("\f")
    found = {}
    for n, t in enumerate(text, 1):
        head = t.strip()[:60]
        m = re.match(r"CHAPTER (\d+)\b", head)
        if m:
            found.setdefault(f"c{int(m.group(1)):02d}", n)
        elif head.startswith("THE END OF THE BOOK"):
            found["answers"] = n
    return found


def nearly_empty(pdf: pathlib.Path, pages: dict) -> set:
    """Chapters whose last page holds only a line or two: they are set a little tighter in the next pass."""
    text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout.split("\f")
    thin = [n for n, t in enumerate(text[:-1], 1) if len(t.split()) < 45]
    return {max((p, c) for c, p in pages.items() if p <= n)[1] for n in thin if n > min(pages.values())}


def squeeze(out: pathlib.Path) -> None:
    """Pack the finished PDF tighter, without losing anything (about 17 MB become 7 MB)."""
    import pikepdf
    with pikepdf.open(out, allow_overwriting_input=True) as pdf:
        pdf.save(out, object_stream_mode=pikepdf.ObjectStreamMode.generate, compress_streams=True, recompress_flate=True)


def build(book: str, phone: bool, quick: bool) -> str:
    out = OUT / f"{BOOKS[book]['stem']}{'-Phone' if phone else ''}.pdf"
    pages, tight = {}, set()
    with tempfile.TemporaryDirectory() as tmp:
        for turn in range(1 if quick else 3):  # 1: where does everything land, 2: close nearly empty pages, 3: right page numbers
            doc, chs = page(book, pages, phone, frozenset(tight))
            to_pdf(doc, out, tmp)
            pages = find_pages(out, chs)
            if turn == 0:
                tight = nearly_empty(out, pages)
    squeeze(out)
    n = subprocess.run(["pdfinfo", str(out)], capture_output=True, text=True).stdout
    missing = [c["no"] for c in chs if c["id"] not in pages]
    return f"{out.name}: {re.search(r'Pages: +(\d+)', n).group(1)} pages, {out.stat().st_size / 1e6:.1f} MB" + (f", no page found for chapters {missing}" if missing else "")


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    quick = "--quick" in sys.argv
    OUT.mkdir(exist_ok=True)
    books = [a for a in sys.argv[1:] if not a.startswith("-")] or [b for b in BOOKS if chapters(b)]
    with ProcessPoolExecutor(4) as pool:  # each edition is its own job
        for job in [pool.submit(build, b, phone, quick) for b in books for phone in ([False] if quick else [False, True])]:
            print(job.result(), flush=True)
