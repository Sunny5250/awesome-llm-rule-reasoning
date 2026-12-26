# 显式规则与多步执行

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **37** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-04 · **CausalNarrative** · [CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives](https://arxiv.org/abs/2612.07472)<br>
  把同一个因果模型写成显式规则与叙事两种版本，检验反事实结论及证据是否充分。<br>
  显式规则与多步执行 · `B` `D`

### 2026-11

- 2026-11-20 · [Degradation of Language Models under Controlled Load: Synchronization, Rule Execution and Misfires on the Background](https://arxiv.org/abs/2611.27404)<br>
  以可控数量的词替换规则，把错位、规则执行错误和误改无关文本分开测量。<br>
  显式规则与多步执行 · `D`

- 2026-11-09 · [A Cost That Practice Accuracy Hides: Worked Solutions in Self-Generated Training Data and the Compositional Use of New Rules](https://arxiv.org/abs/2611.12225)<br>
  让模型学习两条新定量规则，比较生成训练数据时加入已解例题对单条练习和组合迁移的不同影响。<br>
  显式规则与多步执行 · `D`

- 2026-11-09 · **AuDiR** · [AuDiR: Diagnosing Audio Reasoning with Rule and Percept Interventions](https://arxiv.org/abs/2611.12478)<br>
  分别给出音频题所需的通用规则与观察事实，比较感知、规则知识和应用环节。<br>
  显式规则与多步执行 · `B` `D`

### 2026-10

- 2026-10-26 · [Rethinking Evaluation for Principled Generalization Using a Kripkean Challenge to Meaning as Use](https://arxiv.org/abs/2610.35111)<br>
  用规则在新情境下可能存在多种延伸方式这一问题，提出分别检验规则抽象与递归应用的评测设计。<br>
  显式规则与多步执行 · `D`

- 2026-10-14 · **RuleTrek** · [RuleTrek: Benchmarking Agentic Rule Reasoning in Complex Scenarios](https://arxiv.org/abs/2610.19698)<br>
  在分散于多个文件的交互工作区中，分开测量规则识别、规则演绎与端到端推理。<br>
  显式规则与多步执行 · `B` · [GitHub](https://github.com/yuan247/RuleTrek)

### 2026-09

- 2026-09-28 · **RGDT-Bench** · [RGDT-Bench: Benchmarking LLM Reasoning for Rule-Governed Decisions and Their Justifications](https://arxiv.org/abs/2609.34455)<br>
  按规则使用、条件判断、证据和汇总四层检查正确答案的依据是否完整，并用条件级监督训练奖励模型。<br>
  显式规则与多步执行 · `B` `M` `D`

### 2026-08

- 2026-08-27 · **RuleWeaver** · [RuleWeaver: Benchmarking Rule-Centered Scenario Reasoning for Large Language Models](https://arxiv.org/abs/2608.26832)<br>
  把语料中提取的条件规则逐步组合为场景题，同时评价答案质量以及所用规则的精确率与召回率。<br>
  显式规则与多步执行 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.518/) · [GitHub](https://github.com/SharkSpicy-NLP/RuleWeaver)

- 2026-08-24 · **RuleWorld / DynaRule** · [Beyond Factual Knowledge: Benchmarking and Learning Step-Level Procedural Rule Reasoning in Large Language Models](https://arxiv.org/abs/2608.22753)<br>
  把可复用规则注入键值缓存，训练模型每一步重新定位适用规则，并在大规则池中测检索和答题。<br>
  显式规则与多步执行 · `B` `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.435/) · [GitHub](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge)

- 2026-08-12 · **Policy-as-Logic** · [Policy-as-logic for robust reasoning over rules](https://arxiv.org/abs/2608.11905)<br>
  由语言模型提取个案事实并实例化谓词，用答案集求解器执行税收与行李等政策规则。<br>
  显式规则与多步执行 · `M`

### 2026-07

- 2026-07 · **RGCWM** · [Guidelines as Environments: A World Model Approach to Rule Following](https://aclanthology.org/2026.acl-long.741/)<br>
  用指南定义状态空间，显式记录规则间依赖，反事实比较候选回复对规则满足状态的影响。<br>
  显式规则与多步执行 · `M` · ACL 2026

### 2026-06

- 2026-06-03 · **DAR** · [DAR: Deontic Reasoning with Agentic Harnesses](https://arxiv.org/abs/2606.05009)<br>
  允许模型按需查询交叉引用的法规，在 DeonticBench 难题上比较不同智能体框架的收益与开销。<br>
  显式规则与多步执行 · `M` `D` · [GitHub](https://github.com/guangyaodou/harbor-deonticbench) · [Dataset](https://huggingface.co/datasets/gydou/DeonticBench)

### 2026-04

- 2026-04-06 · **DeonticBench** · [DeonticBench: A Benchmark for Reasoning over Rules](https://arxiv.org/abs/2604.04443)<br>
  覆盖税收、行李、移民和住房四域，既支持自然语言作答，也提供 Prolog 参考程序核查规则执行。<br>
  显式规则与多步执行 · `B` · [GitHub](https://github.com/guangyaodou/DeonticBench) · [Dataset](https://huggingface.co/datasets/gydou/DeonticBench)

### 2026-02

- 2026-02-02 · **SIEVE** · [SIEVE: Sample-Efficient Parametric Learning from Natural Language](https://arxiv.org/abs/2604.02339)<br>
  由少量提问与长规则文本生成训练信号，测试将包括 RuleArena 在内的上下文知识写入模型参数。<br>
  显式规则与多步执行 · `M`

## 2025

### 2025-10

- 2025-10-28 · **ASTP** · [Aligning Large Language Models with Procedural Rules: An Autoregressive State-Tracking Prompting for In-Game Trading](https://arxiv.org/abs/2510.25014)<br>
  让模型显式记录游戏交易中的当前状态，逐步执行并核对程序性规则。<br>
  显式规则与多步执行 · `M`

- 2025-10-14 · **PricingLogic / CaR** · [PricingLogic: Evaluating LLMs Reasoning on Complex Tourism Pricing Tasks](https://arxiv.org/abs/2510.12409)<br>
  用中文旅游计价政策考查客户分类和组合折扣，将规则编译与订单参数抽取拆成两步执行。<br>
  显式规则与多步执行 · `B` `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.393/) · [GitHub](https://github.com/EIT-NLP/PricingLogic)

- 2025-10-13 · **LogiNumSynth** · [LogiNumSynth: Synthesizing Joint Logical-Numerical Reasoning Problems for Language Models](https://arxiv.org/abs/2510.11031)<br>
  合成可调难度的逻辑与数值混合问题，控制规则结构和数值运算需求。<br>
  显式规则与多步执行 · `B` `M` · [GitHub](https://github.com/nju-websoft/LogiNumSynth)

- 2025-10-02 · **Advisor Models** · [How to Train Your Advisor: Steering Black-Box LLMs with Advisor Models](https://arxiv.org/abs/2510.02453)<br>
  训练小模型为具体问题生成建议，检验黑盒模型在 RuleArena 税务等任务上的收益。<br>
  显式规则与多步执行 · `M` · [ICML 2026](https://proceedings.mlr.press/v306/asawa26a.html)

- 2025-10-01 · **DAT** · [Structuring Reasoning for Complex Rules Beyond Flat Representations](https://arxiv.org/abs/2510.05134)<br>
  先分析上下文，再按动态模板填入证据并对照规则核验，最后汇总裁决。<br>
  显式规则与多步执行 · `M`

### 2025-09

- 2025-09-23 · [Rule Encoding and Compliance in Large Language Models: An Information-Theoretic Analysis](https://arxiv.org/abs/2510.05106)<br>
  改变系统提示中的规则编码，分析其对注意力和遵守规则行为的影响。<br>
  显式规则与多步执行 · `D`

- 2025-09-22 · **CogniLoad** · [CogniLoad: A Synthetic Natural Language Reasoning Benchmark With Tunable Length, Intrinsic Difficulty, and Distractor Density](https://arxiv.org/abs/2509.18458)<br>
  在合成推理任务中独立控制长度、推理难度与干扰密度。<br>
  显式规则与多步执行 · `B` · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/10b7e27c8eb9571fbbd2ae6a9f8c3855-Abstract-Conference.html)

- 2025-09-12 · **XAgents** · [XAgents: A Unified Framework for Multi-Agent Cooperation via IF-THEN Rules and Multipolar Task Processing Graph](https://arxiv.org/abs/2509.10054)<br>
  用多极任务处理图动态规划，以领域 IF–THEN 规则约束子任务，并以全局规则协调智能体。<br>
  显式规则与多步执行 · `M` · [GitHub](https://github.com/AGI-FBHC/XAgents)

### 2025-08

- 2025-08-12 · **LogicIF / LogicIFGen** · [LogicIF: Towards Complex Logic Instruction Following](https://arxiv.org/abs/2508.09125)<br>
  从代码函数构造带条件、循环、嵌套和调用的可验证指令，测试模型能否逐步模拟。<br>
  显式规则与多步执行 · `B` `M` · [GitHub](https://github.com/mianzhang/LogicIF)

### 2025-06

- 2025-06-10 · **RuleReasoner** · [RuleReasoner: Reinforced Rule-based Reasoning via Domain-aware Dynamic Sampling](https://arxiv.org/abs/2506.08672)<br>
  根据历史奖励更新各类规则任务的采样权重，训练模型跨规则领域推理。<br>
  显式规则与多步执行 · `M` · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/732c5757aa5577de9b103332cf7ac0bf-Abstract-Conference.html) · [GitHub](https://github.com/bigai-nlco/RuleReasoner) · [Dataset](https://huggingface.co/datasets/RuleReasoner/RuleCollection-32K) · [HF](https://huggingface.co/RuleReasoner/RuleReasoner-4B)

### 2025-05

- 2025-05-28 · **RAG-Zeval** · [RAG-Zeval: Towards Robust and Interpretable Evaluation on RAG Responses through End-to-End Rule-Guided Reasoning](https://arxiv.org/abs/2505.22430)<br>
  把回答是否忠实及正确转为规则引导的推理任务，以强化学习训练小型评估器。<br>
  显式规则与多步执行 · `M`

- 2025-05-16 · **GuideBench** · [GuideBench: Benchmarking Domain-Oriented Guideline Following for LLM Agents](https://arxiv.org/abs/2505.11368)<br>
  从多样规则的遵从、规则更新的鲁棒性及与人类偏好的一致性三方面评估领域指南执行。<br>
  显式规则与多步执行 · `B` · [ACL 2025](https://aclanthology.org/2025.acl-long.557/) · [GitHub](https://github.com/Dlxxx/GuideBench)

- 2025-05-16 · **SIAR / R³** · [Improve Rule Retrieval and Reasoning with Self-Induction and Relevance ReEstimate](https://arxiv.org/abs/2505.10870)<br>
  由问题归纳候选规则来扩展检索，再按可实例化程度和对推理的帮助重排结果。<br>
  显式规则与多步执行 · `M` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.286/)

### 2025-03

- 2025-03-14 · **RGF** · [Rule-Guided Feedback: Enhancing Reasoning by Enforcing Rule Adherence in Large Language Models](https://arxiv.org/abs/2503.11336)<br>
  通过规则反馈与主动澄清循环，训练或引导模型逐项改进对任务规则的遵循。<br>
  显式规则与多步执行 · `M`

- 2025-03-02 · [Evidence of conceptual mastery in the application of rules by Large Language Models](https://arxiv.org/abs/2503.00992)<br>
  设置规则字面意义与制定目的相冲突的情景，对照人类与语言模型判断。<br>
  显式规则与多步执行 · `D`

### 2025-01

- 2025-01-31 · **Neurosymbolic LLM** · [Improving Rule-based Reasoning in LLMs using Neurosymbolic Representations](https://arxiv.org/abs/2502.01657)<br>
  将隐藏状态编码为神经符号向量，执行规则变换并把解码结果并回模型。<br>
  显式规则与多步执行 · `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1556/) · [Neurosymbolic-LLM](https://github.com/vdhanraj/Neurosymbolic-LLM) · [Symbolic-Math-Dataset](https://github.com/vdhanraj/Symbolic-Math-Dataset)

## 2024

### 2024-12

- 2024-12-18 · **MetaRuleGPT** · [MetaRuleGPT: Recursive Numerical Reasoning of Language Models Trained with Simple Rules](https://arxiv.org/abs/2412.13536)<br>
  学习简单数值规则及其递归组合，检验规则在新计算中的复用。<br>
  显式规则与多步执行 · `M`

- 2024-12-12 · **RuleArena** · [RuleArena: A Benchmark for Rule-Guided Reasoning with LLMs in Real-World Scenarios](https://arxiv.org/abs/2412.08972)<br>
  在航空行李、NBA 交易和税务文本上分别考察定位适用规则、组合条件与计算数值。<br>
  显式规则与多步执行 · `B` `D` · [ACL 2025](https://aclanthology.org/2025.acl-long.27/) · [GitHub](https://github.com/SkyRiver-2000/RuleArena)

### 2024-10

- 2024-10-09 · **KOR-Bench** · [KOR-Bench: Benchmarking Language Models on Knowledge-Orthogonal Reasoning Tasks](https://arxiv.org/abs/2410.06526)<br>
  在运算、逻辑、密码题、谜题和反事实任务中用新规则减少对领域知识的依赖。<br>
  显式规则与多步执行 · `B` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c6f5851a0d9cb435ed8b50e87bd6a257-Abstract-Conference.html) · [Project](https://kor-bench.github.io/)

### 2024-08

- 2024-08-28 · **LogicGame** · [LogicGame: Benchmarking Rule-Based Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2408.15778)<br>
  用明确的游戏规则分别评估模型执行既定步骤与规划可行步骤的能力。<br>
  显式规则与多步执行 · `B` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.77/) · [GitHub](https://github.com/Hypatiaalegra/LogicGame-Data)

- 2024-08-24 · **Symbolic Working Memory** · [Symbolic Working Memory Enhances Language Models for Complex Rule Application](https://arxiv.org/abs/2408.13654)<br>
  将规则和已知事实同时存为符号与自然语言形式，逐步匹配可用前提并写回新事实。<br>
  显式规则与多步执行 · `M` · [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.974/) · [GitHub](https://github.com/SiyuanWangw/RuleApplication)

### 2024-07

- 2024-07-28 · **Logic Distillation** · [Logic Distillation: Learning from Code Function by Function for Decision-making Tasks](https://arxiv.org/abs/2407.19405)<br>
  把复杂指令拆成可检索函数，蒸馏决策逻辑并按当前状态调用相关函数。<br>
  显式规则与多步执行 · `M`

- 2024-07-11 · **RuleBench / IRFT** · [Beyond Instruction Following: Evaluating Inferential Rule Following of Large Language Models](https://arxiv.org/abs/2407.08440)<br>
  区分执行指令和根据条件推出结论，改变规则数量、形式与反事实设置，并用合成任务训练规则遵循。<br>
  显式规则与多步执行 · `B` `M` · [CCL 2025](https://aclanthology.org/2025.ccl-1.79/) · [Gitee](https://gitee.com/forangel2014/llm-rule-following-code)
