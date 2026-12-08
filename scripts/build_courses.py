#!/usr/bin/env python3
"""Publish only the reviewed files explicitly named in courses/manifest.json."""
import html
import json
import os
import shutil
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit, urlunsplit

import markdown
from bs4 import BeautifulSoup
from markdown.extensions.toc import slugify_unicode

ALLOWED_SUFFIXES = {'.md', '.rs', '.toml', '.lock', '.txt', '.patch', '.csv', '.json'}


def manifest_files(source):
    source = Path(source)
    material = source / 'materials'
    entries = json.loads((source / 'manifest.json').read_text(encoding='utf-8'))['files']
    if not isinstance(entries, list) or not entries:
        raise ValueError('发布清单必须是非空文件列表')
    if material.is_symlink():
        raise ValueError('materials 不能是符号链接')
    checked = []
    for entry in entries:
        if not isinstance(entry, str):
            raise ValueError('发布路径必须是字符串')
        relative = PurePosixPath(entry)
        if (relative.is_absolute() or '..' in relative.parts or '\\' in entry
                or str(relative) != entry or relative.suffix not in ALLOWED_SUFFIXES
                or any(part.startswith('.') or part in {'local', 'target', 'build', 'out'}
                       for part in relative.parts)):
            raise ValueError(f'不允许发布此路径：{entry}')
        current = material
        for part in relative.parts:
            current = current / part
            if current.is_symlink():
                raise ValueError(f'不发布符号链接：{entry}')
        if not current.is_file() or current.stat().st_size > 10 * 1024 * 1024:
            raise ValueError(f'文件不存在或超过 10 MiB：{entry}')
        checked.append(entry)
    if len(checked) != len(set(checked)):
        raise ValueError('发布清单含重复文件')
    return checked


def render(text, destination, site_root):
    converter = markdown.Markdown(
        extensions=['tables', 'fenced_code', 'toc', 'sane_lists', 'md_in_html'],
        extension_configs={'toc': {'slugify': slugify_unicode, 'toc_depth': '2-3'}},
    )
    # Legacy teaching notes have details blocks without Markdown's opt-in flag.
    text = text.replace('<details>', '<details markdown="1">')
    soup = BeautifulSoup(converter.convert(text), 'html.parser')
    for anchor in soup.select('a[href]'):
        parts = urlsplit(anchor['href'])
        if not parts.scheme and not parts.netloc and parts.path.endswith('.md'):
            anchor['href'] = urlunsplit(parts._replace(path=parts.path[:-3] + '.html'))
    for table in soup.find_all('table'):
        scroll = soup.new_tag('div', attrs={'class': 'table-scroll', 'tabindex': '0',
                                         'role': 'region', 'aria-label': '表格，可左右滚动'})
        table.wrap(scroll)
    title = soup.h1.get_text() if soup.h1 else destination.stem
    rel = lambda path: Path(os.path.relpath(site_root / path, destination.parent)).as_posix()
    source_name = destination.with_suffix('.md').name
    return f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · LearnEverything</title>
<link rel="stylesheet" href="{rel('courses/styles.css')}"></head>
<body><a class="skip" href="#content">跳到正文</a>
<header><a class="brand" href="{rel('index.html')}">LearnEverything.</a>
<nav aria-label="课程导航"><a href="{rel('inference/index.html')}">推理引擎</a>
<a href="{rel('system-performance/index.html')}">系统性能</a>
<a href="{rel('courses/materials/README.html')}">全部材料</a></nav></header>
<main id="content" class="document"><p class="source-link"><a href="{html.escape(source_name, quote=True)}">查看 / 下载 Markdown 原文</a></p>
<details class="toc-box"><summary>本页目录</summary>{converter.toc}</details>
<article>{soup}</article></main>
<footer>LearnEverything · 公开课程与技术案例。个人学习记录保存在本地。</footer>
</body></html>'''


def build(source, output):
    source, output = Path(source), Path(output)
    entries = manifest_files(source)  # Validate everything before writing output.
    if source.resolve() == output.resolve() or source.resolve() in output.resolve().parents:
        raise ValueError('输出必须位于课程源目录之外')
    if output.resolve() in source.resolve().parents:
        raise ValueError('输出不能是课程源目录的祖先')
    if output.exists():
        shutil.rmtree(output)
    output.mkdir(parents=True)
    for name in ('index.html', 'styles.css'):
        file = source / name
        if file.is_file() and not file.is_symlink():
            shutil.copy2(file, output / name)
    for entry in entries:
        original = source / 'materials' / entry
        copy = output / 'materials' / entry
        copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(original, copy)
        if original.suffix == '.md':
            destination = copy.with_suffix('.html')
            destination.write_text(render(original.read_text(encoding='utf-8'), destination,
                                          output.parent), encoding='utf-8')
    print(f'Published /courses/: {len(entries)} reviewed source files')


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    build(root / 'courses', root / '_site/courses')
