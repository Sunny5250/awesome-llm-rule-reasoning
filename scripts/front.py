"""Generate featured tables and compact GitHub lists from the canonical bibliography."""
import re
from collections import defaultdict
from urllib.parse import urlsplit

# Pick studies with different kinds of executable artifacts and research questions.
METHODS = {
    '2612.10679': 'Solver-checked steps',
    '2610.22124': 'Agent policy audits',
    '2608.22753': 'Stepwise rule retrieval',
    '2606.05009': 'Tool-assisted reasoning',
    '2604.27960': 'Answer set programming',
    '2510.12409': 'Code-assisted pricing',
    '2509.21874': 'Inductive logic programming',
    '2506.08672': 'Adaptive RL sampling',
    '2502.14768': 'Verifiable puzzle training',
    '2412.16953': 'Decompose and resolve',
    '2411.03349': 'Learned rule extraction',
    '2410.22353': 'Rule-guided retrieval',
    '2408.13654': 'Symbolic working memory',
    '2407.08440': 'Rule-following tuning',
}
BENCHMARKS = {
    '2612.38322': 'Contracts and exemptions',
    '2610.19698': 'Multi-file rule reasoning',
    '2609.38409': 'Defeasible arguments',
    '2609.34455': 'Decision justifications',
    '2608.30413': 'Defaults and exceptions',
    '2608.26832': 'Scenario composition',
    '2608.22753': 'Large rule pools',
    '2604.04443': 'Obligations and statutes',
    '2510.12409': 'Pricing and discounts',
    '2505.11368': 'Guideline updates',
    '2502.01100': 'Constraint solving',
    '2412.08972': 'Real-world calculations',
    '2410.09542': 'Induction vs. execution',
    '2410.06526': 'Knowledge-orthogonal tasks',
    '2408.15778': 'Execution and planning',
    '2407.08440': 'Inferential rule following',
}
DATASETS = {
    '2612.38322': ('25,200 pairs', '1,260 contracts × 20 rules', 'Risk, scope, exemptions'),
    '2612.07472': ('1,000 problems', 'Rules and matching narratives', 'Counterfactual judgments'),
    '2610.19698': ('240 cases', '6 domains, multiple files', 'Identification, deduction, end-to-end'),
    '2609.38409': ('1,440 instances', 'Frozen, engine-verified set', 'Claim status and revision'),
    '2609.34455': ('202.1k slots', '4 decision tracks', 'Condition-level evidence'),
    '2608.06312': ('7,306 errors', '488 GB/T documents', '25 kinds of review error'),
    '2607.03957': ('1,080 pairs', '270 paired-world families', 'Invariance and change'),
    '2606.08932': ('2,290 provisions', 'Chinese and English rules', 'Scope and nested exceptions'),
    '2606.04262': ('230 questions', 'Medication labels', 'Yes, no, ambiguous'),
    '2604.04443': ('1,942 tasks', 'Four domains, v2', 'Numerical or categorical decisions'),
    '2510.19631': ('632 products', 'Hierarchical tariff rules', 'Product codes'),
    '2510.12409': ('300 questions', '42 pricing policies', 'Exact price'),
    '2510.08942': ('397 instances', '23 business scenarios', '3,422 subtasks'),
    '2506.08119': ('2,000+ tasks', '12 business domains', 'Workflow and tool execution'),
    '2505.11368': ('1,272 tasks', '7 guideline categories', 'Guideline adherence and updates'),
    '2503.08669': ('900+ tests', '7 service domains', 'Tool trajectories and outcomes'),
    '2412.08972': ('816 problems', '95 rules in 3 domains', 'Rule application and arithmetic'),
}
TOPIC_EN = {
    'application': 'Explicit Rule Application', 'change': 'Updates and Audits',
    'defeasible': 'Defaults and Exceptions', 'policy': 'Agents and Policy Compliance',
    'law': 'Statutory Reasoning', 'domain': 'Domain Rules', 'logic': 'Formal Logic',
    'proof': 'Proofs and Verification', 'syllogism': 'Syllogisms',
    'puzzle': 'Logic Puzzles', 'induction': 'Rule Induction',
    'abduction': 'Abduction', 'kg': 'Knowledge Graph Rules',
}


def uid(p):
    return p['paper'].rstrip('/').split('/')[-1]


def venue_link(p):
    if not p['venue']:
        return 'arXiv'
    if 'arxiv.org' not in p['paper']:
        return p['venue']
    return '[' + p['venue'] + '](' + p['other_version'] + ')'


