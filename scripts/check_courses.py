#!/usr/bin/env python3
"""Check course coverage, publication boundaries, dates and built local links."""
import re
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
from build_courses import manifest_files

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'courses'
SITE = ROOT / '_site'
PRIVATE = re.compile(r'/(?:home|Users|work)/|(?:profile|journal|reflections)/|'
                     r'(?i:ro\.serialno|androidboot\.serialno)\s*[=:]|'
                     r'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----')


def calendar(path, prefix, count, weeks, start):
    text = path.read_text(encoding='utf-8')
    headings = re.findall(r'^## (' + prefix + r'\d\d)[：:]', text, re.M)
    expected = [f'{prefix}{i:02}' for i in range(1, count + 1)]
    assert sorted(headings) == expected, f'{path.name}: 作业编号缺失或重复'
    table = text.split('## 日历索引', 1)[1].split('<a id=', 1)[0]
    rows = re.findall(r'^\|.*?(\d{4}-\d\d-\d\d) — (\d{4}-\d\d-\d\d).*?\|$', table, re.M)
    assert len(rows) == weeks, f'{path.name}: 日历行数不符'
    first = date.fromisoformat(start)
    for i, (begin, end) in enumerate(rows):
        assert date.fromisoformat(begin) == first + timedelta(weeks=i)
        assert date.fromisoformat(end) == first + timedelta(weeks=i, days=6)
    calendar_ids = re.findall(r'\[(' + prefix + r'\d\d)\b', table)
    assert sorted(calendar_ids) == expected, f'{path.name}: 日历没有覆盖全部作业'


def main():
    files = manifest_files(SOURCE)
    expected_outputs = {'index.html', 'styles.css'}
    for name in files:
        source = SOURCE / 'materials' / name
        text = source.read_text(encoding='utf-8')
        assert not PRIVATE.search(text), f'可能含私人路径或标识：{name}'
        output = SITE / 'courses/materials' / name
        assert output.read_bytes() == source.read_bytes(), f'发布副本不一致：{name}'
        expected_outputs.add('materials/' + name)
        if source.suffix == '.md':
            expected_outputs.add('materials/' + str(Path(name).with_suffix('.html')))
    actual_outputs = {p.relative_to(SITE / 'courses').as_posix()
                      for p in (SITE / 'courses').rglob('*') if p.is_file()}
    assert actual_outputs == expected_outputs, '站点含清单之外的文件或漏文件'

    material = SOURCE / 'materials'
    calendar(material / 'goals/Android推理引擎-周课表.md', 'W', 76, 60, '2026-11-30')
    calendar(material / 'goals/Android系统性能-周课表.md', 'P', 24, 24, '2026-12-14')
    for relative in files:
        p = Path(relative)
        if p.parts[0] != 'goals' or '课表' not in p.name:
            continue
        content = (material / relative).read_text(encoding='utf-8')
        # Every task retains its assigned reading, work, output and assessment.
        for section in re.split(r'^## [WP]\d\d[：:]', content, flags=re.M)[1:]:
            labels = (('阅读范围与停止位置', '本周任务', '提交', '作业/检阅问题', '通过依据')
                      if p.name == 'Android系统性能-周课表.md'
                      else ('阅读', '本周任务', '输出与提交', '作业题', '检阅标准'))
            assert all(word in section for word in labels), p.name

    pages = [SITE / 'index.html', SITE / 'inference/index.html', SITE / 'system-performance/index.html']
    pages += list((SITE / 'courses').rglob('*.html'))
    cache, problems = {}, []
    for page in pages:
        cache[page.resolve()] = BeautifulSoup(page.read_text(encoding='utf-8'), 'html.parser')
    for page in pages:
        soup = cache[page.resolve()]
        for node in soup.select('[href], [src]'):
            target = node.get('href', node.get('src', ''))
            url = urlsplit(target)
            if url.scheme or url.netloc or not target:
                continue
            if url.path.startswith('/'):
                problems.append(f'{page.relative_to(SITE)}: 绝对路径不兼容子目录部署：{target}')
                continue
            dest = (page.parent / unquote(url.path)).resolve() if url.path else page.resolve()
            if dest.is_dir():
                dest = dest / 'index.html'
            if not dest.is_relative_to(SITE.resolve()) or not dest.is_file():
                problems.append(f'{page.relative_to(SITE)}: 缺失目标：{target}')
                continue
            if url.fragment and dest.suffix == '.html':
                if dest not in cache:
                    cache[dest] = BeautifulSoup(dest.read_text(encoding='utf-8'), 'html.parser')
                fragment = unquote(url.fragment)
                if not cache[dest].find(id=fragment) and not cache[dest].find('a', attrs={'name': fragment}):
                    problems.append(f'{page.relative_to(SITE)}: 缺失锚点：{target}')
    if problems:
        raise SystemExit('\n'.join(problems))
    print(f'Course checks passed: {len(files)} sources, {len(pages)} pages; W01–W76 / 60 weeks, P01–P24 / 24 weeks; local links and publication scope')


if __name__ == '__main__':
    main()
