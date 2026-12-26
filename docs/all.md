# 全部论文

[首页](../README.md) · [推理](reasoning.md) · [基准](benchmarks.md) · [方法](methods.md) · [分析](analysis.md) · [归纳](induction.md)

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- [CRRBench: Benchmarking LLMs on Rule-Conditioned Contract Risk Review](https://arxiv.org/abs/2612.38322) · [GitHub](https://github.com/TimeOverflow/CRRBench)<br>
  逐份审查合同，检验模型能否按条款识别风险及豁免情形。

- [Towards Optimal Rule-Compliant Legal Decisions: Pairing Large Language Models with Numerical Solvers](https://arxiv.org/abs/2612.38286)<br>
  将法律资源分配规则译为整数约束，检验方案是否合规且最优。

- [When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory in Evolving Environments](https://arxiv.org/abs/2612.38409) · [GitHub](https://github.com/dududuck00/agent-memory-boundaries)<br>
  只改一条税务或行李规定，检查模型能否更新相关记忆并保留其余判断。

- [When the Rule Is Clear but the Case Isn't: How User Claims Shape LLM Advice](https://arxiv.org/abs/2612.37107) · [GitHub](https://github.com/jenhsia/user-claims-in-llm-advice)<br>
  资格材料不全时，用户自称符合条件会改变模型的建议吗？

- [WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR](https://arxiv.org/abs/2612.32032)<br>
  修改验算程序中的一条规则，找出能重现错答的改法，再据此出题。

- [Reconstructing Corporate Climate Disclosure Scores from Public Rules and Coarse Labels](https://arxiv.org/abs/2612.22546)<br>
  将气候披露评分细则编译成图，结合模型核验的证据逐级估分。

- [ChEBI2Logic: Natural Language to Logic Translation for Chemical Classification](https://arxiv.org/abs/2612.15625)<br>
  将化学类别定义译成逻辑规则，自动验证并用于分子分类。

- [Which Rules Govern Which Actions: Specification Modeling of Agent Skills](https://arxiv.org/abs/2612.14628)<br>
  从技能文档提取声明的规则，判定每个外部动作受哪些条件约束。

- [CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives](https://arxiv.org/abs/2612.07472)<br>
  同一因果关系写成规则或故事，比较模型能否推出反事实结果。

- [Don't prompt, graph it: Reliable SOP compliance via workflow graphs](https://www.amazon.science/publications/dont-prompt-graph-it-reliable-sop-compliance-via-workflow-graphs)<br>
  让模型将操作规程译为分支图，再由规则引擎按个案条件执行。

### 2026-11

- [Can an LLM Reason Like a Lawyer? Benchmarking the ability of LLMs to map the facts of a case to the elements of the applicable legal rule](https://arxiv.org/abs/2611.37706) · [GitHub](https://github.com/archon159/LegalReasoningBench) · [数据](https://huggingface.co/datasets/archon159/LegalReasoningBench)<br>
  将法院认定的个案事实逐项对应到集会自由条款的法律要件。

- [Why Policy Prompts Are Not Enough: Learning Decision Playbooks for Fair and Auditable LLM Governance](https://arxiv.org/abs/2611.36355)<br>
  从误判中学习政策决策表，先判断豁免再检查违规条件。

- [Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Data](https://arxiv.org/abs/2611.33303)<br>
  按指定推理规则核验最短证明，生成无法绕过关键步骤的训练题。

- [Refining and Aligning Clinical Reasoning with Health Guidelines via Formal Constraints](https://arxiv.org/abs/2611.32247)<br>
  将临床指南中的条件和排除项形式化，用四值推理匹配不完整病历。

- [Aligning Judge Models to Be Logically Consistent Multi-Rule Interpreters](https://arxiv.org/abs/2611.29975) · [GitHub](https://github.com/princeton-polaris-lab/inconsistent-judges) · [数据](https://huggingface.co/datasets/ai-law-society-lab/inconsistent-judges)<br>
  将条款单独和合并交给裁判模型，训练它对同一违规行为给出一致判断。

- [Grading Executable Legal Rules Against Independent Records: Transitional Provisions and Korean SME Status](https://arxiv.org/abs/2611.24055) · [GitHub](https://github.com/nepersoned/lextemporis)<br>
  用企业实际披露记录检验模型编写的中小企业认定规则及过渡条款。

- [Right Reason, Wrong Advice: Evaluating Recourse in LLM Explanations of Denied Requests](https://arxiv.org/abs/2611.21545)<br>
  多条规则各自足以拒绝时，检验照模型的建议补救能否改变结论。

- [A Cost That Practice Accuracy Hides: Worked Solutions in Self-Generated Training Data and the Compositional Use of New Rules](https://arxiv.org/abs/2611.12225)<br>
  让小模型学两条新公式，比较看过例解后能否连续套用同一规则。

- [AuDiR: Diagnosing Audio Reasoning with Rule and Percept Interventions](https://arxiv.org/abs/2611.12478)<br>
  分别给出声音线索和判定规则，区分听错、缺少规则和用错规则。

- [Follow the Policy, Fail the Benchmark: Auditing and Revising Policy-Based Decision Benchmarks](https://arxiv.org/abs/2611.07042) · [GitHub](https://github.com/SugarRuy/BAR-Policy-Decision)<br>
  对照政策原文重算九个基准的答案，修正漏掉的条件和计分错误。

- [ALBI: LLM-Guided Inductive Logic Programming via Iterative Generate-Test-Constrain Refinement](https://arxiv.org/abs/2611.05039) · [GitHub](https://github.com/seddiqbenterki/albi)<br>
  大模型提出逻辑规则，用 Prolog 反例修订，并以匿名谓词检验泛化。

- [Same Rule, Different Verdicts: Rubric Language and Clause Structure in LLM Judges for Korean Support Dialogues](https://arxiv.org/abs/2611.04091)<br>
  用韩语和英语改写等价的条件与例外条款，比较对同一段对话的判分。

### 2026-10

- [Constraint Dependency Graph Retrieval for Compliance Detection on Long SKILL Documents](https://arxiv.org/abs/2611.01042)<br>
  沿规程中的前提依赖补全必查条款，再据此判定操作是否合规。

- [Multimodal In-Context Learning with Explicit Rule Induction](https://arxiv.org/abs/2610.41754)<br>
  训练多模态模型从示例归纳隐含属性约束，再结合题中条件计数。

- [Deogen: Automatic Benchmark Generation for Reasoning over Policies](https://arxiv.org/abs/2610.38687)<br>
  把政策转为决策树，沿完整和截断路径生成可裁决与信息不足的题目。

- [Latent Decision Flow Rewards for Clinical Guideline Reasoning](https://arxiv.org/abs/2610.38709) · [GitHub](https://github.com/mims-harvard/GUIDER)<br>
  以多条合规的临床决策路径训练模型，并用结论正误约束过程奖励。

- [RuleForge: Inferring and Instantiating Latent Visual Rules as Executable Programs](https://arxiv.org/abs/2610.38737)<br>
  从图像正反例归纳合取条件，执行生成的场景程序检验规则是否满足。

- [R2A-Sales: A Policy-Atom-Matched Benchmark for Rule-to-Action Gaps in Goal-Directed Sales Agents](https://arxiv.org/abs/2610.34185) · [GitHub](https://github.com/qinyh10300/R2A-Sales-Benchmark)<br>
  固定销售条款和个案事实，对比静态规则判断与实际操作是否合规。

- [Recovering Business Rules as Cascade Lookups for Enterprise Field Prediction](https://arxiv.org/abs/2610.34258) · [GitHub](https://github.com/Fireblossom/CascadER)<br>
  大模型从订单记录提出字段组合，经 SQL 验证后形成级联查表规则。

- [From Clinical Judgment to Checkable Rules: Clinician-Led Guardrails for Mental-Health Chatbots](https://arxiv.org/abs/2610.30690)<br>
  用四项安全规则逐一复核模型的判断，追查它在哪些条件上误判。

- [Spinning Straw into Gold: Small Amounts of Synthetic Derivations Improve Reasoning in Instruction-Tuned Models](https://arxiv.org/abs/2612.04365) · [GitHub](https://github.com/Thiggel/Spinning-Straw-into-Gold) · [模型](https://huggingface.co/collections/flaitenberger/spinning-straw-into-gold-6b05f61d73d00487840ef9a6)<br>
  程序生成多跳蕴含链，检验微调后的模型能否反复应用肯定前件规则。

- [AgenTest: Mining Business Rules to Test LLM Agents for Business Logic Bugs](https://arxiv.org/abs/2610.28116)<br>
  提取业务规则并构造满足其前提的情境，逐条核验实际操作后果。

- [AdaExploreBench: Benchmarking LLM Agents for Proactive Exploration and Test-time Adaptation in Evolving Environments](https://arxiv.org/abs/2610.25950)<br>
  让智能体探索含合取、析取或优先级的决策规则，测试规则改变后的适应能力。

- [AuDQ: Auditable Data Quality through Agentic Rule Discovery](https://arxiv.org/abs/2610.26031)<br>
  大模型分表归纳数据质量约束，再比较自主发现和人工指定的规则。

- [RuleTrek: Benchmarking Agentic Rule Reasoning in Complex Scenarios](https://arxiv.org/abs/2610.19698) · [GitHub](https://github.com/yuan247/RuleTrek)<br>
  从多个文件收集案例事实，分别考查找条款和用条款。

- [More Reasoning Is Not Always Better: Executing Clinical Guidelines with LLMs and Rules](https://arxiv.org/abs/2610.15912)<br>
  让模型从病历提取患者状态，再按临床指南条件执行治疗决策。

- [Learning Probabilistic Logic Programs with Functional Gradient Guided Language Models](https://arxiv.org/abs/2610.12303)<br>
  用函数梯度引导大模型提出一阶规则，并组合成带权逻辑程序。

- [NOMOS: Compiling Written Policies into Statically Verified Tool-Call Gates for LLM Agents](https://arxiv.org/abs/2610.11030)<br>
  把书面政策编译成工具调用的前置条件，静态排查规则绑定错误。

- [Probing for Long-Horizon Deductive Reasoning Capabilities in Language Models with Prolog](https://arxiv.org/abs/2610.11592) · [GitHub](https://github.com/halnegheimish/ProloNg)<br>
  在长上下文中逐层增加 Prolog 规则链深度，测试模型能否持续推导。

- [Verdict Without the Rule: Diagnosing and Auditing Regulatory Rule Sensitivity in LLM Compliance Systems](https://arxiv.org/abs/2610.12313)<br>
  固定案例并删除、替换或否定监管规定，测试模型结论是否随之改变。

- [InsClaimBench: Benchmarking Insurance Claim Adjudication Across the Decision Chain](https://arxiv.org/abs/2610.09671)<br>
  逐条核查保险理赔条件，检验事实变动能否正确传递至赔付金额。

- [Cascade-Balanced Optimization: Learning to Interact with Rules for E-commerce Relevance Modeling](https://arxiv.org/abs/2612.22992)<br>
  让模型为搜索词与商品选择适用的电商规则，再依据条文分步判定相关性。

- [ARCCS: An Automated Regulatory Compliance Checking System](https://arxiv.org/abs/2610.01345) · [GitHub](https://github.com/geofila/ARCCS)<br>
  将监管条文拆成单项义务，逐项检索文档证据并判断是否合规。

- [Internalizing Negation-Gated Logical Rules into LLMs for Document-Level Relation Extraction](https://aclanthology.org/2026.findings-emnlp.2463/) · [GitHub](https://github.com/hyeyoon100/GLINT)<br>
  在模型关系预测中加入带否定条件的逻辑规则，抑制缺乏证据的推断。

- [PercepLog-0: LLM-Augmented Backward Chaining for Legal Reasoning](https://aclanthology.org/2026.findings-emnlp.2099/) · [GitHub](https://github.com/HLR/PercepLog)<br>
  用后向推理追溯法条成立所需前提，让模型执行变量代换与合一。

- [RULE-EDIT: Benchmarking Rule-Level Knowledge Editing in Large Language Models](https://aclanthology.org/2026.findings-emnlp.1924/)<br>
  改写一条数学规则，检验模型能否用新规则重算实例。

- [Selective Compliance in Financial Rule Reasoning: A Solver-Verified Chinese Benchmark and Empirical Analysis](https://aclanthology.org/2026.finnlp-1.44/)<br>
  以形式逻辑核验金融新规下的答案，检验模型能否区分适用条款与干扰条款。

- [SOLID: Infusing Symbolic Logic into LLMs via Dual-Verified Backward Reasoning](https://aclanthology.org/2026.emnlp-main.1528/) · [GitHub](https://github.com/ejie22/SOLID)<br>
  从目标反查规则所需前提，用符号引擎生成的逆向推导轨迹微调模型。

- [T2ER: A Chinese Benchmark for Text-to-Executable-Rule Generation in Medical Insurance](https://aclanthology.org/2026.emnlp-main.2165/) · [GitHub](https://github.com/YHJ1223/T2ER)<br>
  把医保条文译为可执行规则，利用合成病历核验判定结果。

### 2026-09

- [Is This Evidence Decision-Critical? Learning to Verify Rule-Governed Decisions](https://arxiv.org/abs/2609.39608)<br>
  每次只改一项证据，训练模型判断它是否足以改变裁决。

- [ArgGYM: A Procedural, Engine-Verified Benchmark for Structured Defeasible Reasoning](https://arxiv.org/abs/2609.38409) · [GitHub](https://github.com/ieddeveci/ArgGYM)<br>
  给论证设定严格规则与可撤销规则，检验反驳何时推翻原结论。

- [Can a Cacheable Decision Model Follow Rules?](https://arxiv.org/abs/2609.37832) · [GitHub](https://github.com/AltSlate-Labs/certo-rules-or-reuse)<br>
  将候选动作单独编码，检验模型能否随规则变化改选动作。

- [Learning to Prove, Not Just to Answer: Reinforcement Learning from Formal Verification for Natural-Language Logical Reasoning](https://arxiv.org/abs/2609.37203)<br>
  训练时核对每步所用规则的前提、变量代换和结论，再沿证明依赖分配奖励。

- [Coding LLMs Can Be Harnessed to Learn Interpretable Models from Data](https://arxiv.org/abs/2610.14006) · [GitHub](https://github.com/Sylindril/CLIPPER)<br>
  让代码模型从标注样例逐条归纳分类规则，检验整套规则的预测误差。

- [RGDT-Bench: Benchmarking LLM Reasoning for Rule-Governed Decisions and Their Justifications](https://arxiv.org/abs/2609.34455)<br>
  逐项核对决策依据，用条件级标注训练奖励模型。

- [SemTree: Judge-Aware Semantic Decision Trees for Inspectable and Repairable Rule Decisions](https://arxiv.org/abs/2610.13999)<br>
  让模型在决策树中逐项判断条件、豁免和信息缺失，并定位错误分支。

- [Witness: Discovery, Deciphering, and Epiphany in Interactive Puzzle Environments](https://arxiv.org/abs/2609.32208) · [GitHub](https://github.com/fleet-ai/witnessbench) · [项目](https://witnessbench.ai)<br>
  比较智能体自行发现与直接获知网格游戏规则时的表现，分离归纳和执行。

- [GRACE: Grounded Adversarial Reasoning over Canadian Law](https://arxiv.org/abs/2609.23726)<br>
  基于加拿大联邦法律构造场景题，要求组合多项条文得出判断。

- [Code-as-Auditor: Executable Compliance Reasoning via Regulation-to-Code](https://arxiv.org/abs/2609.19199)<br>
  将隐私法规转成决策树，逐项提出事实与反事实问题核验证据。

- [Policy Loopholes in Agent Evaluation: When Policy Ambiguity Masquerades as Agent Error](https://arxiv.org/abs/2609.14400)<br>
  逐条排查航空与零售政策的歧义，分析合理解释为何被误判为错误。

- [Data Quality Rule Generation with LLMs](https://arxiv.org/abs/2609.06053)<br>
  从错误记录生成数据校验规则，过滤无法执行、错误或重复的条件。

- [Accountable AI with Grounded, Faithful, Consistent, Actionable Rationales: A Case Study in Clinical Trial Matching with VERDICT](https://arxiv.org/abs/2609.03366) · [GitHub](https://github.com/stanford-oval/clinical-trial-matching)<br>
  将临床试验入选条件译为逻辑约束，用求解器判定资格并识别关键事实。

- [LLMs Learn Better In-Context from Rules than from Examples](https://arxiv.org/abs/2609.03213) · [GitHub](https://github.com/tinlaboratory/rules-vs-examples)<br>
  同一任务分别给文字规则和输入输出示范，比较模型在新样例上的表现。

### 2026-08

- [DERELAB: Probing Defeasible Reasoning and Confirmation Bias in LLMs with a Generative Benchmark](https://arxiv.org/abs/2608.30413) · [GitHub](https://github.com/Jayanta47/DeReLab)<br>
  对默认规则和属性继承逐轮加入反证，观察模型是否撤回结论。

- [Benchmarking Clinical Decision Pathway Adherence in Large Language Models](https://arxiv.org/abs/2608.26592)<br>
  给出临床指南与病例，对照参考路径检查模型是否按条件选择分支。

- [RuleWeaver: Benchmarking Rule-Centered Scenario Reasoning for Large Language Models](https://arxiv.org/abs/2608.26832) · [GitHub](https://github.com/SharkSpicy-NLP/RuleWeaver)<br>
  将多条条件规则编成场景题，同时核对结论和模型选用的规则。

- [SymbolLKG: Towards Verifiable Logical Reasoning via Logical Knowledge Graph and Symbolic Solvers](https://arxiv.org/abs/2608.26836)<br>
  把文本规则和约束建成依赖图，检索相关规则并调用符号求解器推断。

- [Beyond Factual Knowledge: Benchmarking and Learning Step-Level Procedural Rule Reasoning in Large Language Models](https://arxiv.org/abs/2608.22753) · [GitHub](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge)<br>
  在每一步重新检索可用规则，比较单条、并行和多跳执行。

- [PolicyGuide: From Guarding One Action to Guiding the Whole Workflow for Policy-Compliant LLM Agents](https://arxiv.org/abs/2608.19861)<br>
  将客服政策编成分支图，逐轮核验资格证据、用户确认和动作授权。

- [Rule-Compliant Visual Spatial Planning for Multimodal Large Language Models](https://arxiv.org/abs/2608.20237) · [GitHub](https://github.com/oceanflowlab/RuleMaze)<br>
  在迷宫中加入陌生的通行规则，检查模型规划的每一步能否通行。

- [Structure-Internalized Rule Language Model for Faithful Knowledge Graph Reasoning](https://arxiv.org/abs/2608.17443) · [GitHub](https://github.com/lazyloafer/SIRLM)<br>
  训练模型生成图谱关系规则，用受规则约束的消息传播反馈执行结果。

- [Policy-as-logic for robust reasoning over rules](https://arxiv.org/abs/2608.11905)<br>
  模型从案例抽取事实，交给答案集求解器执行税务和行李条款。

- [Benchmarking and Enhancing LLMs for Rule-Intensive Review of National Standard Documents](https://arxiv.org/abs/2608.06312)<br>
  按国家标准编写规则构造文档错误，让模型定位违规措辞与跨节冲突。

### 2026-07

- [MirrorCraft: Paired Evaluation under Hidden Rule Changes in Minecraft](https://arxiv.org/abs/2607.29218)<br>
  对照正常和修改过的合成与掉落规则，检验智能体能否按新配方行动。

- [HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following](https://arxiv.org/abs/2607.25398) · [GitHub](https://github.com/surge-ai/handbook)<br>
  改写员工手册中的门槛，检查智能体办理业务时是否按新条件行动。

- [Reasoning to Regulate: Chain-of-Thought for Traffic Rule Understanding](https://arxiv.org/abs/2607.24199)<br>
  训练视觉语言模型结合车道布局，判断交通标志的规则适用于哪些车道。

- [Confidently Wrong: Exception Chain Collapse in Frontier LLM Rule Evaluation](https://arxiv.org/abs/2607.23386) · [GitHub](https://github.com/Aethis-ai/confidently-wrong-benchmark)<br>
  以资格审查测试嵌套例外，比较直接作答与求解器执行模型所写规则。

- [Reason Popper-ly: Patching In-Context Reasoning with Inductive Logic Programming](https://arxiv.org/abs/2607.23019)<br>
  用亲属关系组合规则逐步检查模型推导，纠正错误后让模型续推。

- [Euclid-MCP: A Model Context Protocol Server for Deterministic Logical Reasoning via Prolog](https://arxiv.org/abs/2607.21412) · [GitHub](https://github.com/meob/Euclid-MCP)<br>
  让模型将合规规则写成霍恩子句，调用 Prolog 推导并回查证明。

- [LLMs Can See the Smoke but not the Fire: Evaluating Abductive Reasoning with Elenchos](https://arxiv.org/abs/2607.12733)<br>
  对比形式系统变更前后的行为，检验模型能否反推出被修改的推导规则。

- [Think Through a Bottleneck: Hourglass Reasoning for Rigorous Induction](https://arxiv.org/abs/2607.11696) · [GitHub](https://github.com/ZhuHuan09/hourglass-reasoning)<br>
  让模型只在各阶段传递符号结构和规则，检验语言规则归纳与修订效果。

- [NormWorlds-CF: Solver-Verified Counterfactual Normative Reasoning with Metamorphic-Relation GRPO](https://arxiv.org/abs/2607.03957)<br>
  成对修改规范和事实，按两次裁决应否一致给强化学习奖励。

- [ADVENT: LLM-Driven Automatic Predicate Invention for ILP](https://arxiv.org/abs/2607.01585)<br>
  让模型提出描述牌型的辅助谓词，经 Prolog 验证后用于后续规则归纳。

- [Assessing Rule Adherence of LLM Adjudicators in Call of Cthulhu TRPG](https://arxiv.org/abs/2607.02802) · [GitHub](https://github.com/answerrtx/CoC-Seduce)<br>
  按桌游规则判断哪些行动需要检定，再改变玩家措辞观察裁判是否改判。

- [Critic Rule Induction: Improving Temporal Knowledge Graph Forecasting with Generator-Critic Language Models](https://aclanthology.org/2026.findings-acl.1471/)<br>
  让大模型从历史路径归纳时序规则，经事实与时间约束筛选后预测新事件。

- [Guidelines as Environments: A World Model Approach to Rule Following](https://aclanthology.org/2026.acl-long.741/)<br>
  跟踪一条指南如何触发或取消另一条，比较不同回复的后果。

- [Immediate Inference: The Missing Foundation in Large Language Model Logical Reasoning](https://aclanthology.org/2026.acl-long.808/)<br>
  给出命题换位规则，检查模型能否区分有效变换和无效变换。

- [Leibniz: Theory-of-Mind Driven Neuro-Symbolic Logical Reasoning via Multi-Agent Collaboration](https://aclanthology.org/2026.acl-long.924/)<br>
  双智能体分别依据规则扩展已有命题、从待证目标回溯前提。

- [Thinking in Schemas: Robust Syllogistic Reasoning in LLMs](https://aclanthology.org/2026.acl-long.1897/)<br>
  先从前提中选出三段论模式，再代入具体词项判断结论。

### 2026-06

- [PolicyGuard: From Organizational Policies to Neuro-Symbolic Compliance Review Engines](https://arxiv.org/abs/2606.32004)<br>
  将保密协议审查条款拆成事实问题和关系规则，据文档证据判定合规性。

- [PolicyGuard: A Dialogue-Grounded Sub-Agent Verifier for Policy Adherence in LLM Agents](https://arxiv.org/abs/2606.29225)<br>
  结合客服对话逐项检查保险告知、事先查询和用户确认等授权条件。

- [Joint Learning of Experiential Rules and Policies for Large Language Model Agents](https://arxiv.org/abs/2606.27136)<br>
  智能体从成功与失败轨迹修订行动规则，再在相似情境中检索并应用。

- [HOLogicBench: Evaluating Higher-Order Logical Reasoning in LLMs](https://arxiv.org/abs/2606.23238) · [GitHub](https://github.com/wuyucheng2002/HOLMES)<br>
  在法律与金融案例中检验模型如何处理例外、规则优先级和高阶规则。

- [Natural-Language Policies to Executable Decisions: An Interpretable Large Language Model Framework](https://arxiv.org/abs/2608.26124)<br>
  将旅游定价政策归纳为条件树，按订单选择适用分支并计算价格。

- [Neurosymbolic Clinical Trial Matching via LLM-Driven Abduction and Logical Verification](https://arxiv.org/abs/2606.20895)<br>
  大模型将入组标准形式化并推测病例缺失信息，再用约束求解器判定资格。

- [QMFOL: Benchmarking Large Language Model Reasoning via Quantifiable Monadic First-Order Logic Test Case Generation](https://arxiv.org/abs/2606.20227)<br>
  控制合取前件与析取后件的宽度，测量模型串联多条条件规则的能力。

- [DeFAb: A Dataset for Grounded Scientific Discovery through Defeasible Abduction](https://arxiv.org/abs/2606.18557)<br>
  让模型为反例补写例外，再检查哪些原有结论仍应成立。

- [Know Your Limits : On the Faithfulness of LLMs as Solvers and Autoformalizers in Legal Reasoning](https://arxiv.org/abs/2606.16118)<br>
  对照合同条款和求解结果，检查模型是否忽略约束或偷偷补入假设。

- [Medical Heuristic Learning: An LLM-Driven Framework for Interpretable and Auditable Clinical Decision Rules](https://arxiv.org/abs/2606.16337)<br>
  让大模型将数据特征和领域知识写成可执行的临床决策规则并逐轮检验。

- [Automating Geometry-Intensive Compliance Checking in BIM: Graph-Based Semantic Reasoning Framework](https://arxiv.org/abs/2606.12065)<br>
  让模型连接消防规范与建筑构件的空间关系，核验结构是否满足几何要求。

- [From Statute to Control Flow: Span-Grounded Deontic Trees for Defeasible Scope Parsing](https://arxiv.org/abs/2606.08932) · [GitHub](https://github.com/AlexJJJChen/NormBench)<br>
  把中英文法条解析成可追溯到原文的条件树，检查模型遗漏的嵌套例外。

- [Beyond Single-Policy: Evaluating Composed Organization-Specific Policy Alignment in LLM Chatbots](https://arxiv.org/abs/2606.04394)<br>
  构造同时触发多条组织政策的请求，逐项检查回复应包含与应避免的内容。

- [DAR: Deontic Reasoning with Agentic Harnesses](https://arxiv.org/abs/2606.05009) · [GitHub](https://github.com/guangyaodou/harbor-deonticbench) · [数据](https://huggingface.co/datasets/gydou/DeonticBench)<br>
  让模型在推理时按需查阅法条，追踪跨条款引用。

- [Can I Take Another Dose? DoseBench: Evaluating LLM Decision-Making in OTC Dosing QA](https://arxiv.org/abs/2606.04262) · [GitHub](https://github.com/yibo-hu-lab/DoseBench)<br>
  依据用药间隔和累计剂量限制，检验模型能否识别条件缺失与不允许情形。

- [Distilling Answer-Set Programming Rules from LLMs for Neurosymbolic Visual Question Answering](https://arxiv.org/abs/2606.03269)<br>
  大模型从问答样例扩展视觉推理的答案集程序，用求解器反馈修正规则。

- [HERO'S JOURNEY: Testing Complex Rule Induction with Text Games](https://arxiv.org/abs/2606.02556) · [GitHub](https://github.com/asherz720/HerosJourney)<br>
  让模型从文本游戏演示中归纳属性和操作规则，分测多步执行的困难。

### 2026-05

- [Localizing Circuits for Deductive Reasoning Traces in Large Language Models](https://arxiv.org/abs/2605.27824) · [GitHub](https://github.com/phuongnm94/circuits_for_lr_traces)<br>
  干预注意力头，定位模型逐步挑选前提和决定应用哪条规则的机制。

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

- [PluRule: A Benchmark for Moderating Pluralistic Communities on Social Media](https://arxiv.org/abs/2605.17187) · [GitHub](https://github.com/Zoher15/PluRule)<br>
  给出社区版规和评论语境，要求模型指出具体违反的条款或判断无违规。

- [Reasoners or Translators? Contamination-aware Evaluation and Neuro-Symbolic Robustness in Tax Law](https://arxiv.org/abs/2605.16052) · [GitHub](https://github.com/HLR/Legal-Reasoning)<br>
  变更税法条文和案情，比较模型直接裁判与翻译成逻辑后求解的泛化能力。

- [A Deterministic Agentic Workflow for HS Tariff Classification: Multi-Dimensional Rule Reasoning with Interpretable Decisions](https://arxiv.org/abs/2605.14857)<br>
  依据材料、功能与整件优先等归类规则，分阶段核对商品的关税编码。

- [DRIP-R: A Benchmark for Decision-Making and Reasoning Under Real-World Policy Ambiguity in the Retail Domain](https://arxiv.org/abs/2605.07699)<br>
  让模型解释含糊的零售退货条款，比较同一案情下不同处理决定。

### 2026-04

- [LLMs as ASP Programmers: Self-Correction Enables Task-Agnostic Nonmonotonic Reasoning](https://arxiv.org/abs/2604.27960) · [GitHub](https://github.com/azreasoners/llm-asp-programmer)<br>
  将默认规则与例外写成答案集程序，按求解反馈修正译文。

- [Escaping the Agreement Trap: Defensibility Signals for Evaluating Rule-Governed AI](https://arxiv.org/abs/2604.20972)<br>
  让模型按社区规则的层级核验给定审核决定能否成立，并量化歧义。

- [PolicyBank: Evolving Policy Understanding for LLM Agents](https://arxiv.org/abs/2604.15505)<br>
  人为删改工具授权条款，让模型根据纠错反馈补全权限条件。

- [CompliBench: Benchmarking LLM Judges for Compliance Violation Detection in Dialogue Systems](https://arxiv.org/abs/2604.12312) · [GitHub](https://github.com/UCSB-NLP-Chang/CompliBench)<br>
  在多轮客服对话中注入已知违规行为，训练模型定位违反的条款与轮次。

- [CHAIRO: Contextual Hierarchical Analogical Induction and Reasoning Optimization for LLMs](https://arxiv.org/abs/2604.10502)<br>
  模型检索类似内容并归纳适用的审核规则，再据此判断新内容。

- [DeonticBench: A Benchmark for Reasoning over Rules](https://arxiv.org/abs/2604.04443) · [GitHub](https://github.com/guangyaodou/DeonticBench) · [数据](https://huggingface.co/datasets/gydou/DeonticBench)<br>
  给定税务、行李、移民和住房规定，从个案事实推导权益或义务。

- [Failing to Falsify: Evaluating and Mitigating Confirmation Bias in Language Models](https://arxiv.org/abs/2604.02485) · [GitHub](https://github.com/ayushjhaveri/llm-confirmation-bias)<br>
  让模型猜测数字三元组的判定条件，再用反例提示缓解规则探索中的确认偏误。

### 2026-03

- [Learning to Generate Formally Verifiable Step-by-Step Logic Reasoning via Structured Formal Intermediaries](https://arxiv.org/abs/2603.29500)<br>
  要求模型逐步列出依赖、推理规则与结论，按整条推导的核验结果给奖。

- [Near-Miss: Latent Policy Failure Detection in Agentic Workflows](https://arxiv.org/abs/2603.29665) · [GitHub](https://github.com/AgentToolkit/toolguard-violation-analysis)<br>
  检查智能体取消机票前是否查过预订时间，识别碰巧符合时限的决定。

- [CALRK-Bench: Evaluating Context-Aware Legal Reasoning in Korean Law](https://arxiv.org/abs/2603.26332) · [GitHub](https://github.com/jhCOR/CALRKBench)<br>
  用韩国判例测试模型能否判断法条时效、依据是否充分及裁判变动原因。

- [Solver-Aided Verification of Policy Compliance in Tool-Augmented LLM Agents](https://arxiv.org/abs/2603.20449)<br>
  让模型将工具调用政策编成逻辑约束，交由求解器核验当前状态与调用参数。

- [OmniCompliance-100K: A Multi-Domain, Rule-Grounded, Real-World Safety Compliance Dataset](https://arxiv.org/abs/2603.13933) · [GitHub](https://github.com/HKUST-KnowComp/OmniCompliance-100K)<br>
  将近一万三千条合规规则与真实案例配对，要求模型判定行为是否获准。

- [VERDICT: Verifiable Evolving Reasoning with Directive-Informed Collegial Teams for Legal Judgment Prediction](https://arxiv.org/abs/2603.19306) · [GitHub](https://github.com/luckyhui235/VERDICT)<br>
  从已核验的判例中提炼裁判准则，逐项核对新案事实与法定要件。

- [FinRule-Bench: A Benchmark for Joint Reasoning over Financial Tables and Principles](https://arxiv.org/abs/2603.11339)<br>
  给定财务报表和会计原则，测试模型能否识别违规原则并定位多处错项。

- [PRECEPT: Planning Resilience via Experience, Context Engineering & Probing Trajectories A Unified Framework for Test-Time Adaptation with Compositional Rule Learning and Pareto-Guided Prompt Evolution](https://arxiv.org/abs/2603.09641) · [GitHub](https://github.com/arash-shahmansoori/precept-framework)<br>
  智能体按条件精确检索和组合物流操作规则，根据冲突更新失效规则。

- [Evaluation of Deontic Conditional Reasoning in Large Language Models: The Case of Wason's Selection Task](https://arxiv.org/abs/2603.06416) · [GitHub](https://github.com/kmineshima/NeuBAROCO)<br>
  用选卡任务检验模型能否找到违反条件规则的反例。

- [Rule Learning Based on Large Language Models: A Survey](https://doi.org/10.3724/2096-7004.di.2025.0161)<br>
  梳理大模型如何从知识图谱等数据学习规则，以及如何验证和使用规则。

- [DriveCombo: Benchmarking Compositional Traffic Rule Reasoning in Autonomous Driving](https://arxiv.org/abs/2603.01637)<br>
  把交通规则转成动态道路场景，逐级测试多项规则同时适用和冲突时的判断。

- [GMP: A Benchmark for Content Moderation under Co-occurring Violations and Dynamic Rules](https://arxiv.org/abs/2603.01724) · [GitHub](https://github.com/howarddong711/GMP-Benchmark) · [数据](https://huggingface.co/datasets/HowardDong/GMP-Benchmark)<br>
  在同一帖子触犯多条规定及平台更新规则两种情况下测试审核判断。

### 2026-02

- [LogicGraph: Benchmarking Multi-Path Logical Reasoning via Neuro-Symbolic Generation and Verification](https://arxiv.org/abs/2602.21044)<br>
  枚举事实和规则支持的最小证明，检验模型能否找出多条有效推导路径。

- [Causality by Abstraction: Symbolic Rule Learning in Multivariate Timeseries with Large Language Models](https://arxiv.org/abs/2602.17829)<br>
  模型从仿真轨迹提炼带延迟条件的时序规则，用反事实输入检验泛化。

### 2026-01

- [LLM-Assisted Logic Rule Learning: Scaling Human Expertise for Time Series Anomaly Detection](https://arxiv.org/abs/2601.19255)<br>
  让大模型把供应链异常判定经验写成检测规则，再根据标注反复修订。

- [A Balanced Neuro-Symbolic Approach for Commonsense Abductive Logic](https://arxiv.org/abs/2601.18595)<br>
  大模型提出并评估缺失的常识蕴含规则，逐步补入求解器完成证明。

- [OpenExempt: A Diagnostic Benchmark for Legal Reasoning and a Framework for Creating Custom Benchmarks on Demand](https://arxiv.org/abs/2601.13183)<br>
  从美国破产法生成可求解的豁免判定题，区分长推理链和干扰陈述的影响。

- [Improving Chain-of-Thought for Logical Reasoning via Attention-Aware Intervention](https://arxiv.org/abs/2601.09805) · [GitHub](https://github.com/phuongnm94/aai_for_logical_reasoning)<br>
  对规则编号和正文之间的注意力做干预，缓解长链推导时规则内容丢失。

- [Towards a Mechanistic Understanding of Propositional Logical Reasoning in Large Language Models](https://arxiv.org/abs/2601.04260)<br>
  围绕十一类命题推理规则，追踪模型完成单跳和双跳推断的内部机制。

- [From Policy to Logic for Efficient and Interpretable Coverage Assessment](https://arxiv.org/abs/2601.01266)<br>
  检索医疗保险条款并拆成事实和规则，通过符号推理判断是否符合承保条件。

## 2025

### 2025-12

- [RIMRULE: Improving Tool-Using Language Agents via MDL-Guided Rule Learning](https://arxiv.org/abs/2601.00086)<br>
  模型从工具调用失败中归纳使用规则，以最小描述长度合并后检索复用。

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

- [Learned-Rule-Augmented Large Language Model Evaluators](https://arxiv.org/abs/2512.01958)<br>
  模型用树搜索从评分数据提炼判分规则，再学习如何按规则评价新答案。

- [Do Large Language Models Understand Data Visualization Rules?](https://arxiv.org/abs/2602.20137)<br>
  将图表设计约束改写为自然语言，用逻辑求解结果校验模型的违规判断。

### 2025-11

- [SVBRD-LLM: Self-Verifying Behavioral Rule Discovery for Autonomous Vehicle Identification](https://arxiv.org/abs/2511.14977)<br>
  大模型从车辆轨迹提出带阈值的驾驶行为规则，再依据误判筛选识别规则。

- [LLM-Assisted Formalization Enables Deterministic Detection of Statutory Inconsistency in the Internal Revenue Code](https://arxiv.org/abs/2511.11954) · [GitHub](https://github.com/borchuluun/section121-inconsistency-detection)<br>
  将美国税法第121条的不同解释形式化，用逻辑程序找出条款冲突的情形。

- [Benchmarking Multi-Step Legal Reasoning and Analyzing Chain-of-Thought Effects in Large Language Models](https://arxiv.org/abs/2511.07979) · [GitHub](https://github.com/yuwenhan07/MSLR-Bench)<br>
  从中国裁判文书逐步标注争点、法条、适用与结论，评测法律推导质量。

- [Judging by the Rules: Compliance-Aligned Framework for Modern Slavery Statement Monitoring](https://arxiv.org/abs/2511.07803) · [GitHub](https://github.com/mila-studios/aims-alignment)<br>
  对照法定披露义务核验企业反奴役声明，用逐条审核反馈训练合规模型。

- [CLEAR: A Framework Enabling Large Language Models to Discern Confusing Legal Paragraphs](https://aclanthology.org/2025.findings-emnlp.475/)<br>
  让模型提炼易混刑法条款的区别，再对照犯罪事实判定适用的具体款项。

- [MultiLogicNMR(er): A Benchmark and Neural-Symbolic Framework for Non-monotonic Reasoning with Multiple Extensions](https://aclanthology.org/2025.emnlp-main.927/) · [GitHub](https://github.com/sysulic/MultiLogicNMRer)<br>
  给定事实和默认规则，区分必然成立和仅在部分推法下成立的结论。

### 2025-10

- [Normative Reasoning in Large Language Models: A Comparative Benchmark from Logical and Modal Perspectives](https://arxiv.org/abs/2510.26606) · [GitHub](https://github.com/kmineshima/NeuBAROCO)<br>
  比较义务、许可和可能性判断，检查模型能否推出规范允许的结论。

- [Aligning Large Language Models with Procedural Rules: An Autoregressive State-Tracking Prompting for In-Game Trading](https://arxiv.org/abs/2510.25014)<br>
  记录上轮交易状态，检查成交前是否经过最终确认。

- [Policy-Aware Generative AI for Safe, Auditable Data Access Governance](https://arxiv.org/abs/2510.23474)<br>
  对照访问政策逐步核验身份、数据类别和用途，给出放行、拒绝或附条件批准决定。

- [HSCodeComp: A Realistic and Expert-level Benchmark for Deep Search Agents in Hierarchical Rule Application](https://arxiv.org/abs/2510.19631) · [GitHub](https://github.com/ATH-MaaS/Marco-DeepResearch/tree/main/Marco-DeepResearch-Family/HSCodeComp) · [数据](https://huggingface.co/datasets/AIDC-AI/HSCodeComp)<br>
  依据分层关税归类规则，从含噪商品描述推定十位商品编码。

- [RLIE: Rule Generation with Logistic Regression, Iterative Refinement, and Evaluation for Large Language Models](https://arxiv.org/abs/2510.19698)<br>
  大模型生成并修订分类规则，用逻辑回归赋权，比较加权执行与提示推理。

- [ActivationReasoning: Logical Reasoning in Latent Activation Spaces](https://arxiv.org/abs/2510.18184)<br>
  把模型激活映射为命题，再用用户给定的蕴含和合取等规则推出新概念。

- [LexChain: Modeling Legal Reasoning Chains for Chinese Tort Case Analysis](https://arxiv.org/abs/2510.17602) · [GitHub](https://github.com/thunlp/LexChain)<br>
  从判例中识别适用法条，按行为、损害、因果和过错四要件认定侵权责任。

- [HardcoreLogic: Challenging Large Reasoning Models with Long-tail Logic Puzzle Games](https://arxiv.org/abs/2510.12563)<br>
  改写十类游戏的常用规则，测试模型能否适应陌生玩法。

- [PricingLogic: Evaluating LLMs Reasoning on Complex Tourism Pricing Tasks](https://arxiv.org/abs/2510.12409) · [GitHub](https://github.com/EIT-NLP/PricingLogic)<br>
  按旅客资格、票价和优惠叠加条件计算团费。

- [Analyzing and Internalizing Complex Policy Documents for LLM Agents](https://arxiv.org/abs/2510.11588)<br>
  按业务分支条件复杂度生成任务，分离条件条款并定向合成预训练数据。

- [LogiNumSynth: Synthesizing Joint Logical-Numerical Reasoning Problems for Language Models](https://arxiv.org/abs/2510.11031) · [GitHub](https://github.com/nju-websoft/LogiNumSynth)<br>
  将条件判断与算术组合成题，分别调节推理和计算难度。

- [Hybrid Models for Natural Language Reasoning: The Case of Syllogistic Logic](https://arxiv.org/abs/2510.09472)<br>
  用扩展三段论分开考查两种操作，组合不同规则和反复使用同一规则。

- [SOP-Maze: Evaluating Large Language Models on Complicated Business Standard Operating Procedures](https://arxiv.org/abs/2510.08942) · [GitHub](https://github.com/meituan-longcat/SOP-Maze)<br>
  让模型依据多轮对话选择业务规则分支，区分选项过多与嵌套过深的影响。

- [Evaluating LLM-Generated Legal Explanations for Regulatory Compliance in Social Media Influencer Marketing](https://arxiv.org/abs/2510.08111) · [GitHub](https://github.com/HaoyangGui/Evaluating-LLM-Generated-Legal-Explanations)<br>
  增减荷兰广告准则及解释，检查模型能否识别赞助帖并准确引用相关条款。

- [Structuring Reasoning for Complex Rules Beyond Flat Representations](https://arxiv.org/abs/2510.05134)<br>
  按规则依赖关系生成模板，逐项填入证据，再合并裁决。

### 2025-09

- [MuSLR: Multimodal Symbolic Logical Reasoning](https://arxiv.org/abs/2509.25851) · [GitHub](https://github.com/Aiden0526/MuSLR) · [项目](https://llm-symbol.github.io/MuSLR)<br>
  将三十五种原子规则组合成图文推理链，分模块核验跨模态规则应用。

- [Cogito, Ergo Ludo: An Agent that Learns to Play by Reasoning and Planning](https://arxiv.org/abs/2509.25052)<br>
  智能体从每轮轨迹归纳网格游戏的状态变化规则，再据此规划行动。

- [Scaling Policy Compliance Assessment in Language Models with Policy Reasoning Traces](https://arxiv.org/abs/2509.23291)<br>
  生成逐条比对隐私法规与案例的推理链，用于训练及推断时的合规审查。

- [Abductive Logical Rule Induction by Bridging Inductive Logic Programming and Multimodal Large Language Models](https://arxiv.org/abs/2509.21874) · [GitHub](https://github.com/future-item/ILP-CoT)<br>
  多模态模型提出逻辑规则骨架，约束归纳逻辑程序搜索并纠正感知错误。

- [Safety Compliance: Rethinking LLM Safety Reasoning through the Lens of Compliance](https://arxiv.org/abs/2509.22250)<br>
  要求模型指出适用的欧盟法规，据此判断行为是否合规。

- [Large Language Models Imitate Logical Reasoning, but at what Cost?](https://arxiv.org/abs/2509.12645)<br>
  比较不同时期的模型会否按示范逐条匹配事实与规则，并评估执行成本。

- [Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning](https://arxiv.org/abs/2509.03345) · [GitHub](https://github.com/byrantwithyou/inabhyd)<br>
  让模型从观测反推本体中隐藏的一阶公理，分别衡量解释力与简洁性。

### 2025-08

- [On Verifiable Legal Reasoning: A Multi-Agent Framework with Formalized Knowledge Representations](https://arxiv.org/abs/2509.00710) · [GitHub](https://github.com/albsadowski/solar)<br>
  先把税法概念和条款形式化，再将案情映射为事实，通过符号推理计算税额。

- [Language Models and Logic Programs for Trustworthy Tax Reasoning](https://arxiv.org/abs/2508.21051) · [GitHub](https://github.com/wjurayj/legal_logic_programs)<br>
  预先将税法编为逻辑程序，检索示例辅助解析纳税事实，再求解应纳税额。

- [Generics and Default Reasoning in Large Language Models](https://arxiv.org/abs/2508.13718)<br>
  给“鸟会飞”等默认判断加入例外，考查何时该撤回推论。

- [Non-Interactive Symbolic-Aided Chain-of-Thought for Logical Reasoning](https://arxiv.org/abs/2508.12425)<br>
  用符号化示范标出事实和规则的编号，引导模型逐步组合前提推出新事实。

- [Bridging LLMs and Symbolic Reasoning in Educational QA Systems: Insights from the XAI Challenge at IJCNN 2025](https://arxiv.org/abs/2508.01263) · [项目](https://sites.google.com/view/trns-ai/challenge/)<br>
  用求解器验证校规问答中的前提和结论，评测模型提供推理依据的能力。

### 2025-07

- [Towards Enforcing Company Policy Adherence in Agentic Workflows](https://arxiv.org/abs/2507.16459) · [GitHub](https://github.com/IBM-Labs/tool_guard)<br>
  将航空公司政策编译为工具调用前的检查代码，逐项验证操作是否获准。

- [ChainEdit: Propagating Ripple Effects in LLM Knowledge Editing through Logical Rule-Guided Chains](https://arxiv.org/abs/2507.08427) · [GitHub](https://github.com/NUSTM/ChainEdit)<br>
  将图谱关系规则与模型推断对齐，沿蕴含链同步更新关联事实。

- [Using Large Language Models for Legal Decision-Making in Austrian Value-Added Tax Law: A Comparative Study](https://arxiv.org/abs/2507.08468)<br>
  根据奥地利增值税法判定货物或服务的供应地，核对模型给出的法律依据。

- [LLMs model how humans induce logically structured rules](https://arxiv.org/abs/2507.03876)<br>
  对照模型和人的概念分类结果，分析双方从示例归纳的逻辑规则是否相同。

### 2025-06

- [Baba is LLM: Reasoning in a Game with Dynamic Rules](https://arxiv.org/abs/2506.19095) · [GitHub](https://github.com/fien99/LLM_babaisyou)<br>
  游戏中文字的位置决定物体属性，模型要随规则变化重做行动计划。

- [Explainable Rule Application via Structured Prompting: A Neural-Symbolic Approach](https://arxiv.org/abs/2506.16335) · [GitHub](https://github.com/albsadowski/structured-decomposition)<br>
  从证词中识别实体和属性，再用符号规则判定是否构成传闻证据。

- [SLR: Automated Synthesis for Scalable Logical Reasoning](https://arxiv.org/abs/2506.15787) · [GitHub](https://github.com/ml-research/ScalableLogicalReasoning)<br>
  自动合成含关系、算术和递归条件的逻辑题，以可执行验证器训练规则归纳。

- [RuleReasoner: Reinforced Rule-based Reasoning via Domain-aware Dynamic Sampling](https://arxiv.org/abs/2506.08672) · [GitHub](https://github.com/bigai-nlco/RuleReasoner) · [数据](https://huggingface.co/datasets/RuleReasoner/RuleCollection-32K) · [模型](https://huggingface.co/RuleReasoner/RuleReasoner-4B)<br>
  按各领域近期的奖励调整训练题比例，改善跨领域规则推理。

- [Dissecting Logical Reasoning in LLMs: A Fine-Grained Evaluation and Supervision Study](https://arxiv.org/abs/2506.04810) · [GitHub](https://github.com/YujunZhou/FineLogic)<br>
  比较自然语言与符号监督下，模型每步能否只应用一条有效规则。

### 2025-05

- [Reasoning Can Hurt the Inductive Abilities of Large Language Models](https://arxiv.org/abs/2505.24225)<br>
  隐藏棋类和牌局的合法行动或胜负条件，分析并干预模型归纳规则时的错误。

- [LLM-based HSE Compliance Assessment: Benchmark, Performance, and Advancements](https://arxiv.org/abs/2505.22959)<br>
  在健康安全与环境合规案例中逐步评测争点识别、规则回忆、适用和结论。

- [RLJP: Legal Judgment Prediction via First-Order Logic Rule-enhanced with Large Language Models](https://arxiv.org/abs/2505.21281)<br>
  以一阶逻辑表示裁判规则，用易混案例进行对比学习并调整规则后预测判决。

- [Large Language Models' Reasoning Stalls: An Investigation into the Capabilities of Frontier Models](https://arxiv.org/abs/2505.19676)<br>
  在多跳条件推理题中，检查模型会否按前向链式策略逐条应用规则。

- [Legal Rule Induction: Towards Generalizable Principle Discovery from Analogous Judicial Precedents](https://arxiv.org/abs/2505.14104) · [GitHub](https://github.com/HKUST-KnowComp/Legal-Rule-Induction)<br>
  从同类裁判归纳适用条件、行为和法律后果，按专家标注检查过度概括。

- [GuideBench: Benchmarking Domain-Oriented Guideline Following for LLM Agents](https://arxiv.org/abs/2505.11368) · [GitHub](https://github.com/Dlxxx/GuideBench)<br>
  更新领域指南中的条款，比较智能体按新旧版本办事的表现。

- [Improve Rule Retrieval and Reasoning with Self-Induction and Relevance ReEstimate](https://arxiv.org/abs/2505.10870)<br>
  先从问题反推可能适用的规则，再用它们检索和重排原文。

- [MedGUIDE: Benchmarking Clinical Decision-Making in Large Language Models](https://arxiv.org/abs/2505.11613) · [数据](https://huggingface.co/datasets/MedGUIDE/MedGUIDE-MCQA-8K)<br>
  由五十五棵肿瘤诊疗决策树构造病例题，检验模型能否依指南选择诊疗分支。

### 2025-04

- [LogicTree: Structured Proof Exploration for Coherent and Rigorous Logical Reasoning with Large Language Models](https://arxiv.org/abs/2504.14089) · [GitHub](https://github.com/kang-ml/LogicTree)<br>
  把证明搜索拆为先选规则、再找匹配事实，每步只允许一次推导。

- [Evaluating Defeasible Reasoning in LLMs with DEFREASING](https://aclanthology.org/2025.naacl-long.529/)<br>
  检验一般属性能否传给子类和个体，以及哪些例外会阻断继承。

### 2025-03

- [ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning](https://arxiv.org/abs/2503.22738)<br>
  将安全条款提取为按动作组织的概率规则，检索适用规则并核验智能体轨迹。

- [SOPBench: Evaluating Language Agents at Following Standard Operating Procedures and Constraints](https://arxiv.org/abs/2503.08669) · [GitHub](https://github.com/Leezekun/SOPBench)<br>
  让智能体核实服务操作的单项、合取、析取和链式前提，用原程序核验调用。

- [EditLord: Learning Code Transformation Rules for Code Editing](https://arxiv.org/abs/2504.15284)<br>
  模型从编辑前后的代码归纳变换规则，再将其用于提示、微调和迭代修改。

- [Evidence of conceptual mastery in the application of rules by Large Language Models](https://arxiv.org/abs/2503.00992)<br>
  当规则的字面含义与制定目的冲突时，比较模型与人的裁决。

### 2025-02

- [Towards Robust Legal Reasoning: Harnessing Logical LLMs in Law](https://arxiv.org/abs/2502.17638)<br>
  让模型将保险合同和索赔事实分别编为逻辑表示，再判定具体索赔能否获赔。

- [InductionBench: LLMs Fail in the Simplest Complexity Class](https://arxiv.org/abs/2502.15823) · [GitHub](https://github.com/Wenyueh/inductive_reasoning_benchmark)<br>
  从输入输出字符串还原最简局部改写规则集，逐条核对条件与结果。

- [Large Language Models Meet Symbolic Provers for Logical Reasoning Evaluation](https://arxiv.org/abs/2502.06563) · [GitHub](https://github.com/opendatalab/ProverGen)<br>
  组合一阶逻辑规则与事实，生成逐步可核验的演绎题并用于微调。

- [ARISE: Iterative Rule Induction and Synthetic Data Generation for Text Classification](https://arxiv.org/abs/2502.05923)<br>
  从句法片段归纳分类规则，与合成样本互相筛选，再用规则向模型解释标签。

- [SymAgent: A Neural-Symbolic Self-Learning Agent Framework for Complex Reasoning over Knowledge Graphs](https://arxiv.org/abs/2502.03283)<br>
  大模型从知识图谱提炼关系规则，按规则拆解复杂问题并寻找缺失事实。

### 2025-01

- [JustLogic: A Comprehensive Benchmark for Evaluating Deductive Reasoning in Large Language Models](https://arxiv.org/abs/2501.14851) · [GitHub](https://github.com/michaelchen-lab/JustLogic)<br>
  将肯定前件、否定后件等规则组合成多层论证，分析不同组合下的推断错误。

- [Few-shot Policy (de)composition in Conversational Question Answering](https://arxiv.org/abs/2501.11335)<br>
  把政策分解为逻辑图，依据对话逐项赋值，判断是否合规或需要追问。

- [SR-FoT: A Syllogistic-Reasoning Framework of Thought for Large Language Models Tackling Knowledge-based Reasoning Tasks](https://arxiv.org/abs/2501.11599) · [GitHub](https://github.com/RodeWayne/SR-FoT)<br>
  让模型先提出一般规则，再逐项核实个案前提并推出答案。

- [Evaluating Generalization Capability of Language Models across Abductive, Deductive and Inductive Logical Reasoning](https://aclanthology.org/2025.coling-main.330/) · [GitHub](https://github.com/YuSheng-00/UniADILR)<br>
  用同一套逻辑规则构造归纳、演绎和溯因任务，检验模型对未见规则的迁移。

- [Rule-KBQA: Rule-Guided Reasoning for Complex Knowledge Base Question Answering with Large Language Models](https://aclanthology.org/2025.coling-main.562/)<br>
  让微调模型扩充问句解析规则库，再引导符号智能体逐步构建可执行查询。

## 2024

### 2024-12

- [Aristotle: Mastering Logical Reasoning with A Logic-Complete Decompose-Search-Resolve Framework](https://arxiv.org/abs/2412.16953) · [GitHub](https://github.com/Aiden0526/Aristotle)<br>
  模型拆分事实和规则后搜索互补子句，再按归结规则逐步推导。

- [On the Role of Model Prior in Real-World Inductive Reasoning](https://arxiv.org/abs/2412.13645)<br>
  比较有无示例和翻转标签时生成的分类条件，检验模型先验如何影响规则归纳。

- [RuleArena: A Benchmark for Rule-Guided Reasoning with LLMs in Real-World Scenarios](https://arxiv.org/abs/2412.08972) · [GitHub](https://github.com/SkyRiver-2000/RuleArena)<br>
  读航空、NBA 和税务手册，计算行李费、判断交易或核算税额。

### 2024-11

- [A Implies B: Circuit Analysis in LLMs for Propositional Logical Reasoning](https://arxiv.org/abs/2411.04105)<br>
  追踪模型在命题推理中如何从查询定位蕴含规则，再检索匹配事实。

- [RuAG: Learned-rule-augmented Generation for Large Language Models](https://arxiv.org/abs/2411.03349) · [GitHub](https://github.com/microsoft/RuAG)<br>
  模型定义谓词，树搜索从数据中归纳逻辑规则，再把规则写入提示。

- [Verifiable, Debuggable, and Repairable Commonsense Logical Reasoning via LLM-based Theory Resolution](https://aclanthology.org/2024.emnlp-main.379/)<br>
  用理论归结引入模型补全的常识公理，并在冲突时优先采用修正后的规则。

### 2024-10

- [RULEBREAKERS: Challenging LLMs at the Crossroads between Formal Logic and Human-like Reasoning](https://arxiv.org/abs/2410.16502)<br>
  比较常识和形式规则发生冲突时，模型与人如何使用推理规则。

- [SylloBio-NLI: Evaluating Large Language Models on Biomedical Syllogistic Reasoning](https://arxiv.org/abs/2410.14399) · [GitHub](https://github.com/neuro-symbolic-ai/SylloBio-NLI)<br>
  用生物医学事实构造三段论，核查模型的结论和所引前提。

- [Benchmarking Defeasible Reasoning with Large Language Models -- Initial Experiments and Future Directions](https://arxiv.org/abs/2410.12509)<br>
  将可撤销规则转写成自然语言，测试例外和冲突如何改变结论。

- [RuleRAG: Rule-Guided Retrieval-Augmented Generation with Language Models for Question Answering](https://arxiv.org/abs/2410.22353) · [GitHub](https://github.com/chenzhongwu20/RuleRAG_ICL_FT)<br>
  用同一组图谱关系规则引导文档检索与答案推导，并构建五套问答评测。

- [Boosting Deductive Reasoning with Step Signals In RLHF](https://arxiv.org/abs/2410.09528) · [GitHub](https://github.com/zhangyipin/mused)<br>
  用三段论规则从结论逆向生成多步演绎题，并根据各步用法构造训练反馈。

- [P-FOLIO: Evaluating and Improving Logical Reasoning with Abundant Human-Written Reasoning Chains](https://arxiv.org/abs/2410.09207) · [数据](https://huggingface.co/datasets/yale-nlp/P-FOLIO)<br>
  对人工书写的证明逐步标注推理规则，测试模型的规则识别并用于微调。

- [Mars: Situated Inductive Reasoning in an Open-World Environment](https://arxiv.org/abs/2410.08126) · [GitHub](https://github.com/XiaojuanTang/Mars)<br>
  修改挖矿产出与合成配方，让智能体回顾交互轨迹归纳规则并规划行动。

- [KOR-Bench: Benchmarking Language Models on Knowledge-Orthogonal Reasoning Tasks](https://arxiv.org/abs/2410.06526) · [GitHub](https://github.com/KOR-Bench/KOR-Bench) · [项目](https://kor-bench.github.io/)<br>
  给出陌生的运算和游戏规则，减少解题对已有知识的依赖。

- [WALL-E: World Alignment by Rule Learning Improves World Model-based LLM Agents](https://arxiv.org/abs/2410.07484) · [GitHub](https://github.com/elated-sawyer/WALL-E)<br>
  比较模型预测与实际轨迹，归纳、更新和删减环境变化规则以辅助规划。

- [Driving with Regulation: Trustworthy and Interpretable Decision-Making for Autonomous Driving with Retrieval-Augmented Reasoning](https://arxiv.org/abs/2410.04759) · [GitHub](https://github.com/Vickycth/driving-with-regulation)<br>
  针对三个城市的驾驶情境检索当地交规，再判断备选动作是否安全合规。

- [Can Large Language Models Grasp Legal Theories? Enhance Legal Reasoning with Insights from Multi-Agent Collaboration](https://arxiv.org/abs/2410.02507) · [GitHub](https://github.com/yuanwk99/MALR)<br>
  将罪名规定拆成主体、主观、客体与行为四方面，结合案情辨别易混罪名。

### 2024-09

- [Logic-of-Thought: Injecting Logic into Contexts for Full Reasoning in Large Language Models](https://arxiv.org/abs/2409.17539) · [GitHub](https://github.com/HEA1OR/lot)<br>
  将抽取的蕴含关系按逆否律和传递律扩展，再写回上下文辅助推理。

- [Safeguarding Decentralized Social Media: LLM Agents for Automating Community Rule Compliance](https://arxiv.org/abs/2409.08963)<br>
  对照各服务器公布的社区规则，评估模型识别违规帖和解释判断的能力。

### 2024-08

- [LogicGame: Benchmarking Rule-Based Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2408.15778) · [GitHub](https://github.com/Hypatiaalegra/LogicGame-Data)<br>
  给定游戏规则，分别考查执行指定步骤和自行规划。

- [Symbolic Working Memory Enhances Language Models for Complex Rule Application](https://arxiv.org/abs/2408.13654) · [GitHub](https://github.com/SiyuanWangw/RuleApplication)<br>
  将规则和事实存入工作记忆，每推一步就写回新事实，供下一步匹配。

- [IDEA: Enhancing the Rule Learning Ability of Large Language Model Agent through Induction, Deduction, and Abduction](https://arxiv.org/abs/2408.10455) · [GitHub](https://github.com/KaiyuHe998/RULEARN_IDEA)<br>
  让智能体在交互谜题中猜测物品与密码的对应规则，经行动验证和修订后解题。

- [Chain of Condition: Construct, Verify and Solve Conditions for Conditional Question Answering](https://arxiv.org/abs/2408.05442) · [GitHub](https://github.com/Infinite-set/Chain-of-Condition)<br>
  从文档中提取必要条件及逻辑关系，逐项验证后求解并指出缺失条件。

### 2024-07

- [Follow the Rules: Reasoning for Video Anomaly Detection with Large Language Models](https://arxiv.org/abs/2407.10299) · [GitHub](https://github.com/Yuchen413/AnomalyRuler)<br>
  模型从少量正常视频示例归纳场景规则，再按规则定位测试视频中的异常帧。

- [Beyond Instruction Following: Evaluating Inferential Rule Following of Large Language Models](https://arxiv.org/abs/2407.08440) · [Gitee](https://gitee.com/forangel2014/llm-rule-following-code)<br>
  改变条件规则的数量和写法，考查模型能否从给定事实推出新结论。

### 2024-06

- [Chain-of-Knowledge: Integrating Knowledge Reasoning into Large Language Models by Learning from Knowledge Graphs](https://arxiv.org/abs/2407.00653)<br>
  按图谱关系组合规则构造推理链，训练模型通过试错泛化到未见规则。
