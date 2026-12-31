# Sakuranya Notes

一个面向中文阅读的个人静态博客。基础样式使用 [Simple.css](https://github.com/kevquirk/simple.css)，许可证见 `theme/LICENSE`。

## 本地预览

需要 Python 3.10 或更新版本，无需安装第三方依赖。

```bash
python3 build.py
python3 -m http.server 8000 --directory _site
```

打开 http://localhost:8000 。

## 编辑内容

- `site.json` 保存站点名称和描述。
- `posts.json` 保存文章标题、日期、分类、摘要和正文段落。每篇文章使用唯一的英文短名 `slug`。
- `theme/site.css` 和 `theme/orbit.svg` 提供站点视觉样式。
- `CNAME` 保存原有自定义域名，构建时会复制到输出目录。

推送到 main 或 master 后，GitHub Actions 构建并发布 `_site`。GitHub Pages 的构建来源应设为 GitHub Actions。生成目录无需提交。

文章为根据项目技术方向编写的示例手记，可继续修改。发布前请检查内容是否适合公开。

## 根目录页面同步

修改文章或站点后，运行 `python3 build.py --sync-root`，并提交生成的根目录页面。GitHub Actions 仍从 `_site` 发布。
