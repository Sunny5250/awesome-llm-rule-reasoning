# 演绎证明与逐步验证

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **59** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-24 · [Predicting Chain-of-Thought Correctness from Trajectory Geometry](https://arxiv.org/abs/2612.40886)<br>
  在 FOLIO、PrOntoQA 等任务上打乱推导句序，检验语义轨迹的先后顺序能否预测答案正确性。<br>
  演绎证明与逐步验证 · `D`

- 2026-12-07 · **Folio** · [Folio: Retractable Nogoods and Shared Lemmas for Multi-Branch LLM Reasoning](https://arxiv.org/abs/2612.10848)<br>
  跨分支复用前提一致的引理，记录冲突子集并允许审计后恢复误剪分支，在 ProofWriter 等任务上验证。<br>
  演绎证明与逐步验证 · `M`

- 2026-12-07 · **VERST / VERS** · [Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure](https://arxiv.org/abs/2612.10679)<br>
  把原子事实和推断写成可以转为 SMT-LIB 的逐步结构，用求解器判定构造过程奖励。<br>
  演绎证明与逐步验证 · `M` · [GitHub](https://github.com/NJUNLP/VERST)

- 2026-12-07 · **Hedge** · [Verifying and Repairing LLM Reasoning When Step Dependencies Are Uncertain](https://arxiv.org/abs/2612.10817)<br>
  为证明中不确定的步骤依赖估计概率，某步被反驳后据此选择需要重写的后续断言。<br>
  演绎证明与逐步验证 · `M`

### 2026-11

- 2026-11-24 · [Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Data](https://arxiv.org/abs/2611.33303)<br>
  固定可用推理规则，计算最短证明、不可少的前提和各证明必经的步骤，用证书排查深度捷径。<br>
  演绎证明与逐步验证 · `M` `D`

- 2026-11-06 · **Hybrid Reasoning** · [Prove What You Can: Hybrid Neurosymbolic Reasoning for Logical Natural Language Inference](https://arxiv.org/abs/2611.10319)<br>
  对模型提出的证明树逐步做局部验证，保留可证部分，并在结论不确定时尝试修复。<br>
  演绎证明与逐步验证 · `M`

### 2026-10

- 2026-10-22 · [Spinning Straw into Gold: Small Amounts of Synthetic Derivations Improve Reasoning in Instruction-Tuned Models](https://arxiv.org/abs/2612.04365)<br>
  向指令微调数据混入程序生成的多跳演绎示范，比较有无逻辑结构的过程数据对迁移的影响。<br>
  演绎证明与逐步验证 · `M` · [GitHub](https://github.com/Thiggel/Spinning-Straw-into-Gold) · [HF](https://huggingface.co/collections/flaitenberger/spinning-straw-into-gold-6b05f61d73d00487840ef9a6)

- 2026-10-17 · [Verifying Human-Written Reasoning References](https://arxiv.org/abs/2610.24690)<br>
  在 P-FOLIO 上先核对每步引用的前提，再以全部前提复查，区分漏引依据、翻译错误与人类推导错误。<br>
  演绎证明与逐步验证 · `D`

- 2026-10-08 · **ProloNg** · [Probing for Long-Horizon Deductive Reasoning Capabilities in Language Models with Prolog](https://arxiv.org/abs/2610.11592)<br>
  以 Prolog 规则构造深度可调的长程演绎任务，区分上下文检索能力与深层推断能力。<br>
  演绎证明与逐步验证 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1888/) · [GitHub](https://github.com/halnegheimish/ProloNg)

- 2026-10 · **ABED** · [ABED: Assumption-Based Bidirectional Entailment Diagnosis for Open-World Logical Reasoning](https://aclanthology.org/2026.emnlp-main.2193/)<br>
  分别诊断目标及其否定尚缺的假设是已满足、与前提冲突还是仍开放，据此决定三值蕴含标签。<br>
  演绎证明与逐步验证 · `M` · EMNLP 2026

- 2026-10 · **CRAFT** · [Correct Prediction, Wrong Steps? Consensus Reasoning Knowledge Graph for Robust Chain-of-Thought Synthesis](https://aclanthology.org/2026.emnlp-main.502/)<br>
  将多条候选推理链汇聚成知识图谱，提取共有推断重建推导过程，并在逻辑推理基准上评估。<br>
  演绎证明与逐步验证 · `M` · EMNLP 2026

- 2026-10 · [Proof Identity and Divisible Correspondence in Multi-Derivation Reasoning Evaluation](https://aclanthology.org/2026.mathnlp-main.24/)<br>
  在 ProofWriter 中区分同一规则的不同实例化，比较多条证明对应与去重方式如何改变评估。<br>
  演绎证明与逐步验证 · `D` · MathNLP 2026

- 2026-10 · **SOLID** · [SOLID: Infusing Symbolic Logic into LLMs via Dual-Verified Backward Reasoning](https://aclanthology.org/2026.emnlp-main.1528/)<br>
  先核验双向翻译一致性，再从目标回溯必要前提，使用得到的逆向推导轨迹微调模型。<br>
  演绎证明与逐步验证 · `M` · EMNLP 2026 · [GitHub](https://github.com/ejie22/SOLID)

### 2026-09

- 2026-09-29 · **Proof-R1** · [Learning to Prove, Not Just to Answer: Reinforcement Learning from Formal Verification for Natural-Language Logical Reasoning](https://arxiv.org/abs/2609.37203)<br>
  用不可满足性检查逐步履行证明义务，回溯支撑结论的依赖链以分配强化学习奖励。<br>
  演绎证明与逐步验证 · `M`

- 2026-09-28 · **SPRING** · [Rewarding Novel Deductions: Solver-guided Process Supervision for Logical Reasoning](https://arxiv.org/abs/2609.34660)<br>
  在训练期间用 SMT 求解器检查中间步骤，奖励有效且有新增信息的推断，惩罚冲突或重复步骤。<br>
  演绎证明与逐步验证 · `M`

### 2026-08

- 2026-08-20 · **VCRT** · [From Reasoning Strings to Partial Orders: Verifier-Certified Rule Transport through Quotient Policy Optimization](https://arxiv.org/abs/2609.27833)<br>
  回放相邻推理操作，用验证器识别可交换步骤，在 ProofWriter 等环境检验规则迁移。<br>
  演绎证明与逐步验证 · `M`

### 2026-07

- 2026-07-11 · [Interventional Grounding Audits: Black-Box Premise-Dependency Tests for LLM Chain-of-Thought via Predicate Substitution](https://arxiv.org/abs/2607.13069)<br>
  在 PrOntoQA 中替换单条前提的谓词，检查模型各步结论是否真正依赖该前提。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/hironao-nakamura/interventional-grounding-audits)

- 2026-07 · **Leibniz** · [Leibniz: Theory-of-Mind Driven Neuro-Symbolic Logical Reasoning via Multi-Agent Collaboration](https://aclanthology.org/2026.acl-long.924/)<br>
  安排两个智能体分别向前转化命题和从目标逆向归约，通过双向推理处理规则冲突。<br>
  演绎证明与逐步验证 · `M` · ACL 2026

### 2026-06

- 2026-06-22 · **HOLogicBench** · [HOLogicBench: Evaluating Higher-Order Logical Reasoning in LLMs](https://arxiv.org/abs/2606.23238)<br>
  用 Isabelle/HOL 核验规则与策略上的高阶推理，并提供可逐步比对的参考证明。<br>
  演绎证明与逐步验证 · `B` · [GitHub](https://github.com/wuyucheng2002/HOLMES)

### 2026-05

- 2026-05-27 · [Localizing Circuits for Deductive Reasoning Traces in Large Language Models](https://arxiv.org/abs/2605.27824)<br>
  在符号化推导和图遍历提示中定位关注步骤顺序的注意力头，分析控制推理走向的关键位置。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/phuongnm94/circuits_for_lr_traces)

- 2026-05-26 · [Reasoning Depth and Environment Complexity: A Controlled Study of RLVR Data Allocation across Logical Reasoning Tasks](https://arxiv.org/abs/2605.26934)<br>
  分离推理深度与干扰结构复杂度，比较在不同逻辑任务间分配可验证奖励训练样本的效果。<br>
  演绎证明与逐步验证 · `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2033/)

- 2026-05-23 · **A\* Post-Training** · [Learning to Reason Efficiently with A\* Post-Training](https://arxiv.org/abs/2605.24597)<br>
  用 A\* 搜索轨迹做监督微调或训练过程奖励模型，让语言模型生成正确且精简的演绎证明。<br>
  演绎证明与逐步验证 · `M`

- 2026-05-05 · [The Scaling Properties of Implicit Deductive Reasoning in Transformers](https://arxiv.org/abs/2605.04330)<br>
  在 Horn 子句上控制 Transformer 深度和前缀掩码，用反事实增强检验隐式演绎能达到的深度。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/envomp/Implicit-Deductive-Reasoning-in-Transformers)

### 2026-04

- 2026-04-21 · [Discovering a Shared Logical Subspace: Steering LLM Logical Reasoning via Alignment of Natural-Language and Symbolic Views](https://arxiv.org/abs/2604.19716)<br>
  对齐自然语言和符号推理轨迹的残差激活，提取共享子空间并沿该方向干预模型推理。<br>
  演绎证明与逐步验证 · `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.1806/)

- 2026-04-21 · [Do LLMs Game Formalization? Evaluating Faithfulness in Logical Reasoning](https://arxiv.org/abs/2604.19459)<br>
  比较一次生成和两阶段生成 Lean 证明，分别检查模型是否在形式化时误译前提、证明时虚构公理。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/koreankiwi99/formalization-gaming)

- 2026-04-07 · **ProofSketcher** · [ProofSketcher: Hybrid LLM + Lightweight Proof Checker for Reliable Math/Logic Reasoning](https://arxiv.org/abs/2604.06401)<br>
  让模型生成带类型的证明草图，再由轻量检查器把草图展开为需要逐项证明的条件。<br>
  演绎证明与逐步验证 · `M`

### 2026-03

- 2026-03-31 · **PRoSFI** · [Learning to Generate Formally Verifiable Step-by-Step Logic Reasoning via Structured Formal Intermediaries](https://arxiv.org/abs/2603.29500)<br>
  为每步推理生成结构化中间表示并交由证明器验证，只有全部步骤通过时给予高奖励。<br>
  演绎证明与逐步验证 · `M`

- 2026-03-28 · [Rethinking Easy-to-Hard: Limits of Curriculum Learning in Post-Training for Deductive Reasoning](https://arxiv.org/abs/2603.27226)<br>
  在合成逻辑和算术任务上用推理复杂度定义难度，比较由易到难课程与直接随机采样。<br>
  演绎证明与逐步验证 · `D`

- 2026-03 · [From Sentences to Proof Trees: Leveraging Language Models for Structured Reasoning](https://aclanthology.org/2026.eacl-srw.71/)<br>
  在 EntailmentBank 上比较多种提示策略生成逐步蕴含树的能力，显式展示结论依赖哪些句子。<br>
  演绎证明与逐步验证 · `M` · EACL SRW 2026

### 2026-02

- 2026-02-24 · **LogicGraph** · [LogicGraph: Benchmarking Multi-Path Logical Reasoning via Neuro-Symbolic Generation and Verification](https://arxiv.org/abs/2602.21044)<br>
  反向生成含干扰信息的多路径问题，穷举并验证最小证明集合以评估单条和多条证明的生成能力。<br>
  演绎证明与逐步验证 · `B` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.693/)

### 2026-01

- 2026-01-15 · **MatrixCoT** · [Matrix as Plan: Structured Logical Reasoning with Feedback-Driven Replanning](https://arxiv.org/abs/2601.10101)<br>
  把语句规范化并标注类型与引用，用矩阵记录推理计划，根据反馈调整后续推断。<br>
  演绎证明与逐步验证 · `M` · [WWW 2026](https://doi.org/10.1145/3774904.3792213)

- 2026-01-14 · **AAI** · [Improving Chain-of-Thought for Logical Reasoning via Attention-Aware Intervention](https://arxiv.org/abs/2601.09805)<br>
  根据少样本提示识别与逻辑运算符相关的注意力头，在推理时调整这些头的注意力分数。<br>
  演绎证明与逐步验证 · `M` · [EACL Findings 2026](https://aclanthology.org/2026.findings-eacl.152/) · [GitHub](https://github.com/phuongnm94/aai_for_logical_reasoning)

- 2026-01-06 · **Logical Phase Transitions** · [Logical Phase Transitions: Understanding Collapse in LLM Logical Reasoning](https://arxiv.org/abs/2601.02902)<br>
  逐渐增加逻辑深度，追踪模型从表现稳定到推理准确率骤降的临界区间。<br>
  演绎证明与逐步验证 · `D` · [ACL 2026](https://aclanthology.org/2026.acl-long.858/) · [GitHub](https://github.com/AI4SS/Logical-Phase-Transitions)

## 2025

### 2025-12

- 2025-12-29 · **MATP** · [Beyond Correctness: Exposing LLM-generated Logical Flaws in Reasoning via Multi-step Automated Theorem Proving](https://arxiv.org/abs/2512.23511)<br>
  把自然语言的多步推理转换为一阶逻辑，用自动定理证明器识别被正确答案遮蔽的推理错误。<br>
  演绎证明与逐步验证 · `M` `D` · [GitHub](https://github.com/zxyhp/MATP)

- 2025-12-03 · **HBLR** · [From Hypothesis to Premises: LLM-based Backward Logical Reasoning with Selective Symbolic Translation](https://arxiv.org/abs/2512.03360)<br>
  只将高置信片段译为符号，保留其余自然语言，从待证假设向后寻找所需前提。<br>
  演绎证明与逐步验证 · `M` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40434/44395) · [GitHub](https://github.com/wufeiwuwoshihua/HBLR)

- 2025-12 · [Are LLMs Rigorous Logical Reasoners? Empowering Natural Language Proof Generation by Stepwise Decoding with Contrastive Learning](https://aclanthology.org/2025.ijcnlp-long.91/)<br>
  将对比学习和困难负例用于逐步解码，提高自然语言证明生成过程中候选推断的可靠性。<br>
  演绎证明与逐步验证 · `M` · IJCNLP-AACL 2025

### 2025-11

- 2025-11-12 · [Toward Honest Language Models for Deductive Reasoning](https://arxiv.org/abs/2511.09222)<br>
  扰动图中的一条边制造前提不足的问题，考察模型在多步演绎中能否识别何时应当弃答。<br>
  演绎证明与逐步验证 · `B` `D`

- 2025-11-06 · **VeriCoT** · [VeriCoT: Neuro-symbolic Chain-of-Thought Validation via Logical Consistency Checks](https://arxiv.org/abs/2511.04662)<br>
  将每步推理形式化并注明前提来自上下文、常识或已有推导，分别检查逻辑有效性和前提依据。<br>
  演绎证明与逐步验证 · `M`

- 2025-11 · **Logic-Thinker** · [Logic-Thinker: Teaching Large Language Models to Think more Logically.](https://aclanthology.org/2025.findings-emnlp.696/)<br>
  把符号求解器内部的求解过程转为紧凑的自然语言推理链 ThinkerCoT，供语言模型学习。<br>
  演绎证明与逐步验证 · `M` · EMNLP Findings 2025

- 2025-11 · **ProofGrid** · [Stress-Testing the Reasoning Competence of Language Models With Formal Proofs](https://aclanthology.org/2025.findings-emnlp.661/)<br>
  在命题与等式逻辑上测量证明书写、检查、遮蔽恢复及补全，2026 年扩展报告为 arXiv 2605.12524。<br>
  演绎证明与逐步验证 · `B` · EMNLP Findings 2025 · [另版](https://arxiv.org/abs/2605.12524) · [GitHub](https://github.com/System-2-Labs/ProofGrid)

### 2025-10

- 2025-10-29 · [Are Language Models Efficient Reasoners? A Perspective from Logic Programming](https://arxiv.org/abs/2510.25626)<br>
  向应用题注入无关公理，将模型的自然语言证明与逻辑程序找到的最短证明对齐，衡量多余推断。<br>
  演绎证明与逐步验证 · `B` `D` · [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/62d8cb520f9ba0674daf95491ea60f81-Abstract-Conference.html) · [GitHub](https://github.com/rycolab/reasoning-efficiency)

- 2025-10-10 · [Deductive Logic in Language Models: Horizontal vs Vertical Reasoning](https://arxiv.org/abs/2510.09340)<br>
  在从头训练的小型模型上追踪蕴含链，区分逐词生成中间步骤与跨层完成隐式推导。<br>
  演绎证明与逐步验证 · `D`

### 2025-09

- 2025-09-16 · [Large Language Models Imitate Logical Reasoning, but at what Cost?](https://arxiv.org/abs/2509.12645)<br>
  跨三个模型发布时间点比较 PrOntoQA 答题准确率，以及推理能否忠实遵循示范给定的证明策略。<br>
  演绎证明与逐步验证 · `D` · [AJCAI 2025](https://doi.org/10.1007/978-981-95-4969-6_7)

- 2025-09-01 · **CSR / COS** · [Causal Consistency Regularization: Training Verifiably Sensitive Reasoning in Large Language Models](https://arxiv.org/abs/2509.01544)<br>
  用反事实敏感性正则化约束中间推导与结果的关系，测量逻辑扰动后答案是否相应变化。<br>
  演绎证明与逐步验证 · `M` `D`

### 2025-08

- 2025-08-27 · **LogicORM** · [Logical Reasoning with Outcome Reward Models for Test-Time Scaling](https://arxiv.org/abs/2508.19903)<br>
  诱导模型复述错误假设以扩充负例，训练结果奖励模型在测试时筛选演绎推理答案。<br>
  演绎证明与逐步验证 · `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1326/) · [GitHub](https://github.com/RamyaKeerthy/LogicORM)

- 2025-08-17 · **Symbolic-Aided CoT** · [Non-Interactive Symbolic-Aided Chain-of-Thought for Logical Reasoning](https://arxiv.org/abs/2508.12425)<br>
  将轻量符号表示写入少样本示范，约束证明步骤的表达和顺序，无需反复调用求解器。<br>
  演绎证明与逐步验证 · `M` · [PACLIC 2025](https://aclanthology.org/2025.paclic-1.29/)

### 2025-07

- 2025-07 · **VANESSA** · [Verifying the Steps of Deductive Reasoning Chains](https://aclanthology.org/2025.findings-acl.25/)<br>
  逐步人工标注演绎链的有效性，比较语言模型、符号方法和神经符号验证基线。<br>
  演绎证明与逐步验证 · `B` `M` · ACL Findings 2025

### 2025-06

- 2025-06-20 · **DREAM** · [Towards Advanced Mathematical Reasoning for LLMs via First-Order Logic Theorem Proving](https://arxiv.org/abs/2506.17104)<br>
  在 447 条 Lean 4 定理上评测多步一阶逻辑证明，以公理引导策略多样化并反馈子命题错误。<br>
  演绎证明与逐步验证 · `B` `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.628/)

- 2025-06-05 · **FineLogic** · [Dissecting Logical Reasoning in LLMs: A Fine-Grained Evaluation and Supervision Study](https://arxiv.org/abs/2506.04810)<br>
  分开评估结果、单步有效性和内部表示，比较自然语言与三种符号监督对长链迁移的影响。<br>
  演绎证明与逐步验证 · `B` `M` `D` · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.926/) · [GitHub](https://github.com/YujunZhou/FineLogic)

### 2025-05

- 2025-05-26 · [Large Language Models' Reasoning Stalls: An Investigation into the Capabilities of Frontier Models](https://arxiv.org/abs/2505.19676)<br>
  在 PrOntoQA 的 Steamroller 问题上比较模型遵循前向链式等自动证明策略的能力。<br>
  演绎证明与逐步验证 · `D`

- 2025-05-20 · **FOL-Traces** · [FOL-Traces: Verified First-Order Logic Reasoning Traces at Scale](https://arxiv.org/abs/2505.14932)<br>
  提供程序核验的一阶逻辑推导轨迹，用遮蔽操作预测和推导步骤补全评估过程可靠性。<br>
  演绎证明与逐步验证 · `B` · [EACL Findings 2026](https://aclanthology.org/2026.findings-eacl.115/) · [Dataset](https://huggingface.co/datasets/fol-traces/fol-traces)

### 2025-04

- 2025-04-18 · **LogicTree** · [LogicTree: Structured Proof Exploration for Coherent and Rigorous Logical Reasoning with Large Language Models](https://arxiv.org/abs/2504.14089)<br>
  把多前提组合搜索拆成顺序选择，用缓存复用已知推导，减少重复探索。<br>
  演绎证明与逐步验证 · `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1054/) · [GitHub](https://github.com/kang-ml/LogicTree)

### 2025-02

- 2025-02-10 · **ProverQA / ProverGen** · [Large Language Models Meet Symbolic Provers for Logical Reasoning Evaluation](https://arxiv.org/abs/2502.06563)<br>
  结合语言模型与符号证明器生成多样的一阶逻辑问题及有证明依据的中间推导。<br>
  演绎证明与逐步验证 · `B` `M` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/862819c227b16f9af64dd6ad6cfdf275-Abstract-Conference.html) · [GitHub](https://github.com/opendatalab/ProverGen)

## 2024

### 2024-12

- 2024-12-22 · **Aristotle** · [Aristotle: Mastering Logical Reasoning with A Logic-Complete Decompose-Search-Resolve Framework](https://arxiv.org/abs/2412.16953)<br>
  在问题分解、搜索路由与求解三个环节都显式使用逻辑表达式和规则。<br>
  演绎证明与逐步验证 · `M` · [ACL 2025](https://aclanthology.org/2025.acl-long.153/) · [GitHub](https://github.com/Aiden0526/Aristotle)

### 2024-11

- 2024-11-06 · [A Implies B: Circuit Analysis in LLMs for Propositional Logical Reasoning](https://arxiv.org/abs/2411.04105)<br>
  在需要组合多条事实的最小命题任务中定位模型回路，检验推理子步骤是否沿网络层依次完成。<br>
  演绎证明与逐步验证 · `D`

- 2024-11 · **LLM-TRes** · [Verifiable, Debuggable, and Repairable Commonsense Logical Reasoning via LLM-based Theory Resolution](https://aclanthology.org/2024.emnlp-main.379/)<br>
  以理论归结将模型提供的常识纳入可验证推理，支持调试与修复导致错误的公理。<br>
  演绎证明与逐步验证 · `M` · EMNLP 2024

### 2024-10

- 2024-10-12 · **MuseD** · [Boosting Deductive Reasoning with Step Signals In RLHF](https://arxiv.org/abs/2410.09528)<br>
  自动合成难度可控的多步演绎训练和测试样本，并在 RLHF 中引入逐步反馈。<br>
  演绎证明与逐步验证 · `B` `M` · [GitHub](https://github.com/zhangyipin/mused)

- 2024-10-11 · **P-FOLIO** · [P-FOLIO: Evaluating and Improving Logical Reasoning with Abundant Human-Written Reasoning Chains](https://arxiv.org/abs/2410.09207)<br>
  人工撰写一阶逻辑故事的逐步证明，评估单步规则分类和多路径推导，并研究示范与微调的收益。<br>
  演绎证明与逐步验证 · `B` `M` · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.966/) · [Dataset](https://huggingface.co/datasets/yale-nlp/P-FOLIO)

### 2024-08

- 2024-08-07 · [Automated Theorem Provers Help Improve Large Language Model Reasoning](https://arxiv.org/abs/2408.03492)<br>
  在 PrOntoQA 的 Steamroller 问题上将语言模型用作翻译器，交由逻辑程序或自动证明器求解。<br>
  演绎证明与逐步验证 · `M`
