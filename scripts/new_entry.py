#!/usr/bin/env python3
import argparse, json, re, datetime, pathlib, unicodedata
root = pathlib.Path(__file__).resolve().parent.parent
def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
p = argparse.ArgumentParser()
p.add_argument("title"); p.add_argument("--tags", default=""); p.add_argument("--prompt", default="")
a = p.parse_args()
slug, today = slugify(a.title), datetime.date.today().isoformat()
tags = [t.strip() for t in a.tags.split(",") if t.strip()]
d = root / "prototypes" / slug; d.mkdir(parents=True, exist_ok=True)
(d / "meta.json").write_text(json.dumps({"title": a.title, "date": today, "summary": "", "tags": tags, "prompt": a.prompt}, ensure_ascii=False, indent=2))
(d / "index.html").touch()
t = (root / "templates/learning.md").read_text()
(root / "learnings" / f"{today}-{slug}.md").write_text(t.format(title=a.title, date=today, slug=slug, tags=", ".join(tags)))
print("Criado:", d)
