# Awesome LLM Rule Reasoning [![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)

**[规则推理 · 194 篇](docs/reasoning.md)**　[评测基准](docs/benchmarks.md) · [推理方法](docs/methods.md) · [实验分析](docs/analysis.md)　｜　[规则归纳 · 49 篇](docs/induction.md)

## 代表性基准

| 基准 | 任务 |
| --- | --- |
| [CRRBench](https://arxiv.org/abs/2612.38322) · [GitHub](https://github.com/TimeOverflow/CRRBench) | 逐条审查合同风险，判断豁免条件是否成立 |
| [RuleTrek](https://arxiv.org/abs/2610.19698) · [GitHub](https://github.com/yuan247/RuleTrek) | 从多份文件中找齐事实和适用条款 |
| [DeReLab](https://arxiv.org/abs/2608.30413) · [GitHub](https://github.com/Jayanta47/DeReLab) | 加入新证据，判断哪些结论需要撤回 |
| [RuleWeaver](https://arxiv.org/abs/2608.26832) · [GitHub](https://github.com/SharkSpicy-NLP/RuleWeaver) | 分别核对答案和所用规则 |
| [DeonticBench](https://arxiv.org/abs/2604.04443) · [GitHub](https://github.com/guangyaodou/DeonticBench) | 按税务、航空、移民和住房规定处理个案 |
| [PricingLogic](https://arxiv.org/abs/2510.12409) · [GitHub](https://github.com/EIT-NLP/PricingLogic) | 计算多种优惠叠加后的旅游团费 |
| [RuleArena](https://arxiv.org/abs/2412.08972) · [GitHub](https://github.com/SkyRiver-2000/RuleArena) | 计算行李费和税额，判断 NBA 交易能否成立 |
| [KOR-Bench](https://arxiv.org/abs/2410.06526) · [项目](https://kor-bench.github.io/) | 根据题目给出的陌生规则解题 |
| [LogicGame](https://arxiv.org/abs/2408.15778) · [GitHub](https://github.com/Hypatiaalegra/LogicGame-Data) | 按游戏规则执行指定步骤或规划行动 |

## 方法与代码

| 方法 | 做法 |
| --- | --- |
| [DynaRule](https://arxiv.org/abs/2608.22753) · [GitHub](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge) | 从规则库中逐步找出当前推导所需的条款 |
| [DAR](https://arxiv.org/abs/2606.05009) · [GitHub](https://github.com/guangyaodou/harbor-deonticbench) | 让模型按需查阅法规原文并调用计算工具 |
| [LLM+ASP](https://arxiv.org/abs/2604.27960) · [GitHub](https://github.com/azreasoners/llm-asp-programmer) | 将默认规则和例外写成逻辑程序，用求解器检查并修正 |
| [RuleReasoner](https://arxiv.org/abs/2506.08672) · [GitHub](https://github.com/bigai-nlco/RuleReasoner) | 根据各类规则题的训练表现调整采样比例 |
| [LogicTree](https://arxiv.org/abs/2504.14089) · [GitHub](https://github.com/kang-ml/LogicTree) | 逐步匹配事实和规则，复用已经得到的结论 |
| [Symbolic Working Memory](https://arxiv.org/abs/2408.13654) · [GitHub](https://github.com/SiyuanWangw/RuleApplication) | 把每步推出的新事实写回工作记忆 |

[全部论文](docs/all.md) · [2026](docs/all.md#2026) · [2025](docs/all.md#2025) · [2024](docs/all.md#2024)

[离线检索](index.html) · [BibTeX](data/papers.bib) · [CSV](data/papers.csv) · [补充论文](CONTRIBUTING.md)
