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

from figures import timeline, tree
from front import catalog, venue_link

ROOT = Path(__file__).resolve().parents[1]
START, END = '2024-06-26', '2026-12-26'
TOPICS = {
    'application': '显式规则与多步执行',
    'change': '规则变更、冲突与评测审计',
    'defeasible': '默认、例外与义务逻辑',
    'policy': '智能体、流程与政策合规',
    'law': '法律条款与法定推理',
    'domain': '金融、医疗等行业规则',
    'logic': '形式逻辑与语义转换',
    'proof': '演绎证明与逐步验证',
    'syllogism': '三段论与内容偏差',
    'puzzle': '逻辑谜题与约束满足',
    'induction': '规则归纳与交互发现',
    'abduction': '溯因与缺失前提',
    'kg': '知识图谱与规则挖掘',
}
ROLES = {'B': ('benchmarks', 'Benchmarks · 基准与数据集'),
         'M': ('methods', 'Methods · 推理方法'),
         'D': ('diagnostics', 'Diagnostics · 诊断与分析'),
         'S': ('surveys', 'Surveys · 综述')}
FIELDS = 'date date_source title authors paper other_version roles topic name summary resources venue'.split()


def shared(p):
    return 'Task 11' in p['title'] or p['paper'].endswith('2026.semeval-1.224/')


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
        return 'Dataset'
    if 'huggingface.co/' in url:
        return 'HF'
    if 'github.com/' in url:
        return 'GitHub'
    if 'gitee.com/' in url:
        return 'Gitee'
    if 'zenodo' in url:
        return 'Zenodo'
    return 'Project'


def safe(text):
    return re.sub(r'([\[\]|*])', r'\\\1', text)


def entry(p):
    name = '**' + safe(p['name']) + '** · ' if p['name'] else ''
    refs = []
    if p['other_version']:
        if p['venue'] and 'arxiv.org' in p['paper']:
            refs.append(venue_link(p))
        else:
            refs.append('[另版](' + p['other_version'] + ')')
    if p['venue'] and 'arxiv.org' not in p['paper']:
        refs.insert(0, p['venue'])
    names = Counter(label(u) for u in p['resources'])
    for url in p['resources']:
        link = label(url)
        if names[link] > 1:
            link = url.rstrip('/').split('/')[-1]
        refs.append(f'[{safe(link)}]({url})')
    foot = ' · ' + ' · '.join(refs) if refs else ''
    return (f"- {p['date']} · {name}[{safe(p['title'])}]({p['paper']})<br>\n"
            f"  {safe(p['summary'])}<br>\n"
            f"  {TOPICS[p['topic']]} · " + ' '.join('`'+r+'`' for r in p['roles']) + foot)


def page(title, papers):
    lines = ['# ' + title, '[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)',
             f'共 **{len(papers)}** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。']
    years = sorted({p['date'][:4] for p in papers}, reverse=True)
    lines.append(' · '.join(f'[{y}](#{y})' for y in years))
    for y in years:
        lines.append('## ' + y)
        last = None
        for p in papers:
            if not p['date'].startswith(y):
                continue
            if last != p['date'][:7]:
                last = p['date'][:7]
                lines.append('### ' + last)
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


def views(rows):
    toc = []
    pages = {'all': ('All papers · 全部论文', rows),
             'shared-task': ('SemEval 2026 Task 11 · 共享任务', [p for p in rows if shared(p)])}
    for code, (slug, name) in ROLES.items():
        pages[slug] = name, [p for p in rows if code in p['roles']]
    for slug, title in TOPICS.items():
        group = [p for p in rows if p['topic'] == slug]
        pages[slug] = title, group
        counts = [len(group)] + [sum(code in p['roles'] for p in group) for code in ROLES]
        toc.append(f'| [{title}](docs/{slug}.md) | ' + ' | '.join(map(str, counts)) + ' |')
    for slug, (title, group) in pages.items():
        yield 'docs/' + slug + '.md', page(title, group)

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
        if re.search('@@[A-Z]+@@', src):
            raise ValueError('Template placeholder left unresolved')
        return src.rstrip() + '\n'

    extras, proceedings = catalog(rows, TOPICS, safe)
    yield 'docs/venues.md', proceedings
    yield 'assets/paper-tree.svg', tree(rows, TOPICS)
    yield 'assets/timeline.svg', timeline(rows)
    counts = {r: len(pages[slug][1]) for r, (slug, _) in ROLES.items()}
    fields = dict(N=len(rows), RES=sum(bool(p['resources']) for p in rows), START=START, END=END,
                  LATEST=rows[0]['date'], TOPICS='\n'.join(toc),
                  SHARED=len(pages['shared-task'][1]), **counts, **extras)
    yield 'README.md', template('readme.md.in', fields)
    payload = json.dumps(dict(topics=TOPICS, papers=rows), ensure_ascii=False, separators=(',', ':'))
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
