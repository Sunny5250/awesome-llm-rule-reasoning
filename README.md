# Awesome LLM Rule Reasoning [![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)

A collection of **benchmarks, datasets, methods and studies** on how large language models apply, discover, verify and revise rules.

**大语言模型规则推理** · 567 篇论文 · 2024-06-26 至 2026-12-26 · 最新命中 2026-12-24 · 228 篇附作者资源

[**All papers ↓**](docs/all.md) · [**Benchmarks (214)**](docs/benchmarks.md) · [**Methods (353)**](docs/methods.md) · [Diagnostics (150)](docs/diagnostics.md) · [Surveys (10)](docs/surveys.md)

[中文选题导读](GUIDE.md) · [离线检索 / Offline search](index.html) · [BibTeX](data/papers.bib) · [CSV](data/papers.csv) · [JSON](data/papers.json) · [Contribute](CONTRIBUTING.md)

**Start here** · [Rule learning survey](https://doi.org/10.3724/2096-7004.di.2025.0161) · [Logical reasoning survey](https://arxiv.org/abs/2502.09100) · [Hypothesis discovery survey](https://arxiv.org/abs/2505.21935) · [Earlier foundations](FOUNDATIONS.md)

Each paper appears once in the [full list](#paper-list-by-topic). The role tags can overlap. Dates use early public records, usually the arXiv v1 submission date. Venue years may differ. See [coverage and caveats](METHODOLOGY.md).

## Table of Contents

- [Featured Methods with Code](#featured-methods-with-code)
- [Recommended Benchmarks](#recommended-benchmarks)
- [Recent Research by Venue](#recent-research-by-venue)
- [Paper Tree](#paper-tree) · [Timeline](#timeline)
- [Dataset Comparison](#dataset-comparison)
- [Paper List by Topic](#paper-list-by-topic)
- [Contributing and Citation](#contributing-and-citation)

## Featured Methods with Code

Representative implementations across retrieval, formalization, symbolic execution, verification, induction and training. The papers use different test sets and budgets. Star badges show how many GitHub users starred each repository.

| Title | Venue / source | Date | Code / data | Topic |
| :--- | :---: | :---: | :---: | :--- |
| [**VERST / VERS · Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure**](https://arxiv.org/abs/2612.10679) | arXiv | 2026-12-07 | [[Code]](https://github.com/NJUNLP/VERST)<br>![Stars](https://img.shields.io/github/stars/NJUNLP/VERST?style=social) | Solver-checked steps |
| [**PROBE: Learning to Audit Policy Compliance in Tool-Using LLM Agents**](https://arxiv.org/abs/2610.22124) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148145) | 2026-10-15 | [[Code]](https://github.com/Mishrakshitij/PROBE)<br>![Stars](https://img.shields.io/github/stars/Mishrakshitij/PROBE?style=social) | Agent policy audits |
| [**RuleWorld / DynaRule · Beyond Factual Knowledge: Benchmarking and Learning Step-Level Procedural Rule Reasoning in Large Language Models**](https://arxiv.org/abs/2608.22753) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.435/) | 2026-08-24 | [[Code]](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge)<br>![Stars](https://img.shields.io/github/stars/SharkSpicy-NLP/Beyond-Factual-Knowledge?style=social) | Stepwise rule retrieval |
| [**DAR: Deontic Reasoning with Agentic Harnesses**](https://arxiv.org/abs/2606.05009) | arXiv | 2026-06-03 | [[Repo]](https://github.com/guangyaodou/harbor-deonticbench) [[Data]](https://huggingface.co/datasets/gydou/DeonticBench)<br>![Stars](https://img.shields.io/github/stars/guangyaodou/harbor-deonticbench?style=social) | Tool-assisted reasoning |
| [**LLM+ASP · LLMs as ASP Programmers: Self-Correction Enables Task-Agnostic Nonmonotonic Reasoning**](https://arxiv.org/abs/2604.27960) | [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1151/) | 2026-04-30 | [[Code]](https://github.com/azreasoners/llm-asp-programmer)<br>![Stars](https://img.shields.io/github/stars/azreasoners/llm-asp-programmer?style=social) | Answer set programming |
| [**PricingLogic: Evaluating LLMs Reasoning on Complex Tourism Pricing Tasks**](https://arxiv.org/abs/2510.12409) | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.393/) | 2025-10-14 | [[Code]](https://github.com/EIT-NLP/PricingLogic)<br>![Stars](https://img.shields.io/github/stars/EIT-NLP/PricingLogic?style=social) | Code-assisted pricing |
| [**ILP-CoT · Abductive Logical Rule Induction by Bridging Inductive Logic Programming and Multimodal Large Language Models**](https://arxiv.org/abs/2509.21874) | arXiv | 2025-09-26 | [[Code]](https://github.com/future-item/ILP-CoT)<br>![Stars](https://img.shields.io/github/stars/future-item/ILP-CoT?style=social) | Inductive logic programming |
| [**RuleReasoner: Reinforced Rule-based Reasoning via Domain-aware Dynamic Sampling**](https://arxiv.org/abs/2506.08672) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/732c5757aa5577de9b103332cf7ac0bf-Abstract-Conference.html) | 2025-06-10 | [[Repo]](https://github.com/bigai-nlco/RuleReasoner) [[Data]](https://huggingface.co/datasets/RuleReasoner/RuleCollection-32K) [[Model]](https://huggingface.co/RuleReasoner/RuleReasoner-4B)<br>![Stars](https://img.shields.io/github/stars/bigai-nlco/RuleReasoner?style=social) | Adaptive RL sampling |
| [**Logic-RL: Unleashing LLM Reasoning with Rule-Based Reinforcement Learning**](https://arxiv.org/abs/2502.14768) | arXiv | 2025-02-20 | [[Code]](https://github.com/Unakar/Logic-RL)<br>![Stars](https://img.shields.io/github/stars/Unakar/Logic-RL?style=social) | Verifiable puzzle training |
| [**Aristotle: Mastering Logical Reasoning with A Logic-Complete Decompose-Search-Resolve Framework**](https://arxiv.org/abs/2412.16953) | [ACL 2025](https://aclanthology.org/2025.acl-long.153/) | 2024-12-22 | [[Code]](https://github.com/Aiden0526/Aristotle)<br>![Stars](https://img.shields.io/github/stars/Aiden0526/Aristotle?style=social) | Decompose and resolve |
| [**RuAG: Learned-rule-augmented Generation for Large Language Models**](https://arxiv.org/abs/2411.03349) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5d7e8991f75f3e5af14edf7aebb5be5e-Abstract-Conference.html) | 2024-11-04 | [[Code]](https://github.com/microsoft/RuAG)<br>![Stars](https://img.shields.io/github/stars/microsoft/RuAG?style=social) | Learned rule extraction |
| [**RuleRAG: Rule-Guided Retrieval-Augmented Generation with Language Models for Question Answering**](https://arxiv.org/abs/2410.22353) | arXiv | 2024-10-15 | [[Code]](https://github.com/chenzhongwu20/RuleRAG_ICL_FT)<br>![Stars](https://img.shields.io/github/stars/chenzhongwu20/RuleRAG_ICL_FT?style=social) | Rule-guided retrieval |
| [**Symbolic Working Memory Enhances Language Models for Complex Rule Application**](https://arxiv.org/abs/2408.13654) | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.974/) | 2024-08-24 | [[Code]](https://github.com/SiyuanWangw/RuleApplication)<br>![Stars](https://img.shields.io/github/stars/SiyuanWangw/RuleApplication?style=social) | Symbolic working memory |
| [**RuleBench / IRFT · Beyond Instruction Following: Evaluating Inferential Rule Following of Large Language Models**](https://arxiv.org/abs/2407.08440) | [CCL 2025](https://aclanthology.org/2025.ccl-1.79/) | 2024-07-11 | [[Gitee]](https://gitee.com/forangel2014/llm-rule-following-code) | Rule-following tuning |

[All 353 method papers with Chinese notes →](docs/methods.md) · [↑ Contents](#table-of-contents)

## Recommended Benchmarks

Use the tables to choose a task by the kind of rule the model has to handle. A dash means no verified project link was available in this snapshot.

| Title | Venue / source | Date | Code / data | Topic |
| :--- | :---: | :---: | :---: | :--- |
| [**CRRBench: Benchmarking LLMs on Rule-Conditioned Contract Risk Review**](https://arxiv.org/abs/2612.38322) | arXiv | 2026-12-23 | [[GitHub]](https://github.com/TimeOverflow/CRRBench)<br>![Stars](https://img.shields.io/github/stars/TimeOverflow/CRRBench?style=social) | Contracts and exemptions |
| [**RuleTrek: Benchmarking Agentic Rule Reasoning in Complex Scenarios**](https://arxiv.org/abs/2610.19698) | arXiv | 2026-10-14 | [[GitHub]](https://github.com/yuan247/RuleTrek)<br>![Stars](https://img.shields.io/github/stars/yuan247/RuleTrek?style=social) | Multi-file rule reasoning |
| [**ArgGYM: A Procedural, Engine-Verified Benchmark for Structured Defeasible Reasoning**](https://arxiv.org/abs/2609.38409) | arXiv | 2026-09-29 | [[GitHub]](https://github.com/ieddeveci/ArgGYM)<br>![Stars](https://img.shields.io/github/stars/ieddeveci/ArgGYM?style=social) | Defeasible arguments |
| [**RGDT-Bench: Benchmarking LLM Reasoning for Rule-Governed Decisions and Their Justifications**](https://arxiv.org/abs/2609.34455) | arXiv | 2026-09-28 | — | Decision justifications |
| [**DeReLab · DERELAB: Probing Defeasible Reasoning and Confirmation Bias in LLMs with a Generative Benchmark**](https://arxiv.org/abs/2608.30413) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1625/) | 2026-08-31 | [[GitHub]](https://github.com/Jayanta47/DeReLab)<br>![Stars](https://img.shields.io/github/stars/Jayanta47/DeReLab?style=social) | Defaults and exceptions |
| [**RuleWeaver: Benchmarking Rule-Centered Scenario Reasoning for Large Language Models**](https://arxiv.org/abs/2608.26832) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.518/) | 2026-08-27 | [[GitHub]](https://github.com/SharkSpicy-NLP/RuleWeaver)<br>![Stars](https://img.shields.io/github/stars/SharkSpicy-NLP/RuleWeaver?style=social) | Scenario composition |
| [**RuleWorld / DynaRule · Beyond Factual Knowledge: Benchmarking and Learning Step-Level Procedural Rule Reasoning in Large Language Models**](https://arxiv.org/abs/2608.22753) | [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.435/) | 2026-08-24 | [[Code]](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge)<br>![Stars](https://img.shields.io/github/stars/SharkSpicy-NLP/Beyond-Factual-Knowledge?style=social) | Large rule pools |
| [**DeonticBench: A Benchmark for Reasoning over Rules**](https://arxiv.org/abs/2604.04443) | arXiv | 2026-04-06 | [[Repo]](https://github.com/guangyaodou/DeonticBench) [[Data]](https://huggingface.co/datasets/gydou/DeonticBench)<br>![Stars](https://img.shields.io/github/stars/guangyaodou/DeonticBench?style=social) | Obligations and statutes |
| [**PricingLogic: Evaluating LLMs Reasoning on Complex Tourism Pricing Tasks**](https://arxiv.org/abs/2510.12409) | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.393/) | 2025-10-14 | [[Code]](https://github.com/EIT-NLP/PricingLogic)<br>![Stars](https://img.shields.io/github/stars/EIT-NLP/PricingLogic?style=social) | Pricing and discounts |
| [**GuideBench: Benchmarking Domain-Oriented Guideline Following for LLM Agents**](https://arxiv.org/abs/2505.11368) | [ACL 2025](https://aclanthology.org/2025.acl-long.557/) | 2025-05-16 | [[GitHub]](https://github.com/Dlxxx/GuideBench)<br>![Stars](https://img.shields.io/github/stars/Dlxxx/GuideBench?style=social) | Guideline updates |
| [**ZebraLogic: On the Scaling Limits of LLMs for Logical Reasoning**](https://arxiv.org/abs/2502.01100) | [ICML 2025](https://proceedings.mlr.press/v267/lin25i.html) | 2025-02-03 | [[Data]](https://huggingface.co/datasets/allenai/ZebraLogicBench) | Constraint solving |
| [**RuleArena: A Benchmark for Rule-Guided Reasoning with LLMs in Real-World Scenarios**](https://arxiv.org/abs/2412.08972) | [ACL 2025](https://aclanthology.org/2025.acl-long.27/) | 2024-12-12 | [[GitHub]](https://github.com/SkyRiver-2000/RuleArena)<br>![Stars](https://img.shields.io/github/stars/SkyRiver-2000/RuleArena?style=social) | Real-world calculations |
| [**MIRAGE: Evaluating and Explaining Inductive Reasoning Process in Language Models**](https://arxiv.org/abs/2410.09542) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b782a3462ee9d566291cff148333ea9b-Abstract-Conference.html) | 2024-10-12 | [[GitHub]](https://github.com/BugMakerzzz/mirage)<br>![Stars](https://img.shields.io/github/stars/BugMakerzzz/mirage?style=social) | Induction vs. execution |
| [**KOR-Bench: Benchmarking Language Models on Knowledge-Orthogonal Reasoning Tasks**](https://arxiv.org/abs/2410.06526) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c6f5851a0d9cb435ed8b50e87bd6a257-Abstract-Conference.html) | 2024-10-09 | [[Project]](https://kor-bench.github.io/) | Knowledge-orthogonal tasks |
| [**LogicGame: Benchmarking Rule-Based Reasoning Abilities of Large Language Models**](https://arxiv.org/abs/2408.15778) | [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.77/) | 2024-08-28 | [[GitHub]](https://github.com/Hypatiaalegra/LogicGame-Data)<br>![Stars](https://img.shields.io/github/stars/Hypatiaalegra/LogicGame-Data?style=social) | Execution and planning |
| [**RuleBench / IRFT · Beyond Instruction Following: Evaluating Inferential Rule Following of Large Language Models**](https://arxiv.org/abs/2407.08440) | [CCL 2025](https://aclanthology.org/2025.ccl-1.79/) | 2024-07-11 | [[Gitee]](https://gitee.com/forangel2014/llm-rule-following-code) | Inferential rule following |

[All 214 benchmark and dataset papers →](docs/benchmarks.md) · [Compare dataset sizes](#dataset-comparison) · [↑ Contents](#table-of-contents)

## Recent Research by Venue

**274 papers with a publication or conference record.** Venues with at least five entries are shown here. [Browse all venues and workshops →](docs/venues.md) Main tracks, Findings, workshops and shared tasks have separate labels. Other papers are included in the [reverse chronological list](docs/all.md) and [topic index](#paper-list-by-topic). An arXiv label means we have yet to verify a separate publication record.

<details>
<summary><b>SemEval 2026</b> · 33 papers</summary>

- 2026-07-15 · `M` [HABIB_TAZ at SemEval-2026 Task 11: Disentangling Formal Logic from Content via Synthetic Training and Multi-Objective Optimization](https://arxiv.org/abs/2607.14349) · [SemEval 2026](https://aclanthology.org/2026.semeval-1.139/) [[Code]](https://github.com/TahaZahid05/SemEval26-Task-11)
- 2026-07 · `M` [0704mis at SemEval-2026 Task 11: Single-Call Joint Abstraction for Robust Neuro-Symbolic Retrieval](https://aclanthology.org/2026.semeval-1.244/) · SemEval 2026
- 2026-07 · `M` [AICOE-Tredence at SemEval-2026 Task 11: Mitigating Content Bias in Syllogisms via Symbolic Logic-Language Decoupling](https://aclanthology.org/2026.semeval-1.229/) · SemEval 2026
- 2026-07 · `M` [CUETLuminaries at SemEval-2026 Task 11 Disentangling Logical Validity from Semantic Plausibility through Canonical Abstraction](https://aclanthology.org/2026.semeval-1.70/) · SemEval 2026
- 2026-07 · `M` [Dual-View Consistency Testing for Content-Invariant Multilingual Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.224/) · SemEval 2026
- 2026-07 · `M` [dutirshlee at SemEval-2026 Task 11: Symbolic Augmentation for Content-Bias-Resistant Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.73/) · SemEval 2026
- 2026-07 · `D` [d’Olle Grieze at SemEval-2026 Task 11: Comparing the Impact of Supervised Fine-Tuning and Activation Steering on Mitigating Content Effect Bias in Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.167/) · SemEval 2026
- 2026-07 · `D` [Ellat at SemEval-2026 Task 11: Comparing Encoder and Decoder Models for Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.270/) · SemEval 2026
- 2026-07 · `M` [GheGheGhe at SemEval-2026 Task 11: Decoupling Logic from Belief with Bias-Targeted Fine-Tuning and Neuro-Symbolic Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.390/) · SemEval 2026
- 2026-07 · `M` [GigitAI at SemEval-2026 Task 11: Hybrid Symbolic-Neural Approach for Syllogistic Validity Classification](https://aclanthology.org/2026.semeval-1.425/) · SemEval 2026
- 2026-07 · `M+D` [GIL-Zaragoza at SemEval 2026 Task 11: Comparing Classification, Autoformalization, and Ontologies for Formal Reasoning Capabilities](https://aclanthology.org/2026.semeval-1.308/) · SemEval 2026
- 2026-07 · `M` [HCMUSDroneBoys at SemEval-2026 Task 11: Asymmetric Counterfactual Debiasing and Rank-Sensitive Logical Invariance Adaptation for Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.95/) · SemEval 2026
- 2026-07 · `M+D` [HHU-SyLo at SemEval-2026 Task 11: Logic in the Loop – Hybridizing LLMs and Theorem Provers for Robust Formal Reasoning](https://aclanthology.org/2026.semeval-1.400/) · SemEval 2026
- 2026-07 · `M` [Hidetsune at SemEval-2026 Task 11: Adapting Pretrained Reasoning Models with Deep Supervision and Inference Refinement for Content-Independent Validity Classification](https://aclanthology.org/2026.semeval-1.28/) · SemEval 2026
- 2026-07 · `M` [lakshadvani at SemEval-2026 Task 11: A Neuro-Symbolic Approach to Content-Independent Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.80/) · SemEval 2026
- 2026-07 · `M` [ModusPonens at SemEval-2026 Task 11: Breaking the Plausibility Trap in LLMs via Conflict-Aware Ensembling](https://aclanthology.org/2026.semeval-1.10/) · SemEval 2026
- 2026-07 · `M` [pamaldi at SemEval-2026 Task 11: Neuro-Symbolic Syllogistic Reasoning via LLM-Guided Structure Extraction and Deterministic Validation](https://aclanthology.org/2026.semeval-1.186/) · SemEval 2026
- 2026-07 · `M` [Proofbusters at SemEval-2026 Task 11: Neuro-Symbolic Syllogistic Reasoning via LLM-Guided Structure Extraction and Deterministic Validation](https://aclanthology.org/2026.semeval-1.182/) · SemEval 2026
- 2026-07 · `M+D` [RvH-40 at SemEval-2026 Task 11: Disentangling Reasoning from Belief through Symbolic Abstraction](https://aclanthology.org/2026.semeval-1.65/) · SemEval 2026
- 2026-07 · `B` [SemEval-2026 Task 11: Disentangling Content and Formal Reasoning in Large Language Models](https://aclanthology.org/2026.semeval-1.450/) · SemEval 2026 [[GitHub]](https://github.com/neuro-symbolic-ai/semeval_2026_task_11)
- 2026-07 · `M+D` [SpyComet at SemEval-2026 Task 11: When Adversarial Debiasing Backfires - A Comparison of Data-Level and Model-Level Debiasing](https://aclanthology.org/2026.semeval-1.317/) · SemEval 2026
- 2026-07 · `M` [SteerForce at SemEval-2026 Task 11: Reducing Content Effects Using Layered Activation Steering](https://aclanthology.org/2026.semeval-1.143/) · SemEval 2026
- 2026-07 · `M` [Sylloscope at SemEval-2026 Task 11: Decoupling Logic from Belief via DeepSeek-Enhanced Distillation in Qwen Models](https://aclanthology.org/2026.semeval-1.184/) · SemEval 2026
- 2026-07 · `M` [Team ewelinaksiez at SemEval-2026 Task 11: Reducing Content Bias in Syllogistic Reasoning via Semantic Abstraction](https://aclanthology.org/2026.semeval-1.272/) · SemEval 2026
- 2026-07 · `M` [Thiyaga6851 at SemEval-2026 Task 11: Disentangling Content and Formal Reasoning in Large Language Models using Neuro-Symbolic Mapping](https://aclanthology.org/2026.semeval-1.276/) · SemEval 2026
- 2026-07 · `M` [TUCNLP at SemEval-2026 Task 11: Neuro-Symbolic Content Stripping for Debiased Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.423/) · SemEval 2026
- 2026-07 · `M` [YNJTC at SemEval-2026 Task 11: A Neuro-Symbolic Hybrid Pipeline for Content-Independent Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.54/) · SemEval 2026
- 2026-07 · `M` [YNU-HPCC at SemEval-2026 Task 11: Mitigating Content Effects in Syllogistic Reasoning with Qwen2-1.5B-Instruct and XLM-RoBERTa-Large for English and Multilingual Tasks](https://aclanthology.org/2026.semeval-1.40/) · SemEval 2026 [[Code]](https://github.com/YNU-HPCC/semeval-2026-task11)
- 2026-07 · `M` [YNU-NLP at SemEval-2026 Task 11: A Neuro-Symbolic Approach with Reflexion Mechanism Disentangling Content and Formal Reasoning in Language Models](https://aclanthology.org/2026.semeval-1.126/) · SemEval 2026
- 2026-06-08 · `M` [SEF-CLGC at SemEval-2026 Task 11: Logical Notation Impact on Language Model Performance](https://arxiv.org/abs/2606.09157) · [SemEval 2026](https://aclanthology.org/2026.semeval-1.285/)
- 2026-05-06 · `M` [UFAL-CUNI at SemEval-2026 Task 11: An Efficient Modular Neuro-symbolic Method for Syllogistic Reasoning](https://arxiv.org/abs/2605.04941) · [SemEval 2026](https://aclanthology.org/2026.semeval-1.418/) [[Code]](https://github.com/ivankartac/SemEval-2026_task11)
- 2026-04-20 · `M` [FregeLogic at SemEval 2026 Task 11: A Hybrid Neuro-Symbolic Architecture for Content-Robust Syllogistic Validity Prediction](https://arxiv.org/abs/2604.18328) · [SemEval 2026](https://aclanthology.org/2026.semeval-1.329/)
- 2026-03-03 · `M` [ITLC at SemEval-2026 Task 11: Normalization and Deterministic Parsing for Formal Reasoning in LLMs](https://arxiv.org/abs/2603.02676) · [SemEval 2026](https://aclanthology.org/2026.semeval-1.221/) [[Code]](https://github.com/SEACrowd/ITLC_semeval2026_shared_task_11)

</details>

<details>
<summary><b>ACL 2026</b> · 20 papers</summary>

- 2026-07 · `B+M` [Extending First-Order Logic for Factual Reasoning over Knowledge Graphs](https://aclanthology.org/2026.acl-long.1230/) · ACL 2026
- 2026-07 · `M` [Guidelines as Environments: A World Model Approach to Rule Following](https://aclanthology.org/2026.acl-long.741/) · ACL 2026
- 2026-07 · `B+D` [Immediate Inference: The Missing Foundation in Large Language Model Logical Reasoning](https://aclanthology.org/2026.acl-long.808/) · ACL 2026
- 2026-07 · `M` [Injecting Context via Situation Working Memory for Logical Reasoning with LLMs](https://aclanthology.org/2026.acl-long.1499/) · ACL 2026
- 2026-07 · `M` [Leibniz: Theory-of-Mind Driven Neuro-Symbolic Logical Reasoning via Multi-Agent Collaboration](https://aclanthology.org/2026.acl-long.924/) · ACL 2026
- 2026-07 · `M` [Thinking in Schemas: Robust Syllogistic Reasoning in LLMs](https://aclanthology.org/2026.acl-long.1897/) · ACL 2026
- 2026-05-16 · `B` [PluRule: A Benchmark for Moderating Pluralistic Communities on Social Media](https://arxiv.org/abs/2605.17187) · [ACL 2026](https://aclanthology.org/2026.acl-long.1590/) [[GitHub]](https://github.com/Zoher15/PluRule)
- 2026-04-26 · `M+D` [Knowledge Vector of Logical Reasoning in Large Language Models](https://arxiv.org/abs/2604.23877) · [ACL 2026](https://aclanthology.org/2026.acl-long.2021/) [[Code]](https://github.com/lei-nlp-lab/knowledge_vector_acl_2026)
- 2026-04-21 · `M` [Discovering a Shared Logical Subspace: Steering LLM Logical Reasoning via Alignment of Natural-Language and Symbolic Views](https://arxiv.org/abs/2604.19716) · [ACL 2026](https://aclanthology.org/2026.acl-long.1806/)
- 2026-04-12 · `M` [CHAIRO: Contextual Hierarchical Analogical Induction and Reasoning Optimization for LLMs](https://arxiv.org/abs/2604.10502) · [ACL 2026](https://aclanthology.org/2026.acl-long.1692/)
- 2026-01-06 · `D` [Logical Phase Transitions: Understanding Collapse in LLM Logical Reasoning](https://arxiv.org/abs/2601.02902) · [ACL 2026](https://aclanthology.org/2026.acl-long.858/) [[GitHub]](https://github.com/AI4SS/Logical-Phase-Transitions)
- 2026-01-05 · `B` [COMPASS: A Framework for Evaluating Organization-Specific Policy Alignment in LLMs](https://arxiv.org/abs/2601.01836) · [ACL 2026](https://aclanthology.org/2026.acl-long.2139/)
- 2025-12-31 · `M` [RIMRULE: Improving Tool-Using Language Agents via MDL-Guided Rule Learning](https://arxiv.org/abs/2601.00086) · [ACL 2026](https://aclanthology.org/2026.acl-long.1599/)
- 2025-12-24 · `D` [Your Reasoning Benchmark May Not Test Reasoning: Revealing Perception Bottleneck in Abstract Reasoning Benchmarks](https://arxiv.org/abs/2512.21329) · [ACL 2026](https://aclanthology.org/2026.acl-long.826/)
- 2025-10-22 · `B` [HSCodeComp: A Realistic and Expert-level Benchmark for Deep Search Agents in Hierarchical Rule Application](https://arxiv.org/abs/2510.19631) · [ACL 2026](https://aclanthology.org/2026.acl-long.937/) [[Data]](https://huggingface.co/datasets/AIDC-AI/HSCodeComp)
- 2025-10-13 · `B+M` [Analyzing and Internalizing Complex Policy Documents for LLM Agents](https://arxiv.org/abs/2510.11588) · [ACL 2026](https://aclanthology.org/2026.acl-long.767/)
- 2025-10-11 · `S` [A Survey of Inductive Reasoning for Large Language Models](https://arxiv.org/abs/2510.10182) · [ACL 2026](https://aclanthology.org/2026.acl-long.1447/) [[GitHub]](https://github.com/BDML-lab/llm-inductive-reasoning-survey)
- 2025-09-29 · `B+M` [Semantic-Aware Logical Reasoning via a Semiotic Framework](https://arxiv.org/abs/2509.24765) · [ACL 2026](https://aclanthology.org/2026.acl-long.835/) [[Code]](https://github.com/AI4SS/Logic-Agent)
- 2025-08-31 · `B+M` [SATQuest: A Verifier for Logical Reasoning Evaluation and Reinforcement Fine-Tuning of LLMs](https://arxiv.org/abs/2509.00930) · [ACL 2026](https://aclanthology.org/2026.acl-long.96/) [[Code]](https://github.com/sdpkjc/SATQuest)
- 2025-05-24 · `B+M` [Business as Rulesual: A Benchmark and Framework for Business Rule Flow Modeling with LLMs](https://arxiv.org/abs/2505.18542) · [ACL 2026](https://aclanthology.org/2026.acl-long.1625/) [[Code]](https://github.com/oYoungCo/Business-as-Rulesual)

</details>

<details>
<summary><b>EMNLP 2026</b> · 18 papers</summary>

- 2026-10-08 · `S` [Natural Language to First-Order Logic LLM-based Autoformalization](https://arxiv.org/abs/2610.12030) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.568/)
- 2026-10 · `M` [ABED: Assumption-Based Bidirectional Entailment Diagnosis for Open-World Logical Reasoning](https://aclanthology.org/2026.emnlp-main.2193/) · EMNLP 2026
- 2026-10 · `M` [Correct Prediction, Wrong Steps? Consensus Reasoning Knowledge Graph for Robust Chain-of-Thought Synthesis](https://aclanthology.org/2026.emnlp-main.502/) · EMNLP 2026
- 2026-10 · `M` [SOLID: Infusing Symbolic Logic into LLMs via Dual-Verified Backward Reasoning](https://aclanthology.org/2026.emnlp-main.1528/) · EMNLP 2026 [[Code]](https://github.com/ejie22/SOLID)
- 2026-10 · `B` [T2ER: A Chinese Benchmark for Text-to-Executable-Rule Generation in Medical Insurance](https://aclanthology.org/2026.emnlp-main.2165/) · EMNLP 2026 [[GitHub]](https://github.com/YHJ1223/T2ER)
- 2026-09-27 · `D` [Quizzing the Translation: A Prover-Grounded Evaluation Metric for NL→FOL](https://arxiv.org/abs/2609.33612) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.310/) [[GitHub]](https://github.com/pu-suo/siv-metric)
- 2026-09-03 · `M` [Accountable AI with Grounded, Faithful, Consistent, Actionable Rationales: A Case Study in Clinical Trial Matching with VERDICT](https://arxiv.org/abs/2609.03366) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2598/) [[Code]](https://github.com/stanford-oval/clinical-trial-matching)
- 2026-09-02 · `D` [LLMs Learn Better In-Context from Rules than from Examples](https://arxiv.org/abs/2609.03213) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1722/) [[GitHub]](https://github.com/tinlaboratory/rules-vs-examples)
- 2026-08-31 · `B+D` [DERELAB: Probing Defeasible Reasoning and Confirmation Bias in LLMs with a Generative Benchmark](https://arxiv.org/abs/2608.30413) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1625/) [[GitHub]](https://github.com/Jayanta47/DeReLab)
- 2026-08-30 · `M` [JPO: Juris Policy Optimization for Structured Legal Reasoning in Criminal Judgment Prediction](https://arxiv.org/abs/2608.29616) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1071/)
- 2026-06-03 · `M+D` [Beyond Single-Policy: Evaluating Composed Organization-Specific Policy Alignment in LLM Chatbots](https://arxiv.org/abs/2606.04394) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.254/)
- 2026-06-01 · `B+D` [Fixing FOLIO and MALLS: Verified Annotations and an LLM-assisted Framework to Focus Human Relabeling](https://arxiv.org/abs/2606.02837) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.576/) [[Data]](https://huggingface.co/datasets/DSAVlab-UNIUD/FOLIO_validation-curated)
- 2026-05-26 · `D` [Reasoning Depth and Environment Complexity: A Controlled Study of RLVR Data Allocation across Logical Reasoning Tasks](https://arxiv.org/abs/2605.26934) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2033/)
- 2026-02-24 · `B` [LogicGraph: Benchmarking Multi-Path Logical Reasoning via Neuro-Symbolic Generation and Verification](https://arxiv.org/abs/2602.21044) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.693/)
- 2026-01-07 · `B+D` [Towards a Mechanistic Understanding of Propositional Logical Reasoning in Large Language Models](https://arxiv.org/abs/2601.04260) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1260/)
- 2025-09-03 · `B+D` [Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning](https://arxiv.org/abs/2509.03345) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2439/) [[GitHub]](https://github.com/byrantwithyou/inabhyd)
- 2025-05-20 · `B` [Legal Rule Induction: Towards Generalizable Principle Discovery from Analogous Judicial Precedents](https://arxiv.org/abs/2505.14104) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.963/) [[GitHub]](https://github.com/HKUST-KnowComp/Legal-Rule-Induction)
- 2025-03-11 · `B` [SOPBench: Evaluating Language Agents at Following Standard Operating Procedures and Constraints](https://arxiv.org/abs/2503.08669) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.936/) [[GitHub]](https://github.com/Leezekun/SOPBench)

</details>

<details>
<summary><b>EMNLP Findings 2026</b> · 14 papers</summary>

- 2026-10-08 · `B` [Probing for Long-Horizon Deductive Reasoning Capabilities in Language Models with Prolog](https://arxiv.org/abs/2610.11592) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1888/) [[GitHub]](https://github.com/halnegheimish/ProloNg)
- 2026-10 · `M` [Internalizing Negation-Gated Logical Rules into LLMs for Document-Level Relation Extraction](https://aclanthology.org/2026.findings-emnlp.2463/) · EMNLP Findings 2026 [[Code]](https://github.com/hyeyoon100/GLINT)
- 2026-10 · `B` [Multi-MALLS: A Multilingual Benchmark for Natural Language to First-Order Logic Translation](https://aclanthology.org/2026.findings-emnlp.94/) · EMNLP Findings 2026
- 2026-10 · `M` [PercepLog-0: LLM-Augmented Backward Chaining for Legal Reasoning](https://aclanthology.org/2026.findings-emnlp.2099/) · EMNLP Findings 2026 [[Code]](https://github.com/HLR/PercepLog)
- 2026-10 · `B` [RULE-EDIT: Benchmarking Rule-Level Knowledge Editing in Large Language Models](https://aclanthology.org/2026.findings-emnlp.1924/) · EMNLP Findings 2026
- 2026-08-31 · `M+D` [Beyond Surface Forms: Symbolic Edits as a Test for Logical Reasoning with LLMs](https://arxiv.org/abs/2608.30256) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1879/)
- 2026-08-27 · `B` [RuleWeaver: Benchmarking Rule-Centered Scenario Reasoning for Large Language Models](https://arxiv.org/abs/2608.26832) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.518/) [[GitHub]](https://github.com/SharkSpicy-NLP/RuleWeaver)
- 2026-08-24 · `B+M` [Beyond Factual Knowledge: Benchmarking and Learning Step-Level Procedural Rule Reasoning in Large Language Models](https://arxiv.org/abs/2608.22753) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.435/) [[Code]](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge)
- 2026-05-28 · `B+M` [Citation-Closure Retrieval and Per-Rule Attribution for Real-World Regulatory Compliance Question Answering](https://arxiv.org/abs/2605.29742) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.776/) [[Code]](https://github.com/yeongjoonJu/RefWalk)
- 2026-05-08 · `B` [DRIP-R: A Benchmark for Decision-Making and Reasoning Under Real-World Policy Ambiguity in the Retail Domain](https://arxiv.org/abs/2605.07699) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.522/)
- 2026-04-27 · `M` [Faithful Autoformalization via Roundtrip Verification and Repair](https://arxiv.org/abs/2604.25031) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.469/) [[Code]](https://github.com/daneshvar-amrollahi/roundtrip-autoformalization)
- 2026-03-13 · `M` [VERDICT: Verifiable Evolving Reasoning with Directive-Informed Collegial Teams for Legal Judgment Prediction](https://arxiv.org/abs/2603.19306) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.277/) [[Code]](https://github.com/luckyhui235/VERDICT)
- 2026-02-06 · `B` [LogicSkills: A Structured Benchmark for Formal Reasoning in Large Language Models](https://arxiv.org/abs/2602.06533) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.98/) [[GitHub]](https://github.com/brianrabern/LogicSkills)
- 2025-06-27 · `B+M` [Can Video Large Multimodal Models Think Like Doubters-or Double-Down: A Study on Defeasible Video Entailment](https://arxiv.org/abs/2506.22385) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.116/)

</details>

<details>
<summary><b>ACL Findings 2026</b> · 12 papers</summary>

- 2026-07 · `M` [Critic Rule Induction: Improving Temporal Knowledge Graph Forecasting with Generator-Critic Language Models](https://aclanthology.org/2026.findings-acl.1471/) · ACL Findings 2026
- 2026-07 · `M` [LLM Inductive Reasoning Through Multi-Agent Enhanced Monte Carlo Tree Search](https://aclanthology.org/2026.findings-acl.1178/) · ACL Findings 2026 [[Code]](https://github.com/SolarWindRider/MATSIR)
- 2026-07 · `M` [MAC-Reasoner: A Multi-Agent Collaborative Framework for Enhancing Logical Reasoning in Large Language Models](https://aclanthology.org/2026.findings-acl.233/) · ACL Findings 2026
- 2026-07 · `M` [PrefRAG: Correcting Semantic Errors in Auto-Formalization for Logical Reasoning with Program Preference RAG](https://aclanthology.org/2026.findings-acl.795/) · ACL Findings 2026 [[Code]](https://github.com/sysulic/PrefRAG)
- 2026-06-15 · `M` [When Rules Learn: A Self-Evolving Agent for Legal Case Retrieval](https://arxiv.org/abs/2606.17220) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.2152/)
- 2026-04-30 · `M` [LLMs as ASP Programmers: Self-Correction Enables Task-Agnostic Nonmonotonic Reasoning](https://arxiv.org/abs/2604.27960) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1151/) [[Code]](https://github.com/azreasoners/llm-asp-programmer)
- 2026-04-14 · `B+M` [PolicyLLM: Towards Excellent Comprehension of Public Policy for Large Language Models](https://arxiv.org/abs/2604.12995) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.107/) [[Code]](https://github.com/wad3birch/PolicyLLM)
- 2026-03-14 · `B` [OmniCompliance-100K: A Multi-Domain, Rule-Grounded, Real-World Safety Compliance Dataset](https://arxiv.org/abs/2603.13933) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.115/) [[GitHub]](https://github.com/HKUST-KnowComp/OmniCompliance-100K)
- 2026-01-19 · `B+M` [OpenExempt: A Diagnostic Benchmark for Legal Reasoning and a Framework for Creating Custom Benchmarks on Demand](https://arxiv.org/abs/2601.13183) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1328/)
- 2025-11-08 · `B+D` [Evaluating Implicit Biases in LLM Reasoning through Logic Grid Puzzles](https://arxiv.org/abs/2511.06160) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.571/) [[GitHub]](https://github.com/FatimaJahara/PRIME)
- 2025-10-10 · `B` [SOP-Maze: Evaluating Large Language Models on Complicated Business Standard Operating Procedures](https://arxiv.org/abs/2510.08942) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.715/) [[GitHub]](https://github.com/meituan-longcat/SOP-Maze)
- 2025-05-29 · `B` [PBEBench: A Multi-Step Programming by Examples Reasoning Benchmark inspired by Historical Linguistics](https://arxiv.org/abs/2505.23126) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.432/)

</details>

<details>
<summary><b>AAAI 2026</b> · 9 papers</summary>

- 2026-02-03 · `B+D` [Where Norms and References Collide: Evaluating LLMs on Normative Reasoning](https://arxiv.org/abs/2602.02975) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i36.40245)
- 2025-12-18 · `M` [A Solver-in-the-Loop Framework for Improving LLMs on Answer Set Programming for Logic Puzzle Solving](https://arxiv.org/abs/2512.17093) · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/39714/43675)
- 2025-12-08 · `M` [NeSTR: A Neuro-Symbolic Abductive Framework for Temporal Reasoning in Large Language Models](https://arxiv.org/abs/2512.07218) · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40460/44421) [[Code]](https://github.com/fungloeng/NeSTR)
- 2025-12-03 · `M` [From Hypothesis to Premises: LLM-based Backward Logical Reasoning with Selective Symbolic Translation](https://arxiv.org/abs/2512.03360) · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40434/44395) [[Code]](https://github.com/wufeiwuwoshihua/HBLR)
- 2025-11-18 · `B+D` [ConInstruct: Evaluating Large Language Models on Conflict Detection and Resolution in Instructions](https://arxiv.org/abs/2511.14342) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i37.40356)
- 2025-11-14 · `D` [Do LLMs Really Struggle at NL-FOL Translation? Revealing their Strengths via a Novel Benchmarking Strategy](https://arxiv.org/abs/2511.11816) · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40258/44219) [[GitHub]](https://github.com/dslab-uniud/NL-FOL-LT)
- 2025-11-11 · `M` [Judging by the Rules: Compliance-Aligned Framework for Modern Slavery Statement Monitoring](https://arxiv.org/abs/2511.07803) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i46.41298) [[Code]](https://github.com/mila-studios/aims-alignment)
- 2025-08-28 · `M` [Language Models and Logic Programs for Trustworthy Tax Reasoning](https://arxiv.org/abs/2508.21051) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i45.41212) [[Code]](https://github.com/wjurayj/legal_logic_programs)
- 2025-05-18 · `M+D` [Mitigating Content Effects on Reasoning in Language Models through Fine-Grained Activation Steering](https://arxiv.org/abs/2505.12189) · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40617/44578)

</details>

<details>
<summary><b>NeurIPS 2026</b> · 6 papers</summary>

- 2026-11-27 · `B` [Can an LLM Reason Like a Lawyer? Benchmarking the ability of LLMs to map the facts of a case to the elements of the applicable legal rule](https://arxiv.org/abs/2611.37706) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139058) [[Repo]](https://github.com/archon159/LegalReasoningBench) [[Data]](https://huggingface.co/datasets/archon159/LegalReasoningBench)
- 2026-10-15 · `M` [PROBE: Learning to Audit Policy Compliance in Tool-Using LLM Agents](https://arxiv.org/abs/2610.22124) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148145) [[Code]](https://github.com/Mishrakshitij/PROBE)
- 2026-05-29 · `B+D` [StemBind: When MLLMs Get Lost Between Rules and Instances in Abstract Visual Reasoning](https://arxiv.org/abs/2606.00148) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139814) [[Repo]](https://github.com/hexixiang/StemBind) [[Data]](https://huggingface.co/datasets/user48271/Stembind)
- 2026-05-17 · `M` [LPG: Balancing Efficiency and Policy Reasoning in Latent Policy Guardrails](https://arxiv.org/abs/2605.17329) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154458) [[Code]](https://github.com/SaFo-Lab/Latent_Policy_Guard)
- 2026-05-15 · `B` [CHI-Bench: Can AI Agents Automate End-to-End, Long-Horizon, Policy-Rich Healthcare Workflows?](https://arxiv.org/abs/2605.16679) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139361) [[Repo]](https://github.com/actava-ai/chi-bench) [[Data]](https://huggingface.co/datasets/actava/chi-bench)
- 2026-04-02 · `B+M+D` [Failing to Falsify: Evaluating and Mitigating Confirmation Bias in Language Models](https://arxiv.org/abs/2604.02485) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152161) [[Code]](https://github.com/ayushjhaveri/llm-confirmation-bias)

</details>

<details>
<summary><b>EMNLP 2025</b> · 13 papers</summary>

- 2025-11 · `B+M` [MultiLogicNMR(er): A Benchmark and Neural-Symbolic Framework for Non-monotonic Reasoning with Multiple Extensions](https://aclanthology.org/2025.emnlp-main.927/) · EMNLP 2025 [[Code]](https://github.com/sysulic/MultiLogicNMRer)
- 2025-10-14 · `B+M` [PricingLogic: Evaluating LLMs Reasoning on Complex Tourism Pricing Tasks](https://arxiv.org/abs/2510.12409) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.393/) [[Code]](https://github.com/EIT-NLP/PricingLogic)
- 2025-09-12 · `B` [On LLM-Based Scientific Inductive Reasoning Beyond Equations](https://arxiv.org/abs/2509.16226) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.476/) [[GitHub]](https://github.com/thunlp/SIR-Bench)
- 2025-08-27 · `M` [Logical Reasoning with Outcome Reward Models for Test-Time Scaling](https://arxiv.org/abs/2508.19903) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1326/) [[Code]](https://github.com/RamyaKeerthy/LogicORM)
- 2025-06-20 · `B+M` [Towards Advanced Mathematical Reasoning for LLMs via First-Order Logic Theorem Proving](https://arxiv.org/abs/2506.17104) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.628/)
- 2025-05-22 · `M+D` [Do Large Language Models Excel in Complex Logical Reasoning with Formal Language?](https://arxiv.org/abs/2505.16998) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.855/) [[Code]](https://github.com/jiangjin1999/FormalEval)
- 2025-05-21 · `B` [TurnaboutLLM: A Deductive Reasoning Benchmark from Detective Games](https://arxiv.org/abs/2505.15712) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.101/) [[GitHub]](https://github.com/zharry29/turnabout_llm)
- 2025-05-20 · `B` [SATBench: Benchmarking LLMs' Logical Reasoning via Automated Puzzle Generation from SAT Formulas](https://arxiv.org/abs/2505.14615) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1716/) [[GitHub]](https://github.com/Anjiang-Wei/SATBench)
- 2025-04-18 · `M` [LogicTree: Structured Proof Exploration for Coherent and Rigorous Logical Reasoning with Large Language Models](https://arxiv.org/abs/2504.14089) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1054/) [[Code]](https://github.com/kang-ml/LogicTree)
- 2025-04-07 · `B+D` [Do Large Language Models Truly Grasp Addition? A Rule-Focused Diagnostic Using Two-Integer Arithmetic](https://arxiv.org/abs/2504.05262) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.681/) [[GitHub]](https://github.com/kuri-leo/llm-arithmetic-diagnostic)
- 2025-02-16 · `B+D` [LogiDynamics: Unraveling the Dynamics of Inductive, Abductive and Deductive Logical Inferences in LLM Reasoning](https://arxiv.org/abs/2502.11176) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1045/) [[GitHub]](https://github.com/HKUST-KnowComp/LogiDynamics)
- 2025-01-31 · `M` [Improving Rule-based Reasoning in LLMs using Neurosymbolic Representations](https://arxiv.org/abs/2502.01657) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1556/) [[Repo]](https://github.com/vdhanraj/Neurosymbolic-LLM) [[Repo]](https://github.com/vdhanraj/Symbolic-Math-Dataset)
- 2024-12-18 · `D` [On the Role of Model Prior in Real-World Inductive Reasoning](https://arxiv.org/abs/2412.13645) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.534/)

</details>

<details>
<summary><b>ACL Findings 2025</b> · 12 papers</summary>

- 2025-07 · `M` [Logical DA: Enhancing Data Augmentation for Logical Reasoning via a Multi-Agent System](https://aclanthology.org/2025.findings-acl.356/) · ACL Findings 2025
- 2025-07 · `M` [LTRAG: Enhancing Autoformalization and Self-refinement for Logical Reasoning with Thought-Guided RAG](https://aclanthology.org/2025.findings-acl.126/) · ACL Findings 2025 [[Code]](https://github.com/sysulic/LTRAG)
- 2025-07 · `B+M` [Verifying the Steps of Deductive Reasoning Chains](https://aclanthology.org/2025.findings-acl.25/) · ACL Findings 2025
- 2025-05-28 · `B` [Beyond Perception: Evaluating Abstract Visual Reasoning through Multi-Stage Task](https://arxiv.org/abs/2505.21850) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.2/)
- 2025-05-16 · `M` [Improve Rule Retrieval and Reasoning with Self-Induction and Relevance ReEstimate](https://arxiv.org/abs/2505.10870) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.286/)
- 2025-02-25 · `B` [LR²Bench: Evaluating Long-chain Reflective Reasoning Capabilities of Large Language Models via Constraint Satisfaction Problems](https://arxiv.org/abs/2502.17848) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.312/) [[GitHub]](https://github.com/ZNLP/LR2Bench)
- 2025-02-22 · `B+M+D` [Patterns Over Principles: The Fragility of Inductive Reasoning in LLMs under Noisy Observations](https://arxiv.org/abs/2502.16169) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1006/) [[Code]](https://github.com/lcy2723/Robust-Rule-Induction)
- 2024-12-20 · `B+D` [Can Input Attributions Explain Inductive Reasoning in In-Context Learning?](https://arxiv.org/abs/2412.15628) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1092/) [[GitHub]](https://github.com/muyo8692/input-attribution-icl)
- 2024-12-09 · `M` [Inductive Linguistic Reasoning with Large Language Models](https://arxiv.org/abs/2412.17819) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1171/)
- 2024-08-28 · `B` [LogicGame: Benchmarking Rule-Based Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2408.15778) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.77/) [[GitHub]](https://github.com/Hypatiaalegra/LogicGame-Data)
- 2024-08-19 · `B+M` [IDEA: Enhancing the Rule Learning Ability of Large Language Model Agent through Induction, Deduction, and Abduction](https://arxiv.org/abs/2408.10455) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.698/) [[Code]](https://github.com/KaiyuHe998/RULEARN_IDEA)
- 2024-08-16 · `D` [Reasoning Circuits in Language Models: A Mechanistic Interpretation of Syllogistic Inference](https://arxiv.org/abs/2408.08590) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.525/) [[GitHub]](https://github.com/neuro-symbolic-ai/Mechanistic-Interpretation-Syllogism)

</details>

<details>
<summary><b>NeurIPS 2025</b> · 9 papers</summary>

- 2025-10-29 · `B+D` [Are Language Models Efficient Reasoners? A Perspective from Logic Programming](https://arxiv.org/abs/2510.25626) · [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/62d8cb520f9ba0674daf95491ea60f81-Abstract-Conference.html) [[GitHub]](https://github.com/rycolab/reasoning-efficiency)
- 2025-09-30 · `B+M` [MuSLR: Multimodal Symbolic Logical Reasoning](https://arxiv.org/abs/2509.25851) · [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/4a69d58b1a64fd931ef72cd93b71dcbe-Abstract-Conference.html) [[Project]](https://llm-symbol.github.io/MuSLR)
- 2025-05-30 · `B+D` [Reasoning Can Hurt the Inductive Abilities of Large Language Models](https://arxiv.org/abs/2505.24225) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/94f087ae1cc87511d7b098359fc4eaae-Abstract-Conference.html)
- 2025-05-26 · `B+M` [Enigmata: Scaling Logical Reasoning in Large Language Models with Synthetic Verifiable Puzzles](https://arxiv.org/abs/2505.19914) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/058460c719f190500568b341bd06875f-Abstract-Conference.html) [[Project]](https://seed-enigmata.github.io)
- 2025-05-26 · `M` [SynLogic: Synthesizing Verifiable Reasoning Data at Scale for Learning Logical Reasoning and Beyond](https://arxiv.org/abs/2505.19641) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/926ec82c83afe07db613956ae48c6700-Abstract-Conference.html) [[Code]](https://github.com/MiniMax-AI/SynLogic)
- 2025-05-20 · `B` [KORGym: A Dynamic Game Platform for LLM Reasoning Evaluation](https://arxiv.org/abs/2505.14552) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ebfa4297cd6419f64efe86f657ba49d0-Abstract-Conference.html) [[GitHub]](https://github.com/multimodal-art-projection/KORGym)
- 2025-03-28 · `B` [QuestBench: Can LLMs ask the right question to acquire information in reasoning tasks?](https://arxiv.org/abs/2503.22674) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c42c8d51556fabb4b57fc86d3d3d0d09-Abstract-Datasets_and_Benchmarks_Track.html)
- 2025-02-14 · `B` [MIR-Bench: Can Your LLM Recognize Complicated Patterns via Many-Shot In-Context Reasoning?](https://arxiv.org/abs/2502.09933) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/796076672b00f54fb01d05a2e5fde363-Abstract-Datasets_and_Benchmarks_Track.html) [[GitHub]](https://github.com/KaiYan289/MIR-Bench)
- 2024-10-09 · `M` [WALL-E: World Alignment by Rule Learning Improves World Model-based LLM Agents](https://arxiv.org/abs/2410.07484) · [NeurIPS 2025](https://papers.nips.cc/paper_files/paper/2025/hash/5e772a13ccba5255331240dcd99aa38b-Abstract-Conference.html) [[Code]](https://github.com/elated-sawyer/WALL-E)

</details>

<details>
<summary><b>ACL 2025</b> · 8 papers</summary>

- 2025-07-11 · `M` [ChainEdit: Propagating Ripple Effects in LLM Knowledge Editing through Logical Rule-Guided Chains](https://arxiv.org/abs/2507.08427) · [ACL 2025](https://aclanthology.org/2025.acl-long.665/) [[Code]](https://github.com/NUSTM/ChainEdit)
- 2025-07 · `B` [Lexical Recall or Logical Reasoning: Probing the Limits of Reasoning Abilities in Large Language Models](https://aclanthology.org/2025.acl-long.664/) · ACL 2025
- 2025-05-16 · `B` [GuideBench: Benchmarking Domain-Oriented Guideline Following for LLM Agents](https://arxiv.org/abs/2505.11368) · [ACL 2025](https://aclanthology.org/2025.acl-long.557/) [[GitHub]](https://github.com/Dlxxx/GuideBench)
- 2025-02-27 · `B+M` [FINEREASON: Evaluating and Improving LLMs' Deliberate Reasoning through Reflective Puzzle Solving](https://arxiv.org/abs/2502.20238) · [ACL 2025](https://aclanthology.org/2025.acl-long.333/)
- 2025-02-24 · `B+D` [Entailment-Preserving First-order Logic Representations in Natural Language Entailment](https://arxiv.org/abs/2502.16757) · [ACL 2025](https://aclanthology.org/2025.acl-long.286/)
- 2025-02-20 · `B` [InductionBench: LLMs Fail in the Simplest Complexity Class](https://arxiv.org/abs/2502.15823) · [ACL 2025](https://aclanthology.org/2025.acl-long.1287/) [[GitHub]](https://github.com/Wenyueh/inductive_reasoning_benchmark)
- 2024-12-22 · `M` [Aristotle: Mastering Logical Reasoning with A Logic-Complete Decompose-Search-Resolve Framework](https://arxiv.org/abs/2412.16953) · [ACL 2025](https://aclanthology.org/2025.acl-long.153/) [[Code]](https://github.com/Aiden0526/Aristotle)
- 2024-12-12 · `B+D` [RuleArena: A Benchmark for Rule-Guided Reasoning with LLMs in Real-World Scenarios](https://arxiv.org/abs/2412.08972) · [ACL 2025](https://aclanthology.org/2025.acl-long.27/) [[GitHub]](https://github.com/SkyRiver-2000/RuleArena)

</details>

<details>
<summary><b>EMNLP Findings 2025</b> · 6 papers</summary>

- 2025-11 · `B+M` [CLEAR: A Framework Enabling Large Language Models to Discern Confusing Legal Paragraphs](https://aclanthology.org/2025.findings-emnlp.475/) · EMNLP Findings 2025
- 2025-11 · `B+M` [Exploring Deductive and Inductive Reasoning Capabilities of Large Language Models in Procedural Planning](https://aclanthology.org/2025.findings-emnlp.887/) · EMNLP Findings 2025
- 2025-11 · `M` [Logic-Thinker: Teaching Large Language Models to Think more Logically.](https://aclanthology.org/2025.findings-emnlp.696/) · EMNLP Findings 2025
- 2025-11 · `B` [Stress-Testing the Reasoning Competence of Language Models With Formal Proofs](https://aclanthology.org/2025.findings-emnlp.661/) · EMNLP Findings 2025 [[GitHub]](https://github.com/System-2-Labs/ProofGrid)
- 2025-09-19 · `B` [DivLogicEval: A Framework for Benchmarking Logical Reasoning Evaluation in Large Language Models](https://arxiv.org/abs/2509.15587) · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.47/) [[Project]](https://ttchungc.github.io/projects/divlogiceval/)
- 2025-06-05 · `B+M+D` [Dissecting Logical Reasoning in LLMs: A Fine-Grained Evaluation and Supervision Study](https://arxiv.org/abs/2506.04810) · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.926/) [[Code]](https://github.com/YujunZhou/FineLogic)

</details>

<details>
<summary><b>ICLR 2025</b> · 5 papers</summary>

- 2025-02-10 · `B+M` [Large Language Models Meet Symbolic Provers for Logical Reasoning Evaluation](https://arxiv.org/abs/2502.06563) · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/862819c227b16f9af64dd6ad6cfdf275-Abstract-Conference.html) [[Code]](https://github.com/opendatalab/ProverGen)
- 2024-11-04 · `M` [RuAG: Learned-rule-augmented Generation for Large Language Models](https://arxiv.org/abs/2411.03349) · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5d7e8991f75f3e5af14edf7aebb5be5e-Abstract-Conference.html) [[Code]](https://github.com/microsoft/RuAG)
- 2024-10-12 · `B+D` [MIRAGE: Evaluating and Explaining Inductive Reasoning Process in Language Models](https://arxiv.org/abs/2410.09542) · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b782a3462ee9d566291cff148333ea9b-Abstract-Conference.html) [[GitHub]](https://github.com/BugMakerzzz/mirage)
- 2024-10-10 · `M` [Divide and Translate: Compositional First-Order Logic Translation and Verification for Complex Logical Reasoning](https://arxiv.org/abs/2410.08047) · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3e592c571de69a43d7a870ea89c7e33a-Abstract-Conference.html)
- 2024-10-09 · `B` [KOR-Bench: Benchmarking Language Models on Knowledge-Orthogonal Reasoning Tasks](https://arxiv.org/abs/2410.06526) · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c6f5851a0d9cb435ed8b50e87bd6a257-Abstract-Conference.html) [[Project]](https://kor-bench.github.io/)

</details>

<details>
<summary><b>ICML 2025</b> · 5 papers</summary>

- 2025-03-26 · `B+M` [ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning](https://arxiv.org/abs/2503.22738) · [ICML 2025](https://proceedings.mlr.press/v267/chen25ae.html)
- 2025-03-10 · `M` [EditLord: Learning Code Transformation Rules for Code Editing](https://arxiv.org/abs/2504.15284) · [ICML 2025](https://proceedings.mlr.press/v267/li25al.html)
- 2025-02-27 · `D` [Emergent Symbolic Mechanisms Support Abstract Reasoning in Large Language Models](https://arxiv.org/abs/2502.20332) · [ICML 2025](https://proceedings.mlr.press/v267/yang25c.html)
- 2025-02-03 · `B+D` [ZebraLogic: On the Scaling Limits of LLMs for Logical Reasoning](https://arxiv.org/abs/2502.01100) · [ICML 2025](https://proceedings.mlr.press/v267/lin25i.html) [[Data]](https://huggingface.co/datasets/allenai/ZebraLogicBench)
- 2024-10-21 · `B+D` [RULEBREAKERS: Challenging LLMs at the Crossroads between Formal Logic and Human-like Reasoning](https://arxiv.org/abs/2410.16502) · [ICML 2025](https://proceedings.mlr.press/v267/chan25a.html)

</details>

<details>
<summary><b>NAACL 2025</b> · 5 papers</summary>

- 2025-04 · `B` [Evaluating Defeasible Reasoning in LLMs with DEFREASING](https://aclanthology.org/2025.naacl-long.529/) · NAACL 2025
- 2025-04 · `M` [Few-Shot Natural Language to First-Order Logic Translation via Code Generation](https://aclanthology.org/2025.naacl-long.547/) · NAACL 2025
- 2024-12-18 · `M` [Generating Diverse Hypotheses for Inductive Reasoning](https://arxiv.org/abs/2412.13422) · [NAACL 2025](https://aclanthology.org/2025.naacl-long.429/)
- 2024-10-18 · `B` [SylloBio-NLI: Evaluating Large Language Models on Biomedical Syllogistic Reasoning](https://arxiv.org/abs/2410.14399) · [NAACL 2025](https://aclanthology.org/2025.naacl-long.371/) [[GitHub]](https://github.com/neuro-symbolic-ai/SylloBio-NLI)
- 2024-09-26 · `M` [Logic-of-Thought: Injecting Logic into Contexts for Full Reasoning in Large Language Models](https://arxiv.org/abs/2409.17539) · [NAACL 2025](https://aclanthology.org/2025.naacl-long.510/) [[Code]](https://github.com/HEA1OR/lot)

</details>

## Paper Tree

[![Four branches of LLM rule reasoning with 13 primary topics and paper counts](assets/paper-tree.svg)](assets/paper-tree.svg)

Each paper has one primary topic. The examples illustrate the research question in each branch.

## Timeline

[![Research questions from rule updates in December 2026 back to unfamiliar rule application in 2024](assets/timeline.svg)](assets/timeline.svg)

[2026](docs/all.md#2026) · [2025](docs/all.md#2025) · [2024](docs/all.md#2024) · [↑ Contents](#table-of-contents)

## Dataset Comparison

The units matter. A condition-level annotation, a test problem and a contract paired with one rule count different things. Follow the dataset name to the paper for split definitions and version details.

| Dataset | Scale | Material | Evaluation | Date | Access |
| :--- | ---: | :--- | :--- | :--- | :--- |
| [CRRBench](https://arxiv.org/abs/2612.38322) | 25,200 pairs | 1,260 contracts × 20 rules | Risk, scope, exemptions | 2026-12-23 | [[GitHub]](https://github.com/TimeOverflow/CRRBench) |
| [CausalNarrative](https://arxiv.org/abs/2612.07472) | 1,000 problems | Rules and matching narratives | Counterfactual judgments | 2026-12-04 | — |
| [RuleTrek](https://arxiv.org/abs/2610.19698) | 240 cases | 6 domains, multiple files | Identification, deduction, end-to-end | 2026-10-14 | [[GitHub]](https://github.com/yuan247/RuleTrek) |
| [ArgGYM](https://arxiv.org/abs/2609.38409) | 1,440 instances | Frozen, engine-verified set | Claim status and revision | 2026-09-29 | [[GitHub]](https://github.com/ieddeveci/ArgGYM) |
| [RGDT-Bench](https://arxiv.org/abs/2609.34455) | 202.1k slots | 4 decision tracks | Condition-level evidence | 2026-09-28 | — |
| [GB/T-Bench](https://arxiv.org/abs/2608.06312) | 7,306 errors | 488 GB/T documents | 25 kinds of review error | 2026-08-06 | — |
| [NormWorlds-CF](https://arxiv.org/abs/2607.03957) | 1,080 pairs | 270 paired-world families | Invariance and change | 2026-07-04 | — |
| [NormBench](https://arxiv.org/abs/2606.08932) | 2,290 provisions | Chinese and English rules | Scope and nested exceptions | 2026-06-08 | [[Code]](https://github.com/AlexJJJChen/NormBench) |
| [DoseBench](https://arxiv.org/abs/2606.04262) | 230 questions | Medication labels | Yes, no, ambiguous | 2026-06-02 | [[GitHub]](https://github.com/yibo-hu-lab/DoseBench) |
| [DeonticBench](https://arxiv.org/abs/2604.04443v2) | 1,942 tasks | Four domains, v2 | Numerical or categorical decisions | 2026-04-06 | [[Repo]](https://github.com/guangyaodou/DeonticBench) [[Data]](https://huggingface.co/datasets/gydou/DeonticBench) |
| [HSCodeComp](https://arxiv.org/abs/2510.19631) | 632 products | Hierarchical tariff rules | Product codes | 2025-10-22 | [[Data]](https://huggingface.co/datasets/AIDC-AI/HSCodeComp) |
| [PricingLogic](https://arxiv.org/abs/2510.12409) | 300 questions | 42 pricing policies | Exact price | 2025-10-14 | [[Code]](https://github.com/EIT-NLP/PricingLogic) |
| [SOP-Maze](https://arxiv.org/abs/2510.08942) | 397 instances | 23 business scenarios | 3,422 subtasks | 2025-10-10 | [[GitHub]](https://github.com/meituan-longcat/SOP-Maze) |
| [SOP-Bench](https://arxiv.org/abs/2506.08119) | 2,000+ tasks | 12 business domains | Workflow and tool execution | 2025-06-09 | [[GitHub]](https://github.com/amazon-science/sop-bench) |
| [GuideBench](https://arxiv.org/abs/2505.11368) | 1,272 tasks | 7 guideline categories | Guideline adherence and updates | 2025-05-16 | [[GitHub]](https://github.com/Dlxxx/GuideBench) |
| [SOPBench](https://arxiv.org/abs/2503.08669) | 900+ tests | 7 service domains | Tool trajectories and outcomes | 2025-03-11 | [[GitHub]](https://github.com/Leezekun/SOPBench) |
| [RuleArena](https://arxiv.org/abs/2412.08972) | 816 problems | 95 rules in 3 domains | Rule application and arithmetic | 2024-12-12 | [[GitHub]](https://github.com/SkyRiver-2000/RuleArena) |

## Paper List by Topic

**B** benchmark or dataset · **M** method · **D** diagnostic study · **S** survey. Within each topic, papers run newest to oldest. Month-only dates come after day-level entries for that month.

[1. Explicit Rule Application](#topic-application) · [2. Updates and Audits](#topic-change) · [3. Defaults and Exceptions](#topic-defeasible) · [4. Agents and Policy Compliance](#topic-policy) · [5. Statutory Reasoning](#topic-law) · [6. Domain Rules](#topic-domain) · [7. Formal Logic](#topic-logic) · [8. Proofs and Verification](#topic-proof) · [9. Syllogisms](#topic-syllogism) · [10. Logic Puzzles](#topic-puzzle) · [11. Rule Induction](#topic-induction) · [12. Abduction](#topic-abduction) · [13. Knowledge Graph Rules](#topic-kg)

| 主题与中文简介 | 论文 | B | M | D | S |
| --- | ---: | ---: | ---: | ---: | ---: |
| [显式规则与多步执行](docs/application.md) | 37 | 16 | 22 | 10 | 0 |
| [规则变更、冲突与评测审计](docs/change.md) | 13 | 3 | 9 | 9 | 0 |
| [默认、例外与义务逻辑](docs/defeasible.md) | 17 | 14 | 6 | 9 | 0 |
| [智能体、流程与政策合规](docs/policy.md) | 79 | 32 | 54 | 11 | 0 |
| [法律条款与法定推理](docs/law.md) | 38 | 18 | 26 | 7 | 0 |
| [金融、医疗等行业规则](docs/domain.md) | 41 | 17 | 26 | 8 | 0 |
| [形式逻辑与语义转换](docs/logic.md) | 81 | 30 | 46 | 26 | 4 |
| [演绎证明与逐步验证](docs/proof.md) | 59 | 13 | 38 | 20 | 0 |
| [三段论与内容偏差](docs/syllogism.md) | 49 | 8 | 36 | 15 | 1 |
| [逻辑谜题与约束满足](docs/puzzle.md) | 26 | 17 | 12 | 5 | 0 |
| [规则归纳与交互发现](docs/induction.md) | 93 | 35 | 55 | 24 | 3 |
| [溯因与缺失前提](docs/abduction.md) | 17 | 8 | 8 | 4 | 1 |
| [知识图谱与规则挖掘](docs/kg.md) | 17 | 3 | 15 | 2 | 1 |

[SemEval 2026 Task 11](docs/shared-task.md) includes 33 papers on a shared evaluation. Counts refer to papers, so a benchmark used by multiple teams does not imply multiple independent datasets.

<a id="topic-application"></a>

### 1. Explicit Rule Application

[显式规则与多步执行 · 37 篇中文导读](docs/application.md) · [↑ Contents](#table-of-contents)

- 2026-12-04 · `B+D` [CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives](https://arxiv.org/abs/2612.07472) · arXiv
- 2026-11-20 · `D` [Degradation of Language Models under Controlled Load: Synchronization, Rule Execution and Misfires on the Background](https://arxiv.org/abs/2611.27404) · arXiv
- 2026-11-09 · `D` [A Cost That Practice Accuracy Hides: Worked Solutions in Self-Generated Training Data and the Compositional Use of New Rules](https://arxiv.org/abs/2611.12225) · arXiv
- 2026-11-09 · `B+D` [AuDiR: Diagnosing Audio Reasoning with Rule and Percept Interventions](https://arxiv.org/abs/2611.12478) · arXiv
- 2026-10-26 · `D` [Rethinking Evaluation for Principled Generalization Using a Kripkean Challenge to Meaning as Use](https://arxiv.org/abs/2610.35111) · arXiv
- 2026-10-14 · `B` [RuleTrek: Benchmarking Agentic Rule Reasoning in Complex Scenarios](https://arxiv.org/abs/2610.19698) · arXiv [[GitHub]](https://github.com/yuan247/RuleTrek)
- 2026-09-28 · `B+M+D` [RGDT-Bench: Benchmarking LLM Reasoning for Rule-Governed Decisions and Their Justifications](https://arxiv.org/abs/2609.34455) · arXiv
- 2026-08-27 · `B` [RuleWeaver: Benchmarking Rule-Centered Scenario Reasoning for Large Language Models](https://arxiv.org/abs/2608.26832) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.518/) [[GitHub]](https://github.com/SharkSpicy-NLP/RuleWeaver)
- 2026-08-24 · `B+M` [Beyond Factual Knowledge: Benchmarking and Learning Step-Level Procedural Rule Reasoning in Large Language Models](https://arxiv.org/abs/2608.22753) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.435/) [[Code]](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge)
- 2026-08-12 · `M` [Policy-as-logic for robust reasoning over rules](https://arxiv.org/abs/2608.11905) · arXiv
- 2026-07 · `M` [Guidelines as Environments: A World Model Approach to Rule Following](https://aclanthology.org/2026.acl-long.741/) · ACL 2026
- 2026-06-03 · `M+D` [DAR: Deontic Reasoning with Agentic Harnesses](https://arxiv.org/abs/2606.05009) · arXiv [[Repo]](https://github.com/guangyaodou/harbor-deonticbench) [[Data]](https://huggingface.co/datasets/gydou/DeonticBench)
- 2026-04-06 · `B` [DeonticBench: A Benchmark for Reasoning over Rules](https://arxiv.org/abs/2604.04443) · arXiv [[Repo]](https://github.com/guangyaodou/DeonticBench) [[Data]](https://huggingface.co/datasets/gydou/DeonticBench)
- 2026-02-02 · `M` [SIEVE: Sample-Efficient Parametric Learning from Natural Language](https://arxiv.org/abs/2604.02339) · arXiv
- 2025-10-28 · `M` [Aligning Large Language Models with Procedural Rules: An Autoregressive State-Tracking Prompting for In-Game Trading](https://arxiv.org/abs/2510.25014) · arXiv
- 2025-10-14 · `B+M` [PricingLogic: Evaluating LLMs Reasoning on Complex Tourism Pricing Tasks](https://arxiv.org/abs/2510.12409) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.393/) [[Code]](https://github.com/EIT-NLP/PricingLogic)
- 2025-10-13 · `B+M` [LogiNumSynth: Synthesizing Joint Logical-Numerical Reasoning Problems for Language Models](https://arxiv.org/abs/2510.11031) · arXiv [[Code]](https://github.com/nju-websoft/LogiNumSynth)
- 2025-10-02 · `M` [How to Train Your Advisor: Steering Black-Box LLMs with Advisor Models](https://arxiv.org/abs/2510.02453) · [ICML 2026](https://proceedings.mlr.press/v306/asawa26a.html)
- 2025-10-01 · `M` [Structuring Reasoning for Complex Rules Beyond Flat Representations](https://arxiv.org/abs/2510.05134) · arXiv
- 2025-09-23 · `D` [Rule Encoding and Compliance in Large Language Models: An Information-Theoretic Analysis](https://arxiv.org/abs/2510.05106) · arXiv
- 2025-09-22 · `B` [CogniLoad: A Synthetic Natural Language Reasoning Benchmark With Tunable Length, Intrinsic Difficulty, and Distractor Density](https://arxiv.org/abs/2509.18458) · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/10b7e27c8eb9571fbbd2ae6a9f8c3855-Abstract-Conference.html)
- 2025-09-12 · `M` [XAgents: A Unified Framework for Multi-Agent Cooperation via IF-THEN Rules and Multipolar Task Processing Graph](https://arxiv.org/abs/2509.10054) · arXiv [[Code]](https://github.com/AGI-FBHC/XAgents)
- 2025-08-12 · `B+M` [LogicIF: Towards Complex Logic Instruction Following](https://arxiv.org/abs/2508.09125) · arXiv [[Code]](https://github.com/mianzhang/LogicIF)
- 2025-06-10 · `M` [RuleReasoner: Reinforced Rule-based Reasoning via Domain-aware Dynamic Sampling](https://arxiv.org/abs/2506.08672) · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/732c5757aa5577de9b103332cf7ac0bf-Abstract-Conference.html) [[Repo]](https://github.com/bigai-nlco/RuleReasoner) [[Data]](https://huggingface.co/datasets/RuleReasoner/RuleCollection-32K) [[Model]](https://huggingface.co/RuleReasoner/RuleReasoner-4B)
- 2025-05-28 · `M` [RAG-Zeval: Towards Robust and Interpretable Evaluation on RAG Responses through End-to-End Rule-Guided Reasoning](https://arxiv.org/abs/2505.22430) · arXiv
- 2025-05-16 · `B` [GuideBench: Benchmarking Domain-Oriented Guideline Following for LLM Agents](https://arxiv.org/abs/2505.11368) · [ACL 2025](https://aclanthology.org/2025.acl-long.557/) [[GitHub]](https://github.com/Dlxxx/GuideBench)
- 2025-05-16 · `M` [Improve Rule Retrieval and Reasoning with Self-Induction and Relevance ReEstimate](https://arxiv.org/abs/2505.10870) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.286/)
- 2025-03-14 · `M` [Rule-Guided Feedback: Enhancing Reasoning by Enforcing Rule Adherence in Large Language Models](https://arxiv.org/abs/2503.11336) · arXiv
- 2025-03-02 · `D` [Evidence of conceptual mastery in the application of rules by Large Language Models](https://arxiv.org/abs/2503.00992) · arXiv
- 2025-01-31 · `M` [Improving Rule-based Reasoning in LLMs using Neurosymbolic Representations](https://arxiv.org/abs/2502.01657) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1556/) [[Repo]](https://github.com/vdhanraj/Neurosymbolic-LLM) [[Repo]](https://github.com/vdhanraj/Symbolic-Math-Dataset)
- 2024-12-18 · `M` [MetaRuleGPT: Recursive Numerical Reasoning of Language Models Trained with Simple Rules](https://arxiv.org/abs/2412.13536) · arXiv
- 2024-12-12 · `B+D` [RuleArena: A Benchmark for Rule-Guided Reasoning with LLMs in Real-World Scenarios](https://arxiv.org/abs/2412.08972) · [ACL 2025](https://aclanthology.org/2025.acl-long.27/) [[GitHub]](https://github.com/SkyRiver-2000/RuleArena)
- 2024-10-09 · `B` [KOR-Bench: Benchmarking Language Models on Knowledge-Orthogonal Reasoning Tasks](https://arxiv.org/abs/2410.06526) · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c6f5851a0d9cb435ed8b50e87bd6a257-Abstract-Conference.html) [[Project]](https://kor-bench.github.io/)
- 2024-08-28 · `B` [LogicGame: Benchmarking Rule-Based Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2408.15778) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.77/) [[GitHub]](https://github.com/Hypatiaalegra/LogicGame-Data)
- 2024-08-24 · `M` [Symbolic Working Memory Enhances Language Models for Complex Rule Application](https://arxiv.org/abs/2408.13654) · [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.974/) [[Code]](https://github.com/SiyuanWangw/RuleApplication)
- 2024-07-28 · `M` [Logic Distillation: Learning from Code Function by Function for Decision-making Tasks](https://arxiv.org/abs/2407.19405) · arXiv
- 2024-07-11 · `B+M` [Beyond Instruction Following: Evaluating Inferential Rule Following of Large Language Models](https://arxiv.org/abs/2407.08440) · [CCL 2025](https://aclanthology.org/2025.ccl-1.79/) [[Gitee]](https://gitee.com/forangel2014/llm-rule-following-code)

<a id="topic-change"></a>

### 2. Updates and Audits

[规则变更、冲突与评测审计 · 13 篇中文导读](docs/change.md) · [↑ Contents](#table-of-contents)

- 2026-12-23 · `M+D` [When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory in Evolving Environments](https://arxiv.org/abs/2612.38409) · arXiv [[Code]](https://github.com/dududuck00/agent-memory-boundaries)
- 2026-12-19 · `M+D` [WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR](https://arxiv.org/abs/2612.32032) · arXiv
- 2026-11-23 · `M+D` [Aligning Judge Models to Be Logically Consistent Multi-Rule Interpreters](https://arxiv.org/abs/2611.29975) · arXiv [[Repo]](https://github.com/princeton-polaris-lab/inconsistent-judges) [[Data]](https://huggingface.co/datasets/ai-law-society-lab/inconsistent-judges)
- 2026-11-04 · `B+D` [Follow the Policy, Fail the Benchmark: Auditing and Revising Policy-Based Decision Benchmarks](https://arxiv.org/abs/2611.07042) · arXiv [[GitHub]](https://github.com/SugarRuy/BAR-Policy-Decision)
- 2026-11-03 · `D` [Same Rule, Different Verdicts: Rubric Language and Clause Structure in LLM Judges for Korean Support Dialogues](https://arxiv.org/abs/2611.04091) · arXiv
- 2026-10 · `B` [RULE-EDIT: Benchmarking Rule-Level Knowledge Editing in Large Language Models](https://aclanthology.org/2026.findings-emnlp.1924/) · EMNLP Findings 2026
- 2026-09-30 · `M` [Is This Evidence Decision-Critical? Learning to Verify Rule-Governed Decisions](https://arxiv.org/abs/2609.39608) · arXiv
- 2026-09-29 · `M+D` [Can a Cacheable Decision Model Follow Rules?](https://arxiv.org/abs/2609.37832) · arXiv [[Code]](https://github.com/AltSlate-Labs/certo-rules-or-reuse)
- 2026-08-31 · `M+D` [Beyond Surface Forms: Symbolic Edits as a Test for Logical Reasoning with LLMs](https://arxiv.org/abs/2608.30256) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1879/)
- 2026-08-15 · `M` [SkillCommit: Evolving Agent Skills through Behaviorally Validated Scope Expansion](https://arxiv.org/abs/2608.15165) · arXiv
- 2026-04-10 · `M` [Hierarchical Alignment: Enforcing Hierarchical Instruction-Following in LLMs through Logical Consistency](https://arxiv.org/abs/2604.09075) · arXiv
- 2025-12-06 · `M+D` [Conflict-Aware Fusion: Mitigating Logic Inertia in Large Language Models via Structured Cognitive Priors](https://arxiv.org/abs/2512.06393) · arXiv [[Code]](https://github.com/14H034160212/lemo)
- 2025-11-18 · `B+D` [ConInstruct: Evaluating Large Language Models on Conflict Detection and Resolution in Instructions](https://arxiv.org/abs/2511.14342) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i37.40356)

<a id="topic-defeasible"></a>

### 3. Defaults and Exceptions

[默认、例外与义务逻辑 · 17 篇中文导读](docs/defeasible.md) · [↑ Contents](#table-of-contents)

- 2026-12-22 · `D` [Possible or Permitted? How Stated Rules Shape What Language Models Count as Possible](https://arxiv.org/abs/2612.37566) · arXiv
- 2026-09-29 · `B` [ArgGYM: A Procedural, Engine-Verified Benchmark for Structured Defeasible Reasoning](https://arxiv.org/abs/2609.38409) · arXiv [[GitHub]](https://github.com/ieddeveci/ArgGYM)
- 2026-08-31 · `B+D` [DERELAB: Probing Defeasible Reasoning and Confirmation Bias in LLMs with a Generative Benchmark](https://arxiv.org/abs/2608.30413) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1625/) [[GitHub]](https://github.com/Jayanta47/DeReLab)
- 2026-07-04 · `B+M` [NormWorlds-CF: Solver-Verified Counterfactual Normative Reasoning with Metamorphic-Relation GRPO](https://arxiv.org/abs/2607.03957) · arXiv
- 2026-06-24 · `M` [Narration-of-Thought: Inference-Time Scaffolding for Defeasible Ethical Reasoning in Large Language Models](https://arxiv.org/abs/2606.26366) · arXiv
- 2026-04-30 · `M` [LLMs as ASP Programmers: Self-Correction Enables Task-Agnostic Nonmonotonic Reasoning](https://arxiv.org/abs/2604.27960) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1151/) [[Code]](https://github.com/azreasoners/llm-asp-programmer)
- 2026-04-03 · `B+D` [Blind Refusal: Language Models Refuse to Help Users Evade Unjust, Absurd, and Illegitimate Rules](https://arxiv.org/abs/2604.06233) · arXiv
- 2026-03-06 · `B+D` [Evaluation of Deontic Conditional Reasoning in Large Language Models: The Case of Wason's Selection Task](https://arxiv.org/abs/2603.06416) · [EACL 2026](https://aclanthology.org/2026.eacl-short.42/) [[GitHub]](https://github.com/kmineshima/NeuBAROCO)
- 2026-02-03 · `B+D` [Where Norms and References Collide: Evaluating LLMs on Normative Reasoning](https://arxiv.org/abs/2602.02975) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i36.40245)
- 2025-11 · `B+M` [MultiLogicNMR(er): A Benchmark and Neural-Symbolic Framework for Non-monotonic Reasoning with Multiple Extensions](https://aclanthology.org/2025.emnlp-main.927/) · EMNLP 2025 [[Code]](https://github.com/sysulic/MultiLogicNMRer)
- 2025-10-30 · `B+D` [Normative Reasoning in Large Language Models: A Comparative Benchmark from Logical and Modal Perspectives](https://arxiv.org/abs/2510.26606) · [BlackboxNLP 2025](https://aclanthology.org/2025.blackboxnlp-1.17/) [[GitHub]](https://github.com/kmineshima/NeuBAROCO)
- 2025-08-19 · `B+D` [Generics and Default Reasoning in Large Language Models](https://arxiv.org/abs/2508.13718) · arXiv
- 2025-06-27 · `B+M` [Can Video Large Multimodal Models Think Like Doubters-or Double-Down: A Study on Defeasible Video Entailment](https://arxiv.org/abs/2506.22385) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.116/)
- 2025-05-02 · `B+M` [Parameterized Argumentation-based Reasoning Tasks for Benchmarking Generative Language Models](https://arxiv.org/abs/2505.01539) · [ICAIL 2025](https://doi.org/10.1145/3769126.3769230)
- 2025-04 · `B` [Evaluating Defeasible Reasoning in LLMs with DEFREASING](https://aclanthology.org/2025.naacl-long.529/) · NAACL 2025
- 2024-10-21 · `B+D` [RULEBREAKERS: Challenging LLMs at the Crossroads between Formal Logic and Human-like Reasoning](https://arxiv.org/abs/2410.16502) · [ICML 2025](https://proceedings.mlr.press/v267/chan25a.html)
- 2024-10-16 · `B+D` [Benchmarking Defeasible Reasoning with Large Language Models -- Initial Experiments and Future Directions](https://arxiv.org/abs/2410.12509) · arXiv

<a id="topic-policy"></a>

### 4. Agents and Policy Compliance

[智能体、流程与政策合规 · 79 篇中文导读](docs/policy.md) · [↑ Contents](#table-of-contents)

- 2026-12-22 · `D` [When the Rule Is Clear but the Case Isn't: How User Claims Shape LLM Advice](https://arxiv.org/abs/2612.37107) · arXiv [[GitHub]](https://github.com/jenhsia/user-claims-in-llm-advice)
- 2026-12-12 · `M` [AI Agent Governance with Formal Verification](https://arxiv.org/abs/2612.19882) · arXiv
- 2026-12-09 · `B` [CCVABench: Evaluating Virtual Agents in Telecom Contact Centers under Standard Operating Procedures](https://arxiv.org/abs/2612.15236) · arXiv
- 2026-12-09 · `M` [Which Rules Govern Which Actions: Specification Modeling of Agent Skills](https://arxiv.org/abs/2612.14628) · arXiv
- 2026-12 · `M` [Don't prompt, graph it: Reliable SOP compliance via workflow graphs](https://www.amazon.science/publications/dont-prompt-graph-it-reliable-sop-compliance-via-workflow-graphs) · NeurIPS AABA4ET Workshop 2026
- 2026-11-26 · `M` [Why Policy Prompts Are Not Enough: Learning Decision Playbooks for Fair and Auditable LLM Governance](https://arxiv.org/abs/2611.36355) · arXiv
- 2026-11-16 · `D` [Right Reason, Wrong Advice: Evaluating Recourse in LLM Explanations of Denied Requests](https://arxiv.org/abs/2611.21545) · arXiv
- 2026-11-02 · `B+D` [Do Agents Still Follow the Rules? Benchmarking Rule Compliance under Agent Context Compaction](https://arxiv.org/abs/2611.03223) · arXiv [[GitHub]](https://github.com/VUAISec/ARCBench)
- 2026-10-31 · `M` [Constraint Dependency Graph Retrieval for Compliance Detection on Long SKILL Documents](https://arxiv.org/abs/2611.01042) · arXiv
- 2026-10-28 · `B+M` [Deogen: Automatic Benchmark Generation for Reasoning over Policies](https://arxiv.org/abs/2610.38687) · arXiv
- 2026-10-25 · `B+D` [R2A-Sales: A Policy-Atom-Matched Benchmark for Rule-to-Action Gaps in Goal-Directed Sales Agents](https://arxiv.org/abs/2610.34185) · arXiv [[GitHub]](https://github.com/qinyh10300/R2A-Sales-Benchmark)
- 2026-10-23 · `B` [CRM-Agent-Bench: Benchmarking Tool-Using Agents in Stateful Enterprise Environments](https://arxiv.org/abs/2610.32004) · arXiv [[GitHub]](https://github.com/salesforce-misc/crm-agent-bench)
- 2026-10-20 · `M` [AgenTest: Mining Business Rules to Test LLM Agents for Business Logic Bugs](https://arxiv.org/abs/2610.28116) · arXiv
- 2026-10-19 · `B` [CXBench: A Benchmark for Process-Compliant LLM Agents in Regulated Customer-Experience Workflows](https://arxiv.org/abs/2610.25954) · arXiv
- 2026-10-15 · `M` [PROBE: Learning to Audit Policy Compliance in Tool-Using LLM Agents](https://arxiv.org/abs/2610.22124) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148145) [[Code]](https://github.com/Mishrakshitij/PROBE)
- 2026-10-14 · `M` [Policy-Verified Self-Training: Learning Agent Compliance from Verifiable Policy Rewards](https://arxiv.org/abs/2610.19372) · arXiv
- 2026-10-09 · `B` [Evaluating LLMs as Agentic Workflow Executors in Real-World Customer Support Skills](https://arxiv.org/abs/2610.14346) · arXiv
- 2026-10-08 · `M` [NOMOS: Compiling Written Policies into Statically Verified Tool-Call Gates for LLM Agents](https://arxiv.org/abs/2610.11030) · arXiv
- 2026-10-08 · `D` [Verdict Without the Rule: Diagnosing and Auditing Regulatory Rule Sensitivity in LLM Compliance Systems](https://arxiv.org/abs/2610.12313) · [NLLP 2026](https://aclanthology.org/2026.nllp-1.12/)
- 2026-10-06 · `M` [AdaGuard: Enhancing Safety and Policy Compliance with Reasoning-Enabled LLM-As-A-Judge Guardrails](https://arxiv.org/abs/2610.08923) · arXiv
- 2026-09-27 · `M` [SemTree: Judge-Aware Semantic Decision Trees for Inspectable and Repairable Rule Decisions](https://arxiv.org/abs/2610.13999) · arXiv
- 2026-09-22 · `B` [EADC: Evaluation of Advanced and Deep-level Compliance in Large Language Models](https://arxiv.org/abs/2609.26175) · arXiv
- 2026-09-22 · `M` [Policy-as-Skill: Governed LLM Decision Support with Evidence, Deterministic Control, and Audit](https://arxiv.org/abs/2609.27087) · arXiv [[Code]](https://github.com/vtavakkoli/policy-as-skill)
- 2026-09-16 · `M` [Code-as-Auditor: Executable Compliance Reasoning via Regulation-to-Code](https://arxiv.org/abs/2609.19199) · [CIKM 2026](https://doi.org/10.1145/3799682.3840569)
- 2026-09-16 · `B` [PACT: Can Enterprise AI Assistants Be Trusted Under Pressure?](https://arxiv.org/abs/2609.18605) · arXiv [[Repo]](https://github.com/trace-ai-labs/pact) [[Data]](https://huggingface.co/datasets/trace-ai-labs/pact)
- 2026-09-13 · `D` [Policy Loopholes in Agent Evaluation: When Policy Ambiguity Masquerades as Agent Error](https://arxiv.org/abs/2609.14400) · [REALM 2026](https://aclanthology.org/2026.realm-1.98/)
- 2026-08-20 · `M` [PolicyGuide: From Guarding One Action to Guiding the Whole Workflow for Policy-Compliant LLM Agents](https://arxiv.org/abs/2608.19861) · arXiv
- 2026-08-10 · `M` [PolicyKG: An Agentic LLM Pipeline for Translating Institutional Policies into SHACL Knowledge Graphs](https://arxiv.org/abs/2608.09028) · arXiv
- 2026-08-09 · `M` [Domain Agnostic Text Redaction from Natural Language Rules using Instruction Tuning](https://arxiv.org/abs/2608.14693) · arXiv
- 2026-07-28 · `B` [HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following](https://arxiv.org/abs/2607.25398) · arXiv [[GitHub]](https://github.com/surge-ai/handbook)
- 2026-07-08 · `M` [Reason Less, Verify More: Deterministic Gates Recover a Silent Policy-Violation Failure Mode in Tool-Using LLM Agents](https://arxiv.org/abs/2607.07405) · arXiv
- 2026-07-01 · `B+M` [AgentLTL: A Trace-Verification Framework for Measuring, Enforcing, and Training Procedural Compliance in Tool-Using LLM Agents](https://arxiv.org/abs/2607.02599) · arXiv [[Code]](https://github.com/AgentLTL/AgentLTL)
- 2026-06-28 · `M` [PolicyGuard: A Dialogue-Grounded Sub-Agent Verifier for Policy Adherence in LLM Agents](https://arxiv.org/abs/2606.29225) · arXiv
- 2026-06-25 · `M` [Autoformalization of Agent Instructions into Policy-as-Code](https://arxiv.org/abs/2606.26649) · arXiv
- 2026-06-17 · `M` [Deontic Policies for Runtime Governance of Agentic AI Systems](https://arxiv.org/abs/2606.19464) · [IEEE ICWS 2026](https://ieeexplore.ieee.org/abstract/document/11670182)
- 2026-06-03 · `M+D` [Beyond Single-Policy: Evaluating Composed Organization-Specific Policy Alignment in LLM Chatbots](https://arxiv.org/abs/2606.04394) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.254/)
- 2026-05-28 · `B+M` [Citation-Closure Retrieval and Per-Rule Attribution for Real-World Regulatory Compliance Question Answering](https://arxiv.org/abs/2605.29742) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.776/) [[Code]](https://github.com/yeongjoonJu/RefWalk)
- 2026-05-17 · `M` [LPG: Balancing Efficiency and Policy Reasoning in Latent Policy Guardrails](https://arxiv.org/abs/2605.17329) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154458) [[Code]](https://github.com/SaFo-Lab/Latent_Policy_Guard)
- 2026-05-16 · `B` [PluRule: A Benchmark for Moderating Pluralistic Communities on Social Media](https://arxiv.org/abs/2605.17187) · [ACL 2026](https://aclanthology.org/2026.acl-long.1590/) [[GitHub]](https://github.com/Zoher15/PluRule)
- 2026-05-08 · `B` [DRIP-R: A Benchmark for Decision-Making and Reasoning Under Real-World Policy Ambiguity in the Retail Domain](https://arxiv.org/abs/2605.07699) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.522/)
- 2026-04-30 · `M` [Knowledge Graph Representations for LLM-Based Policy Compliance Reasoning](https://arxiv.org/abs/2604.27713) · arXiv
- 2026-04-22 · `M+D` [Escaping the Agreement Trap: Defensibility Signals for Evaluating Rule-Governed AI](https://arxiv.org/abs/2604.20972) · arXiv
- 2026-04-16 · `B+M` [PolicyBank: Evolving Policy Understanding for LLM Agents](https://arxiv.org/abs/2604.15505) · arXiv
- 2026-04-14 · `B+M` [CompliBench: Benchmarking LLM Judges for Compliance Violation Detection in Dialogue Systems](https://arxiv.org/abs/2604.12312) · arXiv [[Code]](https://github.com/UCSB-NLP-Chang/CompliBench)
- 2026-04-14 · `B+M` [PolicyLLM: Towards Excellent Comprehension of Public Policy for Large Language Models](https://arxiv.org/abs/2604.12995) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.107/) [[Code]](https://github.com/wad3birch/PolicyLLM)
- 2026-04-10 · `B` [SAGE: A Service Agent Graph-guided Evaluation Benchmark](https://arxiv.org/abs/2604.09285) · arXiv
- 2026-03-31 · `M+D` [Near-Miss: Latent Policy Failure Detection in Agentic Workflows](https://arxiv.org/abs/2603.29665) · [GEM 2026](https://aclanthology.org/2026.gem-main.30/) [[Code]](https://github.com/AgentToolkit/toolguard-violation-analysis)
- 2026-03-20 · `M` [Solver-Aided Verification of Policy Compliance in Tool-Augmented LLM Agents](https://arxiv.org/abs/2603.20449) · arXiv
- 2026-03-18 · `M` [RPMS: Enhancing LLM-Based Embodied Planning through Rule-Augmented Memory Synergy](https://arxiv.org/abs/2603.17831) · arXiv
- 2026-03-14 · `B` [OmniCompliance-100K: A Multi-Domain, Rule-Grounded, Real-World Safety Compliance Dataset](https://arxiv.org/abs/2603.13933) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.115/) [[GitHub]](https://github.com/HKUST-KnowComp/OmniCompliance-100K)
- 2026-03-03 · `M+D` [Beyond Task Completion: Revealing Corrupt Success in LLM Agents through Procedure-Aware Evaluation](https://arxiv.org/abs/2603.03116) · arXiv
- 2026-03-02 · `B` [GMP: A Benchmark for Content Moderation under Co-occurring Violations and Dynamic Rules](https://arxiv.org/abs/2603.01724) · arXiv [[Repo]](https://github.com/howarddong711/GMP-Benchmark) [[Data]](https://huggingface.co/datasets/HowardDong/GMP-Benchmark)
- 2026-02-18 · `M` [Formal Policy Enforcement for Agentic Systems](https://arxiv.org/abs/2602.16708) · arXiv [[Repo]](https://github.com/sasy-labs/sasy) [[Repo]](https://github.com/sasy-labs/forge)
- 2026-01-16 · `M` [POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation](https://arxiv.org/abs/2601.11816) · arXiv
- 2026-01-13 · `B+M` [Evaluating Implicit Regulatory Compliance in LLM Tool Invocation via Logic-Guided Synthesis](https://arxiv.org/abs/2601.08196) · arXiv
- 2026-01-07 · `M` [STAR-S: Improving Safety Alignment through Self-Taught Reasoning on Safety Rules](https://arxiv.org/abs/2601.03537) · arXiv [[Code]](https://github.com/pikepokenew/STAR_S)
- 2026-01-05 · `B` [COMPASS: A Framework for Evaluating Organization-Specific Policy Alignment in LLMs](https://arxiv.org/abs/2601.01836) · [ACL 2026](https://aclanthology.org/2026.acl-long.2139/)
- 2026-01-02 · `B+M` [Beyond IVR: Benchmarking Customer Support LLM Agents for Business-Adherence](https://arxiv.org/abs/2601.00596) · [EACL Industry 2026](https://aclanthology.org/2026.eacl-industry.15/)
- 2025-12-04 · `M` [Executable Governance for AI: Translating Policies into Rules Using LLMs](https://arxiv.org/abs/2512.04408) · arXiv [[Code]](https://github.com/gautamvarmadatla/Policy-Tests-P2T-for-operationalizing-AI-governance)
- 2025-12-04 · `M` [Personalizing Agent Privacy Decisions via Logical Entailment](https://arxiv.org/abs/2512.05065) · arXiv
- 2025-11-07 · `B` [Pluralistic Behavior Suite: Stress-Testing Multi-Turn Adherence to Custom Behavioral Policies](https://arxiv.org/abs/2511.05018) · arXiv
- 2025-10-30 · `M` [GraphCompliance: Structure-Aware Regulatory Compliance through Policy-Context Graph Alignment](https://arxiv.org/abs/2510.26309) · arXiv [[Code]](https://github.com/CHUNG-JiSeong/GraphCompliance)
- 2025-10-27 · `M` [Policy-Aware Generative AI for Safe, Auditable Data Access Governance](https://arxiv.org/abs/2510.23474) · arXiv
- 2025-10-13 · `B+M` [Analyzing and Internalizing Complex Policy Documents for LLM Agents](https://arxiv.org/abs/2510.11588) · [ACL 2026](https://aclanthology.org/2026.acl-long.767/)
- 2025-10-10 · `B` [SOP-Maze: Evaluating Large Language Models on Complicated Business Standard Operating Procedures](https://arxiv.org/abs/2510.08942) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.715/) [[GitHub]](https://github.com/meituan-longcat/SOP-Maze)
- 2025-09-27 · `M` [Scaling Policy Compliance Assessment in Language Models with Policy Reasoning Traces](https://arxiv.org/abs/2509.23291) · arXiv
- 2025-09-26 · `B+M` [Safety Compliance: Rethinking LLM Safety Reasoning through the Lens of Compliance](https://arxiv.org/abs/2509.22250) · arXiv
- 2025-08-02 · `B` [Bridging LLMs and Symbolic Reasoning in Educational QA Systems: Insights from the XAI Challenge at IJCNN 2025](https://arxiv.org/abs/2508.01263) · arXiv [[Project]](https://sites.google.com/view/trns-ai/challenge/)
- 2025-07-22 · `M` [Towards Enforcing Company Policy Adherence in Agentic Workflows](https://arxiv.org/abs/2507.16459) · [EMNLP Industry 2025](https://aclanthology.org/2025.emnlp-industry.41/) [[Code]](https://github.com/IBM-Labs/tool_guard)
- 2025-06-09 · `B` [SOP-Bench: Complex Industrial SOPs for Evaluating LLM Agents](https://arxiv.org/abs/2506.08119) · arXiv [[GitHub]](https://github.com/amazon-science/sop-bench)
- 2025-06-09 · `B` [τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://arxiv.org/abs/2506.07982) · [ICML 2026](https://proceedings.mlr.press/v306/barres26a.html) [[GitHub]](https://github.com/sierra-research/tau2-bench)
- 2025-03-26 · `B+M` [ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning](https://arxiv.org/abs/2503.22738) · [ICML 2025](https://proceedings.mlr.press/v267/chen25ae.html)
- 2025-03-11 · `B` [SOPBench: Evaluating Language Agents at Following Standard Operating Procedures and Constraints](https://arxiv.org/abs/2503.08669) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.936/) [[GitHub]](https://github.com/Leezekun/SOPBench)
- 2025-01-20 · `M` [Few-shot Policy (de)composition in Conversational Question Answering](https://arxiv.org/abs/2501.11335) · arXiv
- 2024-12-24 · `M` [ICM-Assistant: Instruction-tuning Multimodal Large Language Models for Rule-based Explainable Image Content Moderation](https://arxiv.org/abs/2412.18216) · [AAAI 2025](https://doi.org/10.1609/aaai.v39i8.32908) [[Code]](https://github.com/zhaoyuzhi/ICM-Assistant)
- 2024-12 · `M` [A Novel Multi-Step Prompt Approach for LLM-based Q&As on Banking Supervisory Regulation](https://aclanthology.org/2024.clicit-1.59/) · CLiC-it 2024
- 2024-09-13 · `M+D` [Safeguarding Decentralized Social Media: LLM Agents for Automating Community Rule Compliance](https://arxiv.org/abs/2409.08963) · arXiv
- 2024-09-10 · `M` [RNR: Teaching Large Language Models to Follow Roles and Rules](https://arxiv.org/abs/2409.13733) · arXiv
- 2024-08-10 · `M` [Chain of Condition: Construct, Verify and Solve Conditions for Conditional Question Answering](https://arxiv.org/abs/2408.05442) · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.968/) [[Code]](https://github.com/Infinite-set/Chain-of-Condition)

<a id="topic-law"></a>

### 5. Statutory Reasoning

[法律条款与法定推理 · 38 篇中文导读](docs/law.md) · [↑ Contents](#table-of-contents)

- 2026-12-23 · `B` [CRRBench: Benchmarking LLMs on Rule-Conditioned Contract Risk Review](https://arxiv.org/abs/2612.38322) · arXiv [[GitHub]](https://github.com/TimeOverflow/CRRBench)
- 2026-12-23 · `B+M` [Towards Optimal Rule-Compliant Legal Decisions: Pairing Large Language Models with Numerical Solvers](https://arxiv.org/abs/2612.38286) · arXiv
- 2026-11-27 · `B` [Can an LLM Reason Like a Lawyer? Benchmarking the ability of LLMs to map the facts of a case to the elements of the applicable legal rule](https://arxiv.org/abs/2611.37706) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139058) [[Repo]](https://github.com/archon159/LegalReasoningBench) [[Data]](https://huggingface.co/datasets/archon159/LegalReasoningBench)
- 2026-11-18 · `B+D` [Grading Executable Legal Rules Against Independent Records: Transitional Provisions and Korean SME Status](https://arxiv.org/abs/2611.24055) · arXiv [[GitHub]](https://github.com/nepersoned/lextemporis)
- 2026-11-14 · `B` [SG-LegalClarify: A Large-Scale Benchmark for Legal Reasoning and Ambiguity Recognition in Singapore Law](https://arxiv.org/abs/2611.19643) · arXiv
- 2026-10-01 · `M` [ARCCS: An Automated Regulatory Compliance Checking System](https://arxiv.org/abs/2610.01345) · [EMNLP Demos 2026](https://aclanthology.org/2026.emnlp-demos.10/) [[Code]](https://github.com/geofila/ARCCS)
- 2026-10 · `M` [PercepLog-0: LLM-Augmented Backward Chaining for Legal Reasoning](https://aclanthology.org/2026.findings-emnlp.2099/) · EMNLP Findings 2026 [[Code]](https://github.com/HLR/PercepLog)
- 2026-09-20 · `B+M` [GRACE: Grounded Adversarial Reasoning over Canadian Law](https://arxiv.org/abs/2609.23726) · [NLLP 2026](https://aclanthology.org/2026.nllp-1.3/)
- 2026-08-30 · `M` [JPO: Juris Policy Optimization for Structured Legal Reasoning in Criminal Judgment Prediction](https://arxiv.org/abs/2608.29616) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1071/)
- 2026-08-10 · `B` [LexKairos: Benchmarking Legal Temporal Capabilities in LLMs](https://arxiv.org/abs/2608.09106) · arXiv
- 2026-06-30 · `M` [PolicyGuard: From Organizational Policies to Neuro-Symbolic Compliance Review Engines](https://arxiv.org/abs/2606.32004) · arXiv
- 2026-06-15 · `D` [Know Your Limits : On the Faithfulness of LLMs as Solvers and Autoformalizers in Legal Reasoning](https://arxiv.org/abs/2606.16118) · arXiv
- 2026-06-08 · `B+M+D` [From Statute to Control Flow: Span-Grounded Deontic Trees for Defeasible Scope Parsing](https://arxiv.org/abs/2606.08932) · arXiv [[Code]](https://github.com/AlexJJJChen/NormBench)
- 2026-06 · `M` [HUKB@COLIEE 2026: A Reasoning-Guided Framework for Statute Retrieval and Legal Entailment](https://coliee.org/documents/papers/2026/COLIEE-2026-paper-03.pdf) · COLIEE 2026 [[Code]](https://github.com/kawauso24/coliee2026)
- 2026-05-26 · `B+M` [Which Changes Matter? Towards Trustworthy Legal AI via Relevance-Sensitive Evaluation and Solver-Grounded Reasoning](https://arxiv.org/abs/2605.26530) · arXiv
- 2026-05-15 · `B+D` [Reasoners or Translators? Contamination-aware Evaluation and Neuro-Symbolic Robustness in Tax Law](https://arxiv.org/abs/2605.16052) · arXiv [[GitHub]](https://github.com/HLR/Legal-Reasoning)
- 2026-04-27 · `M` [Faithful Autoformalization via Roundtrip Verification and Repair](https://arxiv.org/abs/2604.25031) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.469/) [[Code]](https://github.com/daneshvar-amrollahi/roundtrip-autoformalization)
- 2026-04-02 · `M` [De Jure: Iterative LLM Self-Refinement for Structured Extraction of Regulatory Rules](https://arxiv.org/abs/2604.02276) · arXiv
- 2026-03-27 · `B` [CALRK-Bench: Evaluating Context-Aware Legal Reasoning in Korean Law](https://arxiv.org/abs/2603.26332) · arXiv [[GitHub]](https://github.com/jhCOR/CALRKBench)
- 2026-03-13 · `M` [VERDICT: Verifiable Evolving Reasoning with Directive-Informed Collegial Teams for Legal Judgment Prediction](https://arxiv.org/abs/2603.19306) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.277/) [[Code]](https://github.com/luckyhui235/VERDICT)
- 2026-01-19 · `B+M` [OpenExempt: A Diagnostic Benchmark for Legal Reasoning and a Framework for Creating Custom Benchmarks on Demand](https://arxiv.org/abs/2601.13183) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1328/)
- 2025-12 · `M` [Structured Four-Stage Legal Translation: From Natural-Language Traffic Rules to PROLOG](https://arxiv.org/abs/2609.20334) · [NLL2FR 2025](https://jurisinformaticscenter.github.io/NLL2FR2025/NLL2FR2025proceedings.pdf#page=75) [[Code]](https://github.com/mtproleg/NLL2FR2025)
- 2025-11-15 · `M` [LLM-Assisted Formalization Enables Deterministic Detection of Statutory Inconsistency in the Internal Revenue Code](https://arxiv.org/abs/2511.11954) · arXiv [[Code]](https://github.com/borchuluun/section121-inconsistency-detection)
- 2025-11-11 · `B+D` [Benchmarking Multi-Step Legal Reasoning and Analyzing Chain-of-Thought Effects in Large Language Models](https://arxiv.org/abs/2511.07979) · arXiv [[GitHub]](https://github.com/yuwenhan07/MSLR-Bench)
- 2025-11-11 · `M` [Judging by the Rules: Compliance-Aligned Framework for Modern Slavery Statement Monitoring](https://arxiv.org/abs/2511.07803) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i46.41298) [[Code]](https://github.com/mila-studios/aims-alignment)
- 2025-11 · `B+M` [CLEAR: A Framework Enabling Large Language Models to Discern Confusing Legal Paragraphs](https://aclanthology.org/2025.findings-emnlp.475/) · EMNLP Findings 2025
- 2025-10-20 · `B+M` [LexChain: Modeling Legal Reasoning Chains for Chinese Tort Case Analysis](https://arxiv.org/abs/2510.17602) · arXiv [[Code]](https://github.com/thunlp/LexChain)
- 2025-10-09 · `D` [Evaluating LLM-Generated Legal Explanations for Regulatory Compliance in Social Media Influencer Marketing](https://arxiv.org/abs/2510.08111) · [NLLP 2025](https://aclanthology.org/2025.nllp-1.12/) [[GitHub]](https://github.com/HaoyangGui/Evaluating-LLM-Generated-Legal-Explanations)
- 2025-08-31 · `M` [On Verifiable Legal Reasoning: A Multi-Agent Framework with Formalized Knowledge Representations](https://arxiv.org/abs/2509.00710) · [CIKM 2025](https://doi.org/10.1145/3746252.3761057) [[Code]](https://github.com/albsadowski/solar)
- 2025-08-28 · `M` [Language Models and Logic Programs for Trustworthy Tax Reasoning](https://arxiv.org/abs/2508.21051) · [AAAI 2026](https://doi.org/10.1609/aaai.v40i45.41212) [[Code]](https://github.com/wjurayj/legal_logic_programs)
- 2025-07-11 · `D` [Using Large Language Models for Legal Decision-Making in Austrian Value-Added Tax Law: A Comparative Study](https://arxiv.org/abs/2507.08468) · [Journal of Business Analytics 2026](https://www.tandfonline.com/doi/full/10.1080/2573234X.2026.2720626)
- 2025-06-19 · `M` [Explainable Rule Application via Structured Prompting: A Neural-Symbolic Approach](https://arxiv.org/abs/2506.16335) · [KES 2025](https://www.sciencedirect.com/science/article/pii/S1877050925030108) [[Code]](https://github.com/albsadowski/structured-decomposition)
- 2025-06-10 · `M` [Toward Robust Legal Text Formalization into Defeasible Deontic Logic using LLMs](https://arxiv.org/abs/2506.08899) · arXiv
- 2025-05-27 · `M` [RLJP: Legal Judgment Prediction via First-Order Logic Rule-enhanced with Large Language Models](https://arxiv.org/abs/2505.21281) · arXiv
- 2025-02-24 · `M` [Towards Robust Legal Reasoning: Harnessing Logical LLMs in Law](https://arxiv.org/abs/2502.17638) · arXiv
- 2025-02-15 · `B` [NitiBench: A Comprehensive Study of LLM Framework Capabilities for Thai Legal Question Answering](https://arxiv.org/abs/2502.10868) · arXiv [[Repo]](https://github.com/vistec-ai/nitibench) [[Data]](https://huggingface.co/datasets/VISAI-AI/nitibench)
- 2024-11 · `B+M` [Attributed Question Answering for Preconditions in the Dutch Law](https://aclanthology.org/2024.nllp-1.12/) · NLLP 2024
- 2024-10-03 · `B+M` [Can Large Language Models Grasp Legal Theories? Enhance Legal Reasoning with Insights from Multi-Agent Collaboration](https://arxiv.org/abs/2410.02507) · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.445/) [[Code]](https://github.com/yuanwk99/MALR)

<a id="topic-domain"></a>

### 6. Domain Rules

[金融、医疗等行业规则 · 41 篇中文导读](docs/domain.md) · [↑ Contents](#table-of-contents)

- 2026-12-14 · `M` [Reconstructing Corporate Climate Disclosure Scores from Public Rules and Coarse Labels](https://arxiv.org/abs/2612.22546) · arXiv
- 2026-12-09 · `M` [ChEBI2Logic: Natural Language to Logic Translation for Chemical Classification](https://arxiv.org/abs/2612.15625) · arXiv
- 2026-12-07 · `B` [Mortgage-Bench: A Benchmark for End-to-End Mortgage Loan Processing Agents](https://arxiv.org/abs/2612.11965) · arXiv
- 2026-12-04 · `M` [RuleCast: Translating Language-Model Judgments of Real-World Rules into Time Series Foundation Models](https://arxiv.org/abs/2612.07602) · arXiv
- 2026-11-24 · `M` [Refining and Aligning Clinical Reasoning with Health Guidelines via Formal Constraints](https://arxiv.org/abs/2611.32247) · arXiv
- 2026-11-04 · `D` [The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules, Unevenly Across Models](https://arxiv.org/abs/2611.06116) · arXiv [[GitHub]](https://github.com/mhuyut/harness-is-the-model)
- 2026-10-28 · `M` [Latent Decision Flow Rewards for Clinical Guideline Reasoning](https://arxiv.org/abs/2610.38709) · arXiv [[Code]](https://github.com/mims-harvard/GUIDER)
- 2026-10-22 · `M+D` [From Clinical Judgment to Checkable Rules: Clinician-Led Guardrails for Mental-Health Chatbots](https://arxiv.org/abs/2610.30690) · arXiv
- 2026-10-11 · `M` [More Reasoning Is Not Always Better: Executing Clinical Guidelines with LLMs and Rules](https://arxiv.org/abs/2610.15912) · arXiv
- 2026-10-07 · `B+D` [InsClaimBench: Benchmarking Insurance Claim Adjudication Across the Decision Chain](https://arxiv.org/abs/2610.09671) · arXiv
- 2026-10-05 · `M` [Cascade-Balanced Optimization: Learning to Interact with Rules for E-commerce Relevance Modeling](https://arxiv.org/abs/2612.22992) · arXiv
- 2026-10 · `B+D` [Selective Compliance in Financial Rule Reasoning: A Solver-Verified Chinese Benchmark and Empirical Analysis](https://aclanthology.org/2026.finnlp-1.44/) · FinNLP 2026
- 2026-10 · `B` [T2ER: A Chinese Benchmark for Text-to-Executable-Rule Generation in Medical Insurance](https://aclanthology.org/2026.emnlp-main.2165/) · EMNLP 2026 [[GitHub]](https://github.com/YHJ1223/T2ER)
- 2026-09-21 · `M` [Spectra: A Rules-Driven LLM Pipeline for Automated KYC Document Processing](https://arxiv.org/abs/2609.25474) · arXiv
- 2026-09-03 · `M` [Accountable AI with Grounded, Faithful, Consistent, Actionable Rationales: A Case Study in Clinical Trial Matching with VERDICT](https://arxiv.org/abs/2609.03366) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2598/) [[Code]](https://github.com/stanford-oval/clinical-trial-matching)
- 2026-08-27 · `B` [Benchmarking Clinical Decision Pathway Adherence in Large Language Models](https://arxiv.org/abs/2608.26592) · arXiv
- 2026-08-06 · `B+M` [Benchmarking and Enhancing LLMs for Rule-Intensive Review of National Standard Documents](https://arxiv.org/abs/2608.06312) · arXiv
- 2026-07-27 · `M` [Reasoning to Regulate: Chain-of-Thought for Traffic Rule Understanding](https://arxiv.org/abs/2607.24199) · arXiv
- 2026-07-25 · `B+M+D` [Confidently Wrong: Exception Chain Collapse in Frontier LLM Rule Evaluation](https://arxiv.org/abs/2607.23386) · arXiv [[Code]](https://github.com/Aethis-ai/confidently-wrong-benchmark)
- 2026-06-22 · `M` [Natural-Language Policies to Executable Decisions: An Interpretable Large Language Model Framework](https://arxiv.org/abs/2608.26124) · [ACL Industry 2026](https://aclanthology.org/2026.acl-industry.114/)
- 2026-06-10 · `M` [Automating Geometry-Intensive Compliance Checking in BIM: Graph-Based Semantic Reasoning Framework](https://arxiv.org/abs/2606.12065) · [Automation in Construction 2026](https://www.sciencedirect.com/science/article/pii/S0926580526002797)
- 2026-06-04 · `D` [When Better Codebooks Are Not Enough: Predictive Performance and Rule Adherence in LLM Political Event Coding](https://arxiv.org/abs/2606.06781) · arXiv
- 2026-06-02 · `B` [Can I Take Another Dose? DoseBench: Evaluating LLM Decision-Making in OTC Dosing QA](https://arxiv.org/abs/2606.04262) · arXiv [[GitHub]](https://github.com/yibo-hu-lab/DoseBench)
- 2026-06-02 · `M` [Learning Reusable Agent Subroutines from Experience](https://arxiv.org/abs/2606.02994) · arXiv
- 2026-05-26 · `M` [MedGuideX: Internalizing Decision Logic from Executable Guidelines into Large Language Models for Clinical Reasoning](https://arxiv.org/abs/2605.26567) · arXiv
- 2026-05-15 · `B` [CHI-Bench: Can AI Agents Automate End-to-End, Long-Horizon, Policy-Rich Healthcare Workflows?](https://arxiv.org/abs/2605.16679) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139361) [[Repo]](https://github.com/actava-ai/chi-bench) [[Data]](https://huggingface.co/datasets/actava/chi-bench)
- 2026-05-14 · `M` [A Deterministic Agentic Workflow for HS Tariff Classification: Multi-Dimensional Rule Reasoning with Interpretable Decisions](https://arxiv.org/abs/2605.14857) · arXiv
- 2026-03-11 · `B` [FinRule-Bench: A Benchmark for Joint Reasoning over Financial Tables and Principles](https://arxiv.org/abs/2603.11339) · arXiv
- 2026-03-02 · `B+M` [DriveCombo: Benchmarking Compositional Traffic Rule Reasoning in Autonomous Driving](https://arxiv.org/abs/2603.01637) · arXiv
- 2026-02-23 · `B+D` [Do Large Language Models Understand Data Visualization Rules?](https://arxiv.org/abs/2602.20137) · arXiv
- 2026-01-03 · `M` [From Policy to Logic for Efficient and Interpretable Coverage Assessment](https://arxiv.org/abs/2601.01266) · [AAAI Bridge AIMedHealth 2026](https://proceedings.mlr.press/v317/pokharel26a.html)
- 2025-12-24 · `M` [Logic Sketch Prompting (LSP): A Deterministic and Interpretable Prompting Method](https://arxiv.org/abs/2512.22258) · arXiv
- 2025-12-14 · `M` [A Rule-Aware Prompt Framework for Structured Numeric Reasoning in Cyber-Physical Systems](https://arxiv.org/abs/2512.12794) · arXiv
- 2025-12-03 · `M+D` [Guideline-Based Medical Reasoning in LLMs](https://arxiv.org/abs/2512.03838) · arXiv
- 2025-11-14 · `B` [UAVBench: An Open Benchmark Dataset for Autonomous and Agentic AI UAV Systems via LLM-Generated Flight Scenarios](https://arxiv.org/abs/2511.11252) · arXiv [[GitHub]](https://github.com/maferrag/UAVBench)
- 2025-10-22 · `B` [HSCodeComp: A Realistic and Expert-level Benchmark for Deep Search Agents in Hierarchical Rule Application](https://arxiv.org/abs/2510.19631) · [ACL 2026](https://aclanthology.org/2026.acl-long.937/) [[Data]](https://huggingface.co/datasets/AIDC-AI/HSCodeComp)
- 2025-07-07 · `M` [MARBLE: A Multi-Agent Rule-Based LLM Reasoning Engine for Accident Severity Prediction](https://arxiv.org/abs/2507.04893) · arXiv
- 2025-05-29 · `B` [LLM-based HSE Compliance Assessment: Benchmark, Performance, and Advancements](https://arxiv.org/abs/2505.22959) · arXiv
- 2025-05-24 · `B+M` [Business as Rulesual: A Benchmark and Framework for Business Rule Flow Modeling with LLMs](https://arxiv.org/abs/2505.18542) · [ACL 2026](https://aclanthology.org/2026.acl-long.1625/) [[Code]](https://github.com/oYoungCo/Business-as-Rulesual)
- 2025-05-16 · `B` [MedGUIDE: Benchmarking Clinical Decision-Making in Large Language Models](https://arxiv.org/abs/2505.11613) · arXiv [[Data]](https://huggingface.co/datasets/MedGUIDE/MedGUIDE-MCQA-8K)
- 2024-10-07 · `M` [Driving with Regulation: Trustworthy and Interpretable Decision-Making for Autonomous Driving with Retrieval-Augmented Reasoning](https://arxiv.org/abs/2410.04759) · arXiv [[Code]](https://github.com/Vickycth/driving-with-regulation)

<a id="topic-logic"></a>

### 7. Formal Logic

[形式逻辑与语义转换 · 81 篇中文导读](docs/logic.md) · [↑ Contents](#table-of-contents)

- 2026-12-11 · `D` [Evaluating LLM Translation into First-Order Logic: Surface Similarity and Prover Accuracy](https://arxiv.org/abs/2612.18742) · arXiv
- 2026-11-24 · `M` [FOL-Proof: Verifying LLM Text-to-Logic Translations via Deterministic Semantics](https://arxiv.org/abs/2611.33078) · arXiv
- 2026-10-23 · `M+D` [LGMT: A Tool for Testing the Logical Reasoning Reliability of LLMs](https://arxiv.org/abs/2610.32627) · arXiv [[Code]](https://github.com/MaxwelsDonc/lgmt-tool)
- 2026-10-18 · `M+D` [When Form Changes but Logic Doesn't: Building Logic-invariant LLMs through Logical Structure](https://arxiv.org/abs/2610.25402) · arXiv [[Code]](https://github.com/GraphmindDartmouth/LoGIST)
- 2026-10-16 · `B+D` [Competence-Based Evaluation of Logical Reasoning in Large Language Models](https://arxiv.org/abs/2610.22894) · arXiv
- 2026-10-09 · `M` [SAT-RL: Training Language Models for Logical Reasoning with Symbolic Solvers](https://arxiv.org/abs/2610.14402) · arXiv [[Code]](https://github.com/sunjia72/SAT-RL)
- 2026-10-08 · `S` [Natural Language to First-Order Logic LLM-based Autoformalization](https://arxiv.org/abs/2610.12030) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.568/)
- 2026-10 · `B` [Multi-MALLS: A Multilingual Benchmark for Natural Language to First-Order Logic Translation](https://aclanthology.org/2026.findings-emnlp.94/) · EMNLP Findings 2026
- 2026-09-27 · `D` [Quizzing the Translation: A Prover-Grounded Evaluation Metric for NL→FOL](https://arxiv.org/abs/2609.33612) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.310/) [[GitHub]](https://github.com/pu-suo/siv-metric)
- 2026-07-29 · `B` [Benchmarking LLM Competence on Logical Inference over Probability Operators](https://arxiv.org/abs/2607.27405) · arXiv
- 2026-07-25 · `M` [SymStep: Symbolic Step Verification for Logical Reasoning](https://arxiv.org/abs/2607.23055) · arXiv [[Code]](https://github.com/Zangir/SymStep)
- 2026-07-24 · `M` [Semiotic logical hexagon theory for LLM logical reasoning](https://arxiv.org/abs/2607.21933) · arXiv
- 2026-07-23 · `M` [Euclid-MCP: A Model Context Protocol Server for Deterministic Logical Reasoning via Prolog](https://arxiv.org/abs/2607.21412) · arXiv [[Code]](https://github.com/meob/Euclid-MCP)
- 2026-07 · `B+M` [Extending First-Order Logic for Factual Reasoning over Knowledge Graphs](https://aclanthology.org/2026.acl-long.1230/) · ACL 2026
- 2026-07 · `M` [Injecting Context via Situation Working Memory for Logical Reasoning with LLMs](https://aclanthology.org/2026.acl-long.1499/) · ACL 2026
- 2026-07 · `M` [MAC-Reasoner: A Multi-Agent Collaborative Framework for Enhancing Logical Reasoning in Large Language Models](https://aclanthology.org/2026.findings-acl.233/) · ACL Findings 2026
- 2026-07 · `M` [PrefRAG: Correcting Semantic Errors in Auto-Formalization for Logical Reasoning with Program Preference RAG](https://aclanthology.org/2026.findings-acl.795/) · ACL Findings 2026 [[Code]](https://github.com/sysulic/PrefRAG)
- 2026-06-19 · `D` [Coherence Under Commitment: Probing Generalization and Vacuous Memorization in LLM Logical Reasoning](https://arxiv.org/abs/2606.21083) · arXiv
- 2026-06-18 · `B` [QMFOL: Benchmarking Large Language Model Reasoning via Quantifiable Monadic First-Order Logic Test Case Generation](https://arxiv.org/abs/2606.20227) · arXiv
- 2026-06-16 · `B+D` [ChLogic: Evaluating Robustness of Logical Reasoning in Chinese Expressions](https://arxiv.org/abs/2606.17905) · arXiv
- 2026-06-15 · `D` [Quantifying Consistency in LLM Logical Reasoning via Structural Uncertainty](https://arxiv.org/abs/2606.17312) · arXiv
- 2026-06-01 · `B+D` [Fixing FOLIO and MALLS: Verified Annotations and an LLM-assisted Framework to Focus Human Relabeling](https://arxiv.org/abs/2606.02837) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.576/) [[Data]](https://huggingface.co/datasets/DSAVlab-UNIUD/FOLIO_validation-curated)
- 2026-05-25 · `M` [Symbolic-Neural Soft-Logic Reasoning: Towards Robust and Verifiable Thinking Chains via Cooperative Evolution](https://arxiv.org/abs/2605.25618) · arXiv
- 2026-04-26 · `M+D` [Knowledge Vector of Logical Reasoning in Large Language Models](https://arxiv.org/abs/2604.23877) · [ACL 2026](https://aclanthology.org/2026.acl-long.2021/) [[Code]](https://github.com/lei-nlp-lab/knowledge_vector_acl_2026)
- 2026-04-20 · `B+M` [From Natural Language to Executable Narsese: A Neuro-Symbolic Benchmark and Pipeline for Reasoning with NARS](https://arxiv.org/abs/2604.18873) · arXiv
- 2026-04-03 · `B+D` [DeltaLogic: Minimal Premise Edits Reveal Belief-Revision Failures in Logical Reasoning Models](https://arxiv.org/abs/2604.02733) · arXiv
- 2026-03-18 · `M` [Draft-and-Prune: Improving the Reliability of Auto-formalization for Logical Reasoning](https://arxiv.org/abs/2603.17233) · arXiv [[Code]](https://github.com/zyni2001/draft-and-prune)
- 2026-03-12 · `M` [Compositional Consistency-Guided Decoding for Three-Way Logical Question Answering](https://arxiv.org/abs/2604.06196) · [ICML Compositional Learning Workshop 2026](https://openreview.net/attachment?id=YGMXm4g0fI&name=pdf)
- 2026-02-06 · `B` [LogicSkills: A Structured Benchmark for Formal Reasoning in Large Language Models](https://arxiv.org/abs/2602.06533) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.98/) [[GitHub]](https://github.com/brianrabern/LogicSkills)
- 2026-01-29 · `M` [NL2LOGIC: AST-Guided Translation of Natural Language into First-Order Logic with Large Language Models](https://arxiv.org/abs/2602.13237) · [EACL Findings 2026](https://aclanthology.org/2026.findings-eacl.317/) [[Code]](https://github.com/peng-gao-lab/nl2logic)
- 2026-01-23 · `M` [Scaling the Scaling Logic: Agentic Meta-Synthesis of Logic Reasoning](https://arxiv.org/abs/2602.13218) · arXiv [[Code]](https://github.com/AdAstraAbyssoque/Scaling-the-Scaling-Logic)
- 2026-01-14 · `M` [Improving Symbolic Translation of Language Models for Logical Reasoning](https://arxiv.org/abs/2601.09446) · arXiv
- 2026-01-12 · `M` [IFDNS: An Iterative Feedback-Driven Neuro-Symbolic Method for Faithful Logical Reasoning](https://arxiv.org/abs/2601.07464) · arXiv
- 2026-01-07 · `B+D` [Towards a Mechanistic Understanding of Propositional Logical Reasoning in Large Language Models](https://arxiv.org/abs/2601.04260) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1260/)
- 2026-01-05 · `B` [ChaosBench-Logic: A Benchmark for Logical and Symbolic Reasoning on Chaotic Dynamical Systems](https://arxiv.org/abs/2601.01982) · arXiv [[GitHub]](https://github.com/11NOel11/ChaosBench-Logic)
- 2025-11-14 · `D` [Do LLMs Really Struggle at NL-FOL Translation? Revealing their Strengths via a Novel Benchmarking Strategy](https://arxiv.org/abs/2511.11816) · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40258/44219) [[GitHub]](https://github.com/dslab-uniud/NL-FOL-LT)
- 2025-11-11 · `D` [Can LLM Agents Really Debate? A Controlled Study of Multi-Agent Debate in Logical Reasoning](https://arxiv.org/abs/2511.07784) · arXiv
- 2025-11-05 · `M` [LFC-DA: Logical Formula-Controlled Data Augmentation for Enhanced Logical Reasoning](https://arxiv.org/abs/2511.03372) · arXiv
- 2025-11 · `M+D` [Into The Limits of Logic: Alignment Methods for Formal Logical Reasoning](https://aclanthology.org/2025.mathnlp-main.8/) · MathNLP 2025
- 2025-10-21 · `M` [ActivationReasoning: Logical Reasoning in Latent Activation Spaces](https://arxiv.org/abs/2510.18184) · [ICLR 2026](https://openreview.net/pdf?id=gGJh5AZTG7)
- 2025-10-12 · `M` [Adaptive Selection of Symbolic Languages for Improving LLM Logical Reasoning](https://arxiv.org/abs/2510.10703) · arXiv
- 2025-09-30 · `B+M` [MuSLR: Multimodal Symbolic Logical Reasoning](https://arxiv.org/abs/2509.25851) · [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/4a69d58b1a64fd931ef72cd93b71dcbe-Abstract-Conference.html) [[Project]](https://llm-symbol.github.io/MuSLR)
- 2025-09-29 · `B+M` [Semantic-Aware Logical Reasoning via a Semiotic Framework](https://arxiv.org/abs/2509.24765) · [ACL 2026](https://aclanthology.org/2026.acl-long.835/) [[Code]](https://github.com/AI4SS/Logic-Agent)
- 2025-09-26 · `M+D` [Advancing Natural Language Formalization to First Order Logic with Fine-tuned LLMs](https://arxiv.org/abs/2509.22338) · arXiv
- 2025-09-22 · `D` [Robustness of Neurosymbolic Reasoners on First-Order Logic Problems](https://arxiv.org/abs/2509.17377) · [ALTA 2025](https://aclanthology.org/2025.alta-main.1/)
- 2025-09-19 · `B` [DivLogicEval: A Framework for Benchmarking Logical Reasoning Evaluation in Large Language Models](https://arxiv.org/abs/2509.15587) · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.47/) [[Project]](https://ttchungc.github.io/projects/divlogiceval/)
- 2025-09 · `B` [A Benchmark for Evaluating Logical Reasoning in Georgian For Large Language Models](https://aclanthology.org/2025.lowresnlp-1.13/) · LoResLM 2025
- 2025-08-31 · `B+M` [SATQuest: A Verifier for Logical Reasoning Evaluation and Reinforcement Fine-Tuning of LLMs](https://arxiv.org/abs/2509.00930) · [ACL 2026](https://aclanthology.org/2026.acl-long.96/) [[Code]](https://github.com/sdpkjc/SATQuest)
- 2025-08 · `M+D` [In the Mood for Inference: Logic-Based Natural Language Inference with Large Language Models](https://aclanthology.org/2025.naloma-1.4/) · NALOMA 2025
- 2025-07 · `B` [Lexical Recall or Logical Reasoning: Probing the Limits of Reasoning Abilities in Large Language Models](https://aclanthology.org/2025.acl-long.664/) · ACL 2025
- 2025-07 · `M` [Logical DA: Enhancing Data Augmentation for Logical Reasoning via a Multi-Agent System](https://aclanthology.org/2025.findings-acl.356/) · ACL Findings 2025
- 2025-07 · `M` [LTRAG: Enhancing Autoformalization and Self-refinement for Logical Reasoning with Thought-Guided RAG](https://aclanthology.org/2025.findings-acl.126/) · ACL Findings 2025 [[Code]](https://github.com/sysulic/LTRAG)
- 2025-06-05 · `B+M` [Are LLMs Stable Formal Logic Translators in Logical Reasoning Across Linguistically Diversified Texts?](https://arxiv.org/abs/2506.04575) · [WWW 2026](https://doi.org/10.1145/3774904.3792161) [[Code]](https://github.com/wufeiwuwoshihua/LinguDiver)
- 2025-05-26 · `B+M` [Enigmata: Scaling Logical Reasoning in Large Language Models with Synthetic Verifiable Puzzles](https://arxiv.org/abs/2505.19914) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/058460c719f190500568b341bd06875f-Abstract-Conference.html) [[Project]](https://seed-enigmata.github.io)
- 2025-05-26 · `M` [SynLogic: Synthesizing Verifiable Reasoning Data at Scale for Learning Logical Reasoning and Beyond](https://arxiv.org/abs/2505.19641) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/926ec82c83afe07db613956ae48c6700-Abstract-Conference.html) [[Code]](https://github.com/MiniMax-AI/SynLogic)
- 2025-05-22 · `M+D` [Do Large Language Models Excel in Complex Logical Reasoning with Formal Language?](https://arxiv.org/abs/2505.16998) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.855/) [[Code]](https://github.com/jiangjin1999/FormalEval)
- 2025-05-21 · `M` [Learning to Reason via Mixture-of-Thought for Logical Reasoning](https://arxiv.org/abs/2505.15817) · arXiv [[Code]](https://github.com/zhengkid/Truth_Table_Logical_Reasoning)
- 2025-05-21 · `B` [TurnaboutLLM: A Deductive Reasoning Benchmark from Detective Games](https://arxiv.org/abs/2505.15712) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.101/) [[GitHub]](https://github.com/zharry29/turnabout_llm)
- 2025-04-09 · `B+M` [Socrates or Smartypants: Testing Logic Reasoning Capabilities of Large Language Models with Logic Programming-based Test Oracles](https://arxiv.org/abs/2504.12312) · arXiv [[Code]](https://github.com/ltroin/Smartybench)
- 2025-04 · `M` [Few-Shot Natural Language to First-Order Logic Translation via Code Generation](https://aclanthology.org/2025.naacl-long.547/) · NAACL 2025
- 2025-03-25 · `B` [Rosetta-PL: Propositional Logic as a Benchmark for Large Language Model Reasoning](https://arxiv.org/abs/2505.00001) · [NAACL SRW 2025](https://aclanthology.org/2025.naacl-srw.53/)
- 2025-02-24 · `B+D` [Entailment-Preserving First-order Logic Representations in Natural Language Entailment](https://arxiv.org/abs/2502.16757) · [ACL 2025](https://aclanthology.org/2025.acl-long.286/)
- 2025-02-24 · `D` [Intermediate Languages Matter: Formal Choice Drives Neurosymbolic LLM Reasoning](https://arxiv.org/abs/2502.17216) · arXiv
- 2025-02-24 · `B` [Logic Haystacks: Probing LLMs Long-Context Logical Reasoning (Without Easily Identifiable Unrelated Padding)](https://arxiv.org/abs/2502.17169) · [EACL 2026](https://aclanthology.org/2026.eacl-short.3/)
- 2025-02-21 · `S` [Empowering LLMs with Logical Reasoning: A Comprehensive Survey](https://arxiv.org/abs/2502.15652) · [IJCAI 2025](https://ijcai.org/proceedings/2025/1155)
- 2025-02-20 · `B` [On the logical skills of large language models: evaluations using arbitrarily complex first-order logic problems](https://arxiv.org/abs/2502.14180) · arXiv [[GitHub]](https://github.com/bkuckuck/logical-skills-of-llms)
- 2025-02-13 · `S` [Logical Reasoning in Large Language Models: A Survey](https://arxiv.org/abs/2502.09100) · arXiv
- 2025-02-04 · `B+D` [Investigating the Robustness of Deductive Reasoning with Large Language Models](https://arxiv.org/abs/2502.04352) · [ECAI 2025](https://doi.org/10.3233/FAIA251007)
- 2025-01-28 · `M` [Instantiation-based Formalization of Logical Reasoning Tasks using Language Models and Logical Solvers](https://arxiv.org/abs/2501.16961) · [IJCAI 2025](https://ijcai.org/proceedings/2025/516)
- 2025-01-24 · `B` [JustLogic: A Comprehensive Benchmark for Evaluating Deductive Reasoning in Large Language Models](https://arxiv.org/abs/2501.14851) · arXiv [[GitHub]](https://github.com/michaelchen-lab/JustLogic)
- 2025-01-24 · `M` [VERUS-LM: a Versatile Framework for Combining LLMs with Symbolic Reasoning](https://arxiv.org/abs/2501.14540) · [ICLP 2025](https://doi.org/10.4204/eptcs.439.5)
- 2024-12 · `D` [A Closer Look at Tool-based Logical Reasoning with LLMs: The Choice of Tool Matters](https://aclanthology.org/2024.alta-1.4/) · ALTA 2024
- 2024-11-26 · `M+D` [Meaningless is better: hashing bias-inducing words in LLM prompts improves performance in logical reasoning and statistical learning](https://arxiv.org/abs/2411.17304) · arXiv
- 2024-10-30 · `B+D` [On Memorization of Large Language Models in Logical Reasoning](https://arxiv.org/abs/2410.23123) · [IJCNLP-AACL 2025](https://aclanthology.org/2025.ijcnlp-long.148/) [[Project]](https://memkklogic.github.io)
- 2024-10-29 · `M` [Leveraging LLMs for Hypothetical Deduction in Logical Inference: A Neuro-Symbolic Approach](https://arxiv.org/abs/2410.21779) · arXiv [[Code]](https://github.com/wufeiwuwoshihua/nshy)
- 2024-10-10 · `M` [Divide and Translate: Compositional First-Order Logic Translation and Verification for Complex Logical Reasoning](https://arxiv.org/abs/2410.08047) · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3e592c571de69a43d7a870ea89c7e33a-Abstract-Conference.html)
- 2024-09-28 · `M` [HYBRIDMIND: Meta Selection of Natural Language and Symbolic Language for Enhanced LLM Reasoning](https://arxiv.org/abs/2409.19381) · arXiv
- 2024-09-26 · `M` [Logic-of-Thought: Injecting Logic into Contexts for Full Reasoning in Large Language Models](https://arxiv.org/abs/2409.17539) · [NAACL 2025](https://aclanthology.org/2025.naacl-long.510/) [[Code]](https://github.com/HEA1OR/lot)
- 2024-09-24 · `M+D` [Strategies for Improving NL-to-FOL Translation with LLMs: Data Generation, Incremental Fine-Tuning, and Verification](https://arxiv.org/abs/2409.16461) · arXiv [[Code]](https://github.com/RamyaKeerthy/Translation-NL2FOL)
- 2024-07-06 · `B` [LogicVista: Multimodal LLM Logical Reasoning Benchmark in Visual Contexts](https://arxiv.org/abs/2407.04973) · arXiv [[GitHub]](https://github.com/Yijia-Xiao/LogicVista)
- 2024-07 · `S` [大模型逻辑推理研究综述(Survey on Logical Reasoning of Large Pre-trained Language Models)](https://aclanthology.org/2024.ccl-2.3/) · CCL 2024

<a id="topic-proof"></a>

### 8. Proofs and Verification

[演绎证明与逐步验证 · 59 篇中文导读](docs/proof.md) · [↑ Contents](#table-of-contents)

- 2026-12-24 · `D` [Predicting Chain-of-Thought Correctness from Trajectory Geometry](https://arxiv.org/abs/2612.40886) · arXiv
- 2026-12-07 · `M` [Folio: Retractable Nogoods and Shared Lemmas for Multi-Branch LLM Reasoning](https://arxiv.org/abs/2612.10848) · arXiv
- 2026-12-07 · `M` [Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure](https://arxiv.org/abs/2612.10679) · arXiv [[Code]](https://github.com/NJUNLP/VERST)
- 2026-12-07 · `M` [Verifying and Repairing LLM Reasoning When Step Dependencies Are Uncertain](https://arxiv.org/abs/2612.10817) · arXiv
- 2026-11-24 · `M+D` [Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Data](https://arxiv.org/abs/2611.33303) · arXiv
- 2026-11-06 · `M` [Prove What You Can: Hybrid Neurosymbolic Reasoning for Logical Natural Language Inference](https://arxiv.org/abs/2611.10319) · arXiv
- 2026-10-22 · `M` [Spinning Straw into Gold: Small Amounts of Synthetic Derivations Improve Reasoning in Instruction-Tuned Models](https://arxiv.org/abs/2612.04365) · arXiv [[Repo]](https://github.com/Thiggel/Spinning-Straw-into-Gold) [[Model]](https://huggingface.co/collections/flaitenberger/spinning-straw-into-gold-6b05f61d73d00487840ef9a6)
- 2026-10-17 · `D` [Verifying Human-Written Reasoning References](https://arxiv.org/abs/2610.24690) · arXiv
- 2026-10-08 · `B` [Probing for Long-Horizon Deductive Reasoning Capabilities in Language Models with Prolog](https://arxiv.org/abs/2610.11592) · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1888/) [[GitHub]](https://github.com/halnegheimish/ProloNg)
- 2026-10 · `M` [ABED: Assumption-Based Bidirectional Entailment Diagnosis for Open-World Logical Reasoning](https://aclanthology.org/2026.emnlp-main.2193/) · EMNLP 2026
- 2026-10 · `M` [Correct Prediction, Wrong Steps? Consensus Reasoning Knowledge Graph for Robust Chain-of-Thought Synthesis](https://aclanthology.org/2026.emnlp-main.502/) · EMNLP 2026
- 2026-10 · `D` [Proof Identity and Divisible Correspondence in Multi-Derivation Reasoning Evaluation](https://aclanthology.org/2026.mathnlp-main.24/) · MathNLP 2026
- 2026-10 · `M` [SOLID: Infusing Symbolic Logic into LLMs via Dual-Verified Backward Reasoning](https://aclanthology.org/2026.emnlp-main.1528/) · EMNLP 2026 [[Code]](https://github.com/ejie22/SOLID)
- 2026-09-29 · `M` [Learning to Prove, Not Just to Answer: Reinforcement Learning from Formal Verification for Natural-Language Logical Reasoning](https://arxiv.org/abs/2609.37203) · arXiv
- 2026-09-28 · `M` [Rewarding Novel Deductions: Solver-guided Process Supervision for Logical Reasoning](https://arxiv.org/abs/2609.34660) · arXiv
- 2026-08-20 · `M` [From Reasoning Strings to Partial Orders: Verifier-Certified Rule Transport through Quotient Policy Optimization](https://arxiv.org/abs/2609.27833) · arXiv
- 2026-07-11 · `D` [Interventional Grounding Audits: Black-Box Premise-Dependency Tests for LLM Chain-of-Thought via Predicate Substitution](https://arxiv.org/abs/2607.13069) · arXiv [[GitHub]](https://github.com/hironao-nakamura/interventional-grounding-audits)
- 2026-07 · `M` [Leibniz: Theory-of-Mind Driven Neuro-Symbolic Logical Reasoning via Multi-Agent Collaboration](https://aclanthology.org/2026.acl-long.924/) · ACL 2026
- 2026-06-22 · `B` [HOLogicBench: Evaluating Higher-Order Logical Reasoning in LLMs](https://arxiv.org/abs/2606.23238) · arXiv [[GitHub]](https://github.com/wuyucheng2002/HOLMES)
- 2026-05-27 · `D` [Localizing Circuits for Deductive Reasoning Traces in Large Language Models](https://arxiv.org/abs/2605.27824) · arXiv [[GitHub]](https://github.com/phuongnm94/circuits_for_lr_traces)
- 2026-05-26 · `D` [Reasoning Depth and Environment Complexity: A Controlled Study of RLVR Data Allocation across Logical Reasoning Tasks](https://arxiv.org/abs/2605.26934) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2033/)
- 2026-05-23 · `M` [Learning to Reason Efficiently with A\* Post-Training](https://arxiv.org/abs/2605.24597) · arXiv
- 2026-05-05 · `D` [The Scaling Properties of Implicit Deductive Reasoning in Transformers](https://arxiv.org/abs/2605.04330) · arXiv [[GitHub]](https://github.com/envomp/Implicit-Deductive-Reasoning-in-Transformers)
- 2026-04-21 · `M` [Discovering a Shared Logical Subspace: Steering LLM Logical Reasoning via Alignment of Natural-Language and Symbolic Views](https://arxiv.org/abs/2604.19716) · [ACL 2026](https://aclanthology.org/2026.acl-long.1806/)
- 2026-04-21 · `D` [Do LLMs Game Formalization? Evaluating Faithfulness in Logical Reasoning](https://arxiv.org/abs/2604.19459) · arXiv [[GitHub]](https://github.com/koreankiwi99/formalization-gaming)
- 2026-04-07 · `M` [ProofSketcher: Hybrid LLM + Lightweight Proof Checker for Reliable Math/Logic Reasoning](https://arxiv.org/abs/2604.06401) · arXiv
- 2026-03-31 · `M` [Learning to Generate Formally Verifiable Step-by-Step Logic Reasoning via Structured Formal Intermediaries](https://arxiv.org/abs/2603.29500) · arXiv
- 2026-03-28 · `D` [Rethinking Easy-to-Hard: Limits of Curriculum Learning in Post-Training for Deductive Reasoning](https://arxiv.org/abs/2603.27226) · arXiv
- 2026-03 · `M` [From Sentences to Proof Trees: Leveraging Language Models for Structured Reasoning](https://aclanthology.org/2026.eacl-srw.71/) · EACL SRW 2026
- 2026-02-24 · `B` [LogicGraph: Benchmarking Multi-Path Logical Reasoning via Neuro-Symbolic Generation and Verification](https://arxiv.org/abs/2602.21044) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.693/)
- 2026-01-15 · `M` [Matrix as Plan: Structured Logical Reasoning with Feedback-Driven Replanning](https://arxiv.org/abs/2601.10101) · [WWW 2026](https://doi.org/10.1145/3774904.3792213)
- 2026-01-14 · `M` [Improving Chain-of-Thought for Logical Reasoning via Attention-Aware Intervention](https://arxiv.org/abs/2601.09805) · [EACL Findings 2026](https://aclanthology.org/2026.findings-eacl.152/) [[Code]](https://github.com/phuongnm94/aai_for_logical_reasoning)
- 2026-01-06 · `D` [Logical Phase Transitions: Understanding Collapse in LLM Logical Reasoning](https://arxiv.org/abs/2601.02902) · [ACL 2026](https://aclanthology.org/2026.acl-long.858/) [[GitHub]](https://github.com/AI4SS/Logical-Phase-Transitions)
- 2025-12-29 · `M+D` [Beyond Correctness: Exposing LLM-generated Logical Flaws in Reasoning via Multi-step Automated Theorem Proving](https://arxiv.org/abs/2512.23511) · arXiv [[Code]](https://github.com/zxyhp/MATP)
- 2025-12-03 · `M` [From Hypothesis to Premises: LLM-based Backward Logical Reasoning with Selective Symbolic Translation](https://arxiv.org/abs/2512.03360) · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40434/44395) [[Code]](https://github.com/wufeiwuwoshihua/HBLR)
- 2025-12 · `M` [Are LLMs Rigorous Logical Reasoners? Empowering Natural Language Proof Generation by Stepwise Decoding with Contrastive Learning](https://aclanthology.org/2025.ijcnlp-long.91/) · IJCNLP-AACL 2025
- 2025-11-12 · `B+D` [Toward Honest Language Models for Deductive Reasoning](https://arxiv.org/abs/2511.09222) · arXiv
- 2025-11-06 · `M` [VeriCoT: Neuro-symbolic Chain-of-Thought Validation via Logical Consistency Checks](https://arxiv.org/abs/2511.04662) · arXiv
- 2025-11 · `M` [Logic-Thinker: Teaching Large Language Models to Think more Logically.](https://aclanthology.org/2025.findings-emnlp.696/) · EMNLP Findings 2025
- 2025-11 · `B` [Stress-Testing the Reasoning Competence of Language Models With Formal Proofs](https://aclanthology.org/2025.findings-emnlp.661/) · EMNLP Findings 2025 [[GitHub]](https://github.com/System-2-Labs/ProofGrid)
- 2025-10-29 · `B+D` [Are Language Models Efficient Reasoners? A Perspective from Logic Programming](https://arxiv.org/abs/2510.25626) · [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/62d8cb520f9ba0674daf95491ea60f81-Abstract-Conference.html) [[GitHub]](https://github.com/rycolab/reasoning-efficiency)
- 2025-10-10 · `D` [Deductive Logic in Language Models: Horizontal vs Vertical Reasoning](https://arxiv.org/abs/2510.09340) · arXiv
- 2025-09-16 · `D` [Large Language Models Imitate Logical Reasoning, but at what Cost?](https://arxiv.org/abs/2509.12645) · [AJCAI 2025](https://doi.org/10.1007/978-981-95-4969-6_7)
- 2025-09-01 · `M+D` [Causal Consistency Regularization: Training Verifiably Sensitive Reasoning in Large Language Models](https://arxiv.org/abs/2509.01544) · arXiv
- 2025-08-27 · `M` [Logical Reasoning with Outcome Reward Models for Test-Time Scaling](https://arxiv.org/abs/2508.19903) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1326/) [[Code]](https://github.com/RamyaKeerthy/LogicORM)
- 2025-08-17 · `M` [Non-Interactive Symbolic-Aided Chain-of-Thought for Logical Reasoning](https://arxiv.org/abs/2508.12425) · [PACLIC 2025](https://aclanthology.org/2025.paclic-1.29/)
- 2025-07 · `B+M` [Verifying the Steps of Deductive Reasoning Chains](https://aclanthology.org/2025.findings-acl.25/) · ACL Findings 2025
- 2025-06-20 · `B+M` [Towards Advanced Mathematical Reasoning for LLMs via First-Order Logic Theorem Proving](https://arxiv.org/abs/2506.17104) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.628/)
- 2025-06-05 · `B+M+D` [Dissecting Logical Reasoning in LLMs: A Fine-Grained Evaluation and Supervision Study](https://arxiv.org/abs/2506.04810) · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.926/) [[Code]](https://github.com/YujunZhou/FineLogic)
- 2025-05-26 · `D` [Large Language Models' Reasoning Stalls: An Investigation into the Capabilities of Frontier Models](https://arxiv.org/abs/2505.19676) · arXiv
- 2025-05-20 · `B` [FOL-Traces: Verified First-Order Logic Reasoning Traces at Scale](https://arxiv.org/abs/2505.14932) · [EACL Findings 2026](https://aclanthology.org/2026.findings-eacl.115/) [[Data]](https://huggingface.co/datasets/fol-traces/fol-traces)
- 2025-04-18 · `M` [LogicTree: Structured Proof Exploration for Coherent and Rigorous Logical Reasoning with Large Language Models](https://arxiv.org/abs/2504.14089) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1054/) [[Code]](https://github.com/kang-ml/LogicTree)
- 2025-02-10 · `B+M` [Large Language Models Meet Symbolic Provers for Logical Reasoning Evaluation](https://arxiv.org/abs/2502.06563) · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/862819c227b16f9af64dd6ad6cfdf275-Abstract-Conference.html) [[Code]](https://github.com/opendatalab/ProverGen)
- 2024-12-22 · `M` [Aristotle: Mastering Logical Reasoning with A Logic-Complete Decompose-Search-Resolve Framework](https://arxiv.org/abs/2412.16953) · [ACL 2025](https://aclanthology.org/2025.acl-long.153/) [[Code]](https://github.com/Aiden0526/Aristotle)
- 2024-11-06 · `D` [A Implies B: Circuit Analysis in LLMs for Propositional Logical Reasoning](https://arxiv.org/abs/2411.04105) · arXiv
- 2024-11 · `M` [Verifiable, Debuggable, and Repairable Commonsense Logical Reasoning via LLM-based Theory Resolution](https://aclanthology.org/2024.emnlp-main.379/) · EMNLP 2024
- 2024-10-12 · `B+M` [Boosting Deductive Reasoning with Step Signals In RLHF](https://arxiv.org/abs/2410.09528) · arXiv [[Code]](https://github.com/zhangyipin/mused)
- 2024-10-11 · `B+M` [P-FOLIO: Evaluating and Improving Logical Reasoning with Abundant Human-Written Reasoning Chains](https://arxiv.org/abs/2410.09207) · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.966/) [[Data]](https://huggingface.co/datasets/yale-nlp/P-FOLIO)
- 2024-08-07 · `M` [Automated Theorem Provers Help Improve Large Language Model Reasoning](https://arxiv.org/abs/2408.03492) · arXiv

<a id="topic-syllogism"></a>

### 9. Syllogisms

[三段论与内容偏差 · 49 篇中文导读](docs/syllogism.md) · [↑ Contents](#table-of-contents)

- 2026-07-26 · `D` [Do Diagrams Help Large Language Models Reason? Evidence from Syllogistic Reasoning](https://arxiv.org/abs/2607.23513) · [Diagrams 2026](https://doi.org/10.1007/978-3-032-34178-5_30) [[GitHub]](https://github.com/kmineshima/euler-diagrams-llm)
- 2026-07-22 · `B+M` [Are you Talking Logic to Me? Assessing Language Models Syllogistic Reasoning Capabilities](https://arxiv.org/abs/2608.12374) · arXiv [[Code]](https://github.com/HannaAbiAkl/clgc)
- 2026-07-20 · `D` [Logical Judgments Under Pressure: Diagnosing Syllogistic Stability with Learned Soft Prefixes](https://arxiv.org/abs/2607.18228) · arXiv
- 2026-07-15 · `M` [HABIB_TAZ at SemEval-2026 Task 11: Disentangling Formal Logic from Content via Synthetic Training and Multi-Objective Optimization](https://arxiv.org/abs/2607.14349) · [SemEval 2026](https://aclanthology.org/2026.semeval-1.139/) [[Code]](https://github.com/TahaZahid05/SemEval26-Task-11)
- 2026-07 · `M` [0704mis at SemEval-2026 Task 11: Single-Call Joint Abstraction for Robust Neuro-Symbolic Retrieval](https://aclanthology.org/2026.semeval-1.244/) · SemEval 2026
- 2026-07 · `M` [AICOE-Tredence at SemEval-2026 Task 11: Mitigating Content Bias in Syllogisms via Symbolic Logic-Language Decoupling](https://aclanthology.org/2026.semeval-1.229/) · SemEval 2026
- 2026-07 · `M` [CUETLuminaries at SemEval-2026 Task 11 Disentangling Logical Validity from Semantic Plausibility through Canonical Abstraction](https://aclanthology.org/2026.semeval-1.70/) · SemEval 2026
- 2026-07 · `M` [Dual-View Consistency Testing for Content-Invariant Multilingual Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.224/) · SemEval 2026
- 2026-07 · `M` [dutirshlee at SemEval-2026 Task 11: Symbolic Augmentation for Content-Bias-Resistant Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.73/) · SemEval 2026
- 2026-07 · `D` [d’Olle Grieze at SemEval-2026 Task 11: Comparing the Impact of Supervised Fine-Tuning and Activation Steering on Mitigating Content Effect Bias in Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.167/) · SemEval 2026
- 2026-07 · `D` [Ellat at SemEval-2026 Task 11: Comparing Encoder and Decoder Models for Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.270/) · SemEval 2026
- 2026-07 · `M` [GheGheGhe at SemEval-2026 Task 11: Decoupling Logic from Belief with Bias-Targeted Fine-Tuning and Neuro-Symbolic Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.390/) · SemEval 2026
- 2026-07 · `M` [GigitAI at SemEval-2026 Task 11: Hybrid Symbolic-Neural Approach for Syllogistic Validity Classification](https://aclanthology.org/2026.semeval-1.425/) · SemEval 2026
- 2026-07 · `M+D` [GIL-Zaragoza at SemEval 2026 Task 11: Comparing Classification, Autoformalization, and Ontologies for Formal Reasoning Capabilities](https://aclanthology.org/2026.semeval-1.308/) · SemEval 2026
- 2026-07 · `M` [HCMUSDroneBoys at SemEval-2026 Task 11: Asymmetric Counterfactual Debiasing and Rank-Sensitive Logical Invariance Adaptation for Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.95/) · SemEval 2026
- 2026-07 · `M+D` [HHU-SyLo at SemEval-2026 Task 11: Logic in the Loop – Hybridizing LLMs and Theorem Provers for Robust Formal Reasoning](https://aclanthology.org/2026.semeval-1.400/) · SemEval 2026
- 2026-07 · `M` [Hidetsune at SemEval-2026 Task 11: Adapting Pretrained Reasoning Models with Deep Supervision and Inference Refinement for Content-Independent Validity Classification](https://aclanthology.org/2026.semeval-1.28/) · SemEval 2026
- 2026-07 · `B+D` [Immediate Inference: The Missing Foundation in Large Language Model Logical Reasoning](https://aclanthology.org/2026.acl-long.808/) · ACL 2026
- 2026-07 · `M` [lakshadvani at SemEval-2026 Task 11: A Neuro-Symbolic Approach to Content-Independent Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.80/) · SemEval 2026
- 2026-07 · `M` [ModusPonens at SemEval-2026 Task 11: Breaking the Plausibility Trap in LLMs via Conflict-Aware Ensembling](https://aclanthology.org/2026.semeval-1.10/) · SemEval 2026
- 2026-07 · `M` [pamaldi at SemEval-2026 Task 11: Neuro-Symbolic Syllogistic Reasoning via LLM-Guided Structure Extraction and Deterministic Validation](https://aclanthology.org/2026.semeval-1.186/) · SemEval 2026
- 2026-07 · `M` [Proofbusters at SemEval-2026 Task 11: Neuro-Symbolic Syllogistic Reasoning via LLM-Guided Structure Extraction and Deterministic Validation](https://aclanthology.org/2026.semeval-1.182/) · SemEval 2026
- 2026-07 · `M+D` [RvH-40 at SemEval-2026 Task 11: Disentangling Reasoning from Belief through Symbolic Abstraction](https://aclanthology.org/2026.semeval-1.65/) · SemEval 2026
- 2026-07 · `B` [SemEval-2026 Task 11: Disentangling Content and Formal Reasoning in Large Language Models](https://aclanthology.org/2026.semeval-1.450/) · SemEval 2026 [[GitHub]](https://github.com/neuro-symbolic-ai/semeval_2026_task_11)
- 2026-07 · `M+D` [SpyComet at SemEval-2026 Task 11: When Adversarial Debiasing Backfires - A Comparison of Data-Level and Model-Level Debiasing](https://aclanthology.org/2026.semeval-1.317/) · SemEval 2026
- 2026-07 · `M` [SteerForce at SemEval-2026 Task 11: Reducing Content Effects Using Layered Activation Steering](https://aclanthology.org/2026.semeval-1.143/) · SemEval 2026
- 2026-07 · `M` [Sylloscope at SemEval-2026 Task 11: Decoupling Logic from Belief via DeepSeek-Enhanced Distillation in Qwen Models](https://aclanthology.org/2026.semeval-1.184/) · SemEval 2026
- 2026-07 · `M` [Team ewelinaksiez at SemEval-2026 Task 11: Reducing Content Bias in Syllogistic Reasoning via Semantic Abstraction](https://aclanthology.org/2026.semeval-1.272/) · SemEval 2026
- 2026-07 · `M` [Thinking in Schemas: Robust Syllogistic Reasoning in LLMs](https://aclanthology.org/2026.acl-long.1897/) · ACL 2026
- 2026-07 · `M` [Thiyaga6851 at SemEval-2026 Task 11: Disentangling Content and Formal Reasoning in Large Language Models using Neuro-Symbolic Mapping](https://aclanthology.org/2026.semeval-1.276/) · SemEval 2026
- 2026-07 · `M` [TUCNLP at SemEval-2026 Task 11: Neuro-Symbolic Content Stripping for Debiased Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.423/) · SemEval 2026
- 2026-07 · `M` [YNJTC at SemEval-2026 Task 11: A Neuro-Symbolic Hybrid Pipeline for Content-Independent Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.54/) · SemEval 2026
- 2026-07 · `M` [YNU-HPCC at SemEval-2026 Task 11: Mitigating Content Effects in Syllogistic Reasoning with Qwen2-1.5B-Instruct and XLM-RoBERTa-Large for English and Multilingual Tasks](https://aclanthology.org/2026.semeval-1.40/) · SemEval 2026 [[Code]](https://github.com/YNU-HPCC/semeval-2026-task11)
- 2026-07 · `M` [YNU-NLP at SemEval-2026 Task 11: A Neuro-Symbolic Approach with Reflexion Mechanism Disentangling Content and Formal Reasoning in Language Models](https://aclanthology.org/2026.semeval-1.126/) · SemEval 2026
- 2026-06-08 · `M` [SEF-CLGC at SemEval-2026 Task 11: Logical Notation Impact on Language Model Performance](https://arxiv.org/abs/2606.09157) · [SemEval 2026](https://aclanthology.org/2026.semeval-1.285/)
- 2026-05-06 · `M` [UFAL-CUNI at SemEval-2026 Task 11: An Efficient Modular Neuro-symbolic Method for Syllogistic Reasoning](https://arxiv.org/abs/2605.04941) · [SemEval 2026](https://aclanthology.org/2026.semeval-1.418/) [[Code]](https://github.com/ivankartac/SemEval-2026_task11)
- 2026-04-20 · `M` [FregeLogic at SemEval 2026 Task 11: A Hybrid Neuro-Symbolic Architecture for Content-Robust Syllogistic Validity Prediction](https://arxiv.org/abs/2604.18328) · [SemEval 2026](https://aclanthology.org/2026.semeval-1.329/)
- 2026-03-03 · `M` [ITLC at SemEval-2026 Task 11: Normalization and Deterministic Parsing for Formal Reasoning in LLMs](https://arxiv.org/abs/2603.02676) · [SemEval 2026](https://aclanthology.org/2026.semeval-1.221/) [[Code]](https://github.com/SEACrowd/ITLC_semeval2026_shared_task_11)
- 2026-03 · `M+D` [Can Activation Steering Generalize Across Languages? A Study on Syllogistic Reasoning in Language Models](https://aclanthology.org/2026.eacl-long.125/) · EACL 2026
- 2026-01-24 · `B+D` [A Syllogistic Probe: Tracing the Evolution of Logic Reasoning in Large Language Models](https://arxiv.org/abs/2601.17426) · arXiv
- 2025-12-14 · `D` [Understanding Syllogistic Reasoning in LLMs from Formal and Natural Language Perspectives](https://arxiv.org/abs/2512.12620) · arXiv [[GitHub]](https://github.com/XAheli/Logic-in-LLMs)
- 2025-10-10 · `B+M` [Hybrid Models for Natural Language Reasoning: The Case of Syllogistic Logic](https://arxiv.org/abs/2510.09472) · arXiv
- 2025-06-08 · `B` [BIS Reasoning 1.0: The First Large-Scale Japanese Benchmark for Belief-Inconsistent Syllogistic Reasoning](https://arxiv.org/abs/2506.06955) · [LREC 2026](https://aclanthology.org/2026.lrec-1.173/)
- 2025-05-18 · `M+D` [Mitigating Content Effects on Reasoning in Language Models through Fine-Grained Activation Steering](https://arxiv.org/abs/2505.12189) · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40617/44578)
- 2025-01-20 · `M` [SR-FoT: A Syllogistic-Reasoning Framework of Thought for Large Language Models Tackling Knowledge-based Reasoning Tasks](https://arxiv.org/abs/2501.11599) · [AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/download/33666/35821) [[Code]](https://github.com/RodeWayne/SR-FoT)
- 2024-10-18 · `B` [SylloBio-NLI: Evaluating Large Language Models on Biomedical Syllogistic Reasoning](https://arxiv.org/abs/2410.14399) · [NAACL 2025](https://aclanthology.org/2025.naacl-long.371/) [[GitHub]](https://github.com/neuro-symbolic-ai/SylloBio-NLI)
- 2024-08-16 · `D` [Reasoning Circuits in Language Models: A Mechanistic Interpretation of Syllogistic Inference](https://arxiv.org/abs/2408.08590) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.525/) [[GitHub]](https://github.com/neuro-symbolic-ai/Mechanistic-Interpretation-Syllogism)
- 2024-08-08 · `B+D` [Exploring Reasoning Biases in Large Language Models Through Syllogism: Insights from the NeuBAROCO Dataset](https://arxiv.org/abs/2408.04403) · [ACL Findings 2024](https://aclanthology.org/2024.findings-acl.950/) [[GitHub]](https://github.com/kmineshima/NeuBAROCO)
- 2024-06-26 · `S` [Categorical Syllogisms Revisited: A Review of the Logical Reasoning Abilities of LLMs for Analyzing Categorical Syllogism](https://arxiv.org/abs/2406.18762) · [NLP4Science 2024](https://aclanthology.org/2024.nlp4science-1.20/)

<a id="topic-puzzle"></a>

### 10. Logic Puzzles

[逻辑谜题与约束满足 · 26 篇中文导读](docs/puzzle.md) · [↑ Contents](#table-of-contents)

- 2026-12-13 · `M` [Reasoning Without Generation: Constraint Solving with a Frozen Decision Model and a Symbolic Controller](https://arxiv.org/abs/2612.23085) · arXiv
- 2026-11-02 · `M` [From Natural Language to Exact Cover: A Neuro-Symbolic Approach to Zebra Puzzles](https://arxiv.org/abs/2611.03641) · arXiv
- 2026-09-16 · `M` [Clueing up LLMs with Tool-Augmented Deductive Reasoning](https://arxiv.org/abs/2609.18736) · arXiv
- 2026-08-20 · `B+M` [Rule-Compliant Visual Spatial Planning for Multimodal Large Language Models](https://arxiv.org/abs/2608.20237) · arXiv [[Code]](https://github.com/oceanflowlab/RuleMaze)
- 2026-07-02 · `B` [Assessing Rule Adherence of LLM Adjudicators in Call of Cthulhu TRPG](https://arxiv.org/abs/2607.02802) · arXiv [[GitHub]](https://github.com/answerrtx/CoC-Seduce)
- 2026-03-17 · `B+D` [How Clued up are LLMs? Evaluating Multi-Step Deductive Reasoning in a Text-Based Game Environment](https://arxiv.org/abs/2603.17169) · arXiv
- 2026-03-02 · `B` [Pencil Puzzle Bench: A Benchmark for Multi-Step Verifiable Reasoning](https://arxiv.org/abs/2603.02119) · arXiv
- 2025-12-18 · `M` [A Solver-in-the-Loop Framework for Improving LLMs on Answer Set Programming for Logic Puzzle Solving](https://arxiv.org/abs/2512.17093) · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/39714/43675)
- 2025-11-08 · `B+D` [Evaluating Implicit Biases in LLM Reasoning through Logic Grid Puzzles](https://arxiv.org/abs/2511.06160) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.571/) [[GitHub]](https://github.com/FatimaJahara/PRIME)
- 2025-11-05 · `B` [MultiZebraLogic: A Multilingual Logical Reasoning Benchmark](https://arxiv.org/abs/2511.03553) · [RESOURCEFUL 2026](https://aclanthology.org/2026.resourceful-4.12/) [[GitHub]](https://github.com/alexandrainst/zebra_puzzles)
- 2025-10-14 · `B` [HardcoreLogic: Challenging Large Reasoning Models with Long-tail Logic Puzzle Games](https://arxiv.org/abs/2510.12563) · arXiv
- 2025-10-13 · `B+D` [PHANTOM RECALL: When Familiar Puzzles Fool Smart Models](https://arxiv.org/abs/2510.11812) · arXiv
- 2025-06-23 · `B` [Baba is LLM: Reasoning in a Game with Dynamic Rules](https://arxiv.org/abs/2506.19095) · arXiv [[GitHub]](https://github.com/fien99/LLM_babaisyou)
- 2025-06-05 · `M` [LogicPuzzleRL: Cultivating Robust Mathematical Reasoning in LLMs via Reinforcement Learning](https://arxiv.org/abs/2506.04821) · arXiv
- 2025-05-20 · `B` [KORGym: A Dynamic Game Platform for LLM Reasoning Evaluation](https://arxiv.org/abs/2505.14552) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ebfa4297cd6419f64efe86f657ba49d0-Abstract-Conference.html) [[GitHub]](https://github.com/multimodal-art-projection/KORGym)
- 2025-05-20 · `B` [SATBench: Benchmarking LLMs' Logical Reasoning via Automated Puzzle Generation from SAT Formulas](https://arxiv.org/abs/2505.14615) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1716/) [[GitHub]](https://github.com/Anjiang-Wei/SATBench)
- 2025-05-19 · `D` [A Reality Check of Language Models as Formalizers on Constraint Satisfaction Problems](https://arxiv.org/abs/2505.13252) · arXiv
- 2025-03-28 · `B` [QuestBench: Can LLMs ask the right question to acquire information in reasoning tasks?](https://arxiv.org/abs/2503.22674) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c42c8d51556fabb4b57fc86d3d3d0d09-Abstract-Datasets_and_Benchmarks_Track.html)
- 2025-02-27 · `B+M` [FINEREASON: Evaluating and Improving LLMs' Deliberate Reasoning through Reflective Puzzle Solving](https://arxiv.org/abs/2502.20238) · [ACL 2025](https://aclanthology.org/2025.acl-long.333/)
- 2025-02-25 · `B` [LR²Bench: Evaluating Long-chain Reflective Reasoning Capabilities of Large Language Models via Constraint Satisfaction Problems](https://arxiv.org/abs/2502.17848) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.312/) [[GitHub]](https://github.com/ZNLP/LR2Bench)
- 2025-02-25 · `B+M` [TextGames: Learning to Self-Play Text-Based Puzzle Games via Language Model Reasoning](https://arxiv.org/abs/2502.18431) · arXiv
- 2025-02-24 · `B+M` [AutoLogi: Automated Generation of Logic Puzzles for Evaluating Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2502.16906) · arXiv [[Code]](https://github.com/8188zq/AutoLogi)
- 2025-02-20 · `M` [Logic-RL: Unleashing LLM Reasoning with Rule-Based Reinforcement Learning](https://arxiv.org/abs/2502.14768) · arXiv [[Code]](https://github.com/Unakar/Logic-RL)
- 2025-02-17 · `M` [Logic.py: Bridging the Gap between LLMs and Constraint Solvers](https://arxiv.org/abs/2502.15776) · arXiv
- 2025-02-03 · `B+D` [ZebraLogic: On the Scaling Limits of LLMs for Logical Reasoning](https://arxiv.org/abs/2502.01100) · [ICML 2025](https://proceedings.mlr.press/v267/lin25i.html) [[Data]](https://huggingface.co/datasets/allenai/ZebraLogicBench)
- 2024-07-04 · `M` [Solving Zebra Puzzles Using Constraint-Guided Multi-Agent Systems](https://arxiv.org/abs/2407.03956) · arXiv

<a id="topic-induction"></a>

### 11. Rule Induction

[规则归纳与交互发现 · 93 篇中文导读](docs/induction.md) · [↑ Contents](#table-of-contents)

- 2026-12-18 · `B+D` [THIRD-ARC: Diagnosing Perceptual Bottlenecks of LLM Agents in Interactive Games with Unknown Rules](https://arxiv.org/abs/2612.30616) · arXiv [[GitHub]](https://github.com/third-intelligence/THIRD-ARC)
- 2026-12-17 · `B` [ARC-AGI-3D: Benchmarking Task Execution from Abstract Goals in Simulated 3D Environments](https://arxiv.org/abs/2612.28817) · arXiv [[Project]](https://www.cardinal-agi.com/benchmark/arc-agi-3d)
- 2026-11-30 · `D` [Guessing Without Momentum: A Language Model States the Rules but Skips the Test](https://arxiv.org/abs/2611.40259) · arXiv
- 2026-11-13 · `M` [Interactive Program Induction with Language Model Priors](https://arxiv.org/abs/2611.18485) · arXiv [[Code]](https://github.com/chanr0/interactive-program-induction)
- 2026-11-07 · `M` [DiSARM: Diverse and Surprising Association Rule Mining with Large Language Models](https://arxiv.org/abs/2611.10445) · arXiv
- 2026-11-03 · `M` [ALBI: LLM-Guided Inductive Logic Programming via Iterative Generate-Test-Constrain Refinement](https://arxiv.org/abs/2611.05039) · arXiv [[Code]](https://github.com/seddiqbenterki/albi)
- 2026-10-30 · `M` [Multimodal In-Context Learning with Explicit Rule Induction](https://arxiv.org/abs/2610.41754) · arXiv
- 2026-10-28 · `B+M` [RuleForge: Inferring and Instantiating Latent Visual Rules as Executable Programs](https://arxiv.org/abs/2610.38737) · arXiv
- 2026-10-25 · `M` [Recovering Business Rules as Cascade Lookups for Enterprise Field Prediction](https://arxiv.org/abs/2610.34258) · [ECML PKDD 2026](https://doi.org/10.1007/978-3-032-37682-4_6) [[Code]](https://github.com/Fireblossom/CascadER)
- 2026-10-19 · `B` [AdaExploreBench: Benchmarking LLM Agents for Proactive Exploration and Test-time Adaptation in Evolving Environments](https://arxiv.org/abs/2610.25950) · arXiv
- 2026-10-19 · `M` [AuDQ: Auditable Data Quality through Agentic Rule Discovery](https://arxiv.org/abs/2610.26031) · [EMNLP Industry 2026](https://aclanthology.org/2026.emnlp-industry.113/)
- 2026-10-15 · `B+D` [Evaluating Inquiry Learning in LLM-Based Agents: Hypothesizing, Reasoning, and Exploration](https://arxiv.org/abs/2610.21604) · arXiv
- 2026-10-08 · `M` [Learning Probabilistic Logic Programs with Functional Gradient Guided Language Models](https://arxiv.org/abs/2610.12303) · arXiv
- 2026-09-28 · `M` [Coding LLMs Can Be Harnessed to Learn Interpretable Models from Data](https://arxiv.org/abs/2610.14006) · arXiv [[Code]](https://github.com/Sylindril/CLIPPER)
- 2026-09-28 · `D` [In-Context Learning Amplifies a Latent Symbolic Circuit](https://arxiv.org/abs/2609.36265) · [ICML Mechanistic Interpretability Workshop 2026](https://openreview.net/forum?id=9MKZdNBMC1) [[GitHub]](https://github.com/melissawessel/icl-symbolic)
- 2026-09-26 · `B+M` [Witness: Discovery, Deciphering, and Epiphany in Interactive Puzzle Environments](https://arxiv.org/abs/2609.32208) · arXiv [[Project]](https://witnessbench.ai)
- 2026-09-12 · `B+D` [Thought without systematicity? Evaluating reasoning models on rule induction tasks](https://arxiv.org/abs/2609.13948) · arXiv [[GitHub]](https://github.com/smonsays/systematicity-eval)
- 2026-09-05 · `M` [Data Quality Rule Generation with LLMs](https://arxiv.org/abs/2609.06053) · arXiv
- 2026-09-02 · `D` [LLMs Learn Better In-Context from Rules than from Examples](https://arxiv.org/abs/2609.03213) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1722/) [[GitHub]](https://github.com/tinlaboratory/rules-vs-examples)
- 2026-07-31 · `B` [MirrorCraft: Paired Evaluation under Hidden Rule Changes in Minecraft](https://arxiv.org/abs/2607.29218) · arXiv
- 2026-07-25 · `M` [Reason Popper-ly: Patching In-Context Reasoning with Inductive Logic Programming](https://arxiv.org/abs/2607.23019) · [NeSy 2026](https://openreview.net/pdf?id=wzAIodeIW3)
- 2026-07-13 · `M` [Think Through a Bottleneck: Hourglass Reasoning for Rigorous Induction](https://arxiv.org/abs/2607.11696) · arXiv [[Code]](https://github.com/ZhuHuan09/hourglass-reasoning)
- 2026-07-02 · `M` [ADVENT: LLM-Driven Automatic Predicate Invention for ILP](https://arxiv.org/abs/2607.01585) · [IEEE IRI 2026](https://doi.org/10.1109/IRI69576.2026.00025)
- 2026-07 · `M` [AMATI at BEA 2026 Shared Task 2: Automatic Short Answer Grading with Inductive Logic Programming and a Large Language Model](https://aclanthology.org/2026.bea-1.89/) · BEA 2026
- 2026-07 · `M` [LLM Inductive Reasoning Through Multi-Agent Enhanced Monte Carlo Tree Search](https://aclanthology.org/2026.findings-acl.1178/) · ACL Findings 2026 [[Code]](https://github.com/SolarWindRider/MATSIR)
- 2026-06-25 · `M` [Joint Learning of Experiential Rules and Policies for Large Language Model Agents](https://arxiv.org/abs/2606.27136) · arXiv
- 2026-06-23 · `M` [AutoSpec: Safety Rule Evolution for LLM Agents via Inductive Logic Programming](https://arxiv.org/abs/2606.24245) · arXiv
- 2026-06-15 · `M` [Medical Heuristic Learning: An LLM-Driven Framework for Interpretable and Auditable Clinical Decision Rules](https://arxiv.org/abs/2606.16337) · arXiv
- 2026-06-15 · `M` [When Rules Learn: A Self-Evolving Agent for Legal Case Retrieval](https://arxiv.org/abs/2606.17220) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.2152/)
- 2026-06-03 · `B+D` [FALSIFYBENCH: Evaluating Inductive Reasoning in LLMs with Rule Discovery Games](https://arxiv.org/abs/2606.04751) · arXiv [[GitHub]](https://github.com/leobertolazzi/FalsifyBench)
- 2026-06-02 · `M` [Distilling Answer-Set Programming Rules from LLMs for Neurosymbolic Visual Question Answering](https://arxiv.org/abs/2606.03269) · [TPLP 2026](https://doi.org/10.1017/S1471068426100684)
- 2026-06-01 · `B+D` [HERO'S JOURNEY: Testing Complex Rule Induction with Text Games](https://arxiv.org/abs/2606.02556) · arXiv [[GitHub]](https://github.com/asherz720/HerosJourney)
- 2026-05-29 · `B+D` [StemBind: When MLLMs Get Lost Between Rules and Instances in Abstract Visual Reasoning](https://arxiv.org/abs/2606.00148) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139814) [[Repo]](https://github.com/hexixiang/StemBind) [[Data]](https://huggingface.co/datasets/user48271/Stembind)
- 2026-05-17 · `B+M` [A2RBench: An Automatic Paradigm for Formally Verifiable Abstract Reasoning Benchmark Generation](https://arxiv.org/abs/2605.17278) · [ICML 2026](https://proceedings.mlr.press/v306/ma26y.html) [[Code]](https://github.com/MAC-AutoML/A2Rbench)
- 2026-04-12 · `M` [CHAIRO: Contextual Hierarchical Analogical Induction and Reasoning Optimization for LLMs](https://arxiv.org/abs/2604.10502) · [ACL 2026](https://aclanthology.org/2026.acl-long.1692/)
- 2026-04-02 · `B+M+D` [Failing to Falsify: Evaluating and Mitigating Confirmation Bias in Language Models](https://arxiv.org/abs/2604.02485) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152161) [[Code]](https://github.com/ayushjhaveri/llm-confirmation-bias)
- 2026-03-30 · `M` [World2Rules: A Neuro-Symbolic Framework for Learning World-Governing Safety Rules for Aviation](https://arxiv.org/abs/2603.28952) · arXiv
- 2026-03-24 · `B` [ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence](https://arxiv.org/abs/2603.24621) · arXiv [[Project]](https://arcprize.org/arc-agi/3)
- 2026-03-20 · `M` [Procedural Refinement by LLM-driven Algorithmic Debugging for ARC-AGI-2](https://arxiv.org/abs/2603.20334) · arXiv
- 2026-03-10 · `M` [PRECEPT: Planning Resilience via Experience, Context Engineering & Probing Trajectories A Unified Framework for Test-Time Adaptation with Compositional Rule Learning and Pareto-Guided Prompt Evolution](https://arxiv.org/abs/2603.09641) · arXiv [[Code]](https://github.com/arash-shahmansoori/precept-framework)
- 2026-03-03 · `S` [Rule Learning Based on Large Language Models: A Survey](https://doi.org/10.3724/2096-7004.di.2025.0161) · Data Intelligence 2026
- 2026-02-19 · `M` [Causality by Abstraction: Symbolic Rule Learning in Multivariate Timeseries with Large Language Models](https://arxiv.org/abs/2602.17829) · arXiv
- 2026-01-27 · `M` [LLM-Assisted Logic Rule Learning: Scaling Human Expertise for Time Series Anomaly Detection](https://arxiv.org/abs/2601.19255) · arXiv
- 2025-12-31 · `M` [RIMRULE: Improving Tool-Using Language Agents via MDL-Guided Rule Learning](https://arxiv.org/abs/2601.00086) · [ACL 2026](https://aclanthology.org/2026.acl-long.1599/)
- 2025-12-24 · `D` [Your Reasoning Benchmark May Not Test Reasoning: Revealing Perception Bottleneck in Abstract Reasoning Benchmarks](https://arxiv.org/abs/2512.21329) · [ACL 2026](https://aclanthology.org/2026.acl-long.826/)
- 2025-12-01 · `M` [Learned-Rule-Augmented Large Language Model Evaluators](https://arxiv.org/abs/2512.01958) · arXiv
- 2025-11-18 · `M` [SVBRD-LLM: Self-Verifying Behavioral Rule Discovery for Autonomous Vehicle Identification](https://arxiv.org/abs/2511.14977) · arXiv
- 2025-11-13 · `D` [Analogical Structure, Minimal Contextual Cues and Contrastive Distractors: Input Design for Sample-Efficient Linguistic Rule Induction](https://arxiv.org/abs/2511.10441) · [EACL 2026](https://aclanthology.org/2026.eacl-long.22/)
- 2025-11 · `B+M` [Exploring Deductive and Inductive Reasoning Capabilities of Large Language Models in Procedural Planning](https://aclanthology.org/2025.findings-emnlp.887/) · EMNLP Findings 2025
- 2025-10-22 · `M` [RLIE: Rule Generation with Logistic Regression, Iterative Refinement, and Evaluation for Large Language Models](https://arxiv.org/abs/2510.19698) · arXiv
- 2025-10-16 · `M` [Code-driven Number Sequence Calculation: Enhancing the inductive Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2510.14620) · arXiv [[Code]](https://github.com/141forever/CodeSeq)
- 2025-10-11 · `S` [A Survey of Inductive Reasoning for Large Language Models](https://arxiv.org/abs/2510.10182) · [ACL 2026](https://aclanthology.org/2026.acl-long.1447/) [[GitHub]](https://github.com/BDML-lab/llm-inductive-reasoning-survey)
- 2025-09-29 · `M` [Cogito, Ergo Ludo: An Agent that Learns to Play by Reasoning and Planning](https://arxiv.org/abs/2509.25052) · arXiv
- 2025-09-26 · `M` [Abductive Logical Rule Induction by Bridging Inductive Logic Programming and Multimodal Large Language Models](https://arxiv.org/abs/2509.21874) · arXiv [[Code]](https://github.com/future-item/ILP-CoT)
- 2025-09-20 · `M` [Question Answering with LLMs and Learning from Answer Sets](https://arxiv.org/abs/2509.16590) · [TPLP 2026](https://doi.org/10.1017/S1471068425100343)
- 2025-09-12 · `B` [On LLM-Based Scientific Inductive Reasoning Beyond Equations](https://arxiv.org/abs/2509.16226) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.476/) [[GitHub]](https://github.com/thunlp/SIR-Bench)
- 2025-08-31 · `D` [Analysis of Error Sources in LLM-based Hypothesis Search for Few-Shot Rule Induction](https://arxiv.org/abs/2509.01016) · arXiv
- 2025-07-05 · `D` [LLMs model how humans induce logically structured rules](https://arxiv.org/abs/2507.03876) · [Journal of Memory and Language 2026](https://doi.org/10.1016/j.jml.2025.104675)
- 2025-06-18 · `B+M` [SLR: Automated Synthesis for Scalable Logical Reasoning](https://arxiv.org/abs/2506.15787) · arXiv [[Code]](https://github.com/ml-research/ScalableLogicalReasoning)
- 2025-05-30 · `B+D` [Reasoning Can Hurt the Inductive Abilities of Large Language Models](https://arxiv.org/abs/2505.24225) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/94f087ae1cc87511d7b098359fc4eaae-Abstract-Conference.html)
- 2025-05-29 · `B` [PBEBench: A Multi-Step Programming by Examples Reasoning Benchmark inspired by Historical Linguistics](https://arxiv.org/abs/2505.23126) · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.432/)
- 2025-05-28 · `B` [Beyond Perception: Evaluating Abstract Visual Reasoning through Multi-Stage Task](https://arxiv.org/abs/2505.21850) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.2/)
- 2025-05-27 · `M` [Hypothesis Generation via LLM-Automated Language Bias for ILP](https://arxiv.org/abs/2505.21486) · [AAAI LMReasoning Bridge 2026](https://openreview.net/pdf/90da2747d87d4c8696f7a57833249169ed8d21da.pdf)
- 2025-05-27 · `B` [MME-Reasoning: A Comprehensive Benchmark for Logical Reasoning in MLLMs](https://arxiv.org/abs/2505.21327) · arXiv [[Repo]](https://github.com/Alpha-Innovator/MME-Reasoning) [[Data]](https://huggingface.co/datasets/U4R/MME-Reasoning)
- 2025-05-20 · `B` [Legal Rule Induction: Towards Generalizable Principle Discovery from Analogous Judicial Precedents](https://arxiv.org/abs/2505.14104) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.963/) [[GitHub]](https://github.com/HKUST-KnowComp/Legal-Rule-Induction)
- 2025-05-17 · `B` [ARC-AGI-2: A New Challenge for Frontier AI Reasoning Systems](https://arxiv.org/abs/2505.11831) · arXiv [[GitHub]](https://github.com/arcprize/ARC-AGI-2)
- 2025-05-17 · `B` [Evaluating the Logical Reasoning Abilities of Large Reasoning Models](https://arxiv.org/abs/2505.11854) · arXiv
- 2025-04-14 · `M` [Improving In-Context Learning with Reasoning Distillation](https://arxiv.org/abs/2504.10647) · arXiv [[Code]](https://github.com/NafisSadeq/reasoning-distillation)
- 2025-04-07 · `B+D` [Do Large Language Models Truly Grasp Addition? A Rule-Focused Diagnostic Using Two-Integer Arithmetic](https://arxiv.org/abs/2504.05262) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.681/) [[GitHub]](https://github.com/kuri-leo/llm-arithmetic-diagnostic)
- 2025-04 · `S` [From Reasoning to Learning: A Survey on Hypothesis Discovery and Rule Learning with Large Language Models](https://arxiv.org/abs/2505.21935) · [TMLR 2025](https://openreview.net/pdf?id=d7W38UzUg0)
- 2025-03-29 · `B` [CodeARC: Benchmarking Reasoning Capabilities of LLM Agents for Inductive Program Synthesis](https://arxiv.org/abs/2503.23145) · [COLM 2025](https://openreview.net/pdf?id=Q5pVZCrrKr) [[GitHub]](https://github.com/Anjiang-Wei/CodeARC)
- 2025-03-17 · `M` [Code-Driven Inductive Synthesis: Enhancing Reasoning Abilities of Large Language Models with Sequences](https://arxiv.org/abs/2503.13109) · arXiv
- 2025-03-10 · `M` [EditLord: Learning Code Transformation Rules for Code Editing](https://arxiv.org/abs/2504.15284) · [ICML 2025](https://proceedings.mlr.press/v267/li25al.html)
- 2025-02-27 · `D` [Emergent Symbolic Mechanisms Support Abstract Reasoning in Large Language Models](https://arxiv.org/abs/2502.20332) · [ICML 2025](https://proceedings.mlr.press/v267/yang25c.html)
- 2025-02-22 · `B+M+D` [Patterns Over Principles: The Fragility of Inductive Reasoning in LLMs under Noisy Observations](https://arxiv.org/abs/2502.16169) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1006/) [[Code]](https://github.com/lcy2723/Robust-Rule-Induction)
- 2025-02-20 · `B` [InductionBench: LLMs Fail in the Simplest Complexity Class](https://arxiv.org/abs/2502.15823) · [ACL 2025](https://aclanthology.org/2025.acl-long.1287/) [[GitHub]](https://github.com/Wenyueh/inductive_reasoning_benchmark)
- 2025-02-16 · `B+D` [LogiDynamics: Unraveling the Dynamics of Inductive, Abductive and Deductive Logical Inferences in LLM Reasoning](https://arxiv.org/abs/2502.11176) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1045/) [[GitHub]](https://github.com/HKUST-KnowComp/LogiDynamics)
- 2025-02-14 · `B` [MIR-Bench: Can Your LLM Recognize Complicated Patterns via Many-Shot In-Context Reasoning?](https://arxiv.org/abs/2502.09933) · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/796076672b00f54fb01d05a2e5fde363-Abstract-Datasets_and_Benchmarks_Track.html) [[GitHub]](https://github.com/KaiYan289/MIR-Bench)
- 2025-02-09 · `M` [ARISE: Iterative Rule Induction and Synthetic Data Generation for Text Classification](https://arxiv.org/abs/2502.05923) · [NAACL Findings 2025](https://aclanthology.org/2025.findings-naacl.359/)
- 2025-01 · `B` [Evaluating Generalization Capability of Language Models across Abductive, Deductive and Inductive Logical Reasoning](https://aclanthology.org/2025.coling-main.330/) · COLING 2025 [[GitHub]](https://github.com/YuSheng-00/UniADILR)
- 2024-12-20 · `B+D` [Can Input Attributions Explain Inductive Reasoning in In-Context Learning?](https://arxiv.org/abs/2412.15628) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1092/) [[GitHub]](https://github.com/muyo8692/input-attribution-icl)
- 2024-12-18 · `M` [Generating Diverse Hypotheses for Inductive Reasoning](https://arxiv.org/abs/2412.13422) · [NAACL 2025](https://aclanthology.org/2025.naacl-long.429/)
- 2024-12-18 · `D` [On the Role of Model Prior in Real-World Inductive Reasoning](https://arxiv.org/abs/2412.13645) · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.534/)
- 2024-12-09 · `M` [Inductive Linguistic Reasoning with Large Language Models](https://arxiv.org/abs/2412.17819) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1171/)
- 2024-11-04 · `M` [RuAG: Learned-rule-augmented Generation for Large Language Models](https://arxiv.org/abs/2411.03349) · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5d7e8991f75f3e5af14edf7aebb5be5e-Abstract-Conference.html) [[Code]](https://github.com/microsoft/RuAG)
- 2024-10-22 · `M+D` [Learning Mathematical Rules with Large Language Models](https://arxiv.org/abs/2410.16973) · [NeurIPS MATH-AI Workshop 2024](https://openreview.net/pdf?id=tIlDF5B6T4)
- 2024-10-12 · `B+D` [MIRAGE: Evaluating and Explaining Inductive Reasoning Process in Language Models](https://arxiv.org/abs/2410.09542) · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b782a3462ee9d566291cff148333ea9b-Abstract-Conference.html) [[GitHub]](https://github.com/BugMakerzzz/mirage)
- 2024-10-10 · `B+M` [Mars: Situated Inductive Reasoning in an Open-World Environment](https://arxiv.org/abs/2410.08126) · [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/1fb6d0b52f5e41b11392841a66dbfe7d-Abstract.html) [[Code]](https://github.com/XiaojuanTang/Mars)
- 2024-10-09 · `M` [WALL-E: World Alignment by Rule Learning Improves World Model-based LLM Agents](https://arxiv.org/abs/2410.07484) · [NeurIPS 2025](https://papers.nips.cc/paper_files/paper/2025/hash/5e772a13ccba5255331240dcd99aa38b-Abstract-Conference.html) [[Code]](https://github.com/elated-sawyer/WALL-E)
- 2024-08-26 · `M` [Say Your Reason: Extract Contextual Rules In Situ for Context-aware Service Recommendation](https://arxiv.org/abs/2408.13977) · arXiv
- 2024-08-19 · `B+M` [IDEA: Enhancing the Rule Learning Ability of Large Language Model Agent through Induction, Deduction, and Abduction](https://arxiv.org/abs/2408.10455) · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.698/) [[Code]](https://github.com/KaiyuHe998/RULEARN_IDEA)
- 2024-07-31 · `M+D` [Inductive or Deductive? Rethinking the Fundamental Reasoning Abilities of LLMs](https://arxiv.org/abs/2408.00114) · arXiv
- 2024-07-14 · `M` [Follow the Rules: Reasoning for Video Anomaly Detection with Large Language Models](https://arxiv.org/abs/2407.10299) · [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/10568.pdf) [[Code]](https://github.com/Yuchen413/AnomalyRuler)

<a id="topic-abduction"></a>

### 12. Abduction

[溯因与缺失前提 · 17 篇中文导读](docs/abduction.md) · [↑ Contents](#table-of-contents)

- 2026-11-07 · `B` [AbductionBench: Benchmarking Abductive Reasoning in Large Language Models](https://arxiv.org/abs/2611.10705) · arXiv
- 2026-08-14 · `M` [CEDAR-GRPO: Process-Aware Reinforcement Learning for General Abductive Reasoning in LLMs](https://arxiv.org/abs/2608.14791) · arXiv [[Code]](https://github.com/cedar-grpo/cedar-grpo)
- 2026-08-04 · `B+D` [Don't Let Me Ask for It: LLMs Show Deficiencies in Active Multi-Turn Information Acquisition for Abductive Inference](https://arxiv.org/abs/2608.03388) · arXiv
- 2026-07-14 · `B+D` [LLMs Can See the Smoke but not the Fire: Evaluating Abductive Reasoning with Elenchos](https://arxiv.org/abs/2607.12733) · arXiv
- 2026-06-18 · `M` [Neurosymbolic Clinical Trial Matching via LLM-Driven Abduction and Logical Verification](https://arxiv.org/abs/2606.20895) · arXiv
- 2026-06-17 · `B` [DeFAb: A Dataset for Grounded Scientific Discovery through Defeasible Abduction](https://arxiv.org/abs/2606.18557) · arXiv
- 2026-05-08 · `M` [Abductive Reasoning with Probabilistic Commonsense](https://arxiv.org/abs/2605.08011) · arXiv
- 2026-04-17 · `M` [Structured Abductive-Deductive-Inductive Reasoning for LLMs via Algebraic Invariants](https://arxiv.org/abs/2604.15727) · [ICLR LLM Reasoning Workshop 2026](https://openreview.net/forum?id=zy6HdcsJ9V)
- 2026-04-09 · `S` [Wiring the 'Why': A Unified Taxonomy and Survey of Abductive Reasoning in LLMs](https://arxiv.org/abs/2604.08016) · arXiv
- 2026-03-22 · `M` [Graph of States: Solving Abductive Tasks with Large Language Models](https://arxiv.org/abs/2603.21250) · [ICML 2026](https://proceedings.mlr.press/v306/luo26f.html) [[Code]](https://github.com/gaorch85/Graph-of-States)
- 2026-01-26 · `M` [A Balanced Neuro-Symbolic Approach for Commonsense Abductive Logic](https://arxiv.org/abs/2601.18595) · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html)
- 2025-12-08 · `M` [NeSTR: A Neuro-Symbolic Abductive Framework for Temporal Reasoning in Large Language Models](https://arxiv.org/abs/2512.07218) · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40460/44421) [[Code]](https://github.com/fungloeng/NeSTR)
- 2025-11-06 · `M` [Abductive Inference in Retrieval-Augmented Language Models: Generating and Validating Missing Premises](https://arxiv.org/abs/2511.04020) · arXiv
- 2025-09-28 · `B` [GEAR: A General Evaluation Framework for Abductive Reasoning](https://arxiv.org/abs/2509.24096) · arXiv [[GitHub]](https://github.com/KaiyuHe998/GEAR-Abduction_evaluation)
- 2025-09-03 · `B+D` [Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning](https://arxiv.org/abs/2509.03345) · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2439/) [[GitHub]](https://github.com/byrantwithyou/inabhyd)
- 2025-03-26 · `B+D` [Abductive Reasoning with Syllogistic Forms in Large Language Models](https://arxiv.org/abs/2603.06428) · [HAR 2024](https://doi.org/10.1007/978-3-031-84595-6_1) [[GitHub]](https://github.com/kmineshima/abduction-syllogism-llm)
- 2024-12-07 · `B` [Black Swan: Abductive and Defeasible Video Reasoning in Unpredictable Events](https://arxiv.org/abs/2412.05725) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/papers/Chinchure_Black_Swan_Abductive_and_Defeasible_Video_Reasoning_in_Unpredictable_Events_CVPR_2025_paper.pdf)

<a id="topic-kg"></a>

### 13. Knowledge Graph Rules

[知识图谱与规则挖掘 · 17 篇中文导读](docs/kg.md) · [↑ Contents](#table-of-contents)

- 2026-12-22 · `M` [From Rules to Concepts and Back: Learning Relational Abstractions for Multi-Hop Reasoning](https://arxiv.org/abs/2612.36184) · arXiv
- 2026-10-07 · `M` [Empowering Users in Graph Rule Mining via Large Language Models](https://arxiv.org/abs/2610.09842) · arXiv
- 2026-10 · `M` [Internalizing Negation-Gated Logical Rules into LLMs for Document-Level Relation Extraction](https://aclanthology.org/2026.findings-emnlp.2463/) · EMNLP Findings 2026 [[Code]](https://github.com/hyeyoon100/GLINT)
- 2026-08-27 · `M` [SymbolLKG: Towards Verifiable Logical Reasoning via Logical Knowledge Graph and Symbolic Solvers](https://arxiv.org/abs/2608.26836) · arXiv
- 2026-08-18 · `M` [Structure-Internalized Rule Language Model for Faithful Knowledge Graph Reasoning](https://arxiv.org/abs/2608.17443) · arXiv [[Code]](https://github.com/lazyloafer/SIRLM)
- 2026-07 · `M` [Critic Rule Induction: Improving Temporal Knowledge Graph Forecasting with Generator-Critic Language Models](https://aclanthology.org/2026.findings-acl.1471/) · ACL Findings 2026
- 2026-05-29 · `M` [One Hypothesis Is Not Enough: Abductive Reasoning with Agentic Hypothesis Refinement over Knowledge Graphs](https://arxiv.org/abs/2605.31370) · arXiv [[Code]](https://github.com/HKUST-KnowComp/HypoAgent)
- 2025-11 · `B` [Benchmarking Knowledge Editing using Logical Rules](https://arxiv.org/abs/2606.10554) · [ISWC 2025](https://ris.uni-paderborn.de/record/61041) [[Repo]](https://github.com/dice-group/Benchmarking-KE) [[Project]](https://doi.org/10.5281/zenodo.15697400)
- 2025-07-31 · `M+D` [Rule2Text: A Framework for Generating and Evaluating Natural Language Explanations of Knowledge Graph Rules](https://arxiv.org/abs/2508.10971) · arXiv [[Code]](https://github.com/idirlab/KGRule2NL)
- 2025-07-11 · `M` [ChainEdit: Propagating Ripple Effects in LLM Knowledge Editing through Logical Rule-Guided Chains](https://arxiv.org/abs/2507.08427) · [ACL 2025](https://aclanthology.org/2025.acl-long.665/) [[Code]](https://github.com/NUSTM/ChainEdit)
- 2025-02-05 · `M` [SymAgent: A Neural-Symbolic Self-Learning Agent Framework for Complex Reasoning over Knowledge Graphs](https://arxiv.org/abs/2502.03283) · [WWW 2025](https://doi.org/10.1145/3696410.3714768)
- 2025-01 · `M` [Rule-KBQA: Rule-Guided Reasoning for Complex Knowledge Base Question Answering with Large Language Models](https://aclanthology.org/2025.coling-main.562/) · COLING 2025
- 2024-10-15 · `B+M` [RuleRAG: Rule-Guided Retrieval-Augmented Generation with Language Models for Question Answering](https://arxiv.org/abs/2410.22353) · arXiv [[Code]](https://github.com/chenzhongwu20/RuleRAG_ICL_FT)
- 2024-09-12 · `M+D` [Learning Rules from KGs Guided by Language Models](https://arxiv.org/abs/2409.07869) · [Computing Conference 2025](https://doi.org/10.1007/978-3-031-92602-0_20) [[Code]](https://github.com/pzh97/Learning-Rules-from-KGs-Guided-by-Language-Models)
- 2024-08-14 · `M` [ONSEP: A Novel Online Neural-Symbolic Framework for Event Prediction Based on Large Language Model](https://arxiv.org/abs/2408.07840) · [ACL Findings 2024](https://aclanthology.org/2024.findings-acl.378/) [[Code]](https://github.com/aqSeabiscuit/ONSEP)
- 2024-08-11 · `S` [Neurosymbolic Methods for Rule Mining](https://arxiv.org/abs/2408.05773) · [FAIA 2025](https://doi.org/10.3233/FAIA250224)
- 2024-06-30 · `B+M` [Chain-of-Knowledge: Integrating Knowledge Reasoning into Large Language Models by Learning from Knowledge Graphs](https://arxiv.org/abs/2407.00653) · arXiv

## Contributing and Citation

Corrections and missing papers are welcome. Please include the primary source and any author-maintained code or data. See [contribution instructions](CONTRIBUTING.md) and [selection criteria](METHODOLOGY.md).

To cite an individual study, import the [BibTeX file](data/papers.bib) and check the final publication record. The bibliography includes preprints.

The structure draws on [M-3LAB’s Awesome Industrial Anomaly Detection](https://github.com/M-3LAB/awesome-industrial-anomaly-detection), [Awesome LLM Reasoning](https://github.com/atfortes/awesome-llm-reasoning) and [Awesome LLM Reasoning with NeSy](https://github.com/NJUAgent/Awesome-LLM-Reasoning-with-NeSy). The diagrams and Chinese notes were created for this collection.

[↑ Contents](#table-of-contents)
