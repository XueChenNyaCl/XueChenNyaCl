# Sakuranya Notes

个人主页与技术手记，使用 Python 构建静态页面，使用本地 Marked 解析 Markdown。

## 本地构建

需要 Python 3.10+ 和 Node.js 20+。

```bash
python3 build.py --sync-root
python3 -m http.server 8000 --directory _site
```

打开 http://localhost:8000 查看。同步参数同时更新仓库根目录的静态页面。

## 写文章

在 `articles/` 下新建以英文短名命名的 Markdown 文件。文件开头填写标题、日期、分类和摘要。

```markdown
---
title: 文章标题
date: 2026-12-31
category: 开发笔记
summary: 一句话介绍文章
---

## 正文标题

在这里写正文，支持列表、链接、表格和代码围栏。
```

构建时 Marked 将正文转换为 HTML。文章由站点作者维护，可使用 Markdown 中的 HTML。

## 维护

`site.json` 保存站点名称。首页介绍在 `build.py` 中维护，样式位于 `theme/site.css`。修改内容后运行同步命令并提交生成的根目录页面。GitHub Actions 从 `_site` 部署。

Simple.css 和 Marked 的许可证分别保存在 `theme/LICENSE` 和 `tools/marked-LICENSE.md`。
