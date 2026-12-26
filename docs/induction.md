# 规则归纳与交互发现

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **93** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-18 · **THIRD-ARC** · [THIRD-ARC: Diagnosing Perceptual Bottlenecks of LLM Agents in Interactive Games with Unknown Rules](https://arxiv.org/abs/2612.30616)<br>
  在未知规则的 ARC-AGI-3 游戏中检查智能体是否漏报或误报状态变化，再用同局面对照追踪这些错误的影响。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/third-intelligence/THIRD-ARC)

- 2026-12-17 · **ARC-AGI-3D** · [ARC-AGI-3D: Benchmarking Task Execution from Abstract Goals in Simulated 3D Environments](https://arxiv.org/abs/2612.28817)<br>
  配对具体和抽象目标指令，在三维交互场景中测试规则发现与计划执行，包含独立的规则发现任务。<br>
  规则归纳与交互发现 · `B` · [Project](https://www.cardinal-agi.com/benchmark/arc-agi-3d)

### 2026-11

- 2026-11-30 · [Guessing Without Momentum: A Language Model States the Rules but Skips the Test](https://arxiv.org/abs/2611.40259)<br>
  在 ARC-AGI-3 的失败节点反复恢复对局，检验能描述规则的语言模型是否会实际测试其预测。<br>
  规则归纳与交互发现 · `D`

- 2026-11-13 · [Interactive Program Induction with Language Model Priors](https://arxiv.org/abs/2611.18485)<br>
  用语言模型提供候选程序的先验，主动查询最能区分候选规则的新输入。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/chanr0/interactive-program-induction)

- 2026-11-07 · **DiSARM** · [DiSARM: Diverse and Surprising Association Rule Mining with Large Language Models](https://arxiv.org/abs/2611.10445)<br>
  结合交易记录的统计信息与大模型对意外程度的判断，筛选多样且有支持的关联规则。<br>
  规则归纳与交互发现 · `M`

- 2026-11-03 · **ALBI** · [ALBI: LLM-Guided Inductive Logic Programming via Iterative Generate-Test-Constrain Refinement](https://arxiv.org/abs/2611.05039)<br>
  由大模型提出逻辑程序，交给 Prolog 测试和反馈约束，并匿名化谓词以检验结构归纳。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/seddiqbenterki/albi)

### 2026-10

- 2026-10-30 · **ERIM** · [Multimodal In-Context Learning with Explicit Rule Induction](https://arxiv.org/abs/2610.41754)<br>
  显式标注多模态示例背后的规则，结合监督微调和强化学习训练模型先归纳再作答。<br>
  规则归纳与交互发现 · `M`

- 2026-10-28 · **Bongard-Forge100k / RuleForge** · [RuleForge: Inferring and Instantiating Latent Visual Rules as Executable Programs](https://arxiv.org/abs/2610.38737)<br>
  从视觉正反例归纳规则，再生成可执行场景程序，用未见规则组合和多次执行检查泛化。<br>
  规则归纳与交互发现 · `B` `M`

- 2026-10-25 · **CascadER** · [Recovering Business Rules as Cascade Lookups for Enterprise Field Prediction](https://arxiv.org/abs/2610.34258)<br>
  从历史订单提出候选业务键，经 SQL 验证后编译为可直接执行的级联查表规则。<br>
  规则归纳与交互发现 · `M` · [ECML PKDD 2026](https://doi.org/10.1007/978-3-032-37682-4_6) · [GitHub](https://github.com/Fireblossom/CascadER)

- 2026-10-19 · **AdaExploreBench** · [AdaExploreBench: Benchmarking LLM Agents for Proactive Exploration and Test-time Adaptation in Evolving Environments](https://arxiv.org/abs/2610.25950)<br>
  把环境动态设为隐藏规则，在规则无提示地变化后测量智能体能否重新搜集证据并更新假设。<br>
  规则归纳与交互发现 · `B`

- 2026-10-19 · **AuDQ** · [AuDQ: Auditable Data Quality through Agentic Rule Discovery](https://arxiv.org/abs/2610.26031)<br>
  通过自主探索或人工引导发现表格数据质量规则，将规则与治理文本及审核记录关联。<br>
  规则归纳与交互发现 · `M` · [EMNLP Industry 2026](https://aclanthology.org/2026.emnlp-industry.113/)

- 2026-10-15 · [Evaluating Inquiry Learning in LLM-Based Agents: Hypothesizing, Reasoning, and Exploration](https://arxiv.org/abs/2610.21604)<br>
  扩展 Countdown 为可干预的交互环境，评估智能体能否通过试验、观察和修正假设恢复变量间关系。<br>
  规则归纳与交互发现 · `B` `D`

- 2026-10-08 · **grasp** · [Learning Probabilistic Logic Programs with Functional Gradient Guided Language Models](https://arxiv.org/abs/2610.12303)<br>
  用函数梯度指导大模型提出一阶规则，再将规则作为弱学习器组合成带权概率逻辑程序。<br>
  规则归纳与交互发现 · `M`

### 2026-09

- 2026-09-28 · [Coding LLMs Can Be Harnessed to Learn Interpretable Models from Data](https://arxiv.org/abs/2610.14006)<br>
  让代码模型根据标注样例逐条构建可解释分类规则，比较其在表格和文本上的泛化。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/Sylindril/CLIPPER)

- 2026-09-28 · [In-Context Learning Amplifies a Latent Symbolic Circuit](https://arxiv.org/abs/2609.36265)<br>
  跨示例数量干预抽象、归纳与检索相关的注意力头，定位示例如何增强规则推断。<br>
  规则归纳与交互发现 · `D` · [ICML Mechanistic Interpretability Workshop 2026](https://openreview.net/forum?id=9MKZdNBMC1) · [GitHub](https://github.com/melissawessel/icl-symbolic)

- 2026-09-26 · **WitnessBench / WitnessGym** · [Witness: Discovery, Deciphering, and Epiphany in Interactive Puzzle Environments](https://arxiv.org/abs/2609.32208)<br>
  在交互式网格谜题中对比已知规则的新组合与全新规则，并用直接提供规则的条件隔离执行难度。<br>
  规则归纳与交互发现 · `B` `M` · [Project](https://witnessbench.ai)

- 2026-09-12 · [Thought without systematicity? Evaluating reasoning models on rule induction tasks](https://arxiv.org/abs/2609.13948)<br>
  对规则归纳题做结构等价的重组与替换，检查同一种规则换了实例后是否仍能稳定求解。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/smonsays/systematicity-eval)

- 2026-09-05 · **LeDQeR** · [Data Quality Rule Generation with LLMs](https://arxiv.org/abs/2609.06053)<br>
  从含错误的数据记录生成候选质量检查规则，再筛选适用于整张表的规则。<br>
  规则归纳与交互发现 · `M`

- 2026-09-02 · [LLMs Learn Better In-Context from Rules than from Examples](https://arxiv.org/abs/2609.03213)<br>
  在相同任务上直接对照规则描述、输入输出示例及其组合，研究指令微调对两种学习方式的影响。<br>
  规则归纳与交互发现 · `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1722/) · [GitHub](https://github.com/tinlaboratory/rules-vs-examples)

### 2026-07

- 2026-07-31 · **MirrorCraft** · [MirrorCraft: Paired Evaluation under Hidden Rule Changes in Minecraft](https://arxiv.org/abs/2607.29218)<br>
  在配对的 Minecraft 世界中只改配方或掉落等隐藏规则，观察智能体能否发现变化并调整行动。<br>
  规则归纳与交互发现 · `B`

- 2026-07-25 · **Reason Popper-ly** · [Reason Popper-ly: Patching In-Context Reasoning with Inductive Logic Programming](https://arxiv.org/abs/2607.23019)<br>
  用归纳逻辑程序设计从推理轨迹学习亲属关系组合规则，在线检错、重写错误步骤并续写。<br>
  规则归纳与交互发现 · `M` · [NeSy 2026](https://openreview.net/pdf?id=wzAIodeIW3)

- 2026-07-13 · **Hourglass** · [Think Through a Bottleneck: Hourglass Reasoning for Rigorous Induction](https://arxiv.org/abs/2607.11696)<br>
  在推理阶段间隔离上下文，只传递压缩的符号模式与规则，用执行错误指导规则修订。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/ZhuHuan09/hourglass-reasoning)

- 2026-07-02 · **ADVENT** · [ADVENT: LLM-Driven Automatic Predicate Invention for ILP](https://arxiv.org/abs/2607.01585)<br>
  让大模型提出有语义的辅助谓词，借助 Prolog 验证后将谓词与归纳规则跨任务复用。<br>
  规则归纳与交互发现 · `M` · [IEEE IRI 2026](https://doi.org/10.1109/IRI69576.2026.00025)

- 2026-07 · **AMATI** · [AMATI at BEA 2026 Shared Task 2: Automatic Short Answer Grading with Inductive Logic Programming and a Large Language Model](https://aclanthology.org/2026.bea-1.89/)<br>
  结合归纳逻辑程序学到的评分规则和 Mistral 对德语简答题评分，比较两类与三类判分效果。<br>
  规则归纳与交互发现 · `M` · BEA 2026

- 2026-07 · **MATSIR** · [LLM Inductive Reasoning Through Multi-Agent Enhanced Monte Carlo Tree Search](https://aclanthology.org/2026.findings-acl.1178/)<br>
  将多智能体协作与蒙特卡洛树搜索结合，通过双重奖励引导候选规则的实质性修订。<br>
  规则归纳与交互发现 · `M` · ACL Findings 2026 · [GitHub](https://github.com/SolarWindRider/MATSIR)

### 2026-06

- 2026-06-25 · **JERP** · [Joint Learning of Experiential Rules and Policies for Large Language Model Agents](https://arxiv.org/abs/2606.27136)<br>
  从同一批交互轨迹同步更新经验规则库与智能体策略，再按当前任务检索规则辅助决策。<br>
  规则归纳与交互发现 · `M`

- 2026-06-23 · **AutoSpec** · [AutoSpec: Safety Rule Evolution for LLM Agents via Inductive Logic Programming](https://arxiv.org/abs/2606.24245)<br>
  从带标签的智能体轨迹中提取误报和漏报反例，用归纳逻辑程序迭代修订安全规则。<br>
  规则归纳与交互发现 · `M`

- 2026-06-15 · **MHL** · [Medical Heuristic Learning: An LLM-Driven Framework for Interpretable and Auditable Clinical Decision Rules](https://arxiv.org/abs/2606.16337)<br>
  结合统计探查与领域知识生成可执行的临床决策规则，保留各版规则并测试特征变化后的修订。<br>
  规则归纳与交互发现 · `M`

- 2026-06-15 · [When Rules Learn: A Self-Evolving Agent for Legal Case Retrieval](https://arxiv.org/abs/2606.17220)<br>
  让智能体生成法律检索的查询改写规则，测试不同组合并根据历史反馈删除无效规则。<br>
  规则归纳与交互发现 · `M` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.2152/)

- 2026-06-03 · **FALSIFYBENCH** · [FALSIFYBENCH: Evaluating Inductive Reasoning in LLMs with Rule Discovery Games](https://arxiv.org/abs/2606.04751)<br>
  让智能体自选例子查询隐藏语义规则，逐轮分析主动寻找反例与归纳成功的关系。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/leobertolazzi/FalsifyBench)

- 2026-06-02 · [Distilling Answer-Set Programming Rules from LLMs for Neurosymbolic Visual Question Answering](https://arxiv.org/abs/2606.03269)<br>
  用视觉问答示例指导大模型扩展答案集程序，根据求解器反馈修正错误规则。<br>
  规则归纳与交互发现 · `M` · [TPLP 2026](https://doi.org/10.1017/S1471068426100684)

- 2026-06-01 · **HERO'S JOURNEY** · [HERO'S JOURNEY: Testing Complex Rule Induction with Text Games](https://arxiv.org/abs/2606.02556)<br>
  以八类文本游戏控制规则形式和可识别性，比较属性与过程规则归纳，并分析多步执行的额外难度。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/asherz720/HerosJourney)

### 2026-05

- 2026-05-29 · **StemBind** · [StemBind: When MLLMs Get Lost Between Rules and Instances in Abstract Visual Reasoning](https://arxiv.org/abs/2606.00148)<br>
  对同一视觉题干分别询问感知、规则和最终选择，定位能报出规则却选错实例的情况。<br>
  规则归纳与交互发现 · `B` `D` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139814) · [GitHub](https://github.com/hexixiang/StemBind) · [Dataset](https://huggingface.co/datasets/user48271/Stembind)

- 2026-05-17 · **A2RBench** · [A2RBench: An Automatic Paradigm for Formally Verifiable Abstract Reasoning Benchmark Generation](https://arxiv.org/abs/2605.17278)<br>
  用模型生成抽象规则题，在保留规则时扩展输入，并用正逆运算的循环一致性检查生成结果。<br>
  规则归纳与交互发现 · `B` `M` · [ICML 2026](https://proceedings.mlr.press/v306/ma26y.html) · [GitHub](https://github.com/MAC-AutoML/A2Rbench)

### 2026-04

- 2026-04-12 · **CHAIRO** · [CHAIRO: Contextual Hierarchical Analogical Induction and Reasoning Optimization for LLMs](https://arxiv.org/abs/2604.10502)<br>
  联合优化相似示例检索、规则归纳和内容审核分类，针对新语境生成适用的审核规则。<br>
  规则归纳与交互发现 · `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.1692/)

- 2026-04-02 · [Failing to Falsify: Evaluating and Mitigating Confirmation Bias in Language Models](https://arxiv.org/abs/2604.02485)<br>
  借助数列三元组的交互规则发现任务检验确认偏误，并将主动寻找反例的行为蒸馏进模型。<br>
  规则归纳与交互发现 · `B` `M` `D` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152161) · [GitHub](https://github.com/ayushjhaveri/llm-confirmation-bias)

### 2026-03

- 2026-03-30 · **World2Rules** · [World2Rules: A Neuro-Symbolic Framework for Learning World-Governing Safety Rules for Aviation](https://arxiv.org/abs/2603.28952)<br>
  从多模态飞行数据与事件报告提议候选事实，再用归纳逻辑程序筛选一致的规则。<br>
  规则归纳与交互发现 · `M`

- 2026-03-24 · **ARC-AGI-3** · [ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence](https://arxiv.org/abs/2603.24621)<br>
  让智能体在没有明确说明的回合制环境中探索操作、推断目标与转移规则，再据此规划行动。<br>
  规则归纳与交互发现 · `B` · [Project](https://arcprize.org/arc-agi/3)

- 2026-03-20 · **ABPR** · [Procedural Refinement by LLM-driven Algorithmic Debugging for ARC-AGI-2](https://arxiv.org/abs/2603.20334)<br>
  把 ARC-AGI-2 的候选变换写成 Prolog 程序，沿证明树定位错误子目标并修订背后的抽象规则。<br>
  规则归纳与交互发现 · `M`

- 2026-03-10 · **PRECEPT** · [PRECEPT: Planning Resilience via Experience, Context Engineering & Probing Trajectories A Unified Framework for Test-Time Adaptation with Compositional Rule Learning and Pareto-Guided Prompt Evolution](https://arxiv.org/abs/2603.09641)<br>
  以结构化条件键检索组合规则，根据来源可靠性与冲突信息动态淘汰失效规则。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/arash-shahmansoori/precept-framework)

- 2026-03-03 · [Rule Learning Based on Large Language Models: A Survey](https://doi.org/10.3724/2096-7004.di.2025.0161)<br>
  梳理神经网络和大语言模型的规则学习方法，讨论知识图谱规则归纳、评测和可解释性。<br>
  规则归纳与交互发现 · `S` · Data Intelligence 2026

### 2026-02

- 2026-02-19 · **ruleXplain** · [Causality by Abstraction: Symbolic Rule Learning in Multivariate Timeseries with Large Language Models](https://arxiv.org/abs/2602.17829)<br>
  使用含时间操作符和延迟语义的受限规则语言，从仿真序列归纳可解释的输入输出关系。<br>
  规则归纳与交互发现 · `M`

### 2026-01

- 2026-01-27 · [LLM-Assisted Logic Rule Learning: Scaling Human Expertise for Time Series Anomaly Detection](https://arxiv.org/abs/2601.19255)<br>
  用专家知识指导时间序列标注，由大模型生成并迭代改进异常检测的符号逻辑规则。<br>
  规则归纳与交互发现 · `M`

## 2025

### 2025-12

- 2025-12-31 · **RIMRULE** · [RIMRULE: Improving Tool-Using Language Agents via MDL-Guided Rule Learning](https://arxiv.org/abs/2601.00086)<br>
  从工具调用失败记录归纳规则，以最小描述长度合并候选规则，在推理时检索注入。<br>
  规则归纳与交互发现 · `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.1599/)

- 2025-12-24 · [Your Reasoning Benchmark May Not Test Reasoning: Revealing Perception Bottleneck in Abstract Reasoning Benchmarks](https://arxiv.org/abs/2512.21329)<br>
  先逐张描述图像，再让模型根据描述归纳规则，分离 Mini-ARC、ACRE 和 Bongard-LOGO 中的视觉与推理错误。<br>
  规则归纳与交互发现 · `D` · [ACL 2026](https://aclanthology.org/2026.acl-long.826/)

- 2025-12-01 · **Chain-of-Rule / RuAE** · [Learned-Rule-Augmented Large Language Model Evaluators](https://arxiv.org/abs/2512.01958)<br>
  从评分数据中用树搜索蒸馏评判规则，再通过引导推理或强化学习训练裁判应用规则。<br>
  规则归纳与交互发现 · `M`

### 2025-11

- 2025-11-18 · **SVBRD-LLM** · [SVBRD-LLM: Self-Verifying Behavioral Rule Discovery for Autonomous Vehicle Identification](https://arxiv.org/abs/2511.14977)<br>
  从交通轨迹对比归纳含条件和阈值的行为规则，再根据独立样本中的误判修订规则库。<br>
  规则归纳与交互发现 · `M`

- 2025-11-13 · [Analogical Structure, Minimal Contextual Cues and Contrastive Distractors: Input Design for Sample-Efficient Linguistic Rule Induction](https://arxiv.org/abs/2511.10441)<br>
  在英文动词交替任务中控制类比结构、最小语境线索和对照干扰项，比较不同模型的规则学习效率。<br>
  规则归纳与交互发现 · `D` · [EACL 2026](https://aclanthology.org/2026.eacl-long.22/)

- 2025-11 · **DIRPP / IMSE** · [Exploring Deductive and Inductive Reasoning Capabilities of Large Language Models in Procedural Planning](https://aclanthology.org/2025.findings-emnlp.887/)<br>
  在流程规划中分测归纳与演绎，让模型先生成多个相似流程，再从中总结可复用的步骤模式。<br>
  规则归纳与交互发现 · `B` `M` · EMNLP Findings 2025

### 2025-10

- 2025-10-22 · **RLIE** · [RLIE: Rule Generation with Logistic Regression, Iterative Refinement, and Evaluation for Large Language Models](https://arxiv.org/abs/2510.19698)<br>
  让模型提出自然语言规则，用逻辑回归学习规则权重并按预测错误迭代修订。<br>
  规则归纳与交互发现 · `M`

- 2025-10-16 · **CodeSeq** · [Code-driven Number Sequence Calculation: Enhancing the inductive Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2510.14620)<br>
  从数列归纳可执行通项，用失败测试的修正轨迹和自主生成测试用例的反馈训练模型。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/141forever/CodeSeq)

- 2025-10-11 · [A Survey of Inductive Reasoning for Large Language Models](https://arxiv.org/abs/2510.10182)<br>
  按训练、测试时搜索与数据增强整理归纳方法，并讨论用观测覆盖率统一评测候选规则。<br>
  规则归纳与交互发现 · `S` · [ACL 2026](https://aclanthology.org/2026.acl-long.1447/) · [GitHub](https://github.com/BDML-lab/llm-inductive-reasoning-survey)

### 2025-09

- 2025-09-29 · **CEL** · [Cogito, Ergo Ludo: An Agent that Learns to Play by Reasoning and Planning](https://arxiv.org/abs/2509.25052)<br>
  在网格游戏中反思每局轨迹，分别更新环境规则和行动策略，测试从零发现玩法的能力。<br>
  规则归纳与交互发现 · `M`

- 2025-09-26 · **ILP-CoT** · [Abductive Logical Rule Induction by Bridging Inductive Logic Programming and Multimodal Large Language Models](https://arxiv.org/abs/2509.21874)<br>
  多模态模型先提议规则结构以缩小搜索空间，归纳逻辑程序再校正事实并求出规则。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/future-item/ILP-CoT)

- 2025-09-20 · **LLM2LAS** · [Question Answering with LLMs and Learning from Answer Sets](https://arxiv.org/abs/2509.16590)<br>
  先让大模型抽取文本语义结构，再用 ILASP 从样例学习规则，交给答案集求解器回答新问题。<br>
  规则归纳与交互发现 · `M` · [TPLP 2026](https://doi.org/10.1017/S1471068425100343)

- 2025-09-12 · **SIRBench-V1** · [On LLM-Based Scientific Inductive Reasoning Beyond Equations](https://arxiv.org/abs/2509.16226)<br>
  将规则归纳放入具体科学情境，测量模型能否从少量现象总结非方程形式的规律并迁移。<br>
  规则归纳与交互发现 · `B` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.476/) · [GitHub](https://github.com/thunlp/SIR-Bench)

### 2025-08

- 2025-08-31 · [Analysis of Error Sources in LLM-based Hypothesis Search for Few-Shot Rule Induction](https://arxiv.org/abs/2509.01016)<br>
  比较少样本规则归纳中的假设搜索与直接程序生成，分析候选假设生成阶段的错误来源。<br>
  规则归纳与交互发现 · `D`

### 2025-07

- 2025-07-05 · [LLMs model how humans induce logically structured rules](https://arxiv.org/abs/2507.03876)<br>
  在人类逻辑概念学习实验中比较语言模型和贝叶斯模型，分析二者归纳出的规则有何不同。<br>
  规则归纳与交互发现 · `D` · [Journal of Memory and Language 2026](https://doi.org/10.1016/j.jml.2025.104675)

### 2025-06

- 2025-06-18 · **SLR-Bench / SLR** · [SLR: Automated Synthesis for Scalable Logical Reasoning](https://arxiv.org/abs/2506.15787)<br>
  同步合成隐藏规则、题目与可执行验证程序，在二十级课程中逐步提高关系、算术和递归复杂度。<br>
  规则归纳与交互发现 · `B` `M` · [GitHub](https://github.com/ml-research/ScalableLogicalReasoning)

### 2025-05

- 2025-05-30 · [Reasoning Can Hurt the Inductive Abilities of Large Language Models](https://arxiv.org/abs/2505.24225)<br>
  在四类隐藏规则游戏中对照直接作答与思维链推理，发现部分模型的规则归纳表现会因显式推理下降。<br>
  规则归纳与交互发现 · `B` `D` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/94f087ae1cc87511d7b098359fc4eaae-Abstract-Conference.html)

- 2025-05-29 · **PBEBench** · [PBEBench: A Multi-Step Programming by Examples Reasoning Benchmark inspired by Historical Linguistics](https://arxiv.org/abs/2505.23126)<br>
  从输入输出样例恢复多步字符串改写程序，测试多个简单规则的顺序组合。<br>
  规则归纳与交互发现 · `B` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.432/)

- 2025-05-28 · **MultiStAR** · [Beyond Perception: Evaluating Abstract Visual Reasoning through Multi-Stage Task](https://arxiv.org/abs/2505.21850)<br>
  在 RAVEN 衍生题上分别评测基础视觉感知、规则发现等中间步骤和最终结果。<br>
  规则归纳与交互发现 · `B` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.2/)

- 2025-05-27 · [Hypothesis Generation via LLM-Automated Language Bias for ILP](https://arxiv.org/abs/2505.21486)<br>
  用多个大模型智能体从文本定义谓词、类型与关系模板，将事实交给归纳逻辑求解器学习一致规则。<br>
  规则归纳与交互发现 · `M` · [AAAI LMReasoning Bridge 2026](https://openreview.net/pdf/90da2747d87d4c8696f7a57833249169ed8d21da.pdf)

- 2025-05-27 · **MME-Reasoning** · [MME-Reasoning: A Comprehensive Benchmark for Logical Reasoning in MLLMs](https://arxiv.org/abs/2505.21327)<br>
  分开构造多模态归纳、演绎和溯因问题，控制视觉感知和背景知识对规则推断测量的干扰。<br>
  规则归纳与交互发现 · `B` · [GitHub](https://github.com/Alpha-Innovator/MME-Reasoning) · [Dataset](https://huggingface.co/datasets/U4R/MME-Reasoning)

- 2025-05-20 · **LRI** · [Legal Rule Induction: Towards Generalizable Principle Discovery from Analogous Judicial Precedents](https://arxiv.org/abs/2505.14104)<br>
  从相似中国司法判例中归纳共享前提、规范行为及法律后果，检验裁判原则能否泛化并避免过度概括。<br>
  规则归纳与交互发现 · `B` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.963/) · [GitHub](https://github.com/HKUST-KnowComp/Legal-Rule-Induction)

- 2025-05-17 · **ARC-AGI-2** · [ARC-AGI-2: A New Challenge for Frontier AI Reasoning Systems](https://arxiv.org/abs/2505.11831)<br>
  用成对示例展示未知网格变换，测试模型能否发现并组合规则，在新输入上构造正确输出。<br>
  规则归纳与交互发现 · `B` · [GitHub](https://github.com/arcprize/ARC-AGI-2)

- 2025-05-17 · **LogiEval / LogiEval-Hard** · [Evaluating the Logical Reasoning Abilities of Large Reasoning Models](https://arxiv.org/abs/2505.11854)<br>
  根据人类考试题区分演绎、归纳、类比和溯因，在逻辑序列与论证分析中比较模型的表现。<br>
  规则归纳与交互发现 · `B`

### 2025-04

- 2025-04-14 · **ReDis** · [Improving In-Context Learning with Reasoning Distillation](https://arxiv.org/abs/2504.10647)<br>
  通过数据增强、过滤和推理蒸馏，帮助模型从列表函数与网格示例中归纳输入输出规则。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/NafisSadeq/reasoning-distillation)

- 2025-04-07 · [Do Large Language Models Truly Grasp Addition? A Rule-Focused Diagnostic Using Two-Integer Arithmetic](https://arxiv.org/abs/2504.05262)<br>
  借助交换律、数字符号重映射和长度变化，诊断模型能否在表面形式变化时保持加法规则。<br>
  规则归纳与交互发现 · `B` `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.681/) · [GitHub](https://github.com/kuri-leo/llm-arithmetic-diagnostic)

- 2025-04 · [From Reasoning to Learning: A Survey on Hypothesis Discovery and Rule Learning with Large Language Models](https://arxiv.org/abs/2505.21935)<br>
  从假设生成、应用和验证梳理大模型如何在溯因、演绎与归纳之间切换。<br>
  规则归纳与交互发现 · `S` · [TMLR 2025](https://openreview.net/pdf?id=d7W38UzUg0)

### 2025-03

- 2025-03-29 · **CodeARC** · [CodeARC: Benchmarking Reasoning Capabilities of LLM Agents for Inductive Program Synthesis](https://arxiv.org/abs/2503.23145)<br>
  允许智能体调用隐藏目标函数获得反馈，再以新输入测试归纳程序能否复现目标行为。<br>
  规则归纳与交互发现 · `B` · [COLM 2025](https://openreview.net/pdf?id=Q5pVZCrrKr) · [GitHub](https://github.com/Anjiang-Wei/CodeARC)

- 2025-03-17 · **CodeSeq** · [Code-Driven Inductive Synthesis: Enhancing Reasoning Abilities of Large Language Models with Sequences](https://arxiv.org/abs/2503.13109)<br>
  把数列规律归纳转化成代码求解通项的任务，利用单元测试提供逐例监督信号。<br>
  规则归纳与交互发现 · `M`

- 2025-03-10 · **EditLord** · [EditLord: Learning Code Transformation Rules for Code Editing](https://arxiv.org/abs/2504.15284)<br>
  从成对代码样例归纳可复用的变换规则，再将规则实例化用于微调或迭代编辑。<br>
  规则归纳与交互发现 · `M` · [ICML 2025](https://proceedings.mlr.press/v267/li25al.html)

### 2025-02

- 2025-02-27 · [Emergent Symbolic Mechanisms Support Abstract Reasoning in Large Language Models](https://arxiv.org/abs/2502.20332)<br>
  在 Llama 3 70B 中定位把符号抽象、序列归纳与变量值检索串联起来的注意力头。<br>
  规则归纳与交互发现 · `D` · [ICML 2025](https://proceedings.mlr.press/v267/yang25c.html)

- 2025-02-22 · **Robust Rule Induction / SRR** · [Patterns Over Principles: The Fragility of Inductive Reasoning in LLMs under Noisy Observations](https://arxiv.org/abs/2502.16169)<br>
  引入带噪示例，分别测量答案准确率与规则一致性，用多样化采样和执行反馈修订假设。<br>
  规则归纳与交互发现 · `B` `M` `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1006/) · [GitHub](https://github.com/lcy2723/Robust-Rule-Induction)

- 2025-02-20 · **InductionBench** · [InductionBench: LLMs Fail in the Simplest Complexity Class](https://arxiv.org/abs/2502.15823)<br>
  按次正则函数层级控制字符串变换的复杂度，观察模型能否从示例恢复简单变换规则。<br>
  规则归纳与交互发现 · `B` · [ACL 2025](https://aclanthology.org/2025.acl-long.1287/) · [GitHub](https://github.com/Wenyueh/inductive_reasoning_benchmark)

- 2025-02-16 · **LogiDynamics** · [LogiDynamics: Unraveling the Dynamics of Inductive, Abductive and Deductive Logical Inferences in LLM Reasoning](https://arxiv.org/abs/2502.11176)<br>
  在类比题上控制模态、难度和答案形式，对比直接归纳与先溯因再演绎的推理流程。<br>
  规则归纳与交互发现 · `B` `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1045/) · [GitHub](https://github.com/HKUST-KnowComp/LogiDynamics)

- 2025-02-14 · **MIR-Bench** · [MIR-Bench: Can Your LLM Recognize Complicated Patterns via Many-Shot In-Context Reasoning?](https://arxiv.org/abs/2502.09933)<br>
  用长上下文中大量输入输出示例测试模型能否归纳同一潜在函数并预测新样例。<br>
  规则归纳与交互发现 · `B` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/796076672b00f54fb01d05a2e5fde363-Abstract-Datasets_and_Benchmarks_Track.html) · [GitHub](https://github.com/KaiYan289/MIR-Bench)

- 2025-02-09 · **ARISE** · [ARISE: Iterative Rule Induction and Synthetic Data Generation for Text Classification](https://arxiv.org/abs/2502.05923)<br>
  从句法片段归纳文本分类规则，让规则筛选与合成数据生成相互迭代。<br>
  规则归纳与交互发现 · `M` · [NAACL Findings 2025](https://aclanthology.org/2025.findings-naacl.359/)

### 2025-01

- 2025-01 · **UniADILR** · [Evaluating Generalization Capability of Language Models across Abductive, Deductive and Inductive Logical Reasoning](https://aclanthology.org/2025.coling-main.330/)<br>
  在共享逻辑成分的归纳、演绎和溯因任务上测试跨推理类型与未见规则泛化。<br>
  规则归纳与交互发现 · `B` · COLING 2025 · [GitHub](https://github.com/YuSheng-00/UniADILR)

## 2024

### 2024-12

- 2024-12-20 · [Can Input Attributions Explain Inductive Reasoning in In-Context Learning?](https://arxiv.org/abs/2412.15628)<br>
  让大多数示例同时符合多个规则，检验归因方法能否找出唯一消除歧义的关键示例。<br>
  规则归纳与交互发现 · `B` `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1092/) · [GitHub](https://github.com/muyo8692/input-attribution-icl)

- 2024-12-18 · **Mixture of Concepts** · [Generating Diverse Hypotheses for Inductive Reasoning](https://arxiv.org/abs/2412.13422)<br>
  先生成不同概念再提出规则假设，减少独立采样反复产生语义相同候选的情况。<br>
  规则归纳与交互发现 · `M` · [NAACL 2025](https://aclanthology.org/2025.naacl-long.429/)

- 2024-12-18 · [On the Role of Model Prior in Real-World Inductive Reasoning](https://arxiv.org/abs/2412.13645)<br>
  通过删除示例与翻转标签，区分模型先验和上下文证据对自然语言假设生成的贡献。<br>
  规则归纳与交互发现 · `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.534/)

- 2024-12-09 · [Inductive Linguistic Reasoning with Large Language Models](https://arxiv.org/abs/2412.17819)<br>
  根据种子例句生成类比示例，帮助模型从低资源语言谜题中推断语法规律。<br>
  规则归纳与交互发现 · `M` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1171/)

### 2024-11

- 2024-11-04 · **RuAG** · [RuAG: Learned-rule-augmented Generation for Large Language Models](https://arxiv.org/abs/2411.03349)<br>
  用语言模型定义谓词，以蒙特卡洛树搜索从离线数据中提炼一阶规则，再转为自然语言加入下游推理提示。<br>
  规则归纳与交互发现 · `M` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5d7e8991f75f3e5af14edf7aebb5be5e-Abstract-Conference.html) · [GitHub](https://github.com/microsoft/RuAG)

### 2024-10

- 2024-10-22 · [Learning Mathematical Rules with Large Language Models](https://arxiv.org/abs/2410.16973)<br>
  以分配律和方程化简等规则合成微调数据，测试模型能否把所学规则迁移到应用题。<br>
  规则归纳与交互发现 · `M` `D` · [NeurIPS MATH-AI Workshop 2024](https://openreview.net/pdf?id=tIlDF5B6T4)

- 2024-10-12 · **MIRAGE** · [MIRAGE: Evaluating and Explaining Inductive Reasoning Process in Language Models](https://arxiv.org/abs/2410.09542)<br>
  分别检查归纳出的规则与新样例答案，揭示模型可借邻近样例答对却未恢复正确规则。<br>
  规则归纳与交互发现 · `B` `D` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b782a3462ee9d566291cff148333ea9b-Abstract-Conference.html) · [GitHub](https://github.com/BugMakerzzz/mirage)

- 2024-10-10 · **Mars / Induction from Reflection** · [Mars: Situated Inductive Reasoning in an Open-World Environment](https://arxiv.org/abs/2410.08126)<br>
  改变游戏环境中的生存与任务依赖规则，要求模型从交互轨迹反思归纳并据此决策。<br>
  规则归纳与交互发现 · `B` `M` · [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/1fb6d0b52f5e41b11392841a66dbfe7d-Abstract.html) · [GitHub](https://github.com/XiaojuanTang/Mars)

- 2024-10-09 · **WALL-E** · [WALL-E: World Alignment by Rule Learning Improves World Model-based LLM Agents](https://arxiv.org/abs/2410.07484)<br>
  根据世界模型预测和环境反馈的差异，迭代归纳、更新和删减描述环境动态的规则。<br>
  规则归纳与交互发现 · `M` · [NeurIPS 2025](https://papers.nips.cc/paper_files/paper/2025/hash/5e772a13ccba5255331240dcd99aa38b-Abstract-Conference.html) · [GitHub](https://github.com/elated-sawyer/WALL-E)

### 2024-08

- 2024-08-26 · **SayRea** · [Say Your Reason: Extract Contextual Rules In Situ for Context-aware Service Recommendation](https://arxiv.org/abs/2408.13977)<br>
  在用户交互中提取个性化的情境条件和偏好规则，应用于服务推荐。<br>
  规则归纳与交互发现 · `M`

- 2024-08-19 · **RULEARN / IDEA** · [IDEA: Enhancing the Rule Learning Ability of Large Language Model Agent through Induction, Deduction, and Abduction](https://arxiv.org/abs/2408.10455)<br>
  在交互任务中先溯因提出假设，再演绎制定验证计划，并用新观测归纳修订规则。<br>
  规则归纳与交互发现 · `B` `M` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.698/) · [GitHub](https://github.com/KaiyuHe998/RULEARN_IDEA)

### 2024-07

- 2024-07-31 · **SolverLearner** · [Inductive or Deductive? Rethinking the Fundamental Reasoning Abilities of LLMs](https://arxiv.org/abs/2408.00114)<br>
  让语言模型从样例推断函数，将执行交给外部求解过程，以隔离归纳和演绎错误。<br>
  规则归纳与交互发现 · `M` `D`

- 2024-07-14 · **AnomalyRuler** · [Follow the Rules: Reasoning for Video Anomaly Detection with Large Language Models](https://arxiv.org/abs/2407.10299)<br>
  从正常视频片段归纳场景规则，再依据这些规则推断新视频中的异常。<br>
  规则归纳与交互发现 · `M` · [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/10568.pdf) · [GitHub](https://github.com/Yuchen413/AnomalyRuler)
