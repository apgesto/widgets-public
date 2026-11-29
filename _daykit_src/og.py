#!/usr/bin/env python3
"""Renders daykit/assets/og-<lang>.png (1200x630) with Playwright for Node.
Run after build.py:  python3 _daykit_src/og.py  (needs `node` with the `playwright` package)"""
import importlib.util, html, json, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build", ROOT / "_daykit_src" / "build.py")
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
css = (ROOT / "daykit/assets/site.css").read_text(encoding="utf-8")
icon = (ROOT / "daykit/assets/daykit-icon.png").as_uri()

jobs = []
tmp = Path(tempfile.mkdtemp())
for lang, t in b.LANGS.items():
    doc = f"""<!doctype html><html lang="{lang}" data-theme="light"><head><meta charset="utf-8"><style>{css}
    body{{margin:0;width:1200px;height:630px;overflow:hidden;background:linear-gradient(135deg,#fff6ef,#fbe3d6)}}
        .og{{display:grid;grid-template-columns:1fr 560px;gap:48px;align-items:center;height:100%;padding:0 64px}}
        .og h1{{font-size:50px;margin:18px 0 18px}} .og p{{font-size:26px;color:#6a5a51;margin:0}}
        .og .logo{{display:flex;align-items:center;gap:16px;font-size:34px;font-weight:700}}
        .og .board{{grid-template-columns:repeat(2,minmax(0,1fr))}} .og .w{{font-size:15px}}
        </style></head><body><div class="og"><div><div class="logo"><img src="{icon}" width="72" height="72">Daykit</div>
        <h1>{html.escape(t['og_title'].split(': ',1)[1][:1].upper() + t['og_title'].split(': ',1)[1][1:])}</h1><p>{html.escape(t['price'].split(' · ')[0])} · Microsoft Store</p></div>
        {b.board(t)}</div></body></html>"""
    src = tmp / f"og-{lang}.html"
    src.write_text(doc, encoding="utf-8")
    jobs.append([src.as_uri(), str(ROOT / f"daykit/assets/og-{lang}.png")])

JS = """
const { chromium } = require('playwright');
(async () => {
  const br = await chromium.launch();
  const pg = await br.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [src, out] of JSON.parse(process.argv[1])) { await pg.goto(src); await pg.screenshot({ path: out }); }
  await br.close();
})();
"""
subprocess.run(["node", "-e", JS, json.dumps(jobs)], check=True)
# 256 colours: ~50 KB instead of ~470 KB per image
from PIL import Image
for _, out in jobs:
    Image.open(out).convert("RGB").quantize(256, method=Image.MEDIANCUT).save(out, optimize=True)
print("ok")