def resource_links(p, stars=False):
    result = []
    badge = ''
    for u in p['resources']:
        loc = urlsplit(u)
        if loc.netloc == 'github.com':
            project = '/'.join(loc.path.strip('/').split('/')[:2])
            name = ('Code' if 'M' in p['roles'] else 'GitHub') if len(p['resources']) == 1 else 'Repo'
            if not badge and stars:
                badge = '<br>![Stars](https://img.shields.io/github/stars/' + project + '?style=social)'
        elif loc.netloc == 'huggingface.co':
            name = 'Data' if '/datasets/' in u else 'Model'
        elif loc.netloc == 'gitee.com':
            name = 'Gitee'
        else:
            name = 'Project'
        result.append('[[' + name + ']](' + u + ')')
    return ' '.join(result) + badge


def featured(rows, items, role, safe):
    lines = ['| Title | Venue / source | Date | Code / data | Topic |',
             '| :--- | :---: | :---: | :---: | :--- |']
    for p in rows:
        k = uid(p)
        if k not in items:
            continue
        if role not in p['roles'] or (role == 'M' and not p['resources']):
            raise ValueError('Review featured entry ' + k)
        name = (p['name'] + ' · ') if p['name'] and p['name'].split(' / ')[0] not in p['title'] else ''
        title = '[**' + safe(name + p['title']) + '**](' + p['paper'] + ')'
        links = resource_links(p, True) or '—'
        lines.append(f"| {title} | {venue_link(p)} | {p['date']} | {links} | {items[k]} |")
    if len(lines) != len(items) + 2:
        raise ValueError('Featured paper not found')
    return '\n'.join(lines)


def dataset_table(rows):
    lines = ['| Dataset | Scale | Material | Evaluation | Date | Access |',
             '| :--- | ---: | :--- | :--- | :--- | :--- |']
    for p in rows:
        if uid(p) not in DATASETS:
            continue
        size, source, label = DATASETS[uid(p)]
        name = p['name'].split(' / ')[0]
        if not name or 'B' not in p['roles']:
            raise ValueError('Invalid dataset entry ' + p['title'])
        url = p['paper'] + ('v2' if uid(p) == '2604.04443' else '')
        lines.append(f"| [{name}]({url}) | {size} | {source} | {label} | {p['date']} | {resource_links(p) or '—'} |")
    if len(lines) != len(DATASETS) + 2:
        raise ValueError('Dataset not found')
    return '\n'.join(lines)


def compact(p, safe, show_venue=True):
    paper = '[' + safe(p['title']) + '](' + p['paper'] + ')'
    published = ' · ' + venue_link(p) if show_venue else ''
    res = resource_links(p)
    tag = '`' + '+'.join(p['roles']) + '`'
    return f"- {p['date']} · {tag} {paper}{published}" + (' ' + res if res else '')


def catalog(rows, topics, safe):
    venues = defaultdict(list)
    for p in rows:
        if p['venue']:
            venues[p['venue']].append(p)
    def venue_key(venue):
        year = re.search(r'20\d{2}', venue)
        return (-int(year.group()) if year else 0, -len(venues[venue]), venue)
    proceedings = []
    toc = []
    for venue in sorted(venues, key=venue_key):
        group = venues[venue]
        if len(group) >= 5:
            toc.append(f'<details>\n<summary><b>{venue}</b> · {len(group)} papers</summary>\n\n' +
                   '\n'.join(compact(p, safe) for p in group) + '\n\n</details>')
        proceedings.append('## ' + venue + '\n\n' + '\n'.join(compact(p, safe) for p in group))
    lists, links = [], []
    for n, (slug, name) in enumerate(topics.items(), 1):
        group = [p for p in rows if p['topic'] == slug]
        anchor = 'topic-' + slug
        links.append(f'[{n}. {TOPIC_EN[slug]}](#{anchor})')
        lists.append(f'<a id="{anchor}"></a>\n\n### {n}. {TOPIC_EN[slug]}\n\n'
                     f'[{name} · {len(group)} 篇中文导读](docs/{slug}.md) · [↑ Contents](#table-of-contents)\n\n' +
                     '\n'.join(compact(p, safe) for p in group))
    full = '# Research by venue\n\n[首页](../README.md) · [全部论文，含预印本](all.md)\n\n'
    full += '\n\n'.join(proceedings) + '\n'
    fields = dict(METHODS=featured(rows, METHODS, 'M', safe), BENCHMARKS=featured(rows, BENCHMARKS, 'B', safe),
                  DATASETS=dataset_table(rows), LINKS=' · '.join(links), LISTS='\n\n'.join(lists),
                  VENUES='\n\n'.join(toc), PUBLISHED=sum(map(len, venues.values())))
    return fields, full
