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
# A research area groups related topics without discarding the finer subject tags.
AREAS = {
    'application': ('Rule Application & Composition', '规则应用与组合', ('application',)),
    'proof': ('Deduction & Proofs', '逻辑演绎与证明', ('proof',)),
    'revision': ('Exceptions & Rule Updates', '例外与规则更新', ('defeasible', 'change')),
    'policy': ('Agents & Policy Compliance', '智能体与政策合规', ('policy',)),
    'law': ('Law & Regulation', '法律与监管', ('law',)),
    'clinical': ('Clinical Guidelines', '临床指南与资格判断', ('clinical',)),
    'domain': ('Business Rules & Technical Standards', '业务规则与技术标准', ('domain',)),
    'induction': ('Rule Induction from Data', '从数据归纳规则', ('induction', 'kg')),
    'interactive': ('Interactive Rule Discovery', '交互式规则发现', ('interactive',)),
}
AREA_FOR = {topic: area for area, (_, _, topics) in AREAS.items() for topic in topics}
LEARNING = {topic for topic, area in AREA_FOR.items() if area in ('induction', 'interactive')}
ROLES = {'B': '基准', 'M': '方法', 'D': '分析', 'S': '综述'}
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
        require(p['topic'] in AREA_FOR, 'topic')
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


def section_art(rows):
    """Render the year dividers and visual keys shared by both languages."""
    colors = {'benchmarks': '#087b72', 'methods': '#5a49b5'}
    icons = {
        'benchmarks': 'M5 18V13 M12 18V5 M19 18V9',
        'methods': 'M2 8 12 3 22 8 12 13Z M2 13 12 18 22 13 M2 18 12 23 22 18',
    }
    for slug, color in colors.items():
        yield f'assets/{slug}.svg', f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
  <rect width="32" height="32" rx="7" fill="{color}"/>
  <path transform="translate(4 4)" d="{icons[slug]}" fill="none" stroke="white"
        stroke-width="{3.5 if slug == 'benchmarks' else 1.8}" stroke-linejoin="round" stroke-linecap="round"/>
</svg>
"""
    for year in sorted({venue_year(p)[1] for p in rows if set('BM') & set(p['roles'])}):
        yield f'assets/year-{year}.svg', f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="76" viewBox="0 0 880 76">
  <rect width="880" height="76" rx="8" fill="#12273e"/>
  <text x="24" y="55" font-family="Arial, sans-serif" font-weight="700" font-size="48" fill="white">{year}</text>
  <g stroke-width="2" fill="none">
    <path stroke="#395673" d="M165 38H880M646 14H880M646 62H880"/>
    <path stroke="#47cdbd" d="M446 38H552L576 14H724L748 38H790"/>
    <path stroke="#a19cff" d="M552 38H624L648 62H766L790 38H880"/>
  </g>
  <g fill="#12273e" stroke-width="3">
    <g stroke="#47cdbd"><circle cx="446" cy="38" r="5"/><circle cx="588" cy="14" r="5"/><circle cx="709" cy="14" r="5"/></g>
    <g stroke="#a19cff"><circle cx="664" cy="62" r="5"/><circle cx="748" cy="62" r="5"/><circle cx="824" cy="38" r="5"/></g>
    <g stroke="white"><circle cx="552" cy="38" r="5"/><circle cx="790" cy="38" r="5"/></g>
  </g>
</svg>
"""
        for slug, color in colors.items():
            for lang in ('en', 'zh'):
                title = slug.title() if lang == 'en' else ('基准' if slug == 'benchmarks' else '方法')
                w = 92 if lang == 'zh' else (142 if slug == 'benchmarks' else 118)
                yield f'assets/{slug}-{year}-{lang}.svg', f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="22" viewBox="0 0 {w} 22">
  <rect width="{w}" height="22" rx="5" fill="{color}"/>
  <path d="M41 5v12" stroke="white" stroke-opacity=".45"/>
  <g font-family="Arial,'Noto Sans CJK SC',sans-serif" font-weight="600" font-size="12" fill="white">
    <text x="7" y="15">{year}</text>
    <text x="48" y="15">{title}</text>
  </g>
  <path transform="translate({w-11} 11)" stroke="white" stroke-width="1.5" stroke-linecap="round" fill="none" d="M0 4V-4 M-3 -1L0 -4 3 -1"/>
