"""Joins every page into one self-contained HTML file, to look at the site before it is public.

python3 _source/preview.py SITE_DIR OUT.html
Page links become #names, because a single file has no folders. The videos stay outside, at their own paths.
"""
import sys, re, base64, pathlib, posixpath, mimetypes
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
here = pathlib.Path(__file__).parent.parent
PAGES = {p.parent.relative_to(src).as_posix().strip("."): p for p in sorted(src.rglob("index.html"))}
name = lambda path: "p-" + (path.replace("/", "-") or "home")
def data(rel):
    f = src / rel
    if not f.exists(): f = here / rel
    mime = {"woff2": "font/woff2", "webp": "image/webp", "vtt": "text/vtt"}.get(f.suffix[1:]) or mimetypes.guess_type(f.name)[0]
    return f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()
css = (here / "site.css").read_text().replace("assets/fonts/archivo.woff2", data("assets/fonts/archivo.woff2"))
# The viewer can force a theme with data-theme; the site itself follows the system.
dark = re.search(r"@media \(prefers-color-scheme:dark\)\{:root\{(.*?)\}\}", css, re.S).group(1)
light = re.search(r":root\{(.*?)\}", css, re.S).group(1)
css += f'\n:root[data-theme=light]{{{light}color-scheme:light}}\n:root[data-theme=dark]{{{dark}color-scheme:dark}}\n[data-page][hidden]{{display:none}}'
parts = []
for path, f in PAGES.items():
    body = re.search(r"<body>(.*)</body>", f.read_text(encoding="utf-8"), re.S).group(1)
    pre = name(path)
    def link(m):
        attr, url = m.group(1), m.group(2)
        if re.match(r"(https?:|mailto:|data:)", url): return m.group(0)
        if url.startswith("#"): return f'{attr}="#{pre}--{url[1:]}"'
        rel, _, frag = url.partition("#")
        target = posixpath.normpath(posixpath.join(path, rel)).strip("./") if rel else path
        if target in PAGES: return f'{attr}="#{name(target)}' + (f'--{frag}"' if frag else '"')
        if target.endswith(".mp4"): return f'src="{target}"'
        if attr != "href": return f'{attr}="{data(target)}"'
        if target.endswith(".pdf"): return 'href="#p-cv"'
        raise SystemExit(f"unknown link {url} in {path}")
    body = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{pre}--{m.group(1)}"', body)
    body = re.sub(r'\b(href|src|poster)="([^"]*)"', link, body)
    lang = "es" if path == "es" or path.startswith("es/") else "en"
    parts.append(f'<div data-page="{pre}" lang="{lang}"{"" if path == "" else " hidden"}>{body}</div>')
if len(sys.argv) > 3:  # the CV as pictures, since a page can't embed a PDF
    imgs = "".join(f'<img src="data:image/png;base64,{base64.b64encode(pathlib.Path(x).read_bytes()).decode()}" alt="CV" style="width:100%;margin-top:16px;border:1px solid #d9dcea">' for x in sys.argv[3:])
    parts.append(f'<div data-page="p-cv" lang="en" hidden><div class="wrap" style="max-width:900px;padding-block:20px"><a class="more" href="#p-home">Volver</a>{imgs}</div></div>')
js = """{const pages=[...document.querySelectorAll('[data-page]')];
const show=()=>{const h=decodeURIComponent(location.hash.slice(1)),id=h.split('--')[0];
const p=pages.find(x=>x.dataset.page===id)||pages.find(x=>x.dataset.page==='p-home');document.querySelectorAll('video').forEach(v=>v.pause());pages.forEach(x=>x.hidden=x!==p);document.documentElement.lang=p.lang;
const t=h.includes('--')&&document.getElementById(h);t?t.scrollIntoView():scrollTo(0,0)};
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;e.preventDefault();
if(location.hash===a.getAttribute('href'))show();else location.hash=a.getAttribute('href')});
addEventListener('hashchange',show);show()}"""
out.write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Portafolio de Carlos Rossi</title>
<meta name="claude:search" content="Private preview of a developer's portfolio website, in English and Spanish: a calendar of counted work days, project pages with illustrations, open source, experience and contact.">
<style>{css}</style></head><body>
{"".join(parts)}
<script>{js}</script></body></html>''', encoding="utf-8")
print(out, out.stat().st_size, "bytes,", len(parts), "pages")
