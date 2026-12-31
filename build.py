from pathlib import Path
from html import escape
import json
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "_site"
site = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))


def e(value):
    return escape(str(value), quote=True)


def read_article(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"Missing front matter in {path.name}")
    metadata, body = text[4:].split("\n---\n", 1)
    fields = {}
    for line in metadata.splitlines():
        key, sep, value = line.partition(":")
        if not sep:
            raise ValueError(f"Invalid metadata in {path.name}")
        fields[key.strip()] = value.strip()
    for key in ("title", "date", "category", "summary"):
        if not fields.get(key):
            raise ValueError(f"Missing {key} in {path.name}")
    if not path.stem.replace("-", "").isalnum():
        raise ValueError(f"Invalid article name {path.name}")
    return {**fields, "slug": path.stem, "body": body.strip()}


posts = sorted(
    (read_article(p) for p in (ROOT / "articles").glob("*.md")),
    key=lambda p: p["date"], reverse=True,
)
node = shutil.which("node") or shutil.which("node.exe")
if not node:
    raise SystemExit("需要 Node.js 20 或更新版本。")
rendered = subprocess.run(
    [node, "tools/render.mjs"],
    input=json.dumps([p["body"] for p in posts], ensure_ascii=False),
    cwd=ROOT, text=True, encoding="utf-8", capture_output=True, check=True,
)
for post, html in zip(posts, json.loads(rendered.stdout), strict=True):
    post["html"] = html


def write(name, text):
    target = OUT / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def shell(title, body, active="", prefix=""):
    links = [
        ("home", "index.html", "首页"),
        ("projects", "#projects" if active == "home" else "index.html#projects", "项目实践"),
        ("archive", "archive.html", "文章"),
    ]
    nav = "".join(
        f'<a data-nav="{key}" href="{prefix}{url}"' + (' aria-current="page"' if key == active else '') + f'>{label}</a>'
        for key, url, label in links
    )
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{e(site['description'])}">
<title>{e(title)} · {e(site['title'])}</title>
<link rel="icon" type="image/svg+xml" href="{prefix}theme/favicon.svg">
<link rel="stylesheet" href="{prefix}theme/simple.css">
<link rel="stylesheet" href="{prefix}theme/site.css">
<link rel="stylesheet" href="{prefix}theme/cinema.css">
<script defer src="{prefix}theme/site.js"></script>
</head>
<body>
<a class="skip" href="#main">跳至正文</a>
<header class="site-header"><div class="header-inner">
<a class="brand" href="{prefix}index.html"><span class="brand-mark" aria-hidden="true">S</span>{e(site['name'])}</a>
<nav aria-label="主导航">{nav}</nav>
</div></header>
<main id="main" class="page {'home-page' if active == 'home' else ''}">{body}</main>
<footer class="site-footer"><div class="footer-inner"><span>{e(site['title'])}</span><span>个人主页与技术手记</span></div></footer>
</body></html>"""


def row(p):
    return f"""<a class="post-row" href="posts/{e(p['slug'])}.html" data-search="{e(p['title']+' '+p['category']+' '+p['summary'])}">
