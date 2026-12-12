#!/usr/bin/env python3
"""Gera site/ com galeria de protótipos e página de aprendizados."""
import json, shutil, pathlib, re, html
import markdown
root = pathlib.Path(__file__).resolve().parent.parent
out = root / "site"
shutil.rmtree(out, ignore_errors=True); out.mkdir()
CSS = "body{font-family:system-ui,sans-serif;max-width:960px;margin:2rem auto;padding:0 1rem;color:#111}a{color:#0a58ca}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1rem}.c{border:1px solid #ddd;border-radius:10px;padding:1rem}.t{font-size:.8rem;color:#666}nav a{margin-right:1rem}"
def page(title, body, prefix=""):
    return f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><style>{CSS}</style><nav><a href="{prefix}index.html">Protótipos</a><a href="{prefix}learnings/index.html">Aprendizados</a></nav>{body}</html>'
def front(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m: return {}, text
    meta = {}
    for l in m.group(1).splitlines():
        if ":" in l:
            k, v = l.split(":", 1); meta[k.strip()] = v.strip().strip("[]")
    return meta, m.group(2)
cards = []
for d in sorted((root / "prototypes").iterdir(), reverse=True):
    if not (d / "meta.json").exists(): continue
    m = json.loads((d / "meta.json").read_text())
    shutil.copytree(d, out / "prototypes" / d.name)
    tags = " ".join(f"#{t}" for t in m.get("tags", []))
    cards.append((m.get("date", ""), f'<div class="c"><h3><a href="prototypes/{d.name}/index.html">{html.escape(m["title"])}</a></h3><p>{html.escape(m.get("summary",""))}</p><div class="t">{m.get("date","")} {html.escape(tags)}</div></div>'))
cards.sort(reverse=True)
(out / "index.html").write_text(page("Protótipos", "<h1>Protótipos</h1><div class='g'>" + "".join(c for _, c in cards) + "</div>"))
(out / "learnings").mkdir()
items = []
for f in sorted((root / "learnings").glob("2*.md"), reverse=True):
    meta, body = front(f.read_text())
    title = meta.get("title", f.stem)
    (out / "learnings" / f"{f.stem}.html").write_text(page(title, f"<h1>{html.escape(title)}</h1><p class='t'>{meta.get('date','')}</p>" + markdown.markdown(body), "../"))
    items.append(f'<li><a href="{f.stem}.html">{html.escape(title)}</a> <span class="t">{meta.get("date","")}</span></li>')
(out / "learnings" / "index.html").write_text(page("Aprendizados", "<h1>Aprendizados</h1><ul>" + "".join(items) + "</ul>", "../"))
# índice em markdown para navegar direto no GitHub
(root / "learnings" / "INDEX.md").write_text("# Índice de aprendizados\n\n" + "\n".join(f"- [{re.search(r'title: (.*)', f.read_text()).group(1) if 'title:' in f.read_text() else f.stem}]({f.name})" for f in sorted((root/'learnings').glob('2*.md'), reverse=True)) + "\n")
print("Site gerado em", out)
