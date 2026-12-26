# 三段论与内容偏差

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **49** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-07

- 2026-07-26 · [Do Diagrams Help Large Language Models Reason? Evidence from Syllogistic Reasoning](https://arxiv.org/abs/2607.23513)<br>
  比较自然语言、逻辑记号、线性图和欧拉图四种表示对三段论判断的影响。<br>
  三段论与内容偏差 · `D` · [Diagrams 2026](https://doi.org/10.1007/978-3-032-34178-5_30) · [GitHub](https://github.com/kmineshima/euler-diagrams-llm)

- 2026-07-22 · **SEF / CLGC** · [Are you Talking Logic to Me? Assessing Language Models Syllogistic Reasoning Capabilities](https://arxiv.org/abs/2608.12374)<br>
  扩充 FOLIO 与 P-FOLIO 的逻辑表示，按三段论类型为小模型提供相应的推理定义。<br>
  三段论与内容偏差 · `B` `M` · [GitHub](https://github.com/HannaAbiAkl/clgc)

- 2026-07-20 · [Logical Judgments Under Pressure: Diagnosing Syllogistic Stability with Learned Soft Prefixes](https://arxiv.org/abs/2607.18228)<br>
  冻结模型并学习软前缀，比较不同逻辑结构和答题界面下原本正确的三段论判断如何改变。<br>
  三段论与内容偏差 · `D`

- 2026-07-15 · **HABIB_TAZ** · [HABIB_TAZ at SemEval-2026 Task 11: Disentangling Formal Logic from Content via Synthetic Training and Multi-Objective Optimization](https://arxiv.org/abs/2607.14349)<br>
  在规则合成的三段论上训练多语编码器，以分组鲁棒优化和一致性约束缓解内容偏差。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.139/) · [GitHub](https://github.com/TahaZahid05/SemEval26-Task-11)

- 2026-07 · **0704mis** · [0704mis at SemEval-2026 Task 11: Single-Call Joint Abstraction for Robust Neuro-Symbolic Retrieval](https://aclanthology.org/2026.semeval-1.244/)<br>
  在一次模型调用中联合抽象所有前提和结论，保持变量映射一致以检索有用前提。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **AICOE-Tredence** · [AICOE-Tredence at SemEval-2026 Task 11: Mitigating Content Bias in Syllogisms via Symbolic Logic-Language Decoupling](https://aclanthology.org/2026.semeval-1.229/)<br>
  将论证抽象为亚里士多德三段论的式与格后分类，并考察将结构知识蒸馏到小模型的可行性。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **CUETLuminaries** · [CUETLuminaries at SemEval-2026 Task 11 Disentangling Logical Validity from Semantic Plausibility through Canonical Abstraction](https://aclanthology.org/2026.semeval-1.70/)<br>
  采用规范化抽象、交叉验证和结构化聚合，联合评估三段论分类准确率与信念偏差。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **0704mis dual-view** · [Dual-View Consistency Testing for Content-Invariant Multilingual Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.224/)<br>
  分别解析多语三段论的原文和掩去实义词的版本，用两次解析的一致性校准有效性判断。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **dutirshlee** · [dutirshlee at SemEval-2026 Task 11: Symbolic Augmentation for Content-Bias-Resistant Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.73/)<br>
  用占位符替换现实实体构造保留逻辑结构的示范，配合 LoRA 微调英语三段论分类器。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **d’Olle Grieze** · [d’Olle Grieze at SemEval-2026 Task 11: Comparing the Impact of Supervised Fine-Tuning and Activation Steering on Mitigating Content Effect Bias in Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.167/)<br>
  跨多个模型家族比较低秩监督微调和激活引导在缓解三段论内容偏差上的差异。<br>
  三段论与内容偏差 · `D` · SemEval 2026

- 2026-07 · **Ellat** · [Ellat at SemEval-2026 Task 11: Comparing Encoder and Decoder Models for Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.270/)<br>
  比较经任务微调的编码器与使用抽象逻辑提示的解码器，测试三段论判断对语义的依赖。<br>
  三段论与内容偏差 · `D` · SemEval 2026

- 2026-07 · **GheGheGhe** · [GheGheGhe at SemEval-2026 Task 11: Decoupling Logic from Belief with Bias-Targeted Fine-Tuning and Neuro-Symbolic Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.390/)<br>
  对比偏差定向微调后的多模型投票与规范逻辑式求解，并将符号方案拓展到前提检索。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **GigitAI** · [GigitAI at SemEval-2026 Task 11: Hybrid Symbolic-Neural Approach for Syllogistic Validity Classification](https://aclanthology.org/2026.semeval-1.425/)<br>
  模型抽取结构后用双向前提检查和否定处理规则验证有效性，并为双重否定设置回退逻辑。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **GIL-Zaragoza** · [GIL-Zaragoza at SemEval 2026 Task 11: Comparing Classification, Autoformalization, and Ontologies for Formal Reasoning Capabilities](https://aclanthology.org/2026.semeval-1.308/)<br>
  比较编码器分类、一阶逻辑配合 Prover9 和 OWL 本体求解三条路线，区分翻译不一致与内容偏差。<br>
  三段论与内容偏差 · `M` `D` · SemEval 2026

- 2026-07 · **HCMUSDroneBoys** · [HCMUSDroneBoys at SemEval-2026 Task 11: Asymmetric Counterfactual Debiasing and Rank-Sensitive Logical Invariance Adaptation for Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.95/)<br>
  只从有效式生成无效反事实样本，并测试适配器秩对消除语义捷径的影响。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **HHU-SyLo** · [HHU-SyLo at SemEval-2026 Task 11: Logic in the Loop – Hybridizing LLMs and Theorem Provers for Robust Formal Reasoning](https://aclanthology.org/2026.semeval-1.400/)<br>
  对比直接预测、翻为一阶逻辑和翻为三段论三元组三种方式的内容偏差。<br>
  三段论与内容偏差 · `M` `D` · SemEval 2026

- 2026-07 · **Hidetsune** · [Hidetsune at SemEval-2026 Task 11: Adapting Pretrained Reasoning Models with Deep Supervision and Inference Refinement for Content-Independent Validity Classification](https://aclanthology.org/2026.semeval-1.28/)<br>
  比较逐层深监督、上下文示范和已接受逻辑训练的模型对三段论有效性分类的影响。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **IIBench** · [Immediate Inference: The Missing Foundation in Large Language Model Logical Reasoning](https://aclanthology.org/2026.acl-long.808/)<br>
  逐项检查直言命题的直接推理操作，追踪量词与否定处理不一致如何影响三段论判断。<br>
  三段论与内容偏差 · `B` `D` · ACL 2026

- 2026-07 · **lakshadvani** · [lakshadvani at SemEval-2026 Task 11: A Neuro-Symbolic Approach to Content-Independent Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.80/)<br>
  让模型仅把自然语言映射为抽象变量，交由确定性程序完成三段论推断。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **ModusPonens** · [ModusPonens at SemEval-2026 Task 11: Breaking the Plausibility Trap in LLMs via Conflict-Aware Ensembling](https://aclanthology.org/2026.semeval-1.10/)<br>
  将常规训练模型与专门过采样冲突样本的模型做软投票，平衡逻辑准确率和内容偏差。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **pamaldi** · [pamaldi at SemEval-2026 Task 11: Neuro-Symbolic Syllogistic Reasoning via LLM-Guided Structure Extraction and Deterministic Validation](https://aclanthology.org/2026.semeval-1.186/)<br>
  先让模型识别四类直言命题及三个项，再确定性计算三段论的格并校验有效式。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **Proofbusters** · [Proofbusters at SemEval-2026 Task 11: Neuro-Symbolic Syllogistic Reasoning via LLM-Guided Structure Extraction and Deterministic Validation](https://aclanthology.org/2026.semeval-1.182/)<br>
  比较模板、对象约束与集合论三种抽象方式，在集合表示中显式纳入存在性条件。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **RvH-40** · [RvH-40 at SemEval-2026 Task 11: Disentangling Reasoning from Belief through Symbolic Abstraction](https://aclanthology.org/2026.semeval-1.65/)<br>
  分别用变量和伪词代替三段论术语，测试模型在语义线索减弱后的推理表现。<br>
  三段论与内容偏差 · `M` `D` · SemEval 2026

- 2026-07 · **SemEval-2026 Task 11** · [SemEval-2026 Task 11: Disentangling Content and Formal Reasoning in Large Language Models](https://aclanthology.org/2026.semeval-1.450/)<br>
  用多语三段论设置四个子任务，在标准或含噪前提下分开测量形式有效性判断与内容偏差。<br>
  三段论与内容偏差 · `B` · SemEval 2026 · [GitHub](https://github.com/neuro-symbolic-ai/semeval_2026_task_11)

- 2026-07 · **SpyComet / MLA-CI** · [SpyComet at SemEval-2026 Task 11: When Adversarial Debiasing Backfires - A Comparison of Data-Level and Model-Level Debiasing](https://aclanthology.org/2026.semeval-1.317/)<br>
  分离结构保真的数据增强和多层对抗训练的效果，分析何时去偏训练反而损害有效性判断。<br>
  三段论与内容偏差 · `M` `D` · SemEval 2026

- 2026-07 · **SteerForce** · [SteerForce at SemEval-2026 Task 11: Reducing Content Effects Using Layered Activation Steering](https://aclanthology.org/2026.semeval-1.143/)<br>
  在推理期间分层调整激活，改变语义可信度与逻辑有效性两种判断信号的相对作用。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **Sylloscope** · [Sylloscope at SemEval-2026 Task 11: Decoupling Logic from Belief via DeepSeek-Enhanced Distillation in Qwen Models](https://aclanthology.org/2026.semeval-1.184/)<br>
  用 DeepSeek-R1 审查三段论并构造训练语料，再将分析过程蒸馏到 Qwen3 模型。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **Team ewelinaksiez** · [Team ewelinaksiez at SemEval-2026 Task 11: Reducing Content Bias in Syllogistic Reasoning via Semantic Abstraction](https://aclanthology.org/2026.semeval-1.272/)<br>
  用符号占位符和伪词逐步替换实义词，保留三段论的结构以增强训练数据。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **Boethius** · [Thinking in Schemas: Robust Syllogistic Reasoning in LLMs](https://aclanthology.org/2026.acl-long.1897/)<br>
  先从前提结构推导三段论模式，再代入具体术语判定有效性，以降低可信度的干扰。<br>
  三段论与内容偏差 · `M` · ACL 2026

- 2026-07 · **Thiyaga6851** · [Thiyaga6851 at SemEval-2026 Task 11: Disentangling Content and Formal Reasoning in Large Language Models using Neuro-Symbolic Mapping](https://aclanthology.org/2026.semeval-1.276/)<br>
  结合模板规则和学习式解析器提取直言命题，显式标记大项、小项和中项。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **TUCNLP** · [TUCNLP at SemEval-2026 Task 11: Neuro-Symbolic Content Stripping for Debiased Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.423/)<br>
  迭代提取抽象命题，按 24 种三段论有效式验证，并用非对称置信阈值选择判定来源。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **YNJTC** · [YNJTC at SemEval-2026 Task 11: A Neuro-Symbolic Hybrid Pipeline for Content-Independent Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.54/)<br>
  结合正则解析和语言模型抽取三段论的式与格，再按传统有效式表判断有效性。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **YNU-HPCC** · [YNU-HPCC at SemEval-2026 Task 11: Mitigating Content Effects in Syllogistic Reasoning with Qwen2-1.5B-Instruct and XLM-RoBERTa-Large for English and Multilingual Tasks](https://aclanthology.org/2026.semeval-1.40/)<br>
  用保留逻辑关系的词汇替换和规则模板扩充训练集，微调英语与多语模型以减轻内容偏差。<br>
  三段论与内容偏差 · `M` · SemEval 2026 · [GitHub](https://github.com/YNU-HPCC/semeval-2026-task11)

- 2026-07 · **YNU-NLP** · [YNU-NLP at SemEval-2026 Task 11: A Neuro-Symbolic Approach with Reflexion Mechanism Disentangling Content and Formal Reasoning in Language Models](https://aclanthology.org/2026.semeval-1.126/)<br>
  配合多任务微调，把三段论译为一阶逻辑后交给 Z3 验证，用反思机制修复解析异常。<br>
  三段论与内容偏差 · `M` · SemEval 2026

### 2026-06

- 2026-06-08 · **SEF-CLGC** · [SEF-CLGC at SemEval-2026 Task 11: Logical Notation Impact on Language Model Performance](https://arxiv.org/abs/2606.09157)<br>
  用自然语言和形式记号混合训练小模型，在三段论有效性判断中测试内容偏差。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.285/)

### 2026-05

- 2026-05-06 · **UFAL-CUNI** · [UFAL-CUNI at SemEval-2026 Task 11: An Efficient Modular Neuro-symbolic Method for Syllogistic Reasoning](https://arxiv.org/abs/2605.04941)<br>
  用小模型将三段论译成一阶逻辑，配合自动证明器，并可用符号检索排除干扰前提。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.418/) · [GitHub](https://github.com/ivankartac/SemEval-2026_task11)

### 2026-04

- 2026-04-20 · **FregeLogic** · [FregeLogic at SemEval 2026 Task 11: A Hybrid Neuro-Symbolic Architecture for Content-Robust Syllogistic Validity Prediction](https://arxiv.org/abs/2604.18328)<br>
  把多个分类器间的分歧作为可能受语义偏差影响的信号，交由 Z3 裁决争议样本。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.329/)

### 2026-03

- 2026-03-03 · **ITLC** · [ITLC at SemEval-2026 Task 11: Normalization and Deterministic Parsing for Formal Reasoning in LLMs](https://arxiv.org/abs/2603.02676)<br>
  将多语三段论规范化为统一逻辑表示，以确定性解析判断有效性。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.221/) · [GitHub](https://github.com/SEACrowd/ITLC_semeval2026_shared_task_11)

- 2026-03 · [Can Activation Steering Generalize Across Languages? A Study on Syllogistic Reasoning in Language Models](https://aclanthology.org/2026.eacl-long.125/)<br>
  以多语三段论测试激活引导降低语义干扰的效果能否从一种语言迁移到另一种语言。<br>
  三段论与内容偏差 · `M` `D` · EACL 2026

### 2026-01

- 2026-01-24 · [A Syllogistic Probe: Tracing the Evolution of Logic Reasoning in Large Language Models](https://arxiv.org/abs/2601.17426)<br>
  用全称命题是否蕴含主项存在这一分歧，检验模型对传统和现代三段论有效性标准的偏好。<br>
  三段论与内容偏差 · `B` `D`

## 2025

### 2025-12

- 2025-12-14 · [Understanding Syllogistic Reasoning in LLMs from Formal and Natural Language Perspectives](https://arxiv.org/abs/2512.12620)<br>
  对比 14 个模型在符号形式和自然语言三段论上的推断，检验表示方式对表现的影响。<br>
  三段论与内容偏差 · `D` · [GitHub](https://github.com/XAheli/Logic-in-LLMs)

### 2025-10

- 2025-10-10 · [Hybrid Models for Natural Language Reasoning: The Case of Syllogistic Logic](https://arxiv.org/abs/2510.09472)<br>
  用扩展三段论区分规则组合与递归应用，提出神经模块加速的符号证明器。<br>
  三段论与内容偏差 · `B` `M`

### 2025-06

- 2025-06-08 · **BIS Reasoning 1.0** · [BIS Reasoning 1.0: The First Large-Scale Japanese Benchmark for Belief-Inconsistent Syllogistic Reasoning](https://arxiv.org/abs/2506.06955)<br>
  构造日语三段论，使有效结论违背常识，测量模型依据常识而误判的倾向。<br>
  三段论与内容偏差 · `B` · [LREC 2026](https://aclanthology.org/2026.lrec-1.173/)

### 2025-05

- 2025-05-18 · [Mitigating Content Effects on Reasoning in Language Models through Fine-Grained Activation Steering](https://arxiv.org/abs/2505.12189)<br>
  在三段论中定位与形式有效性和语义可信度有关的层，通过推理时激活干预削弱内容偏差。<br>
  三段论与内容偏差 · `M` `D` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40617/44578)

### 2025-01

- 2025-01-20 · **SR-FoT** · [SR-FoT: A Syllogistic-Reasoning Framework of Thought for Large Language Models Tackling Knowledge-based Reasoning Tasks](https://arxiv.org/abs/2501.11599)<br>
  引导模型从问题解释中提出大前提，按三段论组织知识调用和后续演绎。<br>
  三段论与内容偏差 · `M` · [AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/download/33666/35821) · [GitHub](https://github.com/RodeWayne/SR-FoT)

## 2024

### 2024-10

- 2024-10-18 · **SylloBio-NLI** · [SylloBio-NLI: Evaluating Large Language Models on Biomedical Syllogistic Reasoning](https://arxiv.org/abs/2410.14399)<br>
  以人类基因组通路知识实例化 28 种三段论模式，联合评估结论有效性和证据提取。<br>
  三段论与内容偏差 · `B` · [NAACL 2025](https://aclanthology.org/2025.naacl-long.371/) · [GitHub](https://github.com/neuro-symbolic-ai/SylloBio-NLI)

### 2024-08

- 2024-08-16 · [Reasoning Circuits in Language Models: A Mechanistic Interpretation of Syllogistic Inference](https://arxiv.org/abs/2408.08590)<br>
  用两种干预方法研究三段论中抑制中项的回路，并检验编码常识的注意力头如何影响结论。<br>
  三段论与内容偏差 · `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.525/) · [GitHub](https://github.com/neuro-symbolic-ai/Mechanistic-Interpretation-Syllogism)

- 2024-08-08 · **NeuBAROCO** · [Exploring Reasoning Biases in Large Language Models Through Syllogism: Insights from the NeuBAROCO Dataset](https://arxiv.org/abs/2408.04403)<br>
  用源自心理学实验的英日双语三段论，比较模型与人类的信念偏差及其他错误。<br>
  三段论与内容偏差 · `B` `D` · [ACL Findings 2024](https://aclanthology.org/2024.findings-acl.950/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

### 2024-06

- 2024-06-26 · [Categorical Syllogisms Revisited: A Review of the Logical Reasoning Abilities of LLMs for Analyzing Categorical Syllogism](https://arxiv.org/abs/2406.18762)<br>
  从三段论的式与格复核已有数据集的结构覆盖，讨论量词解释错误如何影响有效性判断。<br>
  三段论与内容偏差 · `S` · [NLP4Science 2024](https://aclanthology.org/2024.nlp4science-1.20/)
