# 形式逻辑与语义转换

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **81** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-11 · [Evaluating LLM Translation into First-Order Logic: Surface Similarity and Prover Accuracy](https://arxiv.org/abs/2612.18742)<br>
  在 FOLIO 和 ProverQA 上比较公式相似度与证明器准确率，发现错误翻译也能导出正确答案。<br>
  形式逻辑与语义转换 · `D`

### 2026-11

- 2026-11-24 · **FOL-Proof** · [FOL-Proof: Verifying LLM Text-to-Logic Translations via Deterministic Semantics](https://arxiv.org/abs/2611.33078)<br>
  用独立语义分析产生候选解释，再由 SMT 求解器检验模型翻译的一阶逻辑公式是否与其等价。<br>
  形式逻辑与语义转换 · `M`

### 2026-10

- 2026-10-23 · **LGMT** · [LGMT: A Tool for Testing the Logical Reasoning Reliability of LLMs](https://arxiv.org/abs/2610.32627)<br>
  用一阶逻辑等价变换构造对照题，检查同一蕴含关系改写后模型判断是否一致。<br>
  形式逻辑与语义转换 · `M` `D` · [GitHub](https://github.com/MaxwelsDonc/lgmt-tool)

- 2026-10-18 · **LoGIST** · [When Form Changes but Logic Doesn't: Building Logic-invariant LLMs through Logical Structure](https://arxiv.org/abs/2610.25402)<br>
  把逻辑结构编码为决策图嵌入，引导模型在等价改写与未见逻辑形式下保持一致。<br>
  形式逻辑与语义转换 · `M` `D` · [GitHub](https://github.com/GraphmindDartmouth/LoGIST)

- 2026-10-16 · **CBE** · [Competence-Based Evaluation of Logical Reasoning in Large Language Models](https://arxiv.org/abs/2610.22894)<br>
  固定排序规则，同时改变输入规模和题目呈现形式，检验模型在一族同规则任务上能否稳定答对。<br>
  形式逻辑与语义转换 · `B` `D`

- 2026-10-09 · **SAT-RL** · [SAT-RL: Training Language Models for Logical Reasoning with Symbolic Solvers](https://arxiv.org/abs/2610.14402)<br>
  利用多轮工具执行反馈做强化学习，训练模型在逻辑问题上与符号求解器协作。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/sunjia72/SAT-RL)

- 2026-10-08 · [Natural Language to First-Order Logic LLM-based Autoformalization](https://arxiv.org/abs/2610.12030)<br>
  在自然语言自动形式化中区分本体抽取和逻辑翻译，梳理相关数据集、指标与改进方法。<br>
  形式逻辑与语义转换 · `S` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.568/)

- 2026-10 · **Multi-MALLS** · [Multi-MALLS: A Multilingual Benchmark for Natural Language to First-Order Logic Translation](https://aclanthology.org/2026.findings-emnlp.94/)<br>
  用多语言规则表述检验自然语言转一阶逻辑的跨语言泛化能力。<br>
  形式逻辑与语义转换 · `B` · EMNLP Findings 2026

### 2026-09

- 2026-09-27 · **SIV** · [Quizzing the Translation: A Prover-Grounded Evaluation Metric for NL→FOL](https://arxiv.org/abs/2609.33612)<br>
  从参考公式生成两类探针，用证明器检验候选公式在语义上有无漏译或额外断言。<br>
  形式逻辑与语义转换 · `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.310/) · [GitHub](https://github.com/pu-suo/siv-metric)

### 2026-07

- 2026-07-29 · [Benchmarking LLM Competence on Logical Inference over Probability Operators](https://arxiv.org/abs/2607.27405)<br>
  以 15 种推断模板生成含可能性、必然性等情态词的命题，测量否定和措辞变化下的推断能力。<br>
  形式逻辑与语义转换 · `B`

- 2026-07-25 · **SymStep** · [SymStep: Symbolic Step Verification for Logical Reasoning](https://arxiv.org/abs/2607.23055)<br>
  要求模型逐次提交原子断言，由约束传播器拒绝冲突并补全蕴含事实，可再提示优先处理候选最少的变量。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/Zangir/SymStep)

- 2026-07-24 · **HexLogicAgent** · [Semiotic logical hexagon theory for LLM logical reasoning](https://arxiv.org/abs/2607.21933)<br>
  按逻辑六边形组织自然语言陈述间的语义关系，再分步验证后续逻辑推导。<br>
  形式逻辑与语义转换 · `M`

- 2026-07-23 · **Euclid-MCP** · [Euclid-MCP: A Model Context Protocol Server for Deterministic Logical Reasoning via Prolog](https://arxiv.org/abs/2607.21412)<br>
  用中间语言 Euclid-IR 表示 Horn 子句，再编译为 Prolog 并通过 MCP 提供确定性推断。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/meob/Euclid-MCP)

- 2026-07 · **Fact-FOLX-KG / FOLX Prover** · [Extending First-Order Logic for Factual Reasoning over Knowledge Graphs](https://aclanthology.org/2026.acl-long.1230/)<br>
  扩展一阶逻辑的比较谓词和计数量词，用可执行程序验证知识图谱中的复杂事实命题。<br>
  形式逻辑与语义转换 · `B` `M` · ACL 2026

- 2026-07 · **SituW** · [Injecting Context via Situation Working Memory for Logical Reasoning with LLMs](https://aclanthology.org/2026.acl-long.1499/)<br>
  沿时间、空间、因果等维度更新情境记忆，帮助模型跟踪多步推理后仍成立的事实。<br>
  形式逻辑与语义转换 · `M` · ACL 2026

- 2026-07 · **MAC-Reasoner** · [MAC-Reasoner: A Multi-Agent Collaborative Framework for Enhancing Logical Reasoning in Large Language Models](https://aclanthology.org/2026.findings-acl.233/)<br>
  把求解器运行结果转成含逻辑约束的上下文，由多个智能体协作定位并处理冲突。<br>
  形式逻辑与语义转换 · `M` · ACL Findings 2026

- 2026-07 · **PrefRAG / SemanticPref** · [PrefRAG: Correcting Semantic Errors in Auto-Formalization for Logical Reasoning with Program Preference RAG](https://aclanthology.org/2026.findings-acl.795/)<br>
  合成包含语义错误的程序偏好对并检索相关示例，修复能执行但含义有误的形式化结果。<br>
  形式逻辑与语义转换 · `M` · ACL Findings 2026 · [GitHub](https://github.com/sysulic/PrefRAG)

### 2026-06

- 2026-06-19 · **Coherence Under Commitment** · [Coherence Under Commitment: Probing Generalization and Vacuous Memorization in LLM Logical Reasoning](https://arxiv.org/abs/2606.21083)<br>
  联合考察两次查询结果的一致性和模型是否给出实质判断，防止以回避作答换取形式一致。<br>
  形式逻辑与语义转换 · `D`

- 2026-06-18 · **QMFOLBench** · [QMFOL: Benchmarking Large Language Model Reasoning via Quantifiable Monadic First-Order Logic Test Case Generation](https://arxiv.org/abs/2606.20227)<br>
  在一元谓词一阶逻辑上控制推理复杂性，通过回译和证明器核验自然语言题目与逻辑式的一致性。<br>
  形式逻辑与语义转换 · `B`

- 2026-06-16 · **ChLogic** · [ChLogic: Evaluating Robustness of Logical Reasoning in Chinese Expressions](https://arxiv.org/abs/2606.17905)<br>
  用中英对齐的逻辑问题检查语言和表达变化是否改变模型对同一推理结构的判断。<br>
  形式逻辑与语义转换 · `B` `D`

- 2026-06-15 · [Quantifying Consistency in LLM Logical Reasoning via Structural Uncertainty](https://arxiv.org/abs/2606.17312)<br>
  让模型对自行采样的解答做成对偏好判断，从排序分布的稳定性估计推理不确定性。<br>
  形式逻辑与语义转换 · `D`

- 2026-06-01 · **FOLIO / MALLS corrections** · [Fixing FOLIO and MALLS: Verified Annotations and an LLM-assisted Framework to Focus Human Relabeling](https://arxiv.org/abs/2606.02837)<br>
  人工审查 FOLIO 验证集及部分 MALLS 测试样本，区分公式错误、文本歧义与推断标签错误并发布修订标注。<br>
  形式逻辑与语义转换 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.576/) · [Dataset](https://huggingface.co/datasets/DSAVlab-UNIUD/FOLIO_validation-curated)

### 2026-05

- 2026-05-25 · **SSR** · [Symbolic-Neural Soft-Logic Reasoning: Towards Robust and Verifiable Thinking Chains via Cooperative Evolution](https://arxiv.org/abs/2605.25618)<br>
  将硬性逻辑判断放宽为软逻辑推理，协同语言模型和符号组件生成可验证的训练推导链。<br>
  形式逻辑与语义转换 · `M`

### 2026-04

- 2026-04-26 · [Knowledge Vector of Logical Reasoning in Large Language Models](https://arxiv.org/abs/2604.23877)<br>
  比较不同逻辑推理类型的表示向量，用互补损失与子空间约束改进向量干预。<br>
  形式逻辑与语义转换 · `M` `D` · [ACL 2026](https://aclanthology.org/2026.acl-long.2021/) · [GitHub](https://github.com/lei-nlp-lab/knowledge_vector_acl_2026)

- 2026-04-20 · **NARS-Reasoning-v0.1** · [From Natural Language to Executable Narsese: A Neuro-Symbolic Benchmark and Pipeline for Reasoning with NARS](https://arxiv.org/abs/2604.18873)<br>
  将自然语言、一阶逻辑和可执行 Narsese 对齐，用非公理推理系统验证真、假、未知三类判断。<br>
  形式逻辑与语义转换 · `B` `M`

- 2026-04-03 · **DeltaLogic** · [DeltaLogic: Minimal Premise Edits Reveal Belief-Revision Failures in Logical Reasoning Models](https://arxiv.org/abs/2604.02733)<br>
  将静态题改成前提最小变动的短序列，检验模型能否只在证据要求时修正原有结论。<br>
  形式逻辑与语义转换 · `B` `D`

### 2026-03

- 2026-03-18 · **Draft-and-Prune** · [Draft-and-Prune: Improving the Reliability of Auto-formalization for Logical Reasoning](https://arxiv.org/abs/2603.17233)<br>
  生成多种候选形式化方案，验证并剪去不可靠路径，再对剩余方案的求解结果投票。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/zyni2001/draft-and-prune)

- 2026-03-12 · **CGD-PD** · [Compositional Consistency-Guided Decoding for Three-Way Logical Question Answering](https://arxiv.org/abs/2604.06196)<br>
  对假设和机械取反后的假设施加三值标签的一致性约束，结合定向二值蕴含查询校正预测。<br>
  形式逻辑与语义转换 · `M` · [ICML Compositional Learning Workshop 2026](https://openreview.net/attachment?id=YGMXm4g0fI&name=pdf)

### 2026-02

- 2026-02-06 · **LogicSkills** · [LogicSkills: A Structured Benchmark for Formal Reasoning in Large Language Models](https://arxiv.org/abs/2602.06533)<br>
  分别测量形式化、有限反模型构造与有效性判断，用英语和无意义词版本控制语义线索。<br>
  形式逻辑与语义转换 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.98/) · [GitHub](https://github.com/brianrabern/LogicSkills)

### 2026-01

- 2026-01-29 · **NL2LOGIC** · [NL2LOGIC: AST-Guided Translation of Natural Language into First-Order Logic with Large Language Models](https://arxiv.org/abs/2602.13237)<br>
  递归分析自然语言子句，用抽象语法树确定性生成供求解器执行的一阶逻辑代码。<br>
  形式逻辑与语义转换 · `M` · [EACL Findings 2026](https://aclanthology.org/2026.findings-eacl.317/) · [GitHub](https://github.com/peng-gao-lab/nl2logic)

- 2026-01-23 · **Scaling the Scaling Logic** · [Scaling the Scaling Logic: Agentic Meta-Synthesis of Logic Reasoning](https://arxiv.org/abs/2602.13218)<br>
  让智能体迭代生成任务族规范，筛选可验证样本用于训练，并测量在 KOR-Bench 等任务上的迁移。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/AdAstraAbyssoque/Scaling-the-Scaling-Logic)

- 2026-01-14 · **Incremental inference** · [Improving Symbolic Translation of Language Models for Logical Reasoning](https://arxiv.org/abs/2601.09446)<br>
  先生成谓词再翻译为一阶逻辑，将错误分型后用合成数据微调小模型。<br>
  形式逻辑与语义转换 · `M`

- 2026-01-12 · **IFDNS** · [IFDNS: An Iterative Feedback-Driven Neuro-Symbolic Method for Faithful Logical Reasoning](https://arxiv.org/abs/2601.07464)<br>
  在逻辑抽取和翻译阶段多轮反馈，逐步修正自然语言条件关系的形式表示。<br>
  形式逻辑与语义转换 · `M`

- 2026-01-07 · **PropLogic-MI** · [Towards a Mechanistic Understanding of Propositional Logical Reasoning in Large Language Models](https://arxiv.org/abs/2601.04260)<br>
  针对 11 条命题规则的一跳和两跳推理做因果干预，定位分层计算、事实回查和注意力头的作用。<br>
  形式逻辑与语义转换 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1260/)

- 2026-01-05 · **ChaosBench-Logic** · [ChaosBench-Logic: A Benchmark for Logical and Symbolic Reasoning on Chaotic Dynamical Systems](https://arxiv.org/abs/2601.01982)<br>
  在混沌动力系统的统一一阶逻辑本体上测试多跳蕴含、反事实与跨轮一致性。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/11NOel11/ChaosBench-Logic)

## 2025

### 2025-11

- 2025-11-14 · [Do LLMs Really Struggle at NL-FOL Translation? Revealing their Strengths via a Novel Benchmarking Strategy](https://arxiv.org/abs/2511.11816)<br>
  设计自然语言到一阶逻辑的评估协议，分析模板记忆和数据污染对句级逻辑理解测量的干扰。<br>
  形式逻辑与语义转换 · `D` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40258/44219) · [GitHub](https://github.com/dslab-uniud/NL-FOL-LT)

- 2025-11-11 · [Can LLM Agents Really Debate? A Controlled Study of Multi-Agent Debate in Logical Reasoning](https://arxiv.org/abs/2511.07784)<br>
  在骑士、无赖和间谍谜题中控制辩论顺序、团队规模和置信度可见性，逐步核验群体推理。<br>
  形式逻辑与语义转换 · `D`

- 2025-11-05 · **LFC-DA** · [LFC-DA: Logical Formula-Controlled Data Augmentation for Enhanced Logical Reasoning](https://arxiv.org/abs/2511.03372)<br>
  从命题表达式编译规则库，在有界状态空间内搜索有效公式，再转写为自然语言训练题。<br>
  形式逻辑与语义转换 · `M`

- 2025-11 · **LogicSim** · [Into The Limits of Logic: Alignment Methods for Formal Logical Reasoning](https://aclanthology.org/2025.mathnlp-main.8/)<br>
  在 FOLIO 衍生的偏好数据上对齐翻译与推断，并用前提数量和重合度等逻辑信息评价译文。<br>
  形式逻辑与语义转换 · `M` `D` · MathNLP 2025

### 2025-10

- 2025-10-21 · **ActivationReasoning** · [ActivationReasoning: Logical Reasoning in Latent Activation Spaces](https://arxiv.org/abs/2510.18184)<br>
  把模型内部激活的概念映射为命题，在其上应用显式规则组合出新概念并引导生成。<br>
  形式逻辑与语义转换 · `M` · [ICLR 2026](https://openreview.net/pdf?id=gGJh5AZTG7)

- 2025-10-12 · [Adaptive Selection of Symbolic Languages for Improving LLM Logical Reasoning](https://arxiv.org/abs/2510.10703)<br>
  针对题目选择一阶逻辑、逻辑程序或布尔可满足性表示，再调用相应求解器。<br>
  形式逻辑与语义转换 · `M`

### 2025-09

- 2025-09-30 · **MuSLR / LogiCAM** · [MuSLR: Multimodal Symbolic Logical Reasoning](https://arxiv.org/abs/2509.25851)<br>
  在多模态输入上测试给定形式规则的符号推断能力，并提出 LogiCAM 改善推理。<br>
  形式逻辑与语义转换 · `B` `M` · [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/4a69d58b1a64fd931ef72cd93b71dcbe-Abstract-Conference.html) · [Project](https://llm-symbol.github.io/MuSLR)

- 2025-09-29 · **RepublicQA / LogicAgent** · [Semantic-Aware Logical Reasoning via a Semiotic Framework](https://arxiv.org/abs/2509.24765)<br>
  联合控制命题的语义复杂度和推理深度，用多视角语义分析配合自动演绎及反思验证。<br>
  形式逻辑与语义转换 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.835/) · [GitHub](https://github.com/AI4SS/Logic-Agent)

- 2025-09-26 · [Advancing Natural Language Formalization to First Order Logic with Fine-tuned LLMs](https://arxiv.org/abs/2509.22338)<br>
  在 MALLS、Willow 和 FOLIO 等数据上检验给定谓词列表等训练策略能否提高规则形式化的准确性。<br>
  形式逻辑与语义转换 · `M` `D`

- 2025-09-22 · [Robustness of Neurosymbolic Reasoners on First-Order Logic Problems](https://arxiv.org/abs/2509.17377)<br>
  对一阶逻辑题改变单个谓词或互换常量角色，检查神经符号推理能否跟随语义变化。<br>
  形式逻辑与语义转换 · `D` · [ALTA 2025](https://aclanthology.org/2025.alta-main.1/)

- 2025-09-19 · **DivLogicEval** · [DivLogicEval: A Framework for Benchmarking Logical Reasoning Evaluation in Large Language Models](https://arxiv.org/abs/2509.15587)<br>
  用反直觉组合的自然语句构造经典逻辑题，并设计指标减弱答案偏好和随机命中的影响。<br>
  形式逻辑与语义转换 · `B` · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.47/) · [Project](https://ttchungc.github.io/projects/divlogiceval/)

- 2025-09 · **GeoLogicQA** · [A Benchmark for Evaluating Logical Reasoning in Georgian For Large Language Models](https://aclanthology.org/2025.lowresnlp-1.13/)<br>
  以人工筛选的 100 道格鲁吉亚语问题评估低资源语言下的逻辑判断与推断能力。<br>
  形式逻辑与语义转换 · `B` · LoResLM 2025

### 2025-08

- 2025-08-31 · **SATQuest** · [SATQuest: A Verifier for Logical Reasoning Evaluation and Reinforcement Fine-Tuning of LLMs](https://arxiv.org/abs/2509.00930)<br>
  从合取范式生成多种可满足性任务，用 PySAT 验证模型回答并为强化微调提供奖励。<br>
  形式逻辑与语义转换 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.96/) · [GitHub](https://github.com/sdpkjc/SATQuest)

- 2025-08 · [In the Mood for Inference: Logic-Based Natural Language Inference with Large Language Models](https://aclanthology.org/2025.naloma-1.4/)<br>
  让模型以元提示抽取逻辑表示后交由 Prover9 推理，并单独测量注入常识公理的影响。<br>
  形式逻辑与语义转换 · `M` `D` · NALOMA 2025

### 2025-07

- 2025-07 · **Mystery-Zebra** · [Lexical Recall or Logical Reasoning: Probing the Limits of Reasoning Abilities in Large Language Models](https://aclanthology.org/2025.acl-long.664/)<br>
  对经典网格逻辑题混淆词汇，并用多种尺寸和难度的新题检验逻辑抽象能力。<br>
  形式逻辑与语义转换 · `B` · ACL 2025

- 2025-07 · **Logical DA** · [Logical DA: Enhancing Data Augmentation for Logical Reasoning via a Multi-Agent System](https://aclanthology.org/2025.findings-acl.356/)<br>
  让多个智能体配合合成数据和检查标签一致性，以降低少样本逻辑推理增强数据中的噪声。<br>
  形式逻辑与语义转换 · `M` · ACL Findings 2025

- 2025-07 · **LTRAG** · [LTRAG: Enhancing Autoformalization and Self-refinement for Logical Reasoning with Thought-Guided RAG](https://aclanthology.org/2025.findings-acl.126/)<br>
  检索带有思考过程的形式化示例，为逻辑问题的程序生成和错误修订提供参考。<br>
  形式逻辑与语义转换 · `M` · ACL Findings 2025 · [GitHub](https://github.com/sysulic/LTRAG)

### 2025-06

- 2025-06-05 · **SoLT / MenTaL** · [Are LLMs Stable Formal Logic Translators in Logical Reasoning Across Linguistically Diversified Texts?](https://arxiv.org/abs/2506.04575)<br>
  用多层等价改写测试概念的符号漂移，显式维护概念与符号对照表以统一规则中的指代。<br>
  形式逻辑与语义转换 · `B` `M` · [WWW 2026](https://doi.org/10.1145/3774904.3792161) · [GitHub](https://github.com/wufeiwuwoshihua/LinguDiver)

### 2025-05

- 2025-05-26 · **Enigmata / Enigmata-Eval** · [Enigmata: Scaling Logical Reasoning in Large Language Models with Synthetic Verifiable Puzzles](https://arxiv.org/abs/2505.19914)<br>
  配对构造谜题生成器和验证器，支持多任务强化学习，并用独立评测题检验推断能力。<br>
  形式逻辑与语义转换 · `B` `M` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/058460c719f190500568b341bd06875f-Abstract-Conference.html) · [Project](https://seed-enigmata.github.io)

- 2025-05-26 · **SynLogic** · [SynLogic: Synthesizing Verifiable Reasoning Data at Scale for Learning Logical Reasoning and Beyond](https://arxiv.org/abs/2505.19641)<br>
  用面向 35 类逻辑任务的合成器和自动验证器生成可用于强化学习的训练样本。<br>
  形式逻辑与语义转换 · `M` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/926ec82c83afe07db613956ae48c6700-Abstract-Conference.html) · [GitHub](https://github.com/MiniMax-AI/SynLogic)

- 2025-05-22 · **FormalEval** · [Do Large Language Models Excel in Complex Logical Reasoning with Formal Language?](https://arxiv.org/abs/2505.16998)<br>
  比较不同形式语言和推理轨迹的迁移效果，筛选训练样本以提升小模型跨表示泛化能力。<br>
  形式逻辑与语义转换 · `M` `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.855/) · [GitHub](https://github.com/jiangjin1999/FormalEval)

- 2025-05-21 · **Mixture-of-Thought** · [Learning to Reason via Mixture-of-Thought for Logical Reasoning](https://arxiv.org/abs/2505.15817)<br>
  联合训练自然语言、代码与真值表三种推理表示，让模型借助枚举逻辑情形求解。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/zhengkid/Truth_Table_Logical_Reasoning)

- 2025-05-21 · **TurnaboutLLM** · [TurnaboutLLM: A Deductive Reasoning Benchmark from Detective Games](https://arxiv.org/abs/2505.15712)<br>
  从侦探游戏构造长叙事冲突检测题，要求模型定位证词与证据的矛盾。<br>
  形式逻辑与语义转换 · `B` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.101/) · [GitHub](https://github.com/zharry29/turnabout_llm)

### 2025-04

- 2025-04-09 · **SmartyPat-Bench / SmartyPat** · [Socrates or Smartypants: Testing Logic Reasoning Capabilities of Large Language Models with Logic Programming-based Test Oracles](https://arxiv.org/abs/2504.12312)<br>
  以真实帖文构建逻辑谬误测试集，并由 Prolog 规则生成谬误样本交给模型润色。<br>
  形式逻辑与语义转换 · `B` `M` · [GitHub](https://github.com/ltroin/Smartybench)

- 2025-04 · **Code4Logic** · [Few-Shot Natural Language to First-Order Logic Translation via Code Generation](https://aclanthology.org/2025.naacl-long.547/)<br>
  在少样本示范中插入代码片段作为中介，帮助模型将自然语言条件翻译为一阶逻辑。<br>
  形式逻辑与语义转换 · `M` · NAACL 2025

### 2025-03

- 2025-03-25 · **Rosetta-PL** · [Rosetta-PL: Propositional Logic as a Benchmark for Large Language Model Reasoning](https://arxiv.org/abs/2505.00001)<br>
  将 Lean 命题转换到自定义逻辑语言，研究转换时保留逻辑关系对模型泛化的影响。<br>
  形式逻辑与语义转换 · `B` · [NAACL SRW 2025](https://aclanthology.org/2025.naacl-srw.53/)

### 2025-02

- 2025-02-24 · **EPF / EPR** · [Entailment-Preserving First-order Logic Representations in Natural Language Entailment](https://arxiv.org/abs/2502.16757)<br>
  将形式化质量定义为能否保留自然语言蕴含关系，设计无需参考公式的评估指标。<br>
  形式逻辑与语义转换 · `B` `D` · [ACL 2025](https://aclanthology.org/2025.acl-long.286/)

- 2025-02-24 · [Intermediate Languages Matter: Formal Choice Drives Neurosymbolic LLM Reasoning](https://arxiv.org/abs/2502.17216)<br>
  固定自然语言任务并切换四种形式语言，分解中间表示对语法有效性和语义正确性的影响。<br>
  形式逻辑与语义转换 · `D`

- 2025-02-24 · **Logic Haystacks** · [Logic Haystacks: Probing LLMs Long-Context Logical Reasoning (Without Easily Identifiable Unrelated Padding)](https://arxiv.org/abs/2502.17169)<br>
  生成含至多 2,048 个子句并配有一阶逻辑形式的长文本，要求模型定位证据和检测矛盾。<br>
  形式逻辑与语义转换 · `B` · [EACL 2026](https://aclanthology.org/2026.eacl-short.3/)

- 2025-02-21 · [Empowering LLMs with Logical Reasoning: A Comprehensive Survey](https://arxiv.org/abs/2502.15652)<br>
  梳理提升大模型逻辑推理的方法与基准，按蕴含、否定和传递等关系讨论一致性。<br>
  形式逻辑与语义转换 · `S` · [IJCAI 2025](https://ijcai.org/proceedings/2025/1155)

- 2025-02-20 · [On the logical skills of large language models: evaluations using arbitrarily complex first-order logic problems](https://arxiv.org/abs/2502.14180)<br>
  生成复杂度可控的一阶逻辑集合论命题，用真假判定测试推理规划能力。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/bkuckuck/logical-skills-of-llms)

- 2025-02-13 · [Logical Reasoning in Large Language Models: A Survey](https://arxiv.org/abs/2502.09100)<br>
  按演绎、归纳、溯因与类比分解大模型逻辑推理，比较基准、训练和推理增强技术。<br>
  形式逻辑与语义转换 · `S`

- 2025-02-04 · [Investigating the Robustness of Deductive Reasoning with Large Language Models](https://arxiv.org/abs/2502.04352)<br>
  生成七组含噪声或反事实陈述的扰动数据，对比直接推理与自动形式化方法的鲁棒性。<br>
  形式逻辑与语义转换 · `B` `D` · [ECAI 2025](https://doi.org/10.3233/FAIA251007)

### 2025-01

- 2025-01-28 · **SSV** · [Instantiation-based Formalization of Logical Reasoning Tasks using Language Models and Logical Solvers](https://arxiv.org/abs/2501.16961)<br>
  让模型为抽象逻辑式生成具体实例并交给求解器检验，用实例反查形式化过程的语义错误。<br>
  形式逻辑与语义转换 · `M` · [IJCAI 2025](https://ijcai.org/proceedings/2025/516)

- 2025-01-24 · **JustLogic** · [JustLogic: A Comprehensive Benchmark for Evaluating Deductive Reasoning in Large Language Models](https://arxiv.org/abs/2501.14851)<br>
  合成词汇、句法和论证结构可变的命题逻辑任务，降低先验知识对推导的影响。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/michaelchen-lab/JustLogic)

- 2025-01-24 · **VERUS-LM** · [VERUS-LM: a Versatile Framework for Combining LLMs with Symbolic Reasoning](https://arxiv.org/abs/2501.14540)<br>
  把领域知识与具体查询分开编码，让通用提示和符号求解器支持多种推断。<br>
  形式逻辑与语义转换 · `M` · [ICLP 2025](https://doi.org/10.4204/eptcs.439.5)

## 2024

### 2024-12

- 2024-12 · [A Closer Look at Tool-based Logical Reasoning with LLMs: The Choice of Tool Matters](https://aclanthology.org/2024.alta-1.4/)<br>
  对比不同符号求解器及其输入语言，检查神经符号推断表现有多少取决于工具选择。<br>
  形式逻辑与语义转换 · `D` · ALTA 2024

### 2024-11

- 2024-11-26 · [Meaningless is better: hashing bias-inducing words in LLM prompts improves performance in logical reasoning and statistical learning](https://arxiv.org/abs/2411.17304)<br>
  用无意义标识符掩去可能诱发偏差的词，检验外部知识线索对逻辑判断的干扰。<br>
  形式逻辑与语义转换 · `M` `D`

### 2024-10

- 2024-10-30 · **Knights and Knaves** · [On Memorization of Large Language Models in Logical Reasoning](https://arxiv.org/abs/2410.23123)<br>
  动态生成骑士与无赖谜题，用轻微改写测量模型记忆训练实例和泛化推理的差异。<br>
  形式逻辑与语义转换 · `B` `D` · [IJCNLP-AACL 2025](https://aclanthology.org/2025.ijcnlp-long.148/) · [Project](https://memkklogic.github.io)

- 2024-10-29 · **LINA** · [Leveraging LLMs for Hypothetical Deduction in Logical Inference: A Neuro-Symbolic Approach](https://arxiv.org/abs/2410.21779)<br>
  由模型抽取命题并执行假设演绎，减少对外部逻辑求解器的依赖。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/wufeiwuwoshihua/nshy)

- 2024-10-10 · **Divide and Translate** · [Divide and Translate: Compositional First-Order Logic Translation and Verification for Complex Logical Reasoning](https://arxiv.org/abs/2410.08047)<br>
  按逻辑依赖分解复杂语句并组合一阶逻辑子式，再以两类验证算法筛选译法。<br>
  形式逻辑与语义转换 · `M` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3e592c571de69a43d7a870ea89c7e33a-Abstract-Conference.html)

### 2024-09

- 2024-09-28 · **HYBRIDMIND** · [HYBRIDMIND: Meta Selection of Natural Language and Symbolic Language for Enhanced LLM Reasoning](https://arxiv.org/abs/2409.19381)<br>
  训练选择器逐题判断应使用自然语言推理还是符号求解，并在 FOLIO 等任务上评测。<br>
  形式逻辑与语义转换 · `M`

- 2024-09-26 · **Logic-of-Thought** · [Logic-of-Thought: Injecting Logic into Contexts for Full Reasoning in Large Language Models](https://arxiv.org/abs/2409.17539)<br>
  抽取命题逻辑表达式，执行逻辑扩展后把所得信息补入原文上下文供模型继续推理。<br>
  形式逻辑与语义转换 · `M` · [NAACL 2025](https://aclanthology.org/2025.naacl-long.510/) · [GitHub](https://github.com/HEA1OR/lot)

- 2024-09-24 · [Strategies for Improving NL-to-FOL Translation with LLMs: Data Generation, Incremental Fine-Tuning, and Verification](https://arxiv.org/abs/2409.16461)<br>
  按类型分析一阶逻辑翻译错误，研究生成训练数据、增量微调和验证对错误修复的影响。<br>
  形式逻辑与语义转换 · `M` `D` · [GitHub](https://github.com/RamyaKeerthy/Translation-NL2FOL)

### 2024-07

- 2024-07-06 · **LogicVista** · [LogicVista: Multimodal LLM Logical Reasoning Benchmark in Visual Contexts](https://arxiv.org/abs/2407.04973)<br>
  在视觉情境中构造覆盖五类逻辑任务的选择题，测试多模态模型联合识别信息和推断结论的能力。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/Yijia-Xiao/LogicVista)

- 2024-07 · [大模型逻辑推理研究综述(Survey on Logical Reasoning of Large Pre-trained Language Models)](https://aclanthology.org/2024.ccl-2.3/)<br>
  中文综述按任务与推断类型整理评测数据，并比较预训练、指令微调、解码及神经符号方法。<br>
  形式逻辑与语义转换 · `S` · CCL 2024
