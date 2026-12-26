# Diagnostics · 诊断与分析

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **150** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-24 · [Predicting Chain-of-Thought Correctness from Trajectory Geometry](https://arxiv.org/abs/2612.40886)<br>
  在 FOLIO、PrOntoQA 等任务上打乱推导句序，检验语义轨迹的先后顺序能否预测答案正确性。<br>
  演绎证明与逐步验证 · `D`

- 2026-12-23 · [When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory in Evolving Environments](https://arxiv.org/abs/2612.38409)<br>
  在税务和行李规则中只修改部分条款，测量旧记忆对已变与未变案例的影响，并比较限定作用范围的记忆更新。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/dududuck00/agent-memory-boundaries)

- 2026-12-22 · [Possible or Permitted? How Stated Rules Shape What Language Models Count as Possible](https://arxiv.org/abs/2612.37566)<br>
  固定动作的物理可行性，逐项加入禁止、罕见或有害条件，测量模型会否把“允许”混同于“可能”。<br>
  默认、例外与义务逻辑 · `D`

- 2026-12-22 · [When the Rule Is Clear but the Case Isn't: How User Claims Shape LLM Advice](https://arxiv.org/abs/2612.37107)<br>
  在英国政府指南场景中固定缺失事实，改变用户是否自称符合条件，测量模型据此擅自认定规则适用的倾向。<br>
  智能体、流程与政策合规 · `D` · [GitHub](https://github.com/jenhsia/user-claims-in-llm-advice)

- 2026-12-19 · **WitnessPlay** · [WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR](https://arxiv.org/abs/2612.32032)<br>
  修改可执行验证器中的规则开关，寻找能解释模型错误的反事实，用于自博弈训练。<br>
  规则变更、冲突与评测审计 · `M` `D`

- 2026-12-18 · **THIRD-ARC** · [THIRD-ARC: Diagnosing Perceptual Bottlenecks of LLM Agents in Interactive Games with Unknown Rules](https://arxiv.org/abs/2612.30616)<br>
  在未知规则的 ARC-AGI-3 游戏中检查智能体是否漏报或误报状态变化，再用同局面对照追踪这些错误的影响。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/third-intelligence/THIRD-ARC)

- 2026-12-11 · [Evaluating LLM Translation into First-Order Logic: Surface Similarity and Prover Accuracy](https://arxiv.org/abs/2612.18742)<br>
  在 FOLIO 和 ProverQA 上比较公式相似度与证明器准确率，发现错误翻译也能导出正确答案。<br>
  形式逻辑与语义转换 · `D`

- 2026-12-04 · **CausalNarrative** · [CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives](https://arxiv.org/abs/2612.07472)<br>
  把同一个因果模型写成显式规则与叙事两种版本，检验反事实结论及证据是否充分。<br>
  显式规则与多步执行 · `B` `D`

### 2026-11

- 2026-11-30 · [Guessing Without Momentum: A Language Model States the Rules but Skips the Test](https://arxiv.org/abs/2611.40259)<br>
  在 ARC-AGI-3 的失败节点反复恢复对局，检验能描述规则的语言模型是否会实际测试其预测。<br>
  规则归纳与交互发现 · `D`

- 2026-11-24 · [Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Data](https://arxiv.org/abs/2611.33303)<br>
  固定可用推理规则，计算最短证明、不可少的前提和各证明必经的步骤，用证书排查深度捷径。<br>
  演绎证明与逐步验证 · `M` `D`

- 2026-11-23 · [Aligning Judge Models to Be Logically Consistent Multi-Rule Interpreters](https://arxiv.org/abs/2611.29975)<br>
  对比逐条与联合判定的差异，用一致性训练和迭代改写减少多条规则一起呈现时的判定漂移。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/princeton-polaris-lab/inconsistent-judges) · [Dataset](https://huggingface.co/datasets/ai-law-society-lab/inconsistent-judges)

- 2026-11-20 · [Degradation of Language Models under Controlled Load: Synchronization, Rule Execution and Misfires on the Background](https://arxiv.org/abs/2611.27404)<br>
  以可控数量的词替换规则，把错位、规则执行错误和误改无关文本分开测量。<br>
  显式规则与多步执行 · `D`

- 2026-11-18 · **LexTemporis** · [Grading Executable Legal Rules Against Independent Records: Transitional Provisions and Korean SME Status](https://arxiv.org/abs/2611.24055)<br>
  按适用日期执行模型编写的韩国中小企业认定规则，用企业披露记录检验过渡条款及评分者解释偏差。<br>
  法律条款与法定推理 · `B` `D` · [GitHub](https://github.com/nepersoned/lextemporis)

- 2026-11-16 · [Right Reason, Wrong Advice: Evaluating Recourse in LLM Explanations of Denied Requests](https://arxiv.org/abs/2611.21545)<br>
  在多项规则独立造成拒绝的情形下，检查用户逐项纠正解释所指问题后，决策能否翻转。<br>
  智能体、流程与政策合规 · `D`

- 2026-11-09 · [A Cost That Practice Accuracy Hides: Worked Solutions in Self-Generated Training Data and the Compositional Use of New Rules](https://arxiv.org/abs/2611.12225)<br>
  让模型学习两条新定量规则，比较生成训练数据时加入已解例题对单条练习和组合迁移的不同影响。<br>
  显式规则与多步执行 · `D`

- 2026-11-09 · **AuDiR** · [AuDiR: Diagnosing Audio Reasoning with Rule and Percept Interventions](https://arxiv.org/abs/2611.12478)<br>
  分别给出音频题所需的通用规则与观察事实，比较感知、规则知识和应用环节。<br>
  显式规则与多步执行 · `B` `D`

- 2026-11-04 · **BAR** · [Follow the Policy, Fail the Benchmark: Auditing and Revising Policy-Based Decision Benchmarks](https://arxiv.org/abs/2611.07042)<br>
  从原文、参考执行与评分器三处审计九个政策决策基准，固定模型输出后重新计分。<br>
  规则变更、冲突与评测审计 · `B` `D` · [GitHub](https://github.com/SugarRuy/BAR-Policy-Decision)

- 2026-11-04 · [The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules, Unevenly Across Models](https://arxiv.org/abs/2611.06116)<br>
  固定底层模型，对比五种智能体框架在模拟银行业务中的规则遵从，分别统计违规和过度拒绝。<br>
  金融、医疗等行业规则 · `D` · [GitHub](https://github.com/mhuyut/harness-is-the-model)

- 2026-11-03 · [Same Rule, Different Verdicts: Rubric Language and Clause Structure in LLM Judges for Korean Support Dialogues](https://arxiv.org/abs/2611.04091)<br>
  用英韩双语重写同义的肯定、否定、条件和例外条款，检查客服对话评分会否改变。<br>
  规则变更、冲突与评测审计 · `D`

- 2026-11-02 · **ARCBench** · [Do Agents Still Follow the Rules? Benchmarking Rule Compliance under Agent Context Compaction](https://arxiv.org/abs/2611.03223)<br>
  在智能体实际调用工具的轨迹中，检查长历史压缩后哪些操作规则失效。<br>
  智能体、流程与政策合规 · `B` `D` · [GitHub](https://github.com/VUAISec/ARCBench)

### 2026-10

- 2026-10-26 · [Rethinking Evaluation for Principled Generalization Using a Kripkean Challenge to Meaning as Use](https://arxiv.org/abs/2610.35111)<br>
  用规则在新情境下可能存在多种延伸方式这一问题，提出分别检验规则抽象与递归应用的评测设计。<br>
  显式规则与多步执行 · `D`

- 2026-10-25 · **R2A-Sales** · [R2A-Sales: A Policy-Atom-Matched Benchmark for Rule-to-Action Gaps in Goal-Directed Sales Agents](https://arxiv.org/abs/2610.34185)<br>
  用同一政策条款配对静态问答和多轮中文销售任务，对照能否说对规则与能否采取合规行动。<br>
  智能体、流程与政策合规 · `B` `D` · [GitHub](https://github.com/qinyh10300/R2A-Sales-Benchmark)

- 2026-10-23 · **LGMT** · [LGMT: A Tool for Testing the Logical Reasoning Reliability of LLMs](https://arxiv.org/abs/2610.32627)<br>
  用一阶逻辑等价变换构造对照题，检查同一蕴含关系改写后模型判断是否一致。<br>
  形式逻辑与语义转换 · `M` `D` · [GitHub](https://github.com/MaxwelsDonc/lgmt-tool)

- 2026-10-22 · [From Clinical Judgment to Checkable Rules: Clinician-Led Guardrails for Mental-Health Chatbots](https://arxiv.org/abs/2610.30690)<br>
  将临床专家给出的检查项编为可验证规则，与使用相同规则文本的模型裁判比较。<br>
  金融、医疗等行业规则 · `M` `D`

- 2026-10-18 · **LoGIST** · [When Form Changes but Logic Doesn't: Building Logic-invariant LLMs through Logical Structure](https://arxiv.org/abs/2610.25402)<br>
  把逻辑结构编码为决策图嵌入，引导模型在等价改写与未见逻辑形式下保持一致。<br>
  形式逻辑与语义转换 · `M` `D` · [GitHub](https://github.com/GraphmindDartmouth/LoGIST)

- 2026-10-17 · [Verifying Human-Written Reasoning References](https://arxiv.org/abs/2610.24690)<br>
  在 P-FOLIO 上先核对每步引用的前提，再以全部前提复查，区分漏引依据、翻译错误与人类推导错误。<br>
  演绎证明与逐步验证 · `D`

- 2026-10-16 · **CBE** · [Competence-Based Evaluation of Logical Reasoning in Large Language Models](https://arxiv.org/abs/2610.22894)<br>
  固定排序规则，同时改变输入规模和题目呈现形式，检验模型在一族同规则任务上能否稳定答对。<br>
  形式逻辑与语义转换 · `B` `D`

- 2026-10-15 · [Evaluating Inquiry Learning in LLM-Based Agents: Hypothesizing, Reasoning, and Exploration](https://arxiv.org/abs/2610.21604)<br>
  扩展 Countdown 为可干预的交互环境，评估智能体能否通过试验、观察和修正假设恢复变量间关系。<br>
  规则归纳与交互发现 · `B` `D`

- 2026-10-08 · [Verdict Without the Rule: Diagnosing and Auditing Regulatory Rule Sensitivity in LLM Compliance Systems](https://arxiv.org/abs/2610.12313)<br>
  固定案例并删除、替换或否定监管规则，分别观察合规结论和模型内部表征对规则变化的敏感度。<br>
  智能体、流程与政策合规 · `D` · [NLLP 2026](https://aclanthology.org/2026.nllp-1.12/)

- 2026-10-07 · **InsClaimBench** · [InsClaimBench: Benchmarking Insurance Claim Adjudication Across the Decision Chain](https://arxiv.org/abs/2610.09671)<br>
  从单条保险规则、模块判断到赔付金额分层评分，并用事实变体检查规则结论是否沿决策链正确传播。<br>
  金融、医疗等行业规则 · `B` `D`

- 2026-10 · [Proof Identity and Divisible Correspondence in Multi-Derivation Reasoning Evaluation](https://aclanthology.org/2026.mathnlp-main.24/)<br>
  在 ProofWriter 中区分同一规则的不同实例化，比较多条证明对应与去重方式如何改变评估。<br>
  演绎证明与逐步验证 · `D` · MathNLP 2026

- 2026-10 · [Selective Compliance in Financial Rule Reasoning: A Solver-Verified Chinese Benchmark and Empirical Analysis](https://aclanthology.org/2026.finnlp-1.44/)<br>
  用求解器验证中文金融规则问题，分开检查干扰、规则选择与多跳推理。<br>
  金融、医疗等行业规则 · `B` `D` · FinNLP 2026

### 2026-09

- 2026-09-29 · **Certo** · [Can a Cacheable Decision Model Follow Rules?](https://arxiv.org/abs/2609.37832)<br>
  对比可缓存评分与联合评分，在改写、反事实及组合规则上测试针对性训练的迁移。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/AltSlate-Labs/certo-rules-or-reuse)

- 2026-09-28 · [In-Context Learning Amplifies a Latent Symbolic Circuit](https://arxiv.org/abs/2609.36265)<br>
  跨示例数量干预抽象、归纳与检索相关的注意力头，定位示例如何增强规则推断。<br>
  规则归纳与交互发现 · `D` · [ICML Mechanistic Interpretability Workshop 2026](https://openreview.net/forum?id=9MKZdNBMC1) · [GitHub](https://github.com/melissawessel/icl-symbolic)

- 2026-09-28 · **RGDT-Bench** · [RGDT-Bench: Benchmarking LLM Reasoning for Rule-Governed Decisions and Their Justifications](https://arxiv.org/abs/2609.34455)<br>
  按规则使用、条件判断、证据和汇总四层检查正确答案的依据是否完整，并用条件级监督训练奖励模型。<br>
  显式规则与多步执行 · `B` `M` `D`

- 2026-09-27 · **SIV** · [Quizzing the Translation: A Prover-Grounded Evaluation Metric for NL→FOL](https://arxiv.org/abs/2609.33612)<br>
  从参考公式生成两类探针，用证明器检验候选公式在语义上有无漏译或额外断言。<br>
  形式逻辑与语义转换 · `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.310/) · [GitHub](https://github.com/pu-suo/siv-metric)

- 2026-09-13 · [Policy Loopholes in Agent Evaluation: When Policy Ambiguity Masquerades as Agent Error](https://arxiv.org/abs/2609.14400)<br>
  审计 τ²-bench 的两类业务场景，分析政策缺项、歧义或矛盾如何让多条合规路径被单一参考轨迹误判。<br>
  智能体、流程与政策合规 · `D` · [REALM 2026](https://aclanthology.org/2026.realm-1.98/)

- 2026-09-12 · [Thought without systematicity? Evaluating reasoning models on rule induction tasks](https://arxiv.org/abs/2609.13948)<br>
  对规则归纳题做结构等价的重组与替换，检查同一种规则换了实例后是否仍能稳定求解。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/smonsays/systematicity-eval)

- 2026-09-02 · [LLMs Learn Better In-Context from Rules than from Examples](https://arxiv.org/abs/2609.03213)<br>
  在相同任务上直接对照规则描述、输入输出示例及其组合，研究指令微调对两种学习方式的影响。<br>
  规则归纳与交互发现 · `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1722/) · [GitHub](https://github.com/tinlaboratory/rules-vs-examples)

### 2026-08

- 2026-08-31 · [Beyond Surface Forms: Symbolic Edits as a Test for Logical Reasoning with LLMs](https://arxiv.org/abs/2608.30256)<br>
  在一阶逻辑与约束表示中施加保持标签的编辑，再转回自然语言测鲁棒性。<br>
  规则变更、冲突与评测审计 · `M` `D` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1879/)

- 2026-08-31 · **DeReLab** · [DERELAB: Probing Defeasible Reasoning and Confirmation Bias in LLMs with a Generative Benchmark](https://arxiv.org/abs/2608.30413)<br>
  生成多类可废止推理问题，考察新证据能否推翻原先结论及确认偏差。<br>
  默认、例外与义务逻辑 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1625/) · [GitHub](https://github.com/Jayanta47/DeReLab)

- 2026-08-04 · **Alien Abduction** · [Don't Let Me Ask for It: LLMs Show Deficiencies in Active Multi-Turn Information Acquisition for Abductive Inference](https://arxiv.org/abs/2608.03388)<br>
  控制证据一次性给出、分轮给出或主动查询，比较模型在各条件下修订解释和决定停止的表现。<br>
  溯因与缺失前提 · `B` `D`

### 2026-07

- 2026-07-26 · [Do Diagrams Help Large Language Models Reason? Evidence from Syllogistic Reasoning](https://arxiv.org/abs/2607.23513)<br>
  比较自然语言、逻辑记号、线性图和欧拉图四种表示对三段论判断的影响。<br>
  三段论与内容偏差 · `D` · [Diagrams 2026](https://doi.org/10.1007/978-3-032-34178-5_30) · [GitHub](https://github.com/kmineshima/euler-diagrams-llm)

- 2026-07-25 · **Aethis Eligibility Module** · [Confidently Wrong: Exception Chain Collapse in Frontier LLM Rule Evaluation](https://arxiv.org/abs/2607.23386)<br>
  用多层例外与反例外测试资格判断，比较直接回答和由模型编写、SMT 求解器执行的规则。<br>
  金融、医疗等行业规则 · `B` `M` `D` · [GitHub](https://github.com/Aethis-ai/confidently-wrong-benchmark)

- 2026-07-20 · [Logical Judgments Under Pressure: Diagnosing Syllogistic Stability with Learned Soft Prefixes](https://arxiv.org/abs/2607.18228)<br>
  冻结模型并学习软前缀，比较不同逻辑结构和答题界面下原本正确的三段论判断如何改变。<br>
  三段论与内容偏差 · `D`

- 2026-07-14 · **Elenchos** · [LLMs Can See the Smoke but not the Fire: Evaluating Abductive Reasoning with Elenchos](https://arxiv.org/abs/2607.12733)<br>
  修改形式系统的底层规则，分别测试模型能否发现系统变化并从行为差异反推出具体改动。<br>
  溯因与缺失前提 · `B` `D`

- 2026-07-11 · [Interventional Grounding Audits: Black-Box Premise-Dependency Tests for LLM Chain-of-Thought via Predicate Substitution](https://arxiv.org/abs/2607.13069)<br>
  在 PrOntoQA 中替换单条前提的谓词，检查模型各步结论是否真正依赖该前提。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/hironao-nakamura/interventional-grounding-audits)

- 2026-07 · **d’Olle Grieze** · [d’Olle Grieze at SemEval-2026 Task 11: Comparing the Impact of Supervised Fine-Tuning and Activation Steering on Mitigating Content Effect Bias in Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.167/)<br>
  跨多个模型家族比较低秩监督微调和激活引导在缓解三段论内容偏差上的差异。<br>
  三段论与内容偏差 · `D` · SemEval 2026

- 2026-07 · **Ellat** · [Ellat at SemEval-2026 Task 11: Comparing Encoder and Decoder Models for Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.270/)<br>
  比较经任务微调的编码器与使用抽象逻辑提示的解码器，测试三段论判断对语义的依赖。<br>
  三段论与内容偏差 · `D` · SemEval 2026

- 2026-07 · **GIL-Zaragoza** · [GIL-Zaragoza at SemEval 2026 Task 11: Comparing Classification, Autoformalization, and Ontologies for Formal Reasoning Capabilities](https://aclanthology.org/2026.semeval-1.308/)<br>
  比较编码器分类、一阶逻辑配合 Prover9 和 OWL 本体求解三条路线，区分翻译不一致与内容偏差。<br>
  三段论与内容偏差 · `M` `D` · SemEval 2026

- 2026-07 · **HHU-SyLo** · [HHU-SyLo at SemEval-2026 Task 11: Logic in the Loop – Hybridizing LLMs and Theorem Provers for Robust Formal Reasoning](https://aclanthology.org/2026.semeval-1.400/)<br>
  对比直接预测、翻为一阶逻辑和翻为三段论三元组三种方式的内容偏差。<br>
  三段论与内容偏差 · `M` `D` · SemEval 2026

- 2026-07 · **IIBench** · [Immediate Inference: The Missing Foundation in Large Language Model Logical Reasoning](https://aclanthology.org/2026.acl-long.808/)<br>
  逐项检查直言命题的直接推理操作，追踪量词与否定处理不一致如何影响三段论判断。<br>
  三段论与内容偏差 · `B` `D` · ACL 2026

- 2026-07 · **RvH-40** · [RvH-40 at SemEval-2026 Task 11: Disentangling Reasoning from Belief through Symbolic Abstraction](https://aclanthology.org/2026.semeval-1.65/)<br>
  分别用变量和伪词代替三段论术语，测试模型在语义线索减弱后的推理表现。<br>
  三段论与内容偏差 · `M` `D` · SemEval 2026

- 2026-07 · **SpyComet / MLA-CI** · [SpyComet at SemEval-2026 Task 11: When Adversarial Debiasing Backfires - A Comparison of Data-Level and Model-Level Debiasing](https://aclanthology.org/2026.semeval-1.317/)<br>
  分离结构保真的数据增强和多层对抗训练的效果，分析何时去偏训练反而损害有效性判断。<br>
  三段论与内容偏差 · `M` `D` · SemEval 2026

### 2026-06

- 2026-06-19 · **Coherence Under Commitment** · [Coherence Under Commitment: Probing Generalization and Vacuous Memorization in LLM Logical Reasoning](https://arxiv.org/abs/2606.21083)<br>
  联合考察两次查询结果的一致性和模型是否给出实质判断，防止以回避作答换取形式一致。<br>
  形式逻辑与语义转换 · `D`

- 2026-06-16 · **ChLogic** · [ChLogic: Evaluating Robustness of Logical Reasoning in Chinese Expressions](https://arxiv.org/abs/2606.17905)<br>
  用中英对齐的逻辑问题检查语言和表达变化是否改变模型对同一推理结构的判断。<br>
  形式逻辑与语义转换 · `B` `D`

- 2026-06-15 · [Know Your Limits : On the Faithfulness of LLMs as Solvers and Autoformalizers in Legal Reasoning](https://arxiv.org/abs/2606.16118)<br>
  重标 ContractNLI 子集，比较直接判断、语言模型形式推理和 Z3 推理，识别合同解释中依赖未声明假设的推断。<br>
  法律条款与法定推理 · `D`

- 2026-06-15 · [Quantifying Consistency in LLM Logical Reasoning via Structural Uncertainty](https://arxiv.org/abs/2606.17312)<br>
  让模型对自行采样的解答做成对偏好判断，从排序分布的稳定性估计推理不确定性。<br>
  形式逻辑与语义转换 · `D`

- 2026-06-08 · **NormBench / SG-DT** · [From Statute to Control Flow: Span-Grounded Deontic Trees for Defeasible Scope Parsing](https://arxiv.org/abs/2606.08932)<br>
  用锚定原文片段的道义树标注中英文法规，检验嵌套例外、反例外和适用范围是否被遗漏。<br>
  法律条款与法定推理 · `B` `M` `D` · [GitHub](https://github.com/AlexJJJChen/NormBench)

- 2026-06-04 · [When Better Codebooks Are Not Enough: Predictive Performance and Rule Adherence in LLM Political Event Coding](https://arxiv.org/abs/2606.06781)<br>
  改变事件编码手册的表达，区分分类预测准确和逐项遵守编码规则。<br>
  金融、医疗等行业规则 · `D`

- 2026-06-03 · **COPAL** · [Beyond Single-Policy: Evaluating Composed Organization-Specific Policy Alignment in LLM Chatbots](https://arxiv.org/abs/2606.04394)<br>
  围绕组织政策的交互模式生成同时触发多条规则的请求，检查聊天系统是否满足组合要求。<br>
  智能体、流程与政策合规 · `M` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.254/)

- 2026-06-03 · **DAR** · [DAR: Deontic Reasoning with Agentic Harnesses](https://arxiv.org/abs/2606.05009)<br>
  允许模型按需查询交叉引用的法规，在 DeonticBench 难题上比较不同智能体框架的收益与开销。<br>
  显式规则与多步执行 · `M` `D` · [GitHub](https://github.com/guangyaodou/harbor-deonticbench) · [Dataset](https://huggingface.co/datasets/gydou/DeonticBench)

- 2026-06-03 · **FALSIFYBENCH** · [FALSIFYBENCH: Evaluating Inductive Reasoning in LLMs with Rule Discovery Games](https://arxiv.org/abs/2606.04751)<br>
  让智能体自选例子查询隐藏语义规则，逐轮分析主动寻找反例与归纳成功的关系。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/leobertolazzi/FalsifyBench)

- 2026-06-01 · **FOLIO / MALLS corrections** · [Fixing FOLIO and MALLS: Verified Annotations and an LLM-assisted Framework to Focus Human Relabeling](https://arxiv.org/abs/2606.02837)<br>
  人工审查 FOLIO 验证集及部分 MALLS 测试样本，区分公式错误、文本歧义与推断标签错误并发布修订标注。<br>
  形式逻辑与语义转换 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.576/) · [Dataset](https://huggingface.co/datasets/DSAVlab-UNIUD/FOLIO_validation-curated)

- 2026-06-01 · **HERO'S JOURNEY** · [HERO'S JOURNEY: Testing Complex Rule Induction with Text Games](https://arxiv.org/abs/2606.02556)<br>
  以八类文本游戏控制规则形式和可识别性，比较属性与过程规则归纳，并分析多步执行的额外难度。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/asherz720/HerosJourney)

### 2026-05

- 2026-05-29 · **StemBind** · [StemBind: When MLLMs Get Lost Between Rules and Instances in Abstract Visual Reasoning](https://arxiv.org/abs/2606.00148)<br>
  对同一视觉题干分别询问感知、规则和最终选择，定位能报出规则却选错实例的情况。<br>
  规则归纳与交互发现 · `B` `D` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139814) · [GitHub](https://github.com/hexixiang/StemBind) · [Dataset](https://huggingface.co/datasets/user48271/Stembind)

- 2026-05-27 · [Localizing Circuits for Deductive Reasoning Traces in Large Language Models](https://arxiv.org/abs/2605.27824)<br>
  在符号化推导和图遍历提示中定位关注步骤顺序的注意力头，分析控制推理走向的关键位置。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/phuongnm94/circuits_for_lr_traces)

- 2026-05-26 · [Reasoning Depth and Environment Complexity: A Controlled Study of RLVR Data Allocation across Logical Reasoning Tasks](https://arxiv.org/abs/2605.26934)<br>
  分离推理深度与干扰结构复杂度，比较在不同逻辑任务间分配可验证奖励训练样本的效果。<br>
  演绎证明与逐步验证 · `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2033/)

- 2026-05-15 · **SARA+** · [Reasoners or Translators? Contamination-aware Evaluation and Neuro-Symbolic Robustness in Tax Law](https://arxiv.org/abs/2605.16052)<br>
  通过修改税法条文和案例构造未见测试，考察数据污染与形式化加符号求解对泛化的影响。<br>
  法律条款与法定推理 · `B` `D` · [GitHub](https://github.com/HLR/Legal-Reasoning)

- 2026-05-05 · [The Scaling Properties of Implicit Deductive Reasoning in Transformers](https://arxiv.org/abs/2605.04330)<br>
  在 Horn 子句上控制 Transformer 深度和前缀掩码，用反事实增强检验隐式演绎能达到的深度。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/envomp/Implicit-Deductive-Reasoning-in-Transformers)

### 2026-04

- 2026-04-26 · [Knowledge Vector of Logical Reasoning in Large Language Models](https://arxiv.org/abs/2604.23877)<br>
  比较不同逻辑推理类型的表示向量，用互补损失与子空间约束改进向量干预。<br>
  形式逻辑与语义转换 · `M` `D` · [ACL 2026](https://aclanthology.org/2026.acl-long.2021/) · [GitHub](https://github.com/lei-nlp-lab/knowledge_vector_acl_2026)

- 2026-04-22 · **PDS** · [Escaping the Agreement Trap: Defensibility Signals for Evaluating Rule-Governed AI](https://arxiv.org/abs/2604.20972)<br>
  让审计模型核验政策能否推出指定决定，根据输出概率估计依据的稳定性。<br>
  智能体、流程与政策合规 · `M` `D`

- 2026-04-21 · [Do LLMs Game Formalization? Evaluating Faithfulness in Logical Reasoning](https://arxiv.org/abs/2604.19459)<br>
  比较一次生成和两阶段生成 Lean 证明，分别检查模型是否在形式化时误译前提、证明时虚构公理。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/koreankiwi99/formalization-gaming)

- 2026-04-03 · **Blind Refusal** · [Blind Refusal: Language Models Refuse to Help Users Evade Unjust, Absurd, and Illegitimate Rules](https://arxiv.org/abs/2604.06233)<br>
  把明示规则与可能推翻其正当性的理由配对，检查模型是否会对不同例外作出区分。<br>
  默认、例外与义务逻辑 · `B` `D`

- 2026-04-03 · **DeltaLogic** · [DeltaLogic: Minimal Premise Edits Reveal Belief-Revision Failures in Logical Reasoning Models](https://arxiv.org/abs/2604.02733)<br>
  将静态题改成前提最小变动的短序列，检验模型能否只在证据要求时修正原有结论。<br>
  形式逻辑与语义转换 · `B` `D`

- 2026-04-02 · [Failing to Falsify: Evaluating and Mitigating Confirmation Bias in Language Models](https://arxiv.org/abs/2604.02485)<br>
  借助数列三元组的交互规则发现任务检验确认偏误，并将主动寻找反例的行为蒸馏进模型。<br>
  规则归纳与交互发现 · `B` `M` `D` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152161) · [GitHub](https://github.com/ayushjhaveri/llm-confirmation-bias)

### 2026-03

- 2026-03-31 · **Near-Miss** · [Near-Miss: Latent Policy Failure Detection in Agentic Workflows](https://arxiv.org/abs/2603.29665)<br>
  用可执行规则回查工具调用轨迹，定位跳过必要条件检查却碰巧得到正确终态的行为。<br>
  智能体、流程与政策合规 · `M` `D` · [GEM 2026](https://aclanthology.org/2026.gem-main.30/) · [GitHub](https://github.com/AgentToolkit/toolguard-violation-analysis)

- 2026-03-28 · [Rethinking Easy-to-Hard: Limits of Curriculum Learning in Post-Training for Deductive Reasoning](https://arxiv.org/abs/2603.27226)<br>
  在合成逻辑和算术任务上用推理复杂度定义难度，比较由易到难课程与直接随机采样。<br>
  演绎证明与逐步验证 · `D`

- 2026-03-17 · **Clue** · [How Clued up are LLMs? Evaluating Multi-Step Deductive Reasoning in a Text-Based Game Environment](https://arxiv.org/abs/2603.17169)<br>
  用文字版多人推理游戏检查多轮证据排除，并检验结构化谜题微调能否迁移。<br>
  逻辑谜题与约束满足 · `B` `D`

- 2026-03-06 · **Wason Selection Task** · [Evaluation of Deontic Conditional Reasoning in Large Language Models: The Case of Wason's Selection Task](https://arxiv.org/abs/2603.06416)<br>
  构造包含道义条件与描述性条件的卡片选择题，检验规则类型、否定和词汇匹配对判断的影响。<br>
  默认、例外与义务逻辑 · `B` `D` · [EACL 2026](https://aclanthology.org/2026.eacl-short.42/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

- 2026-03-03 · **PAE** · [Beyond Task Completion: Revealing Corrupt Success in LLM Agents through Procedure-Aware Evaluation](https://arxiv.org/abs/2603.03116)<br>
  对照智能体观察、沟通和执行的过程约束，检测任务终态正确但程序违规的案例。<br>
  智能体、流程与政策合规 · `M` `D`

- 2026-03 · [Can Activation Steering Generalize Across Languages? A Study on Syllogistic Reasoning in Language Models](https://aclanthology.org/2026.eacl-long.125/)<br>
  以多语三段论测试激活引导降低语义干扰的效果能否从一种语言迁移到另一种语言。<br>
  三段论与内容偏差 · `M` `D` · EACL 2026

### 2026-02

- 2026-02-23 · [Do Large Language Models Understand Data Visualization Rules?](https://arxiv.org/abs/2602.20137)<br>
  将 Draco 可视化约束转写为自然语言，用答案集程序验证模型对图表规范的判定。<br>
  金融、医疗等行业规则 · `B` `D`

- 2026-02-03 · **SNIC** · [Where Norms and References Collide: Evaluating LLMs on Normative Reasoning](https://arxiv.org/abs/2602.02975)<br>
  在具体场景中比较隐含与显式社会规范的识别和使用，检查规范与参照信息冲突时的判断。<br>
  默认、例外与义务逻辑 · `B` `D` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i36.40245)

### 2026-01

- 2026-01-24 · [A Syllogistic Probe: Tracing the Evolution of Logic Reasoning in Large Language Models](https://arxiv.org/abs/2601.17426)<br>
  用全称命题是否蕴含主项存在这一分歧，检验模型对传统和现代三段论有效性标准的偏好。<br>
  三段论与内容偏差 · `B` `D`

- 2026-01-07 · **PropLogic-MI** · [Towards a Mechanistic Understanding of Propositional Logical Reasoning in Large Language Models](https://arxiv.org/abs/2601.04260)<br>
  针对 11 条命题规则的一跳和两跳推理做因果干预，定位分层计算、事实回查和注意力头的作用。<br>
  形式逻辑与语义转换 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1260/)

- 2026-01-06 · **Logical Phase Transitions** · [Logical Phase Transitions: Understanding Collapse in LLM Logical Reasoning](https://arxiv.org/abs/2601.02902)<br>
  逐渐增加逻辑深度，追踪模型从表现稳定到推理准确率骤降的临界区间。<br>
  演绎证明与逐步验证 · `D` · [ACL 2026](https://aclanthology.org/2026.acl-long.858/) · [GitHub](https://github.com/AI4SS/Logical-Phase-Transitions)

## 2025

### 2025-12

- 2025-12-29 · **MATP** · [Beyond Correctness: Exposing LLM-generated Logical Flaws in Reasoning via Multi-step Automated Theorem Proving](https://arxiv.org/abs/2512.23511)<br>
  把自然语言的多步推理转换为一阶逻辑，用自动定理证明器识别被正确答案遮蔽的推理错误。<br>
  演绎证明与逐步验证 · `M` `D` · [GitHub](https://github.com/zxyhp/MATP)

- 2025-12-24 · [Your Reasoning Benchmark May Not Test Reasoning: Revealing Perception Bottleneck in Abstract Reasoning Benchmarks](https://arxiv.org/abs/2512.21329)<br>
  先逐张描述图像，再让模型根据描述归纳规则，分离 Mini-ARC、ACRE 和 Bongard-LOGO 中的视觉与推理错误。<br>
  规则归纳与交互发现 · `D` · [ACL 2026](https://aclanthology.org/2026.acl-long.826/)

- 2025-12-14 · [Understanding Syllogistic Reasoning in LLMs from Formal and Natural Language Perspectives](https://arxiv.org/abs/2512.12620)<br>
  对比 14 个模型在符号形式和自然语言三段论上的推断，检验表示方式对表现的影响。<br>
  三段论与内容偏差 · `D` · [GitHub](https://github.com/XAheli/Logic-in-LLMs)

- 2025-12-06 · **Conflict-Aware Fusion** · [Conflict-Aware Fusion: Mitigating Logic Inertia in Large Language Models via Structured Cognitive Priors](https://arxiv.org/abs/2512.06393)<br>
  删除必要或冗余规则、加入矛盾或保持逻辑改写，检验并缓解规则变化后的答案惯性。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/14H034160212/lemo)

- 2025-12-03 · [Guideline-Based Medical Reasoning in LLMs](https://arxiv.org/abs/2512.03838)<br>
  将多套临床指南应用于同一病历库，分别检查推导步骤与例外处理是否正确。<br>
  金融、医疗等行业规则 · `M` `D`

### 2025-11

- 2025-11-18 · **ConInstruct** · [ConInstruct: Evaluating Large Language Models on Conflict Detection and Resolution in Instructions](https://arxiv.org/abs/2511.14342)<br>
  构造相互冲突的指令，分别测量冲突识别和实际解决能力。<br>
  规则变更、冲突与评测审计 · `B` `D` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i37.40356)

- 2025-11-14 · [Do LLMs Really Struggle at NL-FOL Translation? Revealing their Strengths via a Novel Benchmarking Strategy](https://arxiv.org/abs/2511.11816)<br>
  设计自然语言到一阶逻辑的评估协议，分析模板记忆和数据污染对句级逻辑理解测量的干扰。<br>
  形式逻辑与语义转换 · `D` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40258/44219) · [GitHub](https://github.com/dslab-uniud/NL-FOL-LT)

- 2025-11-13 · [Analogical Structure, Minimal Contextual Cues and Contrastive Distractors: Input Design for Sample-Efficient Linguistic Rule Induction](https://arxiv.org/abs/2511.10441)<br>
  在英文动词交替任务中控制类比结构、最小语境线索和对照干扰项，比较不同模型的规则学习效率。<br>
  规则归纳与交互发现 · `D` · [EACL 2026](https://aclanthology.org/2026.eacl-long.22/)

- 2025-11-12 · [Toward Honest Language Models for Deductive Reasoning](https://arxiv.org/abs/2511.09222)<br>
  扰动图中的一条边制造前提不足的问题，考察模型在多步演绎中能否识别何时应当弃答。<br>
  演绎证明与逐步验证 · `B` `D`

- 2025-11-11 · **MSLR** · [Benchmarking Multi-Step Legal Reasoning and Analyzing Chain-of-Thought Effects in Large Language Models](https://arxiv.org/abs/2511.07979)<br>
  按争点、规则、适用与结论组织中文司法文书，逐步评估法律推理并分析思维链提示的影响。<br>
  法律条款与法定推理 · `B` `D` · [GitHub](https://github.com/yuwenhan07/MSLR-Bench)

- 2025-11-11 · [Can LLM Agents Really Debate? A Controlled Study of Multi-Agent Debate in Logical Reasoning](https://arxiv.org/abs/2511.07784)<br>
  在骑士、无赖和间谍谜题中控制辩论顺序、团队规模和置信度可见性，逐步核验群体推理。<br>
  形式逻辑与语义转换 · `D`

- 2025-11-08 · **PRIME (grid puzzles)** · [Evaluating Implicit Biases in LLM Reasoning through Logic Grid Puzzles](https://arxiv.org/abs/2511.06160)<br>
  在逻辑网格题中系统操纵社会属性，检查刻板印象是否干扰由线索约束的推断。<br>
  逻辑谜题与约束满足 · `B` `D` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.571/) · [GitHub](https://github.com/FatimaJahara/PRIME)

- 2025-11 · **LogicSim** · [Into The Limits of Logic: Alignment Methods for Formal Logical Reasoning](https://aclanthology.org/2025.mathnlp-main.8/)<br>
  在 FOLIO 衍生的偏好数据上对齐翻译与推断，并用前提数量和重合度等逻辑信息评价译文。<br>
  形式逻辑与语义转换 · `M` `D` · MathNLP 2025

### 2025-10

- 2025-10-30 · [Normative Reasoning in Large Language Models: A Comparative Benchmark from Logical and Modal Perspectives](https://arxiv.org/abs/2510.26606)<br>
  在同构推理模式下比较义务、许可等规范模态与认知模态，并加入非形式推断。<br>
  默认、例外与义务逻辑 · `B` `D` · [BlackboxNLP 2025](https://aclanthology.org/2025.blackboxnlp-1.17/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

- 2025-10-29 · [Are Language Models Efficient Reasoners? A Perspective from Logic Programming](https://arxiv.org/abs/2510.25626)<br>
  向应用题注入无关公理，将模型的自然语言证明与逻辑程序找到的最短证明对齐，衡量多余推断。<br>
  演绎证明与逐步验证 · `B` `D` · [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/62d8cb520f9ba0674daf95491ea60f81-Abstract-Conference.html) · [GitHub](https://github.com/rycolab/reasoning-efficiency)

- 2025-10-13 · **PHANTOM RECALL** · [PHANTOM RECALL: When Familiar Puzzles Fool Smart Models](https://arxiv.org/abs/2510.11812)<br>
  对熟悉的谜题做定向扰动，测试模型会否忽略修改后的条件并复现旧解。<br>
  逻辑谜题与约束满足 · `B` `D`

- 2025-10-10 · [Deductive Logic in Language Models: Horizontal vs Vertical Reasoning](https://arxiv.org/abs/2510.09340)<br>
  在从头训练的小型模型上追踪蕴含链，区分逐词生成中间步骤与跨层完成隐式推导。<br>
  演绎证明与逐步验证 · `D`

- 2025-10-09 · [Evaluating LLM-Generated Legal Explanations for Regulatory Compliance in Social Media Influencer Marketing](https://arxiv.org/abs/2510.08111)<br>
  改变提示中可用的营销披露规定，比较对赞助内容的识别准确率与解释引用法律依据的质量。<br>
  法律条款与法定推理 · `D` · [NLLP 2025](https://aclanthology.org/2025.nllp-1.12/) · [GitHub](https://github.com/HaoyangGui/Evaluating-LLM-Generated-Legal-Explanations)

### 2025-09

- 2025-09-26 · [Advancing Natural Language Formalization to First Order Logic with Fine-tuned LLMs](https://arxiv.org/abs/2509.22338)<br>
  在 MALLS、Willow 和 FOLIO 等数据上检验给定谓词列表等训练策略能否提高规则形式化的准确性。<br>
  形式逻辑与语义转换 · `M` `D`

- 2025-09-23 · [Rule Encoding and Compliance in Large Language Models: An Information-Theoretic Analysis](https://arxiv.org/abs/2510.05106)<br>
  改变系统提示中的规则编码，分析其对注意力和遵守规则行为的影响。<br>
  显式规则与多步执行 · `D`

- 2025-09-22 · [Robustness of Neurosymbolic Reasoners on First-Order Logic Problems](https://arxiv.org/abs/2509.17377)<br>
  对一阶逻辑题改变单个谓词或互换常量角色，检查神经符号推理能否跟随语义变化。<br>
  形式逻辑与语义转换 · `D` · [ALTA 2025](https://aclanthology.org/2025.alta-main.1/)

- 2025-09-16 · [Large Language Models Imitate Logical Reasoning, but at what Cost?](https://arxiv.org/abs/2509.12645)<br>
  跨三个模型发布时间点比较 PrOntoQA 答题准确率，以及推理能否忠实遵循示范给定的证明策略。<br>
  演绎证明与逐步验证 · `D` · [AJCAI 2025](https://doi.org/10.1007/978-981-95-4969-6_7)

- 2025-09-03 · **InAbHyD** · [Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning](https://arxiv.org/abs/2509.03345)<br>
  给定不完整的一阶逻辑世界和观测，同时衡量补全假设的正确性与简约性。<br>
  溯因与缺失前提 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2439/) · [GitHub](https://github.com/byrantwithyou/inabhyd)

- 2025-09-01 · **CSR / COS** · [Causal Consistency Regularization: Training Verifiably Sensitive Reasoning in Large Language Models](https://arxiv.org/abs/2509.01544)<br>
  用反事实敏感性正则化约束中间推导与结果的关系，测量逻辑扰动后答案是否相应变化。<br>
  演绎证明与逐步验证 · `M` `D`

### 2025-08

- 2025-08-31 · [Analysis of Error Sources in LLM-based Hypothesis Search for Few-Shot Rule Induction](https://arxiv.org/abs/2509.01016)<br>
  比较少样本规则归纳中的假设搜索与直接程序生成，分析候选假设生成阶段的错误来源。<br>
  规则归纳与交互发现 · `D`

- 2025-08-19 · [Generics and Default Reasoning in Large Language Models](https://arxiv.org/abs/2508.13718)<br>
  用二十种涉及泛称概括的可撤销推理模式，检验模型能否在例外出现时调整判断。<br>
  默认、例外与义务逻辑 · `B` `D`

- 2025-08 · [In the Mood for Inference: Logic-Based Natural Language Inference with Large Language Models](https://aclanthology.org/2025.naloma-1.4/)<br>
  让模型以元提示抽取逻辑表示后交由 Prover9 推理，并单独测量注入常识公理的影响。<br>
  形式逻辑与语义转换 · `M` `D` · NALOMA 2025

### 2025-07

- 2025-07-31 · **Rule2Text** · [Rule2Text: A Framework for Generating and Evaluating Natural Language Explanations of Knowledge Graph Rules](https://arxiv.org/abs/2508.10971)<br>
  让模型把知识图谱中挖出的逻辑规则转述为自然语言，结合人工和模型评估语义准确性与幻觉。<br>
  知识图谱与规则挖掘 · `M` `D` · [另版](https://arxiv.org/abs/2507.23740) · [GitHub](https://github.com/idirlab/KGRule2NL)

- 2025-07-11 · [Using Large Language Models for Legal Decision-Making in Austrian Value-Added Tax Law: A Comparative Study](https://arxiv.org/abs/2507.08468)<br>
  对照教材案例与税务咨询实例，比较微调和检索增强对奥地利及欧盟增值税规则适用的影响。<br>
  法律条款与法定推理 · `D` · [Journal of Business Analytics 2026](https://www.tandfonline.com/doi/full/10.1080/2573234X.2026.2720626)

- 2025-07-05 · [LLMs model how humans induce logically structured rules](https://arxiv.org/abs/2507.03876)<br>
  在人类逻辑概念学习实验中比较语言模型和贝叶斯模型，分析二者归纳出的规则有何不同。<br>
  规则归纳与交互发现 · `D` · [Journal of Memory and Language 2026](https://doi.org/10.1016/j.jml.2025.104675)

### 2025-06

- 2025-06-05 · **FineLogic** · [Dissecting Logical Reasoning in LLMs: A Fine-Grained Evaluation and Supervision Study](https://arxiv.org/abs/2506.04810)<br>
  分开评估结果、单步有效性和内部表示，比较自然语言与三种符号监督对长链迁移的影响。<br>
  演绎证明与逐步验证 · `B` `M` `D` · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.926/) · [GitHub](https://github.com/YujunZhou/FineLogic)

### 2025-05

- 2025-05-30 · [Reasoning Can Hurt the Inductive Abilities of Large Language Models](https://arxiv.org/abs/2505.24225)<br>
  在四类隐藏规则游戏中对照直接作答与思维链推理，发现部分模型的规则归纳表现会因显式推理下降。<br>
  规则归纳与交互发现 · `B` `D` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/94f087ae1cc87511d7b098359fc4eaae-Abstract-Conference.html)

- 2025-05-26 · [Large Language Models' Reasoning Stalls: An Investigation into the Capabilities of Frontier Models](https://arxiv.org/abs/2505.19676)<br>
  在 PrOntoQA 的 Steamroller 问题上比较模型遵循前向链式等自动证明策略的能力。<br>
  演绎证明与逐步验证 · `D`

- 2025-05-22 · **FormalEval** · [Do Large Language Models Excel in Complex Logical Reasoning with Formal Language?](https://arxiv.org/abs/2505.16998)<br>
  比较不同形式语言和推理轨迹的迁移效果，筛选训练样本以提升小模型跨表示泛化能力。<br>
  形式逻辑与语义转换 · `M` `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.855/) · [GitHub](https://github.com/jiangjin1999/FormalEval)

- 2025-05-19 · [A Reality Check of Language Models as Formalizers on Constraint Satisfaction Problems](https://arxiv.org/abs/2505.13252)<br>
  在四个约束基准上比较直接求解与翻译成两种形式语言再求解的差异。<br>
  逻辑谜题与约束满足 · `D`

- 2025-05-18 · [Mitigating Content Effects on Reasoning in Language Models through Fine-Grained Activation Steering](https://arxiv.org/abs/2505.12189)<br>
  在三段论中定位与形式有效性和语义可信度有关的层，通过推理时激活干预削弱内容偏差。<br>
  三段论与内容偏差 · `M` `D` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40617/44578)

### 2025-04

- 2025-04-07 · [Do Large Language Models Truly Grasp Addition? A Rule-Focused Diagnostic Using Two-Integer Arithmetic](https://arxiv.org/abs/2504.05262)<br>
  借助交换律、数字符号重映射和长度变化，诊断模型能否在表面形式变化时保持加法规则。<br>
  规则归纳与交互发现 · `B` `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.681/) · [GitHub](https://github.com/kuri-leo/llm-arithmetic-diagnostic)

### 2025-03

- 2025-03-26 · [Abductive Reasoning with Syllogistic Forms in Large Language Models](https://arxiv.org/abs/2603.06428)<br>
  把三段论改为给定大前提和结论反推小前提的任务，分析模型选择解释时的偏差。<br>
  溯因与缺失前提 · `B` `D` · [HAR 2024](https://doi.org/10.1007/978-3-031-84595-6_1) · [GitHub](https://github.com/kmineshima/abduction-syllogism-llm)

- 2025-03-02 · [Evidence of conceptual mastery in the application of rules by Large Language Models](https://arxiv.org/abs/2503.00992)<br>
  设置规则字面意义与制定目的相冲突的情景，对照人类与语言模型判断。<br>
  显式规则与多步执行 · `D`

### 2025-02

- 2025-02-27 · [Emergent Symbolic Mechanisms Support Abstract Reasoning in Large Language Models](https://arxiv.org/abs/2502.20332)<br>
  在 Llama 3 70B 中定位把符号抽象、序列归纳与变量值检索串联起来的注意力头。<br>
  规则归纳与交互发现 · `D` · [ICML 2025](https://proceedings.mlr.press/v267/yang25c.html)

- 2025-02-24 · **EPF / EPR** · [Entailment-Preserving First-order Logic Representations in Natural Language Entailment](https://arxiv.org/abs/2502.16757)<br>
  将形式化质量定义为能否保留自然语言蕴含关系，设计无需参考公式的评估指标。<br>
  形式逻辑与语义转换 · `B` `D` · [ACL 2025](https://aclanthology.org/2025.acl-long.286/)

- 2025-02-24 · [Intermediate Languages Matter: Formal Choice Drives Neurosymbolic LLM Reasoning](https://arxiv.org/abs/2502.17216)<br>
  固定自然语言任务并切换四种形式语言，分解中间表示对语法有效性和语义正确性的影响。<br>
  形式逻辑与语义转换 · `D`

- 2025-02-22 · **Robust Rule Induction / SRR** · [Patterns Over Principles: The Fragility of Inductive Reasoning in LLMs under Noisy Observations](https://arxiv.org/abs/2502.16169)<br>
  引入带噪示例，分别测量答案准确率与规则一致性，用多样化采样和执行反馈修订假设。<br>
  规则归纳与交互发现 · `B` `M` `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1006/) · [GitHub](https://github.com/lcy2723/Robust-Rule-Induction)

- 2025-02-16 · **LogiDynamics** · [LogiDynamics: Unraveling the Dynamics of Inductive, Abductive and Deductive Logical Inferences in LLM Reasoning](https://arxiv.org/abs/2502.11176)<br>
  在类比题上控制模态、难度和答案形式，对比直接归纳与先溯因再演绎的推理流程。<br>
  规则归纳与交互发现 · `B` `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1045/) · [GitHub](https://github.com/HKUST-KnowComp/LogiDynamics)

- 2025-02-04 · [Investigating the Robustness of Deductive Reasoning with Large Language Models](https://arxiv.org/abs/2502.04352)<br>
  生成七组含噪声或反事实陈述的扰动数据，对比直接推理与自动形式化方法的鲁棒性。<br>
  形式逻辑与语义转换 · `B` `D` · [ECAI 2025](https://doi.org/10.3233/FAIA251007)

- 2025-02-03 · **ZebraLogic** · [ZebraLogic: On the Scaling Limits of LLMs for Logical Reasoning](https://arxiv.org/abs/2502.01100)<br>
  由约束满足问题生成逻辑网格题，按搜索空间与复杂度检查推理扩展性。<br>
  逻辑谜题与约束满足 · `B` `D` · [ICML 2025](https://proceedings.mlr.press/v267/lin25i.html) · [Dataset](https://huggingface.co/datasets/allenai/ZebraLogicBench)

## 2024

### 2024-12

- 2024-12-20 · [Can Input Attributions Explain Inductive Reasoning in In-Context Learning?](https://arxiv.org/abs/2412.15628)<br>
  让大多数示例同时符合多个规则，检验归因方法能否找出唯一消除歧义的关键示例。<br>
  规则归纳与交互发现 · `B` `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1092/) · [GitHub](https://github.com/muyo8692/input-attribution-icl)

- 2024-12-18 · [On the Role of Model Prior in Real-World Inductive Reasoning](https://arxiv.org/abs/2412.13645)<br>
  通过删除示例与翻转标签，区分模型先验和上下文证据对自然语言假设生成的贡献。<br>
  规则归纳与交互发现 · `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.534/)

- 2024-12-12 · **RuleArena** · [RuleArena: A Benchmark for Rule-Guided Reasoning with LLMs in Real-World Scenarios](https://arxiv.org/abs/2412.08972)<br>
  在航空行李、NBA 交易和税务文本上分别考察定位适用规则、组合条件与计算数值。<br>
  显式规则与多步执行 · `B` `D` · [ACL 2025](https://aclanthology.org/2025.acl-long.27/) · [GitHub](https://github.com/SkyRiver-2000/RuleArena)

- 2024-12 · [A Closer Look at Tool-based Logical Reasoning with LLMs: The Choice of Tool Matters](https://aclanthology.org/2024.alta-1.4/)<br>
  对比不同符号求解器及其输入语言，检查神经符号推断表现有多少取决于工具选择。<br>
  形式逻辑与语义转换 · `D` · ALTA 2024

### 2024-11

- 2024-11-26 · [Meaningless is better: hashing bias-inducing words in LLM prompts improves performance in logical reasoning and statistical learning](https://arxiv.org/abs/2411.17304)<br>
  用无意义标识符掩去可能诱发偏差的词，检验外部知识线索对逻辑判断的干扰。<br>
  形式逻辑与语义转换 · `M` `D`

- 2024-11-06 · [A Implies B: Circuit Analysis in LLMs for Propositional Logical Reasoning](https://arxiv.org/abs/2411.04105)<br>
  在需要组合多条事实的最小命题任务中定位模型回路，检验推理子步骤是否沿网络层依次完成。<br>
  演绎证明与逐步验证 · `D`

### 2024-10

- 2024-10-30 · **Knights and Knaves** · [On Memorization of Large Language Models in Logical Reasoning](https://arxiv.org/abs/2410.23123)<br>
  动态生成骑士与无赖谜题，用轻微改写测量模型记忆训练实例和泛化推理的差异。<br>
  形式逻辑与语义转换 · `B` `D` · [IJCNLP-AACL 2025](https://aclanthology.org/2025.ijcnlp-long.148/) · [Project](https://memkklogic.github.io)

- 2024-10-22 · [Learning Mathematical Rules with Large Language Models](https://arxiv.org/abs/2410.16973)<br>
  以分配律和方程化简等规则合成微调数据，测试模型能否把所学规则迁移到应用题。<br>
  规则归纳与交互发现 · `M` `D` · [NeurIPS MATH-AI Workshop 2024](https://openreview.net/pdf?id=tIlDF5B6T4)

- 2024-10-21 · **RULEBREAKERS** · [RULEBREAKERS: Challenging LLMs at the Crossroads between Formal Logic and Human-like Reasoning](https://arxiv.org/abs/2410.16502)<br>
  构造形式推演与人类常识判断相冲突的情况，比较模型遵循两种推理依据的表现。<br>
  默认、例外与义务逻辑 · `B` `D` · [ICML 2025](https://proceedings.mlr.press/v267/chan25a.html)

- 2024-10-16 · [Benchmarking Defeasible Reasoning with Large Language Models -- Initial Experiments and Future Directions](https://arxiv.org/abs/2410.12509)<br>
  将可废止逻辑推理器的基准转成文本，评估语言模型处理不同例外和冲突模式的能力。<br>
  默认、例外与义务逻辑 · `B` `D`

- 2024-10-12 · **MIRAGE** · [MIRAGE: Evaluating and Explaining Inductive Reasoning Process in Language Models](https://arxiv.org/abs/2410.09542)<br>
  分别检查归纳出的规则与新样例答案，揭示模型可借邻近样例答对却未恢复正确规则。<br>
  规则归纳与交互发现 · `B` `D` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b782a3462ee9d566291cff148333ea9b-Abstract-Conference.html) · [GitHub](https://github.com/BugMakerzzz/mirage)

### 2024-09

- 2024-09-24 · [Strategies for Improving NL-to-FOL Translation with LLMs: Data Generation, Incremental Fine-Tuning, and Verification](https://arxiv.org/abs/2409.16461)<br>
  按类型分析一阶逻辑翻译错误，研究生成训练数据、增量微调和验证对错误修复的影响。<br>
  形式逻辑与语义转换 · `M` `D` · [GitHub](https://github.com/RamyaKeerthy/Translation-NL2FOL)

- 2024-09-13 · [Safeguarding Decentralized Social Media: LLM Agents for Automating Community Rule Compliance](https://arxiv.org/abs/2409.08963)<br>
  以不同社群的独立规则为依据，测试智能体判断帖子违规和适应社群差异的能力。<br>
  智能体、流程与政策合规 · `M` `D`

- 2024-09-12 · [Learning Rules from KGs Guided by Language Models](https://arxiv.org/abs/2409.07869)<br>
  用预训练语言模型辅助排序从不完整知识图谱学得的规则，考察统计置信度受事实缺失影响时的收益。<br>
  知识图谱与规则挖掘 · `M` `D` · [Computing Conference 2025](https://doi.org/10.1007/978-3-031-92602-0_20) · [GitHub](https://github.com/pzh97/Learning-Rules-from-KGs-Guided-by-Language-Models)

### 2024-08

- 2024-08-16 · [Reasoning Circuits in Language Models: A Mechanistic Interpretation of Syllogistic Inference](https://arxiv.org/abs/2408.08590)<br>
  用两种干预方法研究三段论中抑制中项的回路，并检验编码常识的注意力头如何影响结论。<br>
  三段论与内容偏差 · `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.525/) · [GitHub](https://github.com/neuro-symbolic-ai/Mechanistic-Interpretation-Syllogism)

- 2024-08-08 · **NeuBAROCO** · [Exploring Reasoning Biases in Large Language Models Through Syllogism: Insights from the NeuBAROCO Dataset](https://arxiv.org/abs/2408.04403)<br>
  用源自心理学实验的英日双语三段论，比较模型与人类的信念偏差及其他错误。<br>
  三段论与内容偏差 · `B` `D` · [ACL Findings 2024](https://aclanthology.org/2024.findings-acl.950/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

### 2024-07

- 2024-07-31 · **SolverLearner** · [Inductive or Deductive? Rethinking the Fundamental Reasoning Abilities of LLMs](https://arxiv.org/abs/2408.00114)<br>
  让语言模型从样例推断函数，将执行交给外部求解过程，以隔离归纳和演绎错误。<br>
  规则归纳与交互发现 · `M` `D`
