# 如何选择规则推理基准和对照方法

[首页](README.md) · [全部论文](docs/all.md) · [窗前工作](FOUNDATIONS.md)

## 按研究问题选择入口

| 想弄清的问题 | 建议先看 | 值得对照的方法或诊断 |
| --- | --- | --- |
| 给一条陌生规则，模型能据此推出结论吗？ | [RuleBench](https://arxiv.org/abs/2407.08440) · [LogicGame](https://arxiv.org/abs/2408.15778) · [KOR-Bench](https://arxiv.org/abs/2410.06526) | [符号工作记忆](https://arxiv.org/abs/2408.13654) · [RuleReasoner](https://arxiv.org/abs/2506.08672) |
| 规则很多，哪一步找错了条款？ | [RuleWorld](https://arxiv.org/abs/2608.22753) · [RuleTrek](https://arxiv.org/abs/2610.19698) | [SIAR / R³](https://arxiv.org/abs/2505.10870) · [DynaRule](https://arxiv.org/abs/2608.22753) |
| 业务计算错在条款、参数还是算术？ | [RuleArena](https://arxiv.org/abs/2412.08972) · [PricingLogic](https://arxiv.org/abs/2510.12409) · [DeonticBench](https://arxiv.org/abs/2604.04443v2) | [Policy-as-Logic](https://arxiv.org/abs/2608.11905) · [DAR](https://arxiv.org/abs/2606.05009) · [BAR](https://arxiv.org/abs/2611.07042) |
| 条款有例外、更新或缺失事实时怎么办？ | [GuideBench](https://arxiv.org/abs/2505.11368) · [DeReLab](https://arxiv.org/abs/2608.30413) · [DeoGen](https://arxiv.org/abs/2610.38687) | [LLM+ASP](https://arxiv.org/abs/2604.27960) · [局部更新实验](https://arxiv.org/abs/2612.38409) |
| 答案正确时，能否复核依据？ | [P-FOLIO](https://arxiv.org/abs/2410.09207) · [RuleWeaver](https://arxiv.org/abs/2608.26832) · [RGDT-Bench](https://arxiv.org/abs/2609.34455) | [引用前提复核](https://arxiv.org/abs/2610.24690) · [InterPact](https://arxiv.org/abs/2609.39608) |
| 只有样例，能否找出可迁移的规则？ | [MIRAGE](https://arxiv.org/abs/2410.09542) · [InductionBench](https://arxiv.org/abs/2502.15823) · [WitnessBench](https://arxiv.org/abs/2609.32208) | [SolverLearner](https://arxiv.org/abs/2408.00114) · [ILP-CoT](https://arxiv.org/abs/2509.21874) |
