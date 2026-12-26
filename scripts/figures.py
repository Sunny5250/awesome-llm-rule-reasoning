"""Draw the topic tree and reading timeline from the same records as the tables."""
from html import escape


def art(height, title, subtitle):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 {height}" width="1180" height="{height}" role="img">',
            f'<title>{escape(title)}</title><desc>{escape(subtitle)}</desc>',
            '<style>text{font-family:Arial,"Liberation Sans",sans-serif;fill:#173444}.h{font-size:31px;font-weight:700}.s{font-size:19px;fill:#48626c}.g{font-size:22px;font-weight:700}.k{font-size:20px;font-weight:600}.n{font-size:19px;fill:#425a69}</style>',
            '<rect width="100%" height="100%" rx="16" fill="#f6f9fa"/>',
            text(36, 49, title, 'h'), text(36, 82, subtitle, 's')]


def text(x, y, label, cls='k', color=None, align='start'):
    fill = f' style="fill:{color}"' if color else ''
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{align}"{fill}>{escape(str(label))}</text>'


def path(d, color):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2"/>'


def rect(x, y, w, h, color):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{color}"/>'


def dot(x, y, color, radius=5):
    return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{color}"/>'


def tree(rows, topics):
    blocks = [
        ('Apply rules', '#06685b', [('application', 'Explicit rules', 'RuleBench, RuleWorld'),
          ('change', 'Updates and audits', 'BAR, RULE-EDIT'),
          ('defeasible', 'Defaults and exceptions', 'DeReLab, ArgGYM')]),
        ('Make decisions', '#24528a', [('policy', 'Policies and agents', 'SOPBench, ARCBench'),
          ('law', 'Statutory reasoning', 'SARA+, OpenExempt'),
          ('domain', 'Domain procedures', 'FinRule-Bench, T2ER')]),
        ('Check deductions', '#774482', [('logic', 'Formalization and logic', 'FOL-Proof, NL2LOGIC'),
          ('proof', 'Proofs and verification', 'P-FOLIO, ProofGrid'),
          ('syllogism', 'Syllogistic inference', 'NeuBAROCO, SemEval'),
          ('puzzle', 'Constraint solving', 'ZebraLogic, Logic-RL')]),
        ('Discover rules', '#94501c', [('induction', 'Induction', 'MIRAGE, InductionBench'),
          ('abduction', 'Abduction', 'DeFAb, AbductionBench'),
          ('kg', 'Knowledge graph rules', 'RuleRAG, Rule-KBQA')])]
    assert sorted(k for _, _, b in blocks for k, _, _ in b) == sorted(topics)
    a = art(792, 'Rule reasoning in language models',
            'Four research questions, 13 primary topics. Each paper is counted once.')
    a.extend([text(532, 126, 'TOPIC', 's'), text(832, 126, 'EXAMPLES', 's'), text(1142, 126, 'PAPERS', 's', align='end')])
    top = 158
    centers = []
    for name, color, leaves in blocks:
        last = top + 45*(len(leaves)-1)
        mid = (last+top)//2
        centers.append(mid)
        a.extend([path(f'M184 {mid} H216', color), rect(216, mid-24, 239, 48, color),
                  text(335, mid+7, name, 'g', '#ffffff', 'middle'),
                  path(f'M455 {mid} H486 M486 {top} V{last}', color)])
        for key, heading, examples in leaves:
            a.extend([path(f'M486 {top} H511', color), dot(511, top, color),
                      text(532, top+7, heading), text(832, top+7, examples, 's'),
                      text(1140, top+7, sum(r['topic'] == key for r in rows), 'g', color, 'end')])
            top += 45
        top += 9
    mid = (centers[0]+centers[-1])//2
    a.extend([path(f'M184 {centers[0]} V{centers[-1]} M158 {mid} H184', '#82959b'),
              rect(24, mid-42, 134, 84, '#173444'), text(91, mid, len(rows), 'h', '#ffffff', 'middle'),
              text(91, mid+25, 'papers', 's', '#cfe7ea', 'middle'), '</svg>'])
    return '\n'.join(a) + '\n'


def timeline(rows):
    stages = [
        ('Dec 2026', 'What should change after a rule update?', '2612.38409 2612.38322 2612.32032',
         'Local policy drift   /   CRRBench   /   WitnessPlay'),
        ('Sep–Nov 2026', 'Can the stated grounds justify a correct answer?', '2611.07042 2610.19698 2609.34455',
         'BAR   /   RuleTrek   /   RGDT-Bench'),
        ('May–Aug 2026', 'Which rule applies at each step, and which exception wins?', '2608.30413 2608.22753 2606.08932',
         'DeReLab   /   RuleWorld and DynaRule   /   NormBench'),
        ('Jan–Apr 2026', 'Can an external solver execute the right interpretation?', '2604.27960 2604.04443 2603.11339',
         'LLM+ASP   /   DeonticBench   /   FinRule-Bench'),
        ('Jul–Dec 2025', 'How do we separate policy translation from execution?', '2510.12409 2510.11031 2508.09125',
         'PricingLogic and CaR   /   LogiNumSynth   /   LogicIF'),
        ('Jan–Jun 2025', 'Can models transfer rules across tasks and workflows?', '2506.08672 2505.11368 2503.08669',
         'RuleReasoner   /   GuideBench   /   SOPBench'),
        ('Jun–Dec 2024', 'Can a model infer or apply an unfamiliar rule?', '2412.08972 2410.09542 2407.08440',
         'RuleArena   /   MIRAGE   /   RuleBench and IRFT')]
    a = art(761, 'A timeline of research questions',
            'Selected work, newest first. Dates refer to the papers in this collection.')
    ids = {r['paper'].split('/')[-1] for r in rows}
    a.append(path('M234 143 V683', '#9cb5b8'))
    for i, (period, focus, keys, examples) in enumerate(stages):
        assert set(keys.split()) <= ids
        y = 143 + i*90
        color = '#07695e' if i < 4 else '#225795' if i < 6 else '#774482'
        a.extend([text(36, y+7, period, 'k', color), dot(234, y, color, 9), dot(234, y, '#fff', 3),
                  text(270, y+7, focus, 'g'), text(270, y+37, examples, 'n')])
        if i != len(stages)-1:
            a.append(path(f'M270 {y+60} H1138', '#e2eaec'))
    return '\n'.join(a + ['</svg>']) + '\n'
