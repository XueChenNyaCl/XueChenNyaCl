from pathlib import Path
from html import escape
import json
import shutil
import sys

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "_site"
site = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
posts = sorted(json.loads((ROOT / "posts.json").read_text(encoding="utf-8")), key=lambda p: p["date"], reverse=True)
if len({p["slug"] for p in posts}) != len(posts):
    raise ValueError("Duplicate post slug")
for p in posts:
    if not p["slug"].replace("-", "").isalnum():
        raise ValueError("Invalid post slug")

def e(value):
    return escape(str(value), quote=True)

def write(path, text):
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")

def shell(title, body, active="home", prefix=""):
    links = [("home", "index.html", "首页"), ("archive", "archive.html", "文章"), ("about", "about.html", "关于")]
    nav = "".join(f'<a href="{prefix}{url}"' + (' aria-current="page"' if key == active else '') + f'>{label}</a>' for key, url, label in links)
    return f"""<!doctype html>
<html lang="{e(site['language'])}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{e(site['description'])}">
<title>{e(title)} · {e(site['title'])}</title>
<link rel="stylesheet" href="{prefix}theme/simple.css">
<link rel="stylesheet" href="{prefix}theme/site.css">
<script defer src="{prefix}theme/site.js"></script>
</head>
<body>
<a class="skip" href="#main">跳至正文</a>
<header class="site-header"><div class="header-inner">
<a class="brand" href="{prefix}index.html"><span class="brand-mark" aria-hidden="true">✳</span><span>{e(site['title'])}</span></a>
<nav aria-label="主导航">{nav}</nav>
</div></header>
<main id="main">{body}</main>
<footer class="site-footer"><div class="footer-inner"><span>✳ &nbsp;{e(site['title'])}</span><span>写下思考，保留过程。</span></div></footer>
</body></html>"""

def row(p, prefix=""):
    return f"""<article class="post-row" data-search="{e(p['title']+' '+p['category']+' '+p['summary'])}">
<div class="post-meta"><span class="tag">{e(p['category'])}</span><time datetime="{e(p['date'])}">{e(p['date'])}</time></div>
<div class="post-info"><h3><a href="{prefix}posts/{e(p['slug'])}.html">{e(p['title'])}</a></h3><p>{e(p['summary'])}</p></div>
<a class="arrow" href="{prefix}posts/{e(p['slug'])}.html" aria-label="阅读 {e(p['title'])}">↗</a></article>"""

hero = f"""<section class="hero">
<div class="hero-copy"><div class="eyebrow"><span class="dot"></span> PERSONAL FIELD NOTES</div>
<h1>在代码与界面之间<br><em>写下灵感。</em></h1>
<p>这里收集关于交互设计、前端开发与个人建站的思考。把实验、细节和偶然的发现留在笔记里。</p>
<a class="primary-link" href="archive.html">浏览全部文章 <span aria-hidden="true">→</span></a></div>
<div class="hero-art"><img src="theme/orbit.svg" alt="月亮、轨道与代码窗口组成的抽象插画" width="480" height="360"></div>
</section>
<section class="latest"><div class="section-heading"><div><div class="eyebrow">THE NOTEBOOK</div><h2>最近的手记</h2></div><a class="text-link" href="archive.html">全部文章 →</a></div>
<div class="post-list">{''.join(row(p) for p in posts[:4])}</div></section>"""

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for source in (ROOT / "theme").rglob("*"):
    if source.is_file():
        target = OUT / source.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
write("index.html", shell("首页", hero))
archive = f"""<section class="inner-page"><div class="eyebrow">ARCHIVE</div><h1>文章归档</h1>
<p class="lead">按时间浏览所有手记。</p>
<label class="search-label" for="filter">筛选文章</label><input id="filter" type="search" placeholder="输入标题或分类" autocomplete="off">
<p id="filter-status" role="status" aria-live="polite"></p>
<div class="post-list">{''.join(row(p) for p in posts)}</div></section>"""
write("archive.html", shell("文章归档", archive, "archive"))
about = f"""<section class="inner-page prose"><div class="eyebrow">ABOUT</div><h1>关于这本手记</h1>
<p class="lead">你好，这里是 {e(site['title'])}。</p>
<h2>写些什么</h2><p>我对前端界面、交互动画和代码组织很感兴趣。这个空间用来记录开发过程中的想法，以及把一个页面逐步做得更清楚的尝试。</p>
<h2>关于本站</h2><p>本站由静态页面组成，使用 Simple.css 作为基础样式，并针对中文阅读和个人手记的版式进行了调整。</p>
</section>"""
write("about.html", shell("关于", about, "about"))
for p in posts:
    sections = "".join(f"<h2>{e(h)}</h2><p>{e(t)}</p>" for h,t in p["sections"])
    body = f"""<article class="inner-page prose"><a class="back" href="../archive.html">← 返回文章归档</a>
<div class="post-meta"><span class="tag">{e(p['category'])}</span><time datetime="{e(p['date'])}">{e(p['date'])}</time></div>
<h1>{e(p['title'])}</h1><p class="lead">{e(p['summary'])}</p>{sections}
<a class="back" href="../archive.html">← 返回文章归档</a></article>"""
    write("posts/" + p["slug"] + ".html", shell(p["title"], body, "archive", "../"))
if (ROOT / "CNAME").exists():
    shutil.copyfile(ROOT / "CNAME", OUT / "CNAME")
write(".nojekyll", "")
print(f"Built {len(posts)} posts in {OUT}")

if "--sync-root" in sys.argv:
    for name in ("index.html", "archive.html", "about.html"):
        shutil.copyfile(OUT / name, ROOT / name)
    (ROOT / "posts").mkdir(exist_ok=True)
    for page in (OUT / "posts").glob("*.html"):
        shutil.copyfile(page, ROOT / "posts" / page.name)
    print("Synchronized root pages")
