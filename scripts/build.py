"""Validate the bibliography and build all views offline with Python 3.9+."""
import argparse
import csv
import io
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
START, END = '2024-06-26', '2026-12-26'
TOPICS = {
    'application': '规则执行',
    'proof': '逻辑演绎',
    'change': '规则更新',
    'defeasible': '例外与冲突',
    'policy': '政策与流程',
    'law': '法律与合同',
    'domain': '行业规则',
    'induction': '规则归纳',
    'kg': '图谱规则归纳',
}
ROLES = {'B': '基准', 'M': '方法', 'D': '分析', 'S': '综述'}
LEARNING = {'induction', 'kg'}
FIELDS = 'date date_source title authors paper other_version roles topic name summary resources venue'.split()


def validate(papers):
    seen, titles, versions = set(), set(), set()
    for i, p in enumerate(papers, 1):
        def require(condition, field):
            if not condition:
                raise ValueError(f'Invalid {field} in entry {i}: {p.get("title")}')
        require(set(p) == set(FIELDS), 'fields')
        when = p['date']
        require(len(when) in (7, 10) and START <= when <= END, 'date')
        date.fromisoformat(when + ('-01' if len(when) == 7 else ''))
        require(p['topic'] in TOPICS, 'topic')
        if p['venue'] and 'arxiv.org' in p['paper']:
            require(p['other_version'], 'venue source')
        require(isinstance(p['roles'], list) and len(set(p['roles'])) == len(p['roles'])
                and set() < set(p['roles']) <= ROLES.keys(), 'roles')
        require(isinstance(p['authors'], list) and p['authors'] and all(p['authors']), 'authors')
        require(isinstance(p['resources'], list) and len(set(p['resources'])) == len(p['resources']), 'resources')
        require(p['date_source'] and p['title'] and p['summary'], 'empty value')
        for value in [v for v in p.values() if isinstance(v, str)] + p['authors']:
            require(value.strip() == value and not re.search(r'[\n\r\t<>]', value), 'text')
        for url in [p['paper'], *p['resources']] + ([p['other_version']] if p['other_version'] else []):
            require(url.startswith('https://') and urlsplit(url).hostname and
                    not re.search(r"[\s<>|()'\"]", url), 'URL')
        key = re.sub(r'\W', '', p['title'].casefold())
        require(key and key not in titles, 'duplicate title')
        require(p['paper'].rstrip('/') not in seen, 'duplicate paper')
        titles.add(key)
        seen.add(p['paper'].rstrip('/'))
        if p['other_version']:
            versions.add(p['other_version'].rstrip('/'))
    if versions & seen:
        raise ValueError(f'Other versions repeated as main entries: {versions & seen}')
    return sorted(sorted(papers, key=lambda p: p['title'].casefold()), key=lambda p: p['date'], reverse=True)


def label(url):
    if 'huggingface.co/datasets/' in url:
        return '数据'
    if 'huggingface.co/' in url:
        return '模型'
    if 'github.com/' in url:
        return 'GitHub'
    if 'gitee.com/' in url:
        return 'Gitee'
    if 'zenodo' in url:
        return 'Zenodo'
    return '项目'


def safe(text):
    return re.sub(r'([\[\]|*])', r'\\\1', text)


def resources(p):
    return ' · '.join(f'[{label(url)}]({url})' for url in p['resources'])


def entry(p):
    resource = resources(p)
    extra = f' · {resource}' if resource else ''
    return f"- [{safe(p['title'])}]({p['paper']}){extra}<br>\n  {safe(p['summary'])}"


def page(slug, title, papers):
    years = sorted({p['date'][:4] for p in papers}, reverse=True)
    links = ['[首页](../README.md)', '[推理](reasoning.md)', '[基准](benchmarks.md)', '[方法](methods.md)', '[分析](analysis.md)',
             '[归纳](induction.md)', '[全部](all.md)']
    links = [x for x in links if not x.endswith('(' + slug + '.md)')]
    lines = ['# ' + title, ' · '.join(links), ' · '.join(f'[{y}](#{y})' for y in years)]
    for y in years:
        lines.append('## ' + y)
        last = None
        for p in papers:
            if not p['date'].startswith(y):
                continue
            month = p['date'][:7]
            if last != month:
                last = month
                lines.append('### ' + month)
            lines.append(entry(p))
    return '\n\n'.join(lines) + '\n'


def bibtex(p):
    def latex(value):
        return re.sub(r'([&%$#_{}])', r'\\\1', value)
    url = p['paper']
    key = re.sub('[^A-Za-z0-9]+', '-', url.rstrip('/').split('/')[-1])
    data = {'title': '{' + latex(p['title']) + '}', 'author': ' and '.join(map(latex, p['authors'])),
            'year': p['date'][:4], 'url': url}
    if 'arxiv.org/abs/' in url:
        data.update(archivePrefix='arXiv', eprint=url.split('/')[-1])
    if p['venue']:
        data['note'] = latex(p['venue'])
    if url.startswith('https://doi.org/'):
        data['doi'] = url.split('doi.org/')[1]
    return '@misc{rule-' + key + ',\n' + ',\n'.join(
        '  ' + k + ' = {' + v + '}' for k, v in data.items()) + '\n}\n'


