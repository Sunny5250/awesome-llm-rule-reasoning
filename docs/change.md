# 规则变更、冲突与评测审计

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **13** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025)

## 2026

### 2026-12

- 2026-12-23 · [When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory in Evolving Environments](https://arxiv.org/abs/2612.38409)<br>
  在税务和行李规则中只修改部分条款，测量旧记忆对已变与未变案例的影响，并比较限定作用范围的记忆更新。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/dududuck00/agent-memory-boundaries)

- 2026-12-19 · **WitnessPlay** · [WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR](https://arxiv.org/abs/2612.32032)<br>
  修改可执行验证器中的规则开关，寻找能解释模型错误的反事实，用于自博弈训练。<br>
  规则变更、冲突与评测审计 · `M` `D`

### 2026-11

- 2026-11-23 · [Aligning Judge Models to Be Logically Consistent Multi-Rule Interpreters](https://arxiv.org/abs/2611.29975)<br>
  对比逐条与联合判定的差异，用一致性训练和迭代改写减少多条规则一起呈现时的判定漂移。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/princeton-polaris-lab/inconsistent-judges) · [Dataset](https://huggingface.co/datasets/ai-law-society-lab/inconsistent-judges)

- 2026-11-04 · **BAR** · [Follow the Policy, Fail the Benchmark: Auditing and Revising Policy-Based Decision Benchmarks](https://arxiv.org/abs/2611.07042)<br>
  从原文、参考执行与评分器三处审计九个政策决策基准，固定模型输出后重新计分。<br>
  规则变更、冲突与评测审计 · `B` `D` · [GitHub](https://github.com/SugarRuy/BAR-Policy-Decision)

- 2026-11-03 · [Same Rule, Different Verdicts: Rubric Language and Clause Structure in LLM Judges for Korean Support Dialogues](https://arxiv.org/abs/2611.04091)<br>
  用英韩双语重写同义的肯定、否定、条件和例外条款，检查客服对话评分会否改变。<br>
  规则变更、冲突与评测审计 · `D`

### 2026-10

- 2026-10 · **RULE-EDIT** · [RULE-EDIT: Benchmarking Rule-Level Knowledge Editing in Large Language Models](https://aclanthology.org/2026.findings-emnlp.1924/)<br>
  检查规则编辑能否传播到推导实例，以及同一规则在不同表达下能否保持一致。<br>
  规则变更、冲突与评测审计 · `B` · EMNLP Findings 2026

### 2026-09

- 2026-09-30 · **InterPact** · [Is This Evidence Decision-Critical? Learning to Verify Rule-Governed Decisions](https://arxiv.org/abs/2609.39608)<br>
  干预个案证据，训练验证器判断哪些证据变化会改变规则裁决。<br>
  规则变更、冲突与评测审计 · `M`

- 2026-09-29 · **Certo** · [Can a Cacheable Decision Model Follow Rules?](https://arxiv.org/abs/2609.37832)<br>
  对比可缓存评分与联合评分，在改写、反事实及组合规则上测试针对性训练的迁移。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/AltSlate-Labs/certo-rules-or-reuse)

### 2026-08

- 2026-08-31 · [Beyond Surface Forms: Symbolic Edits as a Test for Logical Reasoning with LLMs](https://arxiv.org/abs/2608.30256)<br>
  在一阶逻辑与约束表示中施加保持标签的编辑，再转回自然语言测鲁棒性。<br>
  规则变更、冲突与评测审计 · `M` `D` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1879/)

- 2026-08-15 · **SkillCommit** · [SkillCommit: Evolving Agent Skills through Behaviorally Validated Scope Expansion](https://arxiv.org/abs/2608.15165)<br>
  把经验组织成层次技能库，用行为验证控制规则型任务中技能适用范围的扩大。<br>
  规则变更、冲突与评测审计 · `M`

### 2026-04

- 2026-04-10 · **NSHA** · [Hierarchical Alignment: Enforcing Hierarchical Instruction-Following in LLMs through Logical Consistency](https://arxiv.org/abs/2604.09075)<br>
  把分层指令之间的冲突表示为约束满足问题，在优先级下求可兼容的指令集。<br>
  规则变更、冲突与评测审计 · `M`

## 2025

### 2025-12

- 2025-12-06 · **Conflict-Aware Fusion** · [Conflict-Aware Fusion: Mitigating Logic Inertia in Large Language Models via Structured Cognitive Priors](https://arxiv.org/abs/2512.06393)<br>
  删除必要或冗余规则、加入矛盾或保持逻辑改写，检验并缓解规则变化后的答案惯性。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/14H034160212/lemo)

### 2025-11

- 2025-11-18 · **ConInstruct** · [ConInstruct: Evaluating Large Language Models on Conflict Detection and Resolution in Instructions](https://arxiv.org/abs/2511.14342)<br>
  构造相互冲突的指令，分别测量冲突识别和实际解决能力。<br>
  规则变更、冲突与评测审计 · `B` `D` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i37.40356)
