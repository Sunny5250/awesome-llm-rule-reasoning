# 溯因与缺失前提

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **17** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-11

- 2026-11-07 · **AbductionBench** · [AbductionBench: Benchmarking Abductive Reasoning in Large Language Models](https://arxiv.org/abs/2611.10705)<br>
  统一评测 27 个数据集，含 ProofWriter 和 UniADILR 等规则反推任务，区分答案、证据使用与假设修正。<br>
  溯因与缺失前提 · `B`

### 2026-08

- 2026-08-14 · **CEDAR-GRPO** · [CEDAR-GRPO: Process-Aware Reinforcement Learning for General Abductive Reasoning in LLMs](https://arxiv.org/abs/2608.14791)<br>
  在强化学习中分别奖励证据覆盖和从证据到解释的方向性，测试缺失事实生成与可废止推理迁移。<br>
  溯因与缺失前提 · `M` · [GitHub](https://github.com/cedar-grpo/cedar-grpo)

- 2026-08-04 · **Alien Abduction** · [Don't Let Me Ask for It: LLMs Show Deficiencies in Active Multi-Turn Information Acquisition for Abductive Inference](https://arxiv.org/abs/2608.03388)<br>
  控制证据一次性给出、分轮给出或主动查询，比较模型在各条件下修订解释和决定停止的表现。<br>
  溯因与缺失前提 · `B` `D`

### 2026-07

- 2026-07-14 · **Elenchos** · [LLMs Can See the Smoke but not the Fire: Evaluating Abductive Reasoning with Elenchos](https://arxiv.org/abs/2607.12733)<br>
  修改形式系统的底层规则，分别测试模型能否发现系统变化并从行为差异反推出具体改动。<br>
  溯因与缺失前提 · `B` `D`

### 2026-06

- 2026-06-18 · **αNeSy-CTM** · [Neurosymbolic Clinical Trial Matching via LLM-Driven Abduction and Logical Verification](https://arxiv.org/abs/2606.20895)<br>
  将大模型对不完整文本记录的溯因补全与资格条件的逻辑验证结合，用于试验匹配研究。<br>
  溯因与缺失前提 · `M`

- 2026-06-17 · **DeFAb** · [DeFAb: A Dataset for Grounded Scientific Discovery through Defeasible Abduction](https://arxiv.org/abs/2606.18557)<br>
  让模型补全理论或提出规则例外，通过验证修改后的推论区分有效解释与过度宽泛的例外。<br>
  溯因与缺失前提 · `B`

### 2026-05

- 2026-05-08 · **PACS** · [Abductive Reasoning with Probabilistic Commonsense](https://arxiv.org/abs/2605.08011)<br>
  由大模型提供可能的常识假设，形式求解器据此采样证明并聚合不同假设下的结论。<br>
  溯因与缺失前提 · `M`

### 2026-04

- 2026-04-17 · [Structured Abductive-Deductive-Inductive Reasoning for LLMs via Algebraic Invariants](https://arxiv.org/abs/2604.15727)<br>
  把提出解释、推出预测与检验假设分阶段处理，用代数不变量限制结论的可信度传播。<br>
  溯因与缺失前提 · `M` · [ICLR LLM Reasoning Workshop 2026](https://openreview.net/forum?id=zy6HdcsJ9V)

- 2026-04-09 · [Wiring the 'Why': A Unified Taxonomy and Survey of Abductive Reasoning in LLMs](https://arxiv.org/abs/2604.08016)<br>
  区分候选解释生成和选择，梳理溯因任务、缺失信息类型、数据集和评测策略。<br>
  溯因与缺失前提 · `S`

### 2026-03

- 2026-03-22 · **Graph of States** · [Graph of States: Solving Abductive Tasks with Large Language Models](https://arxiv.org/abs/2603.21250)<br>
  用因果图表示解释依赖，用状态机限制合法转移，减少溯因搜索中丢失证据或回溯失败。<br>
  溯因与缺失前提 · `M` · [ICML 2026](https://proceedings.mlr.press/v306/luo26f.html) · [GitHub](https://github.com/gaorch85/Graph-of-States)

### 2026-01

- 2026-01-26 · [A Balanced Neuro-Symbolic Approach for Commonsense Abductive Logic](https://arxiv.org/abs/2601.18595)<br>
  根据形式求解器的反馈搜索能够补全证明的常识关系，测试缺少前提时的推理能力。<br>
  溯因与缺失前提 · `M` · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html)

## 2025

### 2025-12

- 2025-12-08 · **NeSTR** · [NeSTR: A Neuro-Symbolic Abductive Framework for Temporal Reasoning in Large Language Models](https://arxiv.org/abs/2512.07218)<br>
  用符号编码保留时序关系，通过一致性检查和溯因式修正处理错误的时间推断。<br>
  溯因与缺失前提 · `M` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40460/44421) · [GitHub](https://github.com/fungloeng/NeSTR)

### 2025-11

- 2025-11-06 · [Abductive Inference in Retrieval-Augmented Language Models: Generating and Validating Missing Premises](https://arxiv.org/abs/2511.04020)<br>
  先识别检索证据缺口，再生成并验证缺失前提，以补全从证据到结论的推导。<br>
  溯因与缺失前提 · `M`

### 2025-09

- 2025-09-28 · **GEAR** · [GEAR: A General Evaluation Framework for Abductive Reasoning](https://arxiv.org/abs/2509.24096)<br>
  从解释观测的一致性、对新输入的泛化和候选假设多样性评估开放式溯因。<br>
  溯因与缺失前提 · `B` · [GitHub](https://github.com/KaiyuHe998/GEAR-Abduction_evaluation)

- 2025-09-03 · **InAbHyD** · [Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning](https://arxiv.org/abs/2509.03345)<br>
  给定不完整的一阶逻辑世界和观测，同时衡量补全假设的正确性与简约性。<br>
  溯因与缺失前提 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2439/) · [GitHub](https://github.com/byrantwithyou/inabhyd)

### 2025-03

- 2025-03-26 · [Abductive Reasoning with Syllogistic Forms in Large Language Models](https://arxiv.org/abs/2603.06428)<br>
  把三段论改为给定大前提和结论反推小前提的任务，分析模型选择解释时的偏差。<br>
  溯因与缺失前提 · `B` `D` · [HAR 2024](https://doi.org/10.1007/978-3-031-84595-6_1) · [GitHub](https://github.com/kmineshima/abduction-syllogism-llm)

## 2024

### 2024-12

- 2024-12-07 · **Black Swan** · [Black Swan: Abductive and Defeasible Video Reasoning in Unpredictable Events](https://arxiv.org/abs/2412.05725)<br>
  要求多模态模型解释意外视频事件，并根据后续证据修订早期推断。<br>
  溯因与缺失前提 · `B` · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/papers/Chinchure_Black_Swan_Abductive_and_Defeasible_Video_Reasoning_in_Unpredictable_Events_CVPR_2025_paper.pdf)
