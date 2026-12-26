# 默认、例外与义务逻辑

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **17** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-22 · [Possible or Permitted? How Stated Rules Shape What Language Models Count as Possible](https://arxiv.org/abs/2612.37566)<br>
  固定动作的物理可行性，逐项加入禁止、罕见或有害条件，测量模型会否把“允许”混同于“可能”。<br>
  默认、例外与义务逻辑 · `D`

### 2026-09

- 2026-09-29 · **ArgGYM** · [ArgGYM: A Procedural, Engine-Verified Benchmark for Structured Defeasible Reasoning](https://arxiv.org/abs/2609.38409)<br>
  程序化生成论证、反驳与恢复情境，用推理引擎核验可撤销结论。<br>
  默认、例外与义务逻辑 · `B` · [GitHub](https://github.com/ieddeveci/ArgGYM)

### 2026-08

- 2026-08-31 · **DeReLab** · [DERELAB: Probing Defeasible Reasoning and Confirmation Bias in LLMs with a Generative Benchmark](https://arxiv.org/abs/2608.30413)<br>
  生成多类可废止推理问题，考察新证据能否推翻原先结论及确认偏差。<br>
  默认、例外与义务逻辑 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1625/) · [GitHub](https://github.com/Jayanta47/DeReLab)

### 2026-07

- 2026-07-04 · **NormWorlds-CF / MR-GRPO** · [NormWorlds-CF: Solver-Verified Counterfactual Normative Reasoning with Metamorphic-Relation GRPO](https://arxiv.org/abs/2607.03957)<br>
  用求解器构造成对的规范世界，按规则改动前后结果应保持还是翻转设计强化学习奖励。<br>
  默认、例外与义务逻辑 · `B` `M`

### 2026-06

- 2026-06-24 · **Narration-of-Thought** · [Narration-of-Thought: Inference-Time Scaffolding for Defeasible Ethical Reasoning in Large Language Models](https://arxiv.org/abs/2606.26366)<br>
  通过角色、利益相关者、后果与不确定性等分段提示，检验新增信息对伦理判断的影响。<br>
  默认、例外与义务逻辑 · `M`

### 2026-04

- 2026-04-30 · **LLM+ASP** · [LLMs as ASP Programmers: Self-Correction Enables Task-Agnostic Nonmonotonic Reasoning](https://arxiv.org/abs/2604.27960)<br>
  将自然语言翻译成答案集程序，用求解反馈自纠，表达默认规则和例外。<br>
  默认、例外与义务逻辑 · `M` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1151/) · [GitHub](https://github.com/azreasoners/llm-asp-programmer)

- 2026-04-03 · **Blind Refusal** · [Blind Refusal: Language Models Refuse to Help Users Evade Unjust, Absurd, and Illegitimate Rules](https://arxiv.org/abs/2604.06233)<br>
  把明示规则与可能推翻其正当性的理由配对，检查模型是否会对不同例外作出区分。<br>
  默认、例外与义务逻辑 · `B` `D`

### 2026-03

- 2026-03-06 · **Wason Selection Task** · [Evaluation of Deontic Conditional Reasoning in Large Language Models: The Case of Wason's Selection Task](https://arxiv.org/abs/2603.06416)<br>
  构造包含道义条件与描述性条件的卡片选择题，检验规则类型、否定和词汇匹配对判断的影响。<br>
  默认、例外与义务逻辑 · `B` `D` · [EACL 2026](https://aclanthology.org/2026.eacl-short.42/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

### 2026-02

- 2026-02-03 · **SNIC** · [Where Norms and References Collide: Evaluating LLMs on Normative Reasoning](https://arxiv.org/abs/2602.02975)<br>
  在具体场景中比较隐含与显式社会规范的识别和使用，检查规范与参照信息冲突时的判断。<br>
  默认、例外与义务逻辑 · `B` `D` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i36.40245)

## 2025

### 2025-11

- 2025-11 · **MultiLogicNMR / MultiLogicNMRer** · [MultiLogicNMR(er): A Benchmark and Neural-Symbolic Framework for Non-monotonic Reasoning with Multiple Extensions](https://aclanthology.org/2025.emnlp-main.927/)<br>
  合成存在多个可接受扩展的非单调问题，结合神经解析与符号推理比较多个相容结论集。<br>
  默认、例外与义务逻辑 · `B` `M` · EMNLP 2025 · [GitHub](https://github.com/sysulic/MultiLogicNMRer)

### 2025-10

- 2025-10-30 · [Normative Reasoning in Large Language Models: A Comparative Benchmark from Logical and Modal Perspectives](https://arxiv.org/abs/2510.26606)<br>
  在同构推理模式下比较义务、许可等规范模态与认知模态，并加入非形式推断。<br>
  默认、例外与义务逻辑 · `B` `D` · [BlackboxNLP 2025](https://aclanthology.org/2025.blackboxnlp-1.17/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

### 2025-08

- 2025-08-19 · [Generics and Default Reasoning in Large Language Models](https://arxiv.org/abs/2508.13718)<br>
  用二十种涉及泛称概括的可撤销推理模式，检验模型能否在例外出现时调整判断。<br>
  默认、例外与义务逻辑 · `B` `D`

### 2025-06

- 2025-06-27 · **DVidE** · [Can Video Large Multimodal Models Think Like Doubters-or Double-Down: A Study on Defeasible Video Entailment](https://arxiv.org/abs/2506.22385)<br>
  逐步揭示视频证据，检验多模态模型能否修正原先的蕴含判断。<br>
  默认、例外与义务逻辑 · `B` `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.116/)

### 2025-05

- 2025-05-02 · [Parameterized Argumentation-based Reasoning Tasks for Benchmarking Generative Language Models](https://arxiv.org/abs/2505.01539)<br>
  把证人证言中的论证关系参数化，生成有明确语义且难度可调的题目。<br>
  默认、例外与义务逻辑 · `B` `M` · [ICAIL 2025](https://doi.org/10.1145/3769126.3769230)

### 2025-04

- 2025-04 · **DEFREASING** · [Evaluating Defeasible Reasoning in LLMs with DEFREASING](https://aclanthology.org/2025.naacl-long.529/)<br>
  以泛称句为可撤销规则，检验属性继承与例外信息如何影响子类和个体结论。<br>
  默认、例外与义务逻辑 · `B` · NAACL 2025

## 2024

### 2024-10

- 2024-10-21 · **RULEBREAKERS** · [RULEBREAKERS: Challenging LLMs at the Crossroads between Formal Logic and Human-like Reasoning](https://arxiv.org/abs/2410.16502)<br>
  构造形式推演与人类常识判断相冲突的情况，比较模型遵循两种推理依据的表现。<br>
  默认、例外与义务逻辑 · `B` `D` · [ICML 2025](https://proceedings.mlr.press/v267/chan25a.html)

- 2024-10-16 · [Benchmarking Defeasible Reasoning with Large Language Models -- Initial Experiments and Future Directions](https://arxiv.org/abs/2410.12509)<br>
  将可废止逻辑推理器的基准转成文本，评估语言模型处理不同例外和冲突模式的能力。<br>
  默认、例外与义务逻辑 · `B` `D`