<div class="post-info"><span class="category">{e(p['category'])}</span><h3>{e(p['title'])}</h3><p>{e(p['summary'])}</p></div>
<time datetime="{e(p['date'])}">{e(p['date'])}</time><span class="row-arrow" aria-hidden="true">↗</span>
</a>"""


home = f"""<section class="cinematic-hero">
<img class="scene-image" src="theme/night-rail.svg" width="1600" height="680" alt="">
<div class="scene-shade" aria-hidden="true"></div>
<div class="cinematic-content"><p class="intro-label">个人主页</p>
<h1>{e(site['name'])}<span class="name-dot">.</span></h1>
<p class="role">前端开发与交互设计</p>
<p class="intro-text">我关注界面如何呈现、交互如何反馈，以及代码如何组织。喜欢用 Vue 和 TypeScript 把想法做成可用的页面，在动效与阅读体验之间寻找平衡。</p>
<a class="primary-link" href="#projects">查看项目实践 <span aria-hidden="true">→</span></a>
</div></section>
<div class="home-content">
<section data-reveal class="resume-section" aria-labelledby="skills-title">
<div class="section-title"><h2 id="skills-title">技术与工具</h2></div>
<div class="skills-grid">
<div><h3>前端开发</h3><p>Vue 3 · TypeScript · HTML / CSS</p></div>
<div><h3>交互与动效</h3><p>GSAP · 组件状态 · 响应式布局</p></div>
<div><h3>工程与发布</h3><p>Vite · Git · Ubuntu / WSL</p></div>
</div></section>
<section data-reveal class="resume-section" id="projects" aria-labelledby="projects-title">
<div class="section-title"><h2 id="projects-title">项目实践</h2></div>
<div class="project-grid">
<a class="project-card" href="posts/static-publishing.html"><span class="project-kind">个人建站</span><h3>静态博客</h3><p>将文章内容与页面构建分开，使用 GitHub Pages 发布，保留清晰的阅读路径。</p><span class="card-action">阅读建站记录 <span aria-hidden="true">→</span></span></a>
<a class="project-card" href="posts/vue-components.html"><span class="project-kind">界面开发</span><h3>Vue 组件实践</h3><p>围绕组件职责、状态和事件整理实现方式，探索浮动窗口与交互反馈。</p><span class="card-action">阅读组件笔记 <span aria-hidden="true">→</span></span></a>
</div></section>
<section data-reveal class="resume-section latest" aria-labelledby="latest-title">
<div class="section-title"><h2 id="latest-title">最近的文章</h2><a class="text-link" href="archive.html">查看全部文章 →</a></div>
<div class="post-list">{''.join(row(p) for p in posts[:4])}</div></section>
</div>"""

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for source in (ROOT / "theme").rglob("*"):
    if source.is_file():
        target = OUT / source.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)

write("index.html", shell("个人主页", home, "home"))
archive = f"""<section class="inner-page"><h1>文章归档</h1>
<p class="lead">按时间浏览开发与设计手记。</p>
<label class="search-label" for="filter">搜索文章</label>
<input id="filter" type="search" placeholder="输入标题或分类" autocomplete="off">
<p id="filter-status" role="status" aria-live="polite"></p>
<div class="post-list">{''.join(row(p) for p in posts)}</div></section>"""
write("archive.html", shell("文章归档", archive, "archive"))
about = f"""<section class="inner-page prose"><h1>关于</h1>
<p class="lead">你好，我是 {e(site['name'])}。</p>
<p>我关注前端开发、交互设计与静态建站。主页整理了我的技术方向和项目实践，文章记录具体的开发思考。</p>
<a class="back" href="index.html#projects">查看项目实践 →</a></section>"""
write("about.html", shell("关于", about))
for p in posts:
    body = f"""<article class="inner-page prose">
<a class="back" href="../archive.html">← 返回文章归档</a>
<div class="post-meta"><span>{e(p['category'])}</span><time datetime="{e(p['date'])}">{e(p['date'])}</time></div>
<h1>{e(p['title'])}</h1><p class="lead">{e(p['summary'])}</p>
<div class="article-body">{p['html']}</div>
<a class="back" href="../archive.html">← 返回文章归档</a></article>"""
    write("posts/" + p["slug"] + ".html", shell(p["title"], body, "archive", "../"))
if (ROOT / "CNAME").exists():
    shutil.copyfile(ROOT / "CNAME", OUT / "CNAME")
write(".nojekyll", "")
print(f"Built {len(posts)} Markdown articles in {OUT}")

if "--sync-root" in sys.argv:
    for name in ("index.html", "archive.html", "about.html"):
        shutil.copyfile(OUT / name, ROOT / name)
    (ROOT / "posts").mkdir(exist_ok=True)
    for page in (OUT / "posts").glob("*.html"):
        shutil.copyfile(page, ROOT / "posts" / page.name)
    print("Synchronized root pages")