</svg>
"""


def readme_fields(rows, chinese=False):
    lang = 'zh' if chinese else 'en'
    numbers = {area: f'{i:02}' for i, area in enumerate(AREAS, 1)}
    language = ('[English](README.md) · **简体中文** · [中文导读](docs/all.md)'
                if chinese else '**English** · [简体中文](README.zh-CN.md)')
    columns = '| 论文 | 会议/期刊 | 代码 |' if chinese else '| Paper | Venue | Code |'
    roles = {'B': 'benchmarks', 'M': 'methods'}
    groups = {}
    for p in rows:
        year = venue_year(p)[1]
        area = AREA_FOR[p['topic']]
        for role in roles:
            if role in p['roles']:
                groups.setdefault((year, role, area), []).append(p)

    years = sorted({key[0] for key in groups}, reverse=True)
    headings = {area: zh if chinese else en for area, (en, zh, _) in AREAS.items()}
    nav = ['| 研究方向 | 基准 | 方法 |' if chinese else '| Research Area | Benchmarks | Methods |',
           '| --- | --- | --- |']
    body = []
    shortcuts = []
    anchors = {}
    top = '返回目录' if chinese else 'Back to index'
    for year in years:
        body.append(f'<a id="{year}"></a>\n\n## ![{year}](assets/year-{year}.svg)')
        links = []
        for role, slug in roles.items():
            selected = [area for area in AREAS if (year, role, area) in groups]
            if not selected:
                continue
            heading = ROLES[role] if chinese else slug.title()
            links.append(f'[{heading}](#{slug}-{year})')
            icon = f'<img src="assets/{slug}.svg" width="26" height="26" align="absmiddle" alt="">'
            body.append(f'<a id="{slug}-{year}"></a>\n\n### {icon} &nbsp;{heading}')
            first_induction = next((a for a in selected if a in ('induction', 'interactive')), None)
            for area in selected:
                anchor = f'{slug}-{year}-{area}'
                anchors[year, role, area] = anchor
                # Keep the original links to the rule induction sections working.
                legacy = f'<a id="induction-{slug}-{year}"></a>\n' if area == first_induction else ''
                marker = (f'<a href="#{slug}-{year}"><img align="right" alt="{year} {heading}" '
                          f'src="assets/{slug}-{year}-{lang}.svg" height="22"></a>')
                body.append(f'{legacy}<a id="{anchor}"></a>\n\n#### {marker}`{numbers[area]}` &nbsp;{headings[area]}')
                table = [columns, '| --- | --- | --- |']
                table.extend(paper_row(p) for p in groups[year, role, area])
                body.append('\n'.join(table))

            body.append(f'[↑ {top}](#index)')
        shortcuts.append(f'**[{year}](#{year})**　' + '　·　'.join(links))

    for area, heading in headings.items():
        cells = []
        for role in roles:
            links = [f'[{y}](#{anchors[y, role, area]})'
                     for y in years if (y, role, area) in anchors]
            cells.append(' · '.join(links) or '—')
        if any(cell != '—' for cell in cells):
            nav.append(f"| `{numbers[area]}` {heading} | {' | '.join(cells)} |")
    return {'LANGUAGE': language, 'YEARS': '<br>\n'.join(shortcuts),
            'BROWSE': '按研究方向浏览' if chinese else 'Browse by research area',
            'CONTENTS': '\n'.join(nav), 'PAPERS': '\n\n'.join(body)}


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

    yield from section_art(rows)
    for page_name, chinese in [('README.md', False), ('README.zh-CN.md', True)]:
        yield page_name, template('readme.md.in', readme_fields(rows, chinese))
    fields = dict(START=START[:7].replace('-', '.'), END=END[:7].replace('-', '.'))
    areas = {area: zh for area, (_, zh, _) in AREAS.items()}
    ordered = sorted(rows, key=lambda p: venue_year(p)[1], reverse=True)
    payload = json.dumps(dict(areas=areas, areaFor=AREA_FOR, learning=sorted(LEARNING), papers=ordered),
                         ensure_ascii=False, separators=(',', ':'))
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