def venue_year(p):
    if not p['venue']:
        return 'arXiv', p['date'][:4]
    name, year = p['venue'].rsplit(' ', 1)
    if not re.fullmatch(r'20\d\d', year):
        raise ValueError(f"Expected a publication year for {p['title']}")
    return name, year


def paper_row(p):
    venue, _ = venue_year(p)
    title = f"[{safe(p['title'])}]({p['paper']})"
    if p['venue'] and p['other_version']:
        venue = f"[{safe(venue)}]({p['other_version']})"
    else:
        venue = safe(venue)
    hosts = {'github.com': 'GitHub', 'gitee.com': 'Gitee', 'gitlab.com': 'GitLab'}
    code = []
    for url in p['resources']:
        host = urlsplit(url).hostname
        if host in hosts:
            code.append(f'[{hosts[host]}]({url})')
    return f"| {title} | {venue} | {' · '.join(code) or '—'} |"


def readme_fields(rows, chinese=False):
    language = ('[English](README.md) · **简体中文** · [中文导读](docs/all.md)'
                if chinese else '**English** · [简体中文](README.zh-CN.md)')
    columns = '| 论文 | 发表会议或期刊 | 代码 |' if chinese else '| Paper | Venue | Code |'
    categories = [
        ('benchmarks', 'Benchmarks', '推理基准', False, 'B'),
        ('methods', 'Methods', '推理方法', False, 'M'),
        ('induction-benchmarks', 'Rule Induction Benchmarks', '规则归纳基准', True, 'B'),
        ('induction-methods', 'Rule Induction Methods', '规则归纳方法', True, 'M'),
    ]
    groups = {}
    for p in rows:
        year = venue_year(p)[1]
        for key, _, _, learning, role in categories:
            if (p['topic'] in LEARNING) == learning and role in p['roles']:
                groups.setdefault(year, {}).setdefault(key, []).append(p)

    navigation, body = [], []
    for year in sorted(groups, reverse=True):
        links = []
        body.append(f'## {year}')
        for key, en, zh, _, _ in categories:
            if key not in groups[year]:
                continue
            heading = zh if chinese else en
            anchor = f'{key}-{year}'
            links.append(f'[{heading}](#{anchor})')
            body.append(f'<a id="{anchor}"></a>\n\n### {heading}')
            table = [columns, '| --- | --- | --- |']
            table.extend(paper_row(p) for p in groups[year][key])
            body.append('\n'.join(table))
        navigation.append(f"**[{year}](#{year})**　" + ' · '.join(links))
    return {'LANGUAGE': language, 'CONTENTS': '<br>\n'.join(navigation),
            'PAPERS': '\n\n'.join(body)}


def views(rows):
    applied = [p for p in rows if p['topic'] not in LEARNING]
    induced = [p for p in rows if p['topic'] in LEARNING]
    pages = {
        'benchmarks': ('规则推理基准', [p for p in applied if 'B' in p['roles']]),
        'methods': ('规则推理方法', [p for p in applied if 'M' in p['roles']]),
        'analysis': ('规则推理分析', [p for p in applied if 'D' in p['roles']]),
        'reasoning': ('规则推理', applied),
        'induction': ('规则归纳', induced),
        'all': ('全部论文', rows),
    }
    for slug, (title, group) in pages.items():
        yield 'docs/' + slug + '.md', page(slug, title, group)

    csv_out = io.StringIO()
    writer = csv.DictWriter(csv_out, fieldnames=FIELDS, lineterminator='\n')
    writer.writeheader()
    for p in rows:
        writer.writerow({k: ' | '.join(v) if isinstance(v, list) else v for k, v in p.items()})
    yield 'data/papers.csv', csv_out.getvalue()
    bib = '\n'.join(map(bibtex, rows))
    keys = re.findall(r'^@misc\{(.+),$', bib, re.M)
    if len(set(keys)) != len(rows):
        raise ValueError('Duplicate BibTeX keys')
    yield 'data/papers.bib', bib

    def template(name, values):
        src = (ROOT / 'scripts' / name).read_text(encoding='utf-8')
        for key, val in values.items():
            src = src.replace('@@' + key + '@@', str(val))
        return src.rstrip() + '\n'

    for page_name, chinese in [('README.md', False), ('README.zh-CN.md', True)]:
        yield page_name, template('readme.md.in', readme_fields(rows, chinese))
    fields = dict(START=START[:7].replace('-', '.'), END=END[:7].replace('-', '.'))
    payload = json.dumps(dict(topics=TOPICS, learning=sorted(LEARNING), papers=rows), ensure_ascii=False, separators=(',', ':'))
    yield 'index.html', template('search.html.in', dict(PAYLOAD=payload.replace('<', '\\u003c'), **fields))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='Report stale generated files without writing')
    args = ap.parse_args()
    records = json.loads((ROOT / 'data/papers.json').read_text(encoding='utf-8'))
    rows = validate(records)
    stale = []
    for name, body in views(rows):
        path = ROOT / name
        if args.check:
            if not path.exists() or path.read_bytes() != body.encode():
                stale.append(name)
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(body.encode())
    if stale:
        raise SystemExit('Run python3 scripts/build.py to refresh ' + ', '.join(stale))
    print(len(rows), 'papers,', dict(Counter(r for p in rows for r in p['roles'])),
          'with resources:', sum(bool(p['resources']) for p in rows))


if __name__ == '__main__':
    main()
