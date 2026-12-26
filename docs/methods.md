# 规则推理方法

[首页](../README.md) · [基准](benchmarks.md) · [方法](methods.md) · [分析](analysis.md) · [归纳](induction.md) · [全部](all.md)

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- [Towards Optimal Rule-Compliant Legal Decisions: Pairing Large Language Models with Numerical Solvers](https://arxiv.org/abs/2612.38286)<br>
  将法律资源分配规则译为整数约束，检验方案是否合规且最优。

- [When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory in Evolving Environments](https://arxiv.org/abs/2612.38409) · [GitHub](https://github.com/dududuck00/agent-memory-boundaries)<br>
  税法或行李条款改动后，怎样只更新受影响的记忆？

- [WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR](https://arxiv.org/abs/2612.32032)<br>
  修改验算程序中的一条规则，找出能重现错答的改法，再据此出题。

- [Reconstructing Corporate Climate Disclosure Scores from Public Rules and Coarse Labels](https://arxiv.org/abs/2612.22546)<br>
  将气候披露评分细则编译成图，结合模型核验的证据逐级估分。

- [ChEBI2Logic: Natural Language to Logic Translation for Chemical Classification](https://arxiv.org/abs/2612.15625)<br>
  将化学类别定义译成逻辑规则，自动验证并用于分子分类。

- [Which Rules Govern Which Actions: Specification Modeling of Agent Skills](https://arxiv.org/abs/2612.14628)<br>
  从技能文档提取声明的规则，判定每个外部动作受哪些条件约束。

- [Don't prompt, graph it: Reliable SOP compliance via workflow graphs](https://www.amazon.science/publications/dont-prompt-graph-it-reliable-sop-compliance-via-workflow-graphs)<br>
  让模型将操作规程译为分支图，再由规则引擎按个案条件执行。

### 2026-11

- [Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Data](https://arxiv.org/abs/2611.33303)<br>
  按指定推理规则核验最短证明，生成无法绕过关键步骤的训练题。

- [Refining and Aligning Clinical Reasoning with Health Guidelines via Formal Constraints](https://arxiv.org/abs/2611.32247)<br>
  将临床指南中的条件和排除项形式化，用四值推理匹配不完整病历。

- [Aligning Judge Models to Be Logically Consistent Multi-Rule Interpreters](https://arxiv.org/abs/2611.29975) · [GitHub](https://github.com/princeton-polaris-lab/inconsistent-judges) · [数据](https://huggingface.co/datasets/ai-law-society-lab/inconsistent-judges)<br>
  将条款单独和合并交给裁判模型，训练它对同一违规行为给出一致判断。

### 2026-10

- [Constraint Dependency Graph Retrieval for Compliance Detection on Long SKILL Documents](https://arxiv.org/abs/2611.01042)<br>
  沿规程中的前提依赖补全必查条款，再据此判定操作是否合规。

- [Deogen: Automatic Benchmark Generation for Reasoning over Policies](https://arxiv.org/abs/2610.38687)<br>
  把政策转为决策树，沿完整和截断路径生成可裁决与信息不足的题目。

- [Latent Decision Flow Rewards for Clinical Guideline Reasoning](https://arxiv.org/abs/2610.38709) · [GitHub](https://github.com/mims-harvard/GUIDER)<br>
  以多条合规的临床决策路径训练模型，并用结论正误约束过程奖励。

- [From Clinical Judgment to Checkable Rules: Clinician-Led Guardrails for Mental-Health Chatbots](https://arxiv.org/abs/2610.30690)<br>
  用四项安全规则逐一复核模型的判断，追查它在哪些条件上误判。

- [Spinning Straw into Gold: Small Amounts of Synthetic Derivations Improve Reasoning in Instruction-Tuned Models](https://arxiv.org/abs/2612.04365) · [GitHub](https://github.com/Thiggel/Spinning-Straw-into-Gold) · [模型](https://huggingface.co/collections/flaitenberger/spinning-straw-into-gold-6b05f61d73d00487840ef9a6)<br>
  程序生成多跳蕴含链，检验微调后的模型能否反复应用肯定前件规则。

- [AgenTest: Mining Business Rules to Test LLM Agents for Business Logic Bugs](https://arxiv.org/abs/2610.28116)<br>
  提取业务规则并构造满足其前提的情境，逐条核验实际操作后果。

- [More Reasoning Is Not Always Better: Executing Clinical Guidelines with LLMs and Rules](https://arxiv.org/abs/2610.15912)<br>
  让模型从病历提取患者状态，再按临床指南条件执行治疗决策。

- [NOMOS: Compiling Written Policies into Statically Verified Tool-Call Gates for LLM Agents](https://arxiv.org/abs/2610.11030)<br>
  把书面政策编译成工具调用的前置条件，静态排查规则绑定错误。

- [Cascade-Balanced Optimization: Learning to Interact with Rules for E-commerce Relevance Modeling](https://arxiv.org/abs/2612.22992)<br>
  让模型为搜索词与商品选择适用的电商规则，再依据条文分步判定相关性。

- [ARCCS: An Automated Regulatory Compliance Checking System](https://arxiv.org/abs/2610.01345) · [GitHub](https://github.com/geofila/ARCCS)<br>
  将监管条文拆成单项义务，逐项检索文档证据并判断是否合规。

- [Internalizing Negation-Gated Logical Rules into LLMs for Document-Level Relation Extraction](https://aclanthology.org/2026.findings-emnlp.2463/) · [GitHub](https://github.com/hyeyoon100/GLINT)<br>
  在模型关系预测中加入带否定条件的逻辑规则，抑制缺乏证据的推断。

- [PercepLog-0: LLM-Augmented Backward Chaining for Legal Reasoning](https://aclanthology.org/2026.findings-emnlp.2099/) · [GitHub](https://github.com/HLR/PercepLog)<br>
  用后向推理追溯法条成立所需前提，让模型执行变量代换与合一。

- [Selective Compliance in Financial Rule Reasoning: A Solver-Verified Chinese Benchmark and Empirical Analysis](https://aclanthology.org/2026.finnlp-1.44/)<br>
  以形式逻辑核验金融新规下的答案，检验模型能否区分适用条款与干扰条款。

- [SOLID: Infusing Symbolic Logic into LLMs via Dual-Verified Backward Reasoning](https://aclanthology.org/2026.emnlp-main.1528/) · [GitHub](https://github.com/ejie22/SOLID)<br>
  从目标反查规则所需前提，用符号引擎生成的逆向推导轨迹微调模型。

### 2026-09

- [Is This Evidence Decision-Critical? Learning to Verify Rule-Governed Decisions](https://arxiv.org/abs/2609.39608)<br>
  每次只改一项证据，训练模型判断它是否足以改变裁决。

- [Can a Cacheable Decision Model Follow Rules?](https://arxiv.org/abs/2609.37832) · [GitHub](https://github.com/AltSlate-Labs/certo-rules-or-reuse)<br>
  将候选动作单独编码，检验模型能否随规则变化改选动作。

- [Learning to Prove, Not Just to Answer: Reinforcement Learning from Formal Verification for Natural-Language Logical Reasoning](https://arxiv.org/abs/2609.37203)<br>
  训练时核对每步所用规则的前提、变量代换和结论，再沿证明依赖分配奖励。

- [RGDT-Bench: Benchmarking LLM Reasoning for Rule-Governed Decisions and Their Justifications](https://arxiv.org/abs/2609.34455)<br>
  逐项核对决策依据，用条件级标注训练奖励模型。

- [SemTree: Judge-Aware Semantic Decision Trees for Inspectable and Repairable Rule Decisions](https://arxiv.org/abs/2610.13999)<br>
  让模型在决策树中逐项判断条件、豁免和信息缺失，并定位错误分支。

- [Code-as-Auditor: Executable Compliance Reasoning via Regulation-to-Code](https://arxiv.org/abs/2609.19199)<br>
  将隐私法规转成决策树，逐项提出事实与反事实问题核验证据。

- [Accountable AI with Grounded, Faithful, Consistent, Actionable Rationales: A Case Study in Clinical Trial Matching with VERDICT](https://arxiv.org/abs/2609.03366) · [GitHub](https://github.com/stanford-oval/clinical-trial-matching)<br>
  将临床试验入选条件译为逻辑约束，用求解器判定资格并识别关键事实。

### 2026-08

- [SymbolLKG: Towards Verifiable Logical Reasoning via Logical Knowledge Graph and Symbolic Solvers](https://arxiv.org/abs/2608.26836)<br>
  把文本规则和约束建成依赖图，检索相关规则并调用符号求解器推断。

- [Beyond Factual Knowledge: Benchmarking and Learning Step-Level Procedural Rule Reasoning in Large Language Models](https://arxiv.org/abs/2608.22753) · [GitHub](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge)<br>
  在每一步重新检索可用规则，比较单条、并行和多跳执行。

- [PolicyGuide: From Guarding One Action to Guiding the Whole Workflow for Policy-Compliant LLM Agents](https://arxiv.org/abs/2608.19861)<br>
  将客服政策编成分支图，逐轮核验资格证据、用户确认和动作授权。

- [Rule-Compliant Visual Spatial Planning for Multimodal Large Language Models](https://arxiv.org/abs/2608.20237) · [GitHub](https://github.com/oceanflowlab/RuleMaze)<br>
  在迷宫中加入陌生的通行规则，检查模型规划的每一步能否通行。

- [Policy-as-logic for robust reasoning over rules](https://arxiv.org/abs/2608.11905)<br>
  模型从案例抽取事实，交给答案集求解器执行税务和行李条款。

- [Benchmarking and Enhancing LLMs for Rule-Intensive Review of National Standard Documents](https://arxiv.org/abs/2608.06312)<br>
  按国家标准编写规则构造文档错误，让模型定位违规措辞与跨节冲突。

### 2026-07

- [Reasoning to Regulate: Chain-of-Thought for Traffic Rule Understanding](https://arxiv.org/abs/2607.24199)<br>
  训练视觉语言模型结合车道布局，判断交通标志的规则适用于哪些车道。

- [Confidently Wrong: Exception Chain Collapse in Frontier LLM Rule Evaluation](https://arxiv.org/abs/2607.23386) · [GitHub](https://github.com/Aethis-ai/confidently-wrong-benchmark)<br>
  以资格审查测试嵌套例外，比较直接作答与求解器执行模型所写规则。

- [Reason Popper-ly: Patching In-Context Reasoning with Inductive Logic Programming](https://arxiv.org/abs/2607.23019)<br>
  用亲属关系组合规则逐步检查模型推导，纠正错误后让模型续推。

- [Euclid-MCP: A Model Context Protocol Server for Deterministic Logical Reasoning via Prolog](https://arxiv.org/abs/2607.21412) · [GitHub](https://github.com/meob/Euclid-MCP)<br>
  让模型将合规规则写成霍恩子句，调用 Prolog 推导并回查证明。

- [NormWorlds-CF: Solver-Verified Counterfactual Normative Reasoning with Metamorphic-Relation GRPO](https://arxiv.org/abs/2607.03957)<br>
  成对修改规范和事实，按两次裁决应否一致给强化学习奖励。

- [Guidelines as Environments: A World Model Approach to Rule Following](https://aclanthology.org/2026.acl-long.741/)<br>
  跟踪一条指南如何触发或取消另一条，比较不同回复的后果。

- [Leibniz: Theory-of-Mind Driven Neuro-Symbolic Logical Reasoning via Multi-Agent Collaboration](https://aclanthology.org/2026.acl-long.924/)<br>
  双智能体分别依据规则扩展已有命题、从待证目标回溯前提。

- [Thinking in Schemas: Robust Syllogistic Reasoning in LLMs](https://aclanthology.org/2026.acl-long.1897/)<br>
  让模型先选出匹配前提的三段论规则，再代入具体词项推断。

### 2026-06

- [PolicyGuard: From Organizational Policies to Neuro-Symbolic Compliance Review Engines](https://arxiv.org/abs/2606.32004)<br>
  将保密协议审查条款拆成事实问题和关系规则，据文档证据判定合规性。

- [PolicyGuard: A Dialogue-Grounded Sub-Agent Verifier for Policy Adherence in LLM Agents](https://arxiv.org/abs/2606.29225)<br>
  结合客服对话逐项检查保险告知、事先查询和用户确认等授权条件。

- [Natural-Language Policies to Executable Decisions: An Interpretable Large Language Model Framework](https://arxiv.org/abs/2608.26124)<br>
  将旅游定价政策归纳为条件树，按订单选择适用分支并计算价格。

- [Neurosymbolic Clinical Trial Matching via LLM-Driven Abduction and Logical Verification](https://arxiv.org/abs/2606.20895)<br>
  大模型将入组标准形式化并推测病例缺失信息，再用约束求解器判定资格。

- [Automating Geometry-Intensive Compliance Checking in BIM: Graph-Based Semantic Reasoning Framework](https://arxiv.org/abs/2606.12065)<br>
  让模型连接消防规范与建筑构件的空间关系，核验结构是否满足几何要求。

- [From Statute to Control Flow: Span-Grounded Deontic Trees for Defeasible Scope Parsing](https://arxiv.org/abs/2606.08932) · [GitHub](https://github.com/AlexJJJChen/NormBench)<br>
  把中英文法条解析成可追溯到原文的条件树，检查模型遗漏的嵌套例外。

- [Beyond Single-Policy: Evaluating Composed Organization-Specific Policy Alignment in LLM Chatbots](https://arxiv.org/abs/2606.04394)<br>
  构造同时触发多条组织政策的请求，逐项检查回复应包含与应避免的内容。

- [DAR: Deontic Reasoning with Agentic Harnesses](https://arxiv.org/abs/2606.05009) · [GitHub](https://github.com/guangyaodou/harbor-deonticbench) · [数据](https://huggingface.co/datasets/gydou/DeonticBench)<br>
  让模型在推理时按需查阅法条，追踪跨条款引用。

### 2026-05

- [MedGuideX: Internalizing Decision Logic from Executable Guidelines into Large Language Models for Clinical Reasoning](https://arxiv.org/abs/2605.26567)<br>
  从可执行的临床指南生成事实与反事实样例，训练模型根据条件变化调整结论。

- [Which Changes Matter? Towards Trustworthy Legal AI via Relevance-Sensitive Evaluation and Solver-Grounded Reasoning](https://arxiv.org/abs/2605.26530)<br>
  改动案件关键或无关事实，借助求解器核验模型是否依据法条改变结论。

- [Symbolic-Neural Soft-Logic Reasoning: Towards Robust and Verifiable Thinking Chains via Cooperative Evolution](https://arxiv.org/abs/2605.25618)<br>
  按待证结论检索匹配的条件规则，再将前件拆成子目标逐层回溯。

- [Learning to Reason Efficiently with A\* Post-Training](https://arxiv.org/abs/2605.24597)<br>
  用 A\* 生成的证明训练模型选择前提已满足的规则，减少冗余推导。

- [LPG: Balancing Efficiency and Policy Reasoning in Latent Policy Guardrails](https://arxiv.org/abs/2605.17329) · [GitHub](https://github.com/SaFo-Lab/Latent_Policy_Guard)<br>
  训练模型按临时给定的安全条款判定违规，并删除触发条款检查结论翻转。

- [A Deterministic Agentic Workflow for HS Tariff Classification: Multi-Dimensional Rule Reasoning with Interpretable Decisions](https://arxiv.org/abs/2605.14857)<br>
  依据材料、功能与整件优先等归类规则，分阶段核对商品的关税编码。

### 2026-04

- [LLMs as ASP Programmers: Self-Correction Enables Task-Agnostic Nonmonotonic Reasoning](https://arxiv.org/abs/2604.27960) · [GitHub](https://github.com/azreasoners/llm-asp-programmer)<br>
  将默认规则与例外写成答案集程序，按求解反馈修正译文。

- [Escaping the Agreement Trap: Defensibility Signals for Evaluating Rule-Governed AI](https://arxiv.org/abs/2604.20972)<br>
  让模型按社区规则的层级核验给定审核决定能否成立，并量化歧义。

- [PolicyBank: Evolving Policy Understanding for LLM Agents](https://arxiv.org/abs/2604.15505)<br>
  人为删改工具授权条款，让模型根据纠错反馈补全权限条件。

- [CompliBench: Benchmarking LLM Judges for Compliance Violation Detection in Dialogue Systems](https://arxiv.org/abs/2604.12312) · [GitHub](https://github.com/UCSB-NLP-Chang/CompliBench)<br>
  在多轮客服对话中注入已知违规行为，训练模型定位违反的条款与轮次。

### 2026-03

- [Learning to Generate Formally Verifiable Step-by-Step Logic Reasoning via Structured Formal Intermediaries](https://arxiv.org/abs/2603.29500)<br>
  要求模型逐步列出依赖、推理规则与结论，按整条推导的核验结果给奖。

- [Solver-Aided Verification of Policy Compliance in Tool-Augmented LLM Agents](https://arxiv.org/abs/2603.20449)<br>
  让模型将工具调用政策编成逻辑约束，交由求解器核验当前状态与调用参数。

- [FinRule-Bench: A Benchmark for Joint Reasoning over Financial Tables and Principles](https://arxiv.org/abs/2603.11339)<br>
  给定财务报表和会计原则，测试模型能否识别违规原则并定位多处错项。

- [PRECEPT: Planning Resilience via Experience, Context Engineering & Probing Trajectories A Unified Framework for Test-Time Adaptation with Compositional Rule Learning and Pareto-Guided Prompt Evolution](https://arxiv.org/abs/2603.09641) · [GitHub](https://github.com/arash-shahmansoori/precept-framework)<br>
  智能体按条件精确检索和组合物流操作规则，根据冲突更新失效规则。

- [DriveCombo: Benchmarking Compositional Traffic Rule Reasoning in Autonomous Driving](https://arxiv.org/abs/2603.01637)<br>
  把交通规则转成动态道路场景，逐级测试多项规则同时适用和冲突时的判断。

### 2026-01

- [A Balanced Neuro-Symbolic Approach for Commonsense Abductive Logic](https://arxiv.org/abs/2601.18595)<br>
  大模型提出并评估缺失的常识蕴含规则，逐步补入求解器完成证明。

- [Improving Chain-of-Thought for Logical Reasoning via Attention-Aware Intervention](https://arxiv.org/abs/2601.09805) · [GitHub](https://github.com/phuongnm94/aai_for_logical_reasoning)<br>
  对规则编号和正文之间的注意力做干预，缓解长链推导时规则内容丢失。

- [From Policy to Logic for Efficient and Interpretable Coverage Assessment](https://arxiv.org/abs/2601.01266)<br>
  检索医疗保险条款并拆成事实和规则，通过符号推理判断是否符合承保条件。

## 2025

### 2025-12

- [Logic Sketch Prompting (LSP): A Deterministic and Interpretable Prompting Method](https://arxiv.org/abs/2512.22258)<br>
  将用药条件拆成带类型的变量和确定性判断步骤，核对药理规则是否满足。

- [A Rule-Aware Prompt Framework for Structured Numeric Reasoning in Cyber-Physical Systems](https://arxiv.org/abs/2512.12794)<br>
  将电网运行规则与标准化测量值分开提示，让模型按给定判据识别异常。

- [Conflict-Aware Fusion: Mitigating Logic Inertia in Large Language Models via Structured Cognitive Priors](https://arxiv.org/abs/2512.06393) · [GitHub](https://github.com/14H034160212/lemo)<br>
  删掉必要或冗余规则，检验模型能否只在答案应变时改判。

- [Personalizing Agent Privacy Decisions via Logical Entailment](https://arxiv.org/abs/2512.05065)<br>
  结合模型和逻辑蕴含规则，判断用户既往授权能否推出新数据请求的许可。

- [Guideline-Based Medical Reasoning in LLMs](https://arxiv.org/abs/2512.03838)<br>
  按重症评分指南和本地例外生成推导链，训练模型从临床指标计算评分。

### 2025-11

- [LLM-Assisted Formalization Enables Deterministic Detection of Statutory Inconsistency in the Internal Revenue Code](https://arxiv.org/abs/2511.11954) · [GitHub](https://github.com/borchuluun/section121-inconsistency-detection)<br>
  将美国税法第121条的不同解释形式化，用逻辑程序找出条款冲突的情形。

- [Judging by the Rules: Compliance-Aligned Framework for Modern Slavery Statement Monitoring](https://arxiv.org/abs/2511.07803) · [GitHub](https://github.com/mila-studios/aims-alignment)<br>
  对照法定披露义务核验企业反奴役声明，用逐条审核反馈训练合规模型。

- [CLEAR: A Framework Enabling Large Language Models to Discern Confusing Legal Paragraphs](https://aclanthology.org/2025.findings-emnlp.475/)<br>
  让模型提炼易混刑法条款的区别，再对照犯罪事实判定适用的具体款项。

- [MultiLogicNMR(er): A Benchmark and Neural-Symbolic Framework for Non-monotonic Reasoning with Multiple Extensions](https://aclanthology.org/2025.emnlp-main.927/) · [GitHub](https://github.com/sysulic/MultiLogicNMRer)<br>
  给定事实和默认规则，区分必然成立和仅在部分推法下成立的结论。

### 2025-10

- [GraphCompliance: Structure-Aware Regulatory Compliance through Policy-Context Graph Alignment](https://arxiv.org/abs/2510.26309) · [GitHub](https://github.com/CHUNG-JiSeong/GraphCompliance)<br>
  分别构建政策图和事实图，将条款条件与涉事主体、事件逐一对齐后判断合规性。

- [Aligning Large Language Models with Procedural Rules: An Autoregressive State-Tracking Prompting for In-Game Trading](https://arxiv.org/abs/2510.25014)<br>
  记录上轮交易状态，检查成交前是否经过最终确认。

- [Policy-Aware Generative AI for Safe, Auditable Data Access Governance](https://arxiv.org/abs/2510.23474)<br>
  对照访问政策逐步核验身份、数据类别和用途，给出放行、拒绝或附条件批准决定。

- [ActivationReasoning: Logical Reasoning in Latent Activation Spaces](https://arxiv.org/abs/2510.18184)<br>
  把模型激活映射为命题，再用用户给定的蕴含和合取等规则推出新概念。

- [LexChain: Modeling Legal Reasoning Chains for Chinese Tort Case Analysis](https://arxiv.org/abs/2510.17602) · [GitHub](https://github.com/thunlp/LexChain)<br>
  从判例中识别适用法条，按行为、损害、因果和过错四要件认定侵权责任。

- [PricingLogic: Evaluating LLMs Reasoning on Complex Tourism Pricing Tasks](https://arxiv.org/abs/2510.12409) · [GitHub](https://github.com/EIT-NLP/PricingLogic)<br>
  从旅游订单提取计价参数，把多项优惠条款编成程序算出最终价格。

- [Analyzing and Internalizing Complex Policy Documents for LLM Agents](https://arxiv.org/abs/2510.11588)<br>
  按业务分支条件复杂度生成任务，分离条件条款并定向合成预训练数据。

- [LogiNumSynth: Synthesizing Joint Logical-Numerical Reasoning Problems for Language Models](https://arxiv.org/abs/2510.11031) · [GitHub](https://github.com/nju-websoft/LogiNumSynth)<br>
  将条件判断与算术组合成题，分别调节推理和计算难度。

- [Hybrid Models for Natural Language Reasoning: The Case of Syllogistic Logic](https://arxiv.org/abs/2510.09472)<br>
  用扩展三段论分开考查两种操作，组合不同规则和反复使用同一规则。

- [Structuring Reasoning for Complex Rules Beyond Flat Representations](https://arxiv.org/abs/2510.05134)<br>
  按规则依赖关系生成模板，逐项填入证据，再合并裁决。

### 2025-09

- [MuSLR: Multimodal Symbolic Logical Reasoning](https://arxiv.org/abs/2509.25851) · [项目](https://llm-symbol.github.io/MuSLR)<br>
  将三十五种原子规则组合成图文推理链，分模块核验跨模态规则应用。

- [Scaling Policy Compliance Assessment in Language Models with Policy Reasoning Traces](https://arxiv.org/abs/2509.23291)<br>
  生成逐条比对隐私法规与案例的推理链，用于训练及推断时的合规审查。

- [Safety Compliance: Rethinking LLM Safety Reasoning through the Lens of Compliance](https://arxiv.org/abs/2509.22250)<br>
  依据欧盟人工智能法和数据保护条例构造情境，训练模型判断行为合规性。

### 2025-08

- [On Verifiable Legal Reasoning: A Multi-Agent Framework with Formalized Knowledge Representations](https://arxiv.org/abs/2509.00710) · [GitHub](https://github.com/albsadowski/solar)<br>
  先把税法概念和条款形式化，再将案情映射为事实，通过符号推理计算税额。

- [Language Models and Logic Programs for Trustworthy Tax Reasoning](https://arxiv.org/abs/2508.21051) · [GitHub](https://github.com/wjurayj/legal_logic_programs)<br>
  预先将税法编为逻辑程序，检索示例辅助解析纳税事实，再求解应纳税额。

- [Non-Interactive Symbolic-Aided Chain-of-Thought for Logical Reasoning](https://arxiv.org/abs/2508.12425)<br>
  用符号化示范标出事实和规则的编号，引导模型逐步组合前提推出新事实。

### 2025-07

- [Towards Enforcing Company Policy Adherence in Agentic Workflows](https://arxiv.org/abs/2507.16459) · [GitHub](https://github.com/IBM-Labs/tool_guard)<br>
  将航空公司政策编译为工具调用前的检查代码，逐项验证操作是否获准。

- [ChainEdit: Propagating Ripple Effects in LLM Knowledge Editing through Logical Rule-Guided Chains](https://arxiv.org/abs/2507.08427) · [GitHub](https://github.com/NUSTM/ChainEdit)<br>
  将图谱关系规则与模型推断对齐，沿蕴含链同步更新关联事实。

### 2025-06

- [Explainable Rule Application via Structured Prompting: A Neural-Symbolic Approach](https://arxiv.org/abs/2506.16335) · [GitHub](https://github.com/albsadowski/structured-decomposition)<br>
  从证词中识别实体和属性，再用符号规则判定是否构成传闻证据。

- [RuleReasoner: Reinforced Rule-based Reasoning via Domain-aware Dynamic Sampling](https://arxiv.org/abs/2506.08672) · [GitHub](https://github.com/bigai-nlco/RuleReasoner) · [数据](https://huggingface.co/datasets/RuleReasoner/RuleCollection-32K) · [模型](https://huggingface.co/RuleReasoner/RuleReasoner-4B)<br>
  按各领域近期的奖励调整训练题比例，改善跨领域规则推理。

### 2025-05

- [LLM-based HSE Compliance Assessment: Benchmark, Performance, and Advancements](https://arxiv.org/abs/2505.22959)<br>
  在健康安全与环境合规案例中逐步评测争点识别、规则回忆、适用和结论。

- [RLJP: Legal Judgment Prediction via First-Order Logic Rule-enhanced with Large Language Models](https://arxiv.org/abs/2505.21281)<br>
  以一阶逻辑表示裁判规则，用易混案例进行对比学习并调整规则后预测判决。

- [Improve Rule Retrieval and Reasoning with Self-Induction and Relevance ReEstimate](https://arxiv.org/abs/2505.10870)<br>
  先从问题反推可能适用的规则，再用它们检索和重排原文。

### 2025-04

- [LogicTree: Structured Proof Exploration for Coherent and Rigorous Logical Reasoning with Large Language Models](https://arxiv.org/abs/2504.14089) · [GitHub](https://github.com/kang-ml/LogicTree)<br>
  把证明搜索拆为先选规则、再找匹配事实，每步只允许一次推导。

### 2025-03

- [ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning](https://arxiv.org/abs/2503.22738)<br>
  将安全条款提取为按动作组织的概率规则，检索适用规则并核验智能体轨迹。

### 2025-02

- [Towards Robust Legal Reasoning: Harnessing Logical LLMs in Law](https://arxiv.org/abs/2502.17638)<br>
  让模型将保险合同和索赔事实分别编为逻辑表示，再判定具体索赔能否获赔。

- [Large Language Models Meet Symbolic Provers for Logical Reasoning Evaluation](https://arxiv.org/abs/2502.06563) · [GitHub](https://github.com/opendatalab/ProverGen)<br>
  组合一阶逻辑规则与事实，生成逐步可核验的演绎题并用于微调。

### 2025-01

- [Few-shot Policy (de)composition in Conversational Question Answering](https://arxiv.org/abs/2501.11335)<br>
  把政策分解为逻辑图，依据对话逐项赋值，判断是否合规或需要追问。

- [SR-FoT: A Syllogistic-Reasoning Framework of Thought for Large Language Models Tackling Knowledge-based Reasoning Tasks](https://arxiv.org/abs/2501.11599) · [GitHub](https://github.com/RodeWayne/SR-FoT)<br>
  让模型提出一般判据，再主动核实个案事实，按判据得出结论。

## 2024

### 2024-12

- [Aristotle: Mastering Logical Reasoning with A Logic-Complete Decompose-Search-Resolve Framework](https://arxiv.org/abs/2412.16953) · [GitHub](https://github.com/Aiden0526/Aristotle)<br>
  模型拆分事实和规则后搜索互补子句，再按归结规则逐步推导。

### 2024-11

- [Verifiable, Debuggable, and Repairable Commonsense Logical Reasoning via LLM-based Theory Resolution](https://aclanthology.org/2024.emnlp-main.379/)<br>
  用理论归结引入模型补全的常识公理，并在冲突时优先采用修正后的规则。

### 2024-10

- [RuleRAG: Rule-Guided Retrieval-Augmented Generation with Language Models for Question Answering](https://arxiv.org/abs/2410.22353) · [GitHub](https://github.com/chenzhongwu20/RuleRAG_ICL_FT)<br>
  用同一组图谱关系规则引导文档检索与答案推导，并构建五套问答评测。

- [Boosting Deductive Reasoning with Step Signals In RLHF](https://arxiv.org/abs/2410.09528) · [GitHub](https://github.com/zhangyipin/mused)<br>
  用三段论规则从结论逆向生成多步演绎题，并根据各步用法构造训练反馈。

- [P-FOLIO: Evaluating and Improving Logical Reasoning with Abundant Human-Written Reasoning Chains](https://arxiv.org/abs/2410.09207) · [数据](https://huggingface.co/datasets/yale-nlp/P-FOLIO)<br>
  对人工书写的证明逐步标注推理规则，测试模型的规则识别并用于微调。

- [Driving with Regulation: Trustworthy and Interpretable Decision-Making for Autonomous Driving with Retrieval-Augmented Reasoning](https://arxiv.org/abs/2410.04759) · [GitHub](https://github.com/Vickycth/driving-with-regulation)<br>
  针对三个城市的驾驶情境检索当地交规，再判断备选动作是否安全合规。

- [Can Large Language Models Grasp Legal Theories? Enhance Legal Reasoning with Insights from Multi-Agent Collaboration](https://arxiv.org/abs/2410.02507) · [GitHub](https://github.com/yuanwk99/MALR)<br>
  将罪名规定拆成主体、主观、客体与行为四方面，结合案情辨别易混罪名。

### 2024-09

- [Logic-of-Thought: Injecting Logic into Contexts for Full Reasoning in Large Language Models](https://arxiv.org/abs/2409.17539) · [GitHub](https://github.com/HEA1OR/lot)<br>
  将抽取的蕴含关系按逆否律和传递律扩展，再写回上下文辅助推理。

### 2024-08

- [Symbolic Working Memory Enhances Language Models for Complex Rule Application](https://arxiv.org/abs/2408.13654) · [GitHub](https://github.com/SiyuanWangw/RuleApplication)<br>
  将规则和事实存入工作记忆，每推一步就写回新事实，供下一步匹配。

- [Chain of Condition: Construct, Verify and Solve Conditions for Conditional Question Answering](https://arxiv.org/abs/2408.05442) · [GitHub](https://github.com/Infinite-set/Chain-of-Condition)<br>
  从文档中提取必要条件及逻辑关系，逐项验证后求解并指出缺失条件。

### 2024-07

- [Beyond Instruction Following: Evaluating Inferential Rule Following of Large Language Models](https://arxiv.org/abs/2407.08440) · [Gitee](https://gitee.com/forangel2014/llm-rule-following-code)<br>
  改变条件规则的数量和写法，考查模型能否从给定事实推出新结论。

### 2024-06

- [Chain-of-Knowledge: Integrating Knowledge Reasoning into Large Language Models by Learning from Knowledge Graphs](https://arxiv.org/abs/2407.00653)<br>
  按图谱关系组合规则构造推理链，训练模型通过试错泛化到未见规则。
