# 知识图谱与规则挖掘

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **17** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-22 · **CBM-Cortex** · [From Rules to Concepts and Back: Learning Relational Abstractions for Multi-Hop Reasoning](https://arxiv.org/abs/2612.36184)<br>
  从短链关系规则中提取共享概念，再提出新规则，用递归闭包检验它们对多跳查询的影响。<br>
  知识图谱与规则挖掘 · `M`

### 2026-10

- 2026-10-07 · [Empowering Users in Graph Rule Mining via Large Language Models](https://arxiv.org/abs/2610.09842)<br>
  让大模型把自然语言需求转换成图关联规则查询，并在对话中修订和解释规则。<br>
  知识图谱与规则挖掘 · `M`

- 2026-10 · **GLINT** · [Internalizing Negation-Gated Logical Rules into LLMs for Document-Level Relation Extraction](https://aclanthology.org/2026.findings-emnlp.2463/)<br>
  通过可学习的否定门控制规则原子，纠正文档级关系抽取中大模型过度预测的隐含关系。<br>
  知识图谱与规则挖掘 · `M` · EMNLP Findings 2026 · [GitHub](https://github.com/hyeyoon100/GLINT)

### 2026-08

- 2026-08-27 · **SymbolLKG** · [SymbolLKG: Towards Verifiable Logical Reasoning via Logical Knowledge Graph and Symbolic Solvers](https://arxiv.org/abs/2608.26836)<br>
  把规则与约束作为逻辑知识图谱节点，沿依赖关系检索并将问题分派给符号求解器。<br>
  知识图谱与规则挖掘 · `M`

- 2026-08-18 · **SIRLM** · [Structure-Internalized Rule Language Model for Faithful Knowledge Graph Reasoning](https://arxiv.org/abs/2608.17443)<br>
  用结构关系记忆辅助大模型生成规则，再经规则约束的消息传播验证图谱推理证据。<br>
  知识图谱与规则挖掘 · `M` · [GitHub](https://github.com/lazyloafer/SIRLM)

### 2026-07

- 2026-07 · **CRI** · [Critic Rule Induction: Improving Temporal Knowledge Graph Forecasting with Generator-Critic Language Models](https://aclanthology.org/2026.findings-acl.1471/)<br>
  从历史图路径泛化时序规则，用事实证据、时间约束和统计信息筛选后进行可追溯预测。<br>
  知识图谱与规则挖掘 · `M` · ACL Findings 2026

### 2026-05

- 2026-05-29 · **HypoAgent** · [One Hypothesis Is Not Enough: Abductive Reasoning with Agentic Hypothesis Refinement over Knowledge Graphs](https://arxiv.org/abs/2605.31370)<br>
  按一阶假设的分支覆盖率定位未解释的观测实体，结合图邻域证据迭代修订逻辑假设。<br>
  知识图谱与规则挖掘 · `M` · [GitHub](https://github.com/HKUST-KnowComp/HypoAgent)

## 2025

### 2025-11

- 2025-11 · [Benchmarking Knowledge Editing using Logical Rules](https://arxiv.org/abs/2606.10554)<br>
  从知识图谱抽取依赖被编辑事实的规则，生成多跳问题并对照直接记忆与逻辑后果更新的差异。<br>
  知识图谱与规则挖掘 · `B` · [ISWC 2025](https://ris.uni-paderborn.de/record/61041) · [GitHub](https://github.com/dice-group/Benchmarking-KE) · [Zenodo](https://doi.org/10.5281/zenodo.15697400)

### 2025-07

- 2025-07-31 · **Rule2Text** · [Rule2Text: A Framework for Generating and Evaluating Natural Language Explanations of Knowledge Graph Rules](https://arxiv.org/abs/2508.10971)<br>
  让模型把知识图谱中挖出的逻辑规则转述为自然语言，结合人工和模型评估语义准确性与幻觉。<br>
  知识图谱与规则挖掘 · `M` `D` · [另版](https://arxiv.org/abs/2507.23740) · [GitHub](https://github.com/idirlab/KGRule2NL)

- 2025-07-11 · **ChainEdit** · [ChainEdit: Propagating Ripple Effects in LLM Knowledge Editing through Logical Rule-Guided Chains](https://arxiv.org/abs/2507.08427)<br>
  从知识图谱抽取逻辑规则，将单条事实编辑沿推理链传递到相关事实，并检查更新的一致性。<br>
  知识图谱与规则挖掘 · `M` · [ACL 2025](https://aclanthology.org/2025.acl-long.665/) · [GitHub](https://github.com/NUSTM/ChainEdit)

### 2025-02

- 2025-02-05 · **SymAgent** · [SymAgent: A Neural-Symbolic Self-Learning Agent Framework for Complex Reasoning over Knowledge Graphs](https://arxiv.org/abs/2502.03283)<br>
  让规划器从知识图谱归纳符号规则以分解问题，执行器再结合图谱和文档补足证据。<br>
  知识图谱与规则挖掘 · `M` · [WWW 2025](https://doi.org/10.1145/3696410.3714768)

### 2025-01

- 2025-01 · **Rule-KBQA** · [Rule-KBQA: Rule-Guided Reasoning for Complex Knowledge Base Question Answering with Large Language Models](https://aclanthology.org/2025.coling-main.562/)<br>
  从样例抽取规则并由微调模型补充规则库，再指导符号智能体构造可执行的知识库查询。<br>
  知识图谱与规则挖掘 · `M` · COLING 2025

## 2024

### 2024-10

- 2024-10-15 · **RuleRAG** · [RuleRAG: Rule-Guided Retrieval-Augmented Generation with Language Models for Question Answering](https://arxiv.org/abs/2410.22353)<br>
  以显式规则共同引导检索与生成，并从知识图谱构建规则增强问答数据。<br>
  知识图谱与规则挖掘 · `B` `M` · [GitHub](https://github.com/chenzhongwu20/RuleRAG_ICL_FT)

### 2024-09

- 2024-09-12 · [Learning Rules from KGs Guided by Language Models](https://arxiv.org/abs/2409.07869)<br>
  用预训练语言模型辅助排序从不完整知识图谱学得的规则，考察统计置信度受事实缺失影响时的收益。<br>
  知识图谱与规则挖掘 · `M` `D` · [Computing Conference 2025](https://doi.org/10.1007/978-3-031-92602-0_20) · [GitHub](https://github.com/pzh97/Learning-Rules-from-KGs-Guided-by-Language-Models)

### 2024-08

- 2024-08-14 · **ONSEP** · [ONSEP: A Novel Online Neural-Symbolic Framework for Event Prediction Based on Large Language Model](https://arxiv.org/abs/2408.07840)<br>
  从实时事件动态挖掘因果规则，并结合长短期历史增强语言模型的时序图谱预测。<br>
  知识图谱与规则挖掘 · `M` · [ACL Findings 2024](https://aclanthology.org/2024.findings-acl.378/) · [GitHub](https://github.com/aqSeabiscuit/ONSEP)

- 2024-08-11 · [Neurosymbolic Methods for Rule Mining](https://arxiv.org/abs/2408.05773)<br>
  概述归纳逻辑程序、路径采样与神经符号规则挖掘，并专门讨论大语言模型辅助规则学习。<br>
  知识图谱与规则挖掘 · `S` · [FAIA 2025](https://doi.org/10.3233/FAIA250224)

### 2024-06

- 2024-06-30 · **KnowReason / Chain-of-Knowledge** · [Chain-of-Knowledge: Integrating Knowledge Reasoning into Large Language Models by Learning from Knowledge Graphs](https://arxiv.org/abs/2407.00653)<br>
  从图谱挖掘规则构造 KnowReason，再以试错训练缓解模型过拟合已有规则的问题。<br>
  知识图谱与规则挖掘 · `B` `M`
