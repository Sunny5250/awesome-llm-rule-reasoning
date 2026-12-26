# 法律条款与法定推理

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **38** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-23 · **CRRBench** · [CRRBench: Benchmarking LLMs on Rule-Conditioned Contract Risk Review](https://arxiv.org/abs/2612.38322)<br>
  将完整企业合同与结构化审查规则配对，按适用范围、风险条件和豁免项分析漏报与误报。<br>
  法律条款与法定推理 · `B` · [GitHub](https://github.com/TimeOverflow/CRRBench)

- 2026-12-23 · [Towards Optimal Rule-Compliant Legal Decisions: Pairing Large Language Models with Numerical Solvers](https://arxiv.org/abs/2612.38286)<br>
  在有预算与硬约束的法律资源分配题上，用混合整数求解器检验模型翻译的规则，并区分满足全部约束与达到最优。<br>
  法律条款与法定推理 · `B` `M`

### 2026-11

- 2026-11-27 · **LegalReasoningBench** · [Can an LLM Reason Like a Lawyer? Benchmarking the ability of LLMs to map the facts of a case to the elements of the applicable legal rule](https://arxiv.org/abs/2611.37706)<br>
  利用欧洲人权法院判决的事实段与论证段，检验模型能否把个案事实映射到法律条款的构成要件。<br>
  法律条款与法定推理 · `B` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139058) · [GitHub](https://github.com/archon159/LegalReasoningBench) · [Dataset](https://huggingface.co/datasets/archon159/LegalReasoningBench)

- 2026-11-18 · **LexTemporis** · [Grading Executable Legal Rules Against Independent Records: Transitional Provisions and Korean SME Status](https://arxiv.org/abs/2611.24055)<br>
  按适用日期执行模型编写的韩国中小企业认定规则，用企业披露记录检验过渡条款及评分者解释偏差。<br>
  法律条款与法定推理 · `B` `D` · [GitHub](https://github.com/nepersoned/lextemporis)

- 2026-11-14 · **SG-LegalClarify** · [SG-LegalClarify: A Large-Scale Benchmark for Legal Reasoning and Ambiguity Recognition in Singapore Law](https://arxiv.org/abs/2611.19643)<br>
  要求模型依据新加坡法律分析开放式问题，同时识别事实或条件不清的情况。<br>
  法律条款与法定推理 · `B`

### 2026-10

- 2026-10-01 · **ARCCS** · [ARCCS: An Automated Regulatory Compliance Checking System](https://arxiv.org/abs/2610.01345)<br>
  把监管条文拆成可追溯的原子义务，逐项检索文档证据并生成合规判断、置信度和理由。<br>
  法律条款与法定推理 · `M` · [EMNLP Demos 2026](https://aclanthology.org/2026.emnlp-demos.10/) · [GitHub](https://github.com/geofila/ARCCS)

- 2026-10 · **PercepLog-0** · [PercepLog-0: LLM-Augmented Backward Chaining for Legal Reasoning](https://aclanthology.org/2026.findings-emnlp.2099/)<br>
  用后向链推控制法条推理流程，让语言模型在自然语言文本上执行代换与合一等局部操作。<br>
  法律条款与法定推理 · `M` · EMNLP Findings 2026 · [GitHub](https://github.com/HLR/PercepLog)

### 2026-09

- 2026-09-20 · **GRACE / CLeAR-4B** · [GRACE: Grounded Adversarial Reasoning over Canadian Law](https://arxiv.org/abs/2609.23726)<br>
  依据加拿大联邦法构造需要组合多条规定、处理事实不全或辩护立场的问题，并训练轻量法律模型。<br>
  法律条款与法定推理 · `B` `M` · [NLLP 2026](https://aclanthology.org/2026.nllp-1.3/)

### 2026-08

- 2026-08-30 · **JPO** · [JPO: Juris Policy Optimization for Structured Legal Reasoning in Criminal Judgment Prediction](https://arxiv.org/abs/2608.29616)<br>
  用分步监督和强化学习检查中国刑事案件中事实、法条、罪名与量刑推理的一致性。<br>
  法律条款与法定推理 · `M` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1071/)

- 2026-08-10 · **LexKairos** · [LexKairos: Benchmarking Legal Temporal Capabilities in LLMs](https://arxiv.org/abs/2608.09106)<br>
  在中国法条和裁判案例上区分时间知识、案件时间建模，以及依据时点判断适用法条的能力。<br>
  法律条款与法定推理 · `B`

### 2026-06

- 2026-06-30 · **PolicyGuard (document review)** · [PolicyGuard: From Organizational Policies to Neuro-Symbolic Compliance Review Engines](https://arxiv.org/abs/2606.32004)<br>
  把组织的合同审查政策形式化为类型化关系规则，让模型回答局部证据问题，再由符号执行器判断保密协议是否合规。<br>
  法律条款与法定推理 · `M`

- 2026-06-15 · [Know Your Limits : On the Faithfulness of LLMs as Solvers and Autoformalizers in Legal Reasoning](https://arxiv.org/abs/2606.16118)<br>
  重标 ContractNLI 子集，比较直接判断、语言模型形式推理和 Z3 推理，识别合同解释中依赖未声明假设的推断。<br>
  法律条款与法定推理 · `D`

- 2026-06-08 · **NormBench / SG-DT** · [From Statute to Control Flow: Span-Grounded Deontic Trees for Defeasible Scope Parsing](https://arxiv.org/abs/2606.08932)<br>
  用锚定原文片段的道义树标注中英文法规，检验嵌套例外、反例外和适用范围是否被遗漏。<br>
  法律条款与法定推理 · `B` `M` `D` · [GitHub](https://github.com/AlexJJJChen/NormBench)

- 2026-06 · **HUKB** · [HUKB@COLIEE 2026: A Reasoning-Guided Framework for Statute Retrieval and Legal Entailment](https://coliee.org/documents/papers/2026/COLIEE-2026-paper-03.pdf)<br>
  用初步推理扩展日本民法检索，沿准用关系补充候选条文再筛选证据，分析检索与最终蕴含判断的差距。<br>
  法律条款与法定推理 · `M` · COLIEE 2026 · [GitHub](https://github.com/kawauso24/coliee2026)

### 2026-05

- 2026-05-26 · **LexGuard** · [Which Changes Matter? Towards Trustworthy Legal AI via Relevance-Sensitive Evaluation and Solver-Grounded Reasoning](https://arxiv.org/abs/2605.26530)<br>
  对照应改变和不应改变结论的案件扰动，利用多智能体与 SMT 求解器核验事实是否满足法条。<br>
  法律条款与法定推理 · `B` `M`

- 2026-05-15 · **SARA+** · [Reasoners or Translators? Contamination-aware Evaluation and Neuro-Symbolic Robustness in Tax Law](https://arxiv.org/abs/2605.16052)<br>
  通过修改税法条文和案例构造未见测试，考察数据污染与形式化加符号求解对泛化的影响。<br>
  法律条款与法定推理 · `B` `D` · [GitHub](https://github.com/HLR/Legal-Reasoning)

### 2026-04

- 2026-04-27 · [Faithful Autoformalization via Roundtrip Verification and Repair](https://arxiv.org/abs/2604.25031)<br>
  将法规形式化后译回自然语言并再次形式化，通过逻辑等价检查定位和修复翻译偏差。<br>
  法律条款与法定推理 · `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.469/) · [GitHub](https://github.com/daneshvar-amrollahi/roundtrip-autoformalization)

- 2026-04-02 · **De Jure** · [De Jure: Iterative LLM Self-Refinement for Structured Extraction of Regulatory Rules](https://arxiv.org/abs/2604.02276)<br>
  从多领域监管文本迭代抽取结构化规则，用自我精化减少对人工标注的需求。<br>
  法律条款与法定推理 · `M`

### 2026-03

- 2026-03-27 · **CALRK-Bench** · [CALRK-Bench: Evaluating Context-Aware Legal Reasoning in Korean Law](https://arxiv.org/abs/2603.26332)<br>
  在韩国法律案例中改变上下文并叠加规范，检查法律判断能否随之调整。<br>
  法律条款与法定推理 · `B` · [GitHub](https://github.com/jhCOR/CALRKBench)

- 2026-03-13 · **VERDICT** · [VERDICT: Verifiable Evolving Reasoning with Directive-Informed Collegial Teams for Legal Judgment Prediction](https://arxiv.org/abs/2603.19306)<br>
  用多个智能体起草、核验和修订裁判意见，把已核验的案例经验提炼成可更新的判定指引。<br>
  法律条款与法定推理 · `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.277/) · [GitHub](https://github.com/luckyhui235/VERDICT)

### 2026-01

- 2026-01-19 · **OpenExempt** · [OpenExempt: A Diagnostic Benchmark for Legal Reasoning and a Framework for Creating Custom Benchmarks on Demand](https://arxiv.org/abs/2601.13183)<br>
  围绕法律豁免条件生成可控案例，分离法律规则应用时的不同错误来源。<br>
  法律条款与法定推理 · `B` `M` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1328/)

## 2025

### 2025-12

- 2025-12 · **S4L** · [Structured Four-Stage Legal Translation: From Natural-Language Traffic Rules to PROLOG](https://arxiv.org/abs/2609.20334)<br>
  依次抽取语义角色、补全场景、映射逻辑并生成 Prolog 规则，评估自然语言交通法规的形式化。<br>
  法律条款与法定推理 · `M` · [NLL2FR 2025](https://jurisinformaticscenter.github.io/NLL2FR2025/NLL2FR2025proceedings.pdf#page=75) · [GitHub](https://github.com/mtproleg/NLL2FR2025)

### 2025-11

- 2025-11-15 · [LLM-Assisted Formalization Enables Deterministic Detection of Statutory Inconsistency in the Internal Revenue Code](https://arxiv.org/abs/2511.11954)<br>
  让模型把美国税法第 121 条编码为 Prolog 规则，用符号推断检测条款之间的潜在不一致。<br>
  法律条款与法定推理 · `M` · [GitHub](https://github.com/borchuluun/section121-inconsistency-detection)

- 2025-11-11 · **MSLR** · [Benchmarking Multi-Step Legal Reasoning and Analyzing Chain-of-Thought Effects in Large Language Models](https://arxiv.org/abs/2511.07979)<br>
  按争点、规则、适用与结论组织中文司法文书，逐步评估法律推理并分析思维链提示的影响。<br>
  法律条款与法定推理 · `B` `D` · [GitHub](https://github.com/yuwenhan07/MSLR-Bench)

- 2025-11-11 · **CA-Judge / CALLM** · [Judging by the Rules: Compliance-Aligned Framework for Modern Slavery Statement Monitoring](https://arxiv.org/abs/2511.07803)<br>
  以法定披露要求为依据，逐条评估模型为企业声明给出的合规理由，并用反馈训练判定模型。<br>
  法律条款与法定推理 · `M` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i46.41298) · [GitHub](https://github.com/mila-studios/aims-alignment)

- 2025-11 · **LPP / CLEAR** · [CLEAR: A Framework Enabling Large Language Models to Discern Confusing Legal Paragraphs](https://aclanthology.org/2025.findings-emnlp.475/)<br>
  要求模型从案件事实辨析易混淆的法律条款，通过检索规则、提炼要点和分析案例选择具体款项。<br>
  法律条款与法定推理 · `B` `M` · EMNLP Findings 2025

### 2025-10

- 2025-10-20 · **LexChain** · [LexChain: Modeling Legal Reasoning Chains for Chinese Tort Case Analysis](https://arxiv.org/abs/2510.17602)<br>
  把中国民事侵权案件的法律适用过程拆为三个模块，分步评估并以提示或训练显式建模推理链。<br>
  法律条款与法定推理 · `B` `M` · [GitHub](https://github.com/thunlp/LexChain)

- 2025-10-09 · [Evaluating LLM-Generated Legal Explanations for Regulatory Compliance in Social Media Influencer Marketing](https://arxiv.org/abs/2510.08111)<br>
  改变提示中可用的营销披露规定，比较对赞助内容的识别准确率与解释引用法律依据的质量。<br>
  法律条款与法定推理 · `D` · [NLLP 2025](https://aclanthology.org/2025.nllp-1.12/) · [GitHub](https://github.com/HaoyangGui/Evaluating-LLM-Generated-Legal-Explanations)

### 2025-08

- 2025-08-31 · **SOLAR** · [On Verifiable Legal Reasoning: A Multi-Agent Framework with Formalized Knowledge Representations](https://arxiv.org/abs/2509.00710)<br>
  让智能体先抽取税法概念和形式规则，再将案件事实映射到本体并调用符号推断和计算程序。<br>
  法律条款与法定推理 · `M` · [CIKM 2025](https://doi.org/10.1145/3746252.3761057) · [GitHub](https://github.com/albsadowski/solar)

- 2025-08-28 · [Language Models and Logic Programs for Trustworthy Tax Reasoning](https://arxiv.org/abs/2508.21051)<br>
  预先把税法转为逻辑程序，再结合语言模型处理个案，在 SARA 上同时衡量税额计算和出错成本。<br>
  法律条款与法定推理 · `M` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i45.41212) · [GitHub](https://github.com/wjurayj/legal_logic_programs)

### 2025-07

- 2025-07-11 · [Using Large Language Models for Legal Decision-Making in Austrian Value-Added Tax Law: A Comparative Study](https://arxiv.org/abs/2507.08468)<br>
  对照教材案例与税务咨询实例，比较微调和检索增强对奥地利及欧盟增值税规则适用的影响。<br>
  法律条款与法定推理 · `D` · [Journal of Business Analytics 2026](https://www.tandfonline.com/doi/full/10.1080/2573234X.2026.2720626)

### 2025-06

- 2025-06-19 · [Explainable Rule Application via Structured Prompting: A Neural-Symbolic Approach](https://arxiv.org/abs/2506.16335)<br>
  将传闻证据判定拆成实体识别、属性抽取及符号规则执行，逐步检查例外条款的适用。<br>
  法律条款与法定推理 · `M` · [KES 2025](https://www.sciencedirect.com/science/article/pii/S1877050925030108) · [GitHub](https://github.com/albsadowski/structured-decomposition)

- 2025-06-10 · [Toward Robust Legal Text Formalization into Defeasible Deontic Logic using LLMs](https://arxiv.org/abs/2506.08899)<br>
  把法律文本分阶段转换为可废止义务逻辑，增加精化步骤并检查形式化的完整性。<br>
  法律条款与法定推理 · `M`

### 2025-05

- 2025-05-27 · **RLJP** · [RLJP: Legal Judgment Prediction via First-Order Logic Rule-enhanced with Large Language Models](https://arxiv.org/abs/2505.21281)<br>
  把法律判断依据表示为一阶逻辑规则，通过对比学习增强判决预测。<br>
  法律条款与法定推理 · `M`

### 2025-02

- 2025-02-24 · [Towards Robust Legal Reasoning: Harnessing Logical LLMs in Law](https://arxiv.org/abs/2502.17638)<br>
  在保险理赔案例中比较直接作答、自由编码和引导式合同规则形式化，判断索赔是否属于承保范围。<br>
  法律条款与法定推理 · `M`

- 2025-02-15 · **NitiBench** · [NitiBench: A Comprehensive Study of LLM Framework Capabilities for Thai Legal Question Answering](https://arxiv.org/abs/2502.10868)<br>
  以泰国金融法与真实税法案例评估分条检索、交叉引用和长上下文对法规问答的影响。<br>
  法律条款与法定推理 · `B` · [GitHub](https://github.com/vistec-ai/nitibench) · [Dataset](https://huggingface.co/datasets/VISAI-AI/nitibench)

## 2024

### 2024-11

- 2024-11 · [Attributed Question Answering for Preconditions in the Dutch Law](https://aclanthology.org/2024.nllp-1.12/)<br>
  围绕荷兰法中某项决定成立所需的先决条件建立问答集，并用检索增强生成追溯相关条文。<br>
  法律条款与法定推理 · `B` `M` · NLLP 2024

### 2024-10

- 2024-10-03 · **MALR** · [Can Large Language Models Grasp Legal Theories? Enhance Legal Reasoning with Insights from Multi-Agent Collaboration](https://arxiv.org/abs/2410.02507)<br>
  通过易混淆罪名预测检验法律规则辨析，让多个智能体分解任务并从规则中提取判断依据。<br>
  法律条款与法定推理 · `B` `M` · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.445/) · [GitHub](https://github.com/yuanwk99/MALR)
