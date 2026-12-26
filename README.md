# Awesome LLM Rule Reasoning [![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)

[规则推理](docs/reasoning.md)收录 194 篇关于大模型如何应用和检验规则的论文。[规则归纳](docs/induction.md)另列 49 篇，关注模型如何从样例中发现规则。

[**推理基准**](docs/benchmarks.md) · [**推理方法**](docs/methods.md) · [实验分析](docs/analysis.md) · [全部论文](docs/all.md)

## 代表性基准

| 论文 | 任务 | 资源 |
| --- | --- | --- |
| [CRRBench](https://arxiv.org/abs/2612.38322) | 按审查条款和豁免条件判断合同风险 | [GitHub](https://github.com/TimeOverflow/CRRBench) |
| [RuleTrek](https://arxiv.org/abs/2610.19698) | 跨文件找齐事实，选出适用条款并完成推断 | [GitHub](https://github.com/yuan247/RuleTrek) |
| [DeReLab](https://arxiv.org/abs/2608.30413) | 新证据出现后，判断哪些结论需要撤回 | [GitHub](https://github.com/Jayanta47/DeReLab) |
| [RuleWeaver](https://arxiv.org/abs/2608.26832) | 同时核对答案和用到的规则 | [GitHub](https://github.com/SharkSpicy-NLP/RuleWeaver) |
| [DeonticBench](https://arxiv.org/abs/2604.04443) | 根据税务、航空、移民和住房规定处理个案 | [GitHub](https://github.com/guangyaodou/DeonticBench) · [数据](https://huggingface.co/datasets/gydou/DeonticBench) |
| [PricingLogic](https://arxiv.org/abs/2510.12409) | 计算多种优惠相互影响时的旅游团费 | [GitHub](https://github.com/EIT-NLP/PricingLogic) |
| [RuleArena](https://arxiv.org/abs/2412.08972) | 查手册算行李费、核税或判断 NBA 交易能否成立 | [GitHub](https://github.com/SkyRiver-2000/RuleArena) |
| [KOR-Bench](https://arxiv.org/abs/2410.06526) | 学习陌生规则并当场解题 | [项目](https://kor-bench.github.io/) |
| [LogicGame](https://arxiv.org/abs/2408.15778) | 执行给定步骤，或按游戏规则自行规划 | [GitHub](https://github.com/Hypatiaalegra/LogicGame-Data) |

## 方法与代码

| 论文 | 做法 | 资源 |
| --- | --- | --- |
| [DynaRule](https://arxiv.org/abs/2608.22753) | 每推一步，重新选取这一步所需的规则 | [GitHub](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge) |
| [DAR](https://arxiv.org/abs/2606.05009) | 把法规作为文件交给模型，允许按需查阅和计算 | [GitHub](https://github.com/guangyaodou/harbor-deonticbench) · [数据](https://huggingface.co/datasets/gydou/DeonticBench) |
| [CaR](https://arxiv.org/abs/2510.12409) | 将计价规则编成程序，再填入每笔订单的参数 | [GitHub](https://github.com/EIT-NLP/PricingLogic) |
| [RuleReasoner](https://arxiv.org/abs/2506.08672) | 根据各类规则题的训练表现调整抽题比例 | [GitHub](https://github.com/bigai-nlco/RuleReasoner) · [数据](https://huggingface.co/datasets/RuleReasoner/RuleCollection-32K) · [模型](https://huggingface.co/RuleReasoner/RuleReasoner-4B) |
| [RuAG](https://arxiv.org/abs/2411.03349) | 从历史数据中挖掘逻辑规则，写进提示供模型使用 | [GitHub](https://github.com/microsoft/RuAG) |
| [Symbolic Working Memory](https://arxiv.org/abs/2408.13654) | 每推出一条新事实，就将它写回工作记忆 | [GitHub](https://github.com/SiyuanWangw/RuleApplication) |

---

[按年份浏览](docs/all.md)　[2026](docs/all.md#2026) · [2025](docs/all.md#2025) · [2024](docs/all.md#2024)

[离线检索](index.html) · [BibTeX](data/papers.bib) · [CSV](data/papers.csv) · [补充论文](CONTRIBUTING.md)
