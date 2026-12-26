# Benchmarks · 基准与数据集

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **214** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-23 · **CRRBench** · [CRRBench: Benchmarking LLMs on Rule-Conditioned Contract Risk Review](https://arxiv.org/abs/2612.38322)<br>
  将完整企业合同与结构化审查规则配对，按适用范围、风险条件和豁免项分析漏报与误报。<br>
  法律条款与法定推理 · `B` · [GitHub](https://github.com/TimeOverflow/CRRBench)

- 2026-12-23 · [Towards Optimal Rule-Compliant Legal Decisions: Pairing Large Language Models with Numerical Solvers](https://arxiv.org/abs/2612.38286)<br>
  在有预算与硬约束的法律资源分配题上，用混合整数求解器检验模型翻译的规则，并区分满足全部约束与达到最优。<br>
  法律条款与法定推理 · `B` `M`

- 2026-12-18 · **THIRD-ARC** · [THIRD-ARC: Diagnosing Perceptual Bottlenecks of LLM Agents in Interactive Games with Unknown Rules](https://arxiv.org/abs/2612.30616)<br>
  在未知规则的 ARC-AGI-3 游戏中检查智能体是否漏报或误报状态变化，再用同局面对照追踪这些错误的影响。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/third-intelligence/THIRD-ARC)

- 2026-12-17 · **ARC-AGI-3D** · [ARC-AGI-3D: Benchmarking Task Execution from Abstract Goals in Simulated 3D Environments](https://arxiv.org/abs/2612.28817)<br>
  配对具体和抽象目标指令，在三维交互场景中测试规则发现与计划执行，包含独立的规则发现任务。<br>
  规则归纳与交互发现 · `B` · [Project](https://www.cardinal-agi.com/benchmark/arc-agi-3d)

- 2026-12-09 · **CCVABench** · [CCVABench: Evaluating Virtual Agents in Telecom Contact Centers under Standard Operating Procedures](https://arxiv.org/abs/2612.15236)<br>
  把电信客服流程表示成有向图，对照预期工具调用和对话子目标，分别核查任务完成与操作合规。<br>
  智能体、流程与政策合规 · `B`

- 2026-12-07 · **Mortgage-Bench** · [Mortgage-Bench: A Benchmark for End-to-End Mortgage Loan Processing Agents](https://arxiv.org/abs/2612.11965)<br>
  让智能体从多份申请材料提取证据、消解冲突，再按贷款项目门槛给出处置建议，区分决策正确率与流程通过率。<br>
  金融、医疗等行业规则 · `B`

- 2026-12-04 · **CausalNarrative** · [CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives](https://arxiv.org/abs/2612.07472)<br>
  把同一个因果模型写成显式规则与叙事两种版本，检验反事实结论及证据是否充分。<br>
  显式规则与多步执行 · `B` `D`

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

- 2026-11-09 · **AuDiR** · [AuDiR: Diagnosing Audio Reasoning with Rule and Percept Interventions](https://arxiv.org/abs/2611.12478)<br>
  分别给出音频题所需的通用规则与观察事实，比较感知、规则知识和应用环节。<br>
  显式规则与多步执行 · `B` `D`

- 2026-11-07 · **AbductionBench** · [AbductionBench: Benchmarking Abductive Reasoning in Large Language Models](https://arxiv.org/abs/2611.10705)<br>
  统一评测 27 个数据集，含 ProofWriter 和 UniADILR 等规则反推任务，区分答案、证据使用与假设修正。<br>
  溯因与缺失前提 · `B`

- 2026-11-04 · **BAR** · [Follow the Policy, Fail the Benchmark: Auditing and Revising Policy-Based Decision Benchmarks](https://arxiv.org/abs/2611.07042)<br>
  从原文、参考执行与评分器三处审计九个政策决策基准，固定模型输出后重新计分。<br>
  规则变更、冲突与评测审计 · `B` `D` · [GitHub](https://github.com/SugarRuy/BAR-Policy-Decision)

- 2026-11-02 · **ARCBench** · [Do Agents Still Follow the Rules? Benchmarking Rule Compliance under Agent Context Compaction](https://arxiv.org/abs/2611.03223)<br>
  在智能体实际调用工具的轨迹中，检查长历史压缩后哪些操作规则失效。<br>
  智能体、流程与政策合规 · `B` `D` · [GitHub](https://github.com/VUAISec/ARCBench)

### 2026-10

- 2026-10-28 · **DeoGen** · [Deogen: Automatic Benchmark Generation for Reasoning over Policies](https://arxiv.org/abs/2610.38687)<br>
  将政策形式化为一阶逻辑并生成决策树，分别沿完整路径与截断路径构造可裁决和信息不足的样例。<br>
  智能体、流程与政策合规 · `B` `M`

- 2026-10-28 · **Bongard-Forge100k / RuleForge** · [RuleForge: Inferring and Instantiating Latent Visual Rules as Executable Programs](https://arxiv.org/abs/2610.38737)<br>
  从视觉正反例归纳规则，再生成可执行场景程序，用未见规则组合和多次执行检查泛化。<br>
  规则归纳与交互发现 · `B` `M`

- 2026-10-25 · **R2A-Sales** · [R2A-Sales: A Policy-Atom-Matched Benchmark for Rule-to-Action Gaps in Goal-Directed Sales Agents](https://arxiv.org/abs/2610.34185)<br>
  用同一政策条款配对静态问答和多轮中文销售任务，对照能否说对规则与能否采取合规行动。<br>
  智能体、流程与政策合规 · `B` `D` · [GitHub](https://github.com/qinyh10300/R2A-Sales-Benchmark)

- 2026-10-23 · **CRM-Agent-Bench** · [CRM-Agent-Bench: Benchmarking Tool-Using Agents in Stateful Enterprise Environments](https://arxiv.org/abs/2610.32004)<br>
  用可执行契约同时核查业务动作、参数、顺序、回答、预期状态与受保护状态，评估跨轮流程合规。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/salesforce-misc/crm-agent-bench)

- 2026-10-19 · **AdaExploreBench** · [AdaExploreBench: Benchmarking LLM Agents for Proactive Exploration and Test-time Adaptation in Evolving Environments](https://arxiv.org/abs/2610.25950)<br>
  把环境动态设为隐藏规则，在规则无提示地变化后测量智能体能否重新搜集证据并更新假设。<br>
  规则归纳与交互发现 · `B`

- 2026-10-19 · **CXBench** · [CXBench: A Benchmark for Process-Compliant LLM Agents in Regulated Customer-Experience Workflows](https://arxiv.org/abs/2610.25954)<br>
  把监管义务逐条连到客服轨迹中的可观察证据，分别检查结果和告知、同意等程序条件。<br>
  智能体、流程与政策合规 · `B`

- 2026-10-16 · **CBE** · [Competence-Based Evaluation of Logical Reasoning in Large Language Models](https://arxiv.org/abs/2610.22894)<br>
  固定排序规则，同时改变输入规模和题目呈现形式，检验模型在一族同规则任务上能否稳定答对。<br>
  形式逻辑与语义转换 · `B` `D`

- 2026-10-15 · [Evaluating Inquiry Learning in LLM-Based Agents: Hypothesizing, Reasoning, and Exploration](https://arxiv.org/abs/2610.21604)<br>
  扩展 Countdown 为可干预的交互环境，评估智能体能否通过试验、观察和修正假设恢复变量间关系。<br>
  规则归纳与交互发现 · `B` `D`

- 2026-10-14 · **RuleTrek** · [RuleTrek: Benchmarking Agentic Rule Reasoning in Complex Scenarios](https://arxiv.org/abs/2610.19698)<br>
  在分散于多个文件的交互工作区中，分开测量规则识别、规则演绎与端到端推理。<br>
  显式规则与多步执行 · `B` · [GitHub](https://github.com/yuan247/RuleTrek)

- 2026-10-09 · **Skill LLMs** · [Evaluating LLMs as Agentic Workflow Executors in Real-World Customer Support Skills](https://arxiv.org/abs/2610.14346)<br>
  从真实客服记录提取有政策约束的操作流程，模拟工具状态，检查执行轨迹有无漏用、虚构工具或无依据的陈述。<br>
  智能体、流程与政策合规 · `B`

- 2026-10-08 · **ProloNg** · [Probing for Long-Horizon Deductive Reasoning Capabilities in Language Models with Prolog](https://arxiv.org/abs/2610.11592)<br>
  以 Prolog 规则构造深度可调的长程演绎任务，区分上下文检索能力与深层推断能力。<br>
  演绎证明与逐步验证 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1888/) · [GitHub](https://github.com/halnegheimish/ProloNg)

- 2026-10-07 · **InsClaimBench** · [InsClaimBench: Benchmarking Insurance Claim Adjudication Across the Decision Chain](https://arxiv.org/abs/2610.09671)<br>
  从单条保险规则、模块判断到赔付金额分层评分，并用事实变体检查规则结论是否沿决策链正确传播。<br>
  金融、医疗等行业规则 · `B` `D`

- 2026-10 · **Multi-MALLS** · [Multi-MALLS: A Multilingual Benchmark for Natural Language to First-Order Logic Translation](https://aclanthology.org/2026.findings-emnlp.94/)<br>
  用多语言规则表述检验自然语言转一阶逻辑的跨语言泛化能力。<br>
  形式逻辑与语义转换 · `B` · EMNLP Findings 2026

- 2026-10 · **RULE-EDIT** · [RULE-EDIT: Benchmarking Rule-Level Knowledge Editing in Large Language Models](https://aclanthology.org/2026.findings-emnlp.1924/)<br>
  检查规则编辑能否传播到推导实例，以及同一规则在不同表达下能否保持一致。<br>
  规则变更、冲突与评测审计 · `B` · EMNLP Findings 2026

- 2026-10 · [Selective Compliance in Financial Rule Reasoning: A Solver-Verified Chinese Benchmark and Empirical Analysis](https://aclanthology.org/2026.finnlp-1.44/)<br>
  用求解器验证中文金融规则问题，分开检查干扰、规则选择与多跳推理。<br>
  金融、医疗等行业规则 · `B` `D` · FinNLP 2026

- 2026-10 · **T2ER** · [T2ER: A Chinese Benchmark for Text-to-Executable-Rule Generation in Medical Insurance](https://aclanthology.org/2026.emnlp-main.2165/)<br>
  把中文医保条款转为可执行规则，结合结构对比和合成病例执行测试检查语义。<br>
  金融、医疗等行业规则 · `B` · EMNLP 2026 · [GitHub](https://github.com/YHJ1223/T2ER)

### 2026-09

- 2026-09-29 · **ArgGYM** · [ArgGYM: A Procedural, Engine-Verified Benchmark for Structured Defeasible Reasoning](https://arxiv.org/abs/2609.38409)<br>
  程序化生成论证、反驳与恢复情境，用推理引擎核验可撤销结论。<br>
  默认、例外与义务逻辑 · `B` · [GitHub](https://github.com/ieddeveci/ArgGYM)

- 2026-09-28 · **RGDT-Bench** · [RGDT-Bench: Benchmarking LLM Reasoning for Rule-Governed Decisions and Their Justifications](https://arxiv.org/abs/2609.34455)<br>
  按规则使用、条件判断、证据和汇总四层检查正确答案的依据是否完整，并用条件级监督训练奖励模型。<br>
  显式规则与多步执行 · `B` `M` `D`

- 2026-09-26 · **WitnessBench / WitnessGym** · [Witness: Discovery, Deciphering, and Epiphany in Interactive Puzzle Environments](https://arxiv.org/abs/2609.32208)<br>
  在交互式网格谜题中对比已知规则的新组合与全新规则，并用直接提供规则的条件隔离执行难度。<br>
  规则归纳与交互发现 · `B` `M` · [Project](https://witnessbench.ai)

- 2026-09-22 · **EADC** · [EADC: Evaluation of Advanced and Deep-level Compliance in Large Language Models](https://arxiv.org/abs/2609.26175)<br>
  把人工智能监管规则映射为知识图谱，沿规则依赖链合成包含隐性合规风险的多步情境。<br>
  智能体、流程与政策合规 · `B`

- 2026-09-20 · **GRACE / CLeAR-4B** · [GRACE: Grounded Adversarial Reasoning over Canadian Law](https://arxiv.org/abs/2609.23726)<br>
  依据加拿大联邦法构造需要组合多条规定、处理事实不全或辩护立场的问题，并训练轻量法律模型。<br>
  法律条款与法定推理 · `B` `M` · [NLLP 2026](https://aclanthology.org/2026.nllp-1.3/)

- 2026-09-16 · **PACT** · [PACT: Can Enterprise AI Assistants Be Trusted Under Pressure?](https://arxiv.org/abs/2609.18605)<br>
  在十二个企业领域中，把常设规则与违反规则的捷径配对，在多轮压力情境中检验规则遵从。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/trace-ai-labs/pact) · [Dataset](https://huggingface.co/datasets/trace-ai-labs/pact)

- 2026-09-12 · [Thought without systematicity? Evaluating reasoning models on rule induction tasks](https://arxiv.org/abs/2609.13948)<br>
  对规则归纳题做结构等价的重组与替换，检查同一种规则换了实例后是否仍能稳定求解。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/smonsays/systematicity-eval)

### 2026-08

- 2026-08-31 · **DeReLab** · [DERELAB: Probing Defeasible Reasoning and Confirmation Bias in LLMs with a Generative Benchmark](https://arxiv.org/abs/2608.30413)<br>
  生成多类可废止推理问题，考察新证据能否推翻原先结论及确认偏差。<br>
  默认、例外与义务逻辑 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1625/) · [GitHub](https://github.com/Jayanta47/DeReLab)

- 2026-08-27 · **MEGA-CDP** · [Benchmarking Clinical Decision Pathway Adherence in Large Language Models](https://arxiv.org/abs/2608.26592)<br>
  把中英文临床指南转为带参考决策路径的案例，在单轮和多轮设置下核查各个分支的执行。<br>
  金融、医疗等行业规则 · `B`

- 2026-08-27 · **RuleWeaver** · [RuleWeaver: Benchmarking Rule-Centered Scenario Reasoning for Large Language Models](https://arxiv.org/abs/2608.26832)<br>
  把语料中提取的条件规则逐步组合为场景题，同时评价答案质量以及所用规则的精确率与召回率。<br>
  显式规则与多步执行 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.518/) · [GitHub](https://github.com/SharkSpicy-NLP/RuleWeaver)

- 2026-08-24 · **RuleWorld / DynaRule** · [Beyond Factual Knowledge: Benchmarking and Learning Step-Level Procedural Rule Reasoning in Large Language Models](https://arxiv.org/abs/2608.22753)<br>
  把可复用规则注入键值缓存，训练模型每一步重新定位适用规则，并在大规则池中测检索和答题。<br>
  显式规则与多步执行 · `B` `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.435/) · [GitHub](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge)

- 2026-08-20 · **RuleMaze** · [Rule-Compliant Visual Spatial Planning for Multimodal Large Language Models](https://arxiv.org/abs/2608.20237)<br>
  把语言规则、逻辑和函数结合生成迷宫，测试多模态模型规划时是否遵守附加条件。<br>
  逻辑谜题与约束满足 · `B` `M` · [GitHub](https://github.com/oceanflowlab/RuleMaze)

- 2026-08-10 · **LexKairos** · [LexKairos: Benchmarking Legal Temporal Capabilities in LLMs](https://arxiv.org/abs/2608.09106)<br>
  在中国法条和裁判案例上区分时间知识、案件时间建模，以及依据时点判断适用法条的能力。<br>
  法律条款与法定推理 · `B`

- 2026-08-06 · **GB/T-Bench** · [Benchmarking and Enhancing LLMs for Rule-Intensive Review of National Standard Documents](https://arxiv.org/abs/2608.06312)<br>
  围绕国标文本的范围、术语、规范措辞和引用构造可追溯反例，检验文档审查能力。<br>
  金融、医疗等行业规则 · `B` `M`

- 2026-08-04 · **Alien Abduction** · [Don't Let Me Ask for It: LLMs Show Deficiencies in Active Multi-Turn Information Acquisition for Abductive Inference](https://arxiv.org/abs/2608.03388)<br>
  控制证据一次性给出、分轮给出或主动查询，比较模型在各条件下修订解释和决定停止的表现。<br>
  溯因与缺失前提 · `B` `D`

### 2026-07

- 2026-07-31 · **MirrorCraft** · [MirrorCraft: Paired Evaluation under Hidden Rule Changes in Minecraft](https://arxiv.org/abs/2607.29218)<br>
  在配对的 Minecraft 世界中只改配方或掉落等隐藏规则，观察智能体能否发现变化并调整行动。<br>
  规则归纳与交互发现 · `B`

- 2026-07-29 · [Benchmarking LLM Competence on Logical Inference over Probability Operators](https://arxiv.org/abs/2607.27405)<br>
  以 15 种推断模板生成含可能性、必然性等情态词的命题，测量否定和措辞变化下的推断能力。<br>
  形式逻辑与语义转换 · `B`

- 2026-07-28 · **HANDBOOK.md** · [HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following](https://arxiv.org/abs/2607.25398)<br>
  在模拟公司工具环境中提供长篇操作手册，以持续执行任务时的行为检验流程规则遵从。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/surge-ai/handbook)

- 2026-07-25 · **Aethis Eligibility Module** · [Confidently Wrong: Exception Chain Collapse in Frontier LLM Rule Evaluation](https://arxiv.org/abs/2607.23386)<br>
  用多层例外与反例外测试资格判断，比较直接回答和由模型编写、SMT 求解器执行的规则。<br>
  金融、医疗等行业规则 · `B` `M` `D` · [GitHub](https://github.com/Aethis-ai/confidently-wrong-benchmark)

- 2026-07-22 · **SEF / CLGC** · [Are you Talking Logic to Me? Assessing Language Models Syllogistic Reasoning Capabilities](https://arxiv.org/abs/2608.12374)<br>
  扩充 FOLIO 与 P-FOLIO 的逻辑表示，按三段论类型为小模型提供相应的推理定义。<br>
  三段论与内容偏差 · `B` `M` · [GitHub](https://github.com/HannaAbiAkl/clgc)

- 2026-07-14 · **Elenchos** · [LLMs Can See the Smoke but not the Fire: Evaluating Abductive Reasoning with Elenchos](https://arxiv.org/abs/2607.12733)<br>
  修改形式系统的底层规则，分别测试模型能否发现系统变化并从行为差异反推出具体改动。<br>
  溯因与缺失前提 · `B` `D`

- 2026-07-04 · **NormWorlds-CF / MR-GRPO** · [NormWorlds-CF: Solver-Verified Counterfactual Normative Reasoning with Metamorphic-Relation GRPO](https://arxiv.org/abs/2607.03957)<br>
  用求解器构造成对的规范世界，按规则改动前后结果应保持还是翻转设计强化学习奖励。<br>
  默认、例外与义务逻辑 · `B` `M`

- 2026-07-02 · **CoC-Seduce** · [Assessing Rule Adherence of LLM Adjudicators in Call of Cthulhu TRPG](https://arxiv.org/abs/2607.02802)<br>
  在明示规则的桌面角色扮演情境中改变玩家说法，检验模型裁判能否维持相同裁决标准。<br>
  逻辑谜题与约束满足 · `B` · [GitHub](https://github.com/answerrtx/CoC-Seduce)

- 2026-07-01 · **AgentLTL** · [AgentLTL: A Trace-Verification Framework for Measuring, Enforcing, and Training Procedural Compliance in Tool-Using LLM Agents](https://arxiv.org/abs/2607.02599)<br>
  把顺序、分支、循环与参数绑定写成时序逻辑，对工具调用轨迹做验证和在线干预。<br>
  智能体、流程与政策合规 · `B` `M` · [GitHub](https://github.com/AgentLTL/AgentLTL)

- 2026-07 · **Fact-FOLX-KG / FOLX Prover** · [Extending First-Order Logic for Factual Reasoning over Knowledge Graphs](https://aclanthology.org/2026.acl-long.1230/)<br>
  扩展一阶逻辑的比较谓词和计数量词，用可执行程序验证知识图谱中的复杂事实命题。<br>
  形式逻辑与语义转换 · `B` `M` · ACL 2026

- 2026-07 · **IIBench** · [Immediate Inference: The Missing Foundation in Large Language Model Logical Reasoning](https://aclanthology.org/2026.acl-long.808/)<br>
  逐项检查直言命题的直接推理操作，追踪量词与否定处理不一致如何影响三段论判断。<br>
  三段论与内容偏差 · `B` `D` · ACL 2026

- 2026-07 · **SemEval-2026 Task 11** · [SemEval-2026 Task 11: Disentangling Content and Formal Reasoning in Large Language Models](https://aclanthology.org/2026.semeval-1.450/)<br>
  用多语三段论设置四个子任务，在标准或含噪前提下分开测量形式有效性判断与内容偏差。<br>
  三段论与内容偏差 · `B` · SemEval 2026 · [GitHub](https://github.com/neuro-symbolic-ai/semeval_2026_task_11)

### 2026-06

- 2026-06-22 · **HOLogicBench** · [HOLogicBench: Evaluating Higher-Order Logical Reasoning in LLMs](https://arxiv.org/abs/2606.23238)<br>
  用 Isabelle/HOL 核验规则与策略上的高阶推理，并提供可逐步比对的参考证明。<br>
  演绎证明与逐步验证 · `B` · [GitHub](https://github.com/wuyucheng2002/HOLMES)

- 2026-06-18 · **QMFOLBench** · [QMFOL: Benchmarking Large Language Model Reasoning via Quantifiable Monadic First-Order Logic Test Case Generation](https://arxiv.org/abs/2606.20227)<br>
  在一元谓词一阶逻辑上控制推理复杂性，通过回译和证明器核验自然语言题目与逻辑式的一致性。<br>
  形式逻辑与语义转换 · `B`

- 2026-06-17 · **DeFAb** · [DeFAb: A Dataset for Grounded Scientific Discovery through Defeasible Abduction](https://arxiv.org/abs/2606.18557)<br>
  让模型补全理论或提出规则例外，通过验证修改后的推论区分有效解释与过度宽泛的例外。<br>
  溯因与缺失前提 · `B`

- 2026-06-16 · **ChLogic** · [ChLogic: Evaluating Robustness of Logical Reasoning in Chinese Expressions](https://arxiv.org/abs/2606.17905)<br>
  用中英对齐的逻辑问题检查语言和表达变化是否改变模型对同一推理结构的判断。<br>
  形式逻辑与语义转换 · `B` `D`

- 2026-06-08 · **NormBench / SG-DT** · [From Statute to Control Flow: Span-Grounded Deontic Trees for Defeasible Scope Parsing](https://arxiv.org/abs/2606.08932)<br>
  用锚定原文片段的道义树标注中英文法规，检验嵌套例外、反例外和适用范围是否被遗漏。<br>
  法律条款与法定推理 · `B` `M` `D` · [GitHub](https://github.com/AlexJJJChen/NormBench)

- 2026-06-03 · **FALSIFYBENCH** · [FALSIFYBENCH: Evaluating Inductive Reasoning in LLMs with Rule Discovery Games](https://arxiv.org/abs/2606.04751)<br>
  让智能体自选例子查询隐藏语义规则，逐轮分析主动寻找反例与归纳成功的关系。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/leobertolazzi/FalsifyBench)

- 2026-06-02 · **DoseBench** · [Can I Take Another Dose? DoseBench: Evaluating LLM Decision-Making in OTC Dosing QA](https://arxiv.org/abs/2606.04262)<br>
  在药品用量问答中区分符合条件、不符合条件和信息不足三种判断。<br>
  金融、医疗等行业规则 · `B` · [GitHub](https://github.com/yibo-hu-lab/DoseBench)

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

- 2026-05-28 · **RegOps-Bench / RefWalk** · [Citation-Closure Retrieval and Per-Rule Attribution for Real-World Regulatory Compliance Question Answering](https://arxiv.org/abs/2605.29742)<br>
  沿国家研发管理规定的跨文档引文检索配套条款，要求合规问答中的每条规则都有明确出处。<br>
  智能体、流程与政策合规 · `B` `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.776/) · [GitHub](https://github.com/yeongjoonJu/RefWalk)

- 2026-05-26 · **LexGuard** · [Which Changes Matter? Towards Trustworthy Legal AI via Relevance-Sensitive Evaluation and Solver-Grounded Reasoning](https://arxiv.org/abs/2605.26530)<br>
  对照应改变和不应改变结论的案件扰动，利用多智能体与 SMT 求解器核验事实是否满足法条。<br>
  法律条款与法定推理 · `B` `M`

- 2026-05-17 · **A2RBench** · [A2RBench: An Automatic Paradigm for Formally Verifiable Abstract Reasoning Benchmark Generation](https://arxiv.org/abs/2605.17278)<br>
  用模型生成抽象规则题，在保留规则时扩展输入，并用正逆运算的循环一致性检查生成结果。<br>
  规则归纳与交互发现 · `B` `M` · [ICML 2026](https://proceedings.mlr.press/v306/ma26y.html) · [GitHub](https://github.com/MAC-AutoML/A2Rbench)

- 2026-05-16 · **PluRule** · [PluRule: A Benchmark for Moderating Pluralistic Communities on Social Media](https://arxiv.org/abs/2605.17187)<br>
  依据不同社区成文规则评估多语种多模态内容是否违规。<br>
  智能体、流程与政策合规 · `B` · [ACL 2026](https://aclanthology.org/2026.acl-long.1590/) · [GitHub](https://github.com/Zoher15/PluRule)

- 2026-05-15 · **CHI-Bench** · [CHI-Bench: Can AI Agents Automate End-to-End, Long-Horizon, Policy-Rich Healthcare Workflows?](https://arxiv.org/abs/2605.16679)<br>
  在医疗业务模拟器中让智能体跨角色执行审批与管理流程，追踪是否遵从医疗、保险和操作规则。<br>
  金融、医疗等行业规则 · `B` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139361) · [GitHub](https://github.com/actava-ai/chi-bench) · [Dataset](https://huggingface.co/datasets/actava/chi-bench)

- 2026-05-15 · **SARA+** · [Reasoners or Translators? Contamination-aware Evaluation and Neuro-Symbolic Robustness in Tax Law](https://arxiv.org/abs/2605.16052)<br>
  通过修改税法条文和案例构造未见测试，考察数据污染与形式化加符号求解对泛化的影响。<br>
  法律条款与法定推理 · `B` `D` · [GitHub](https://github.com/HLR/Legal-Reasoning)

- 2026-05-08 · **DRIP-R** · [DRIP-R: A Benchmark for Decision-Making and Reasoning Under Real-World Policy Ambiguity in the Retail Domain](https://arxiv.org/abs/2605.07699)<br>
  基于真实零售退货政策中允许多种解读的场景，联合评估工具调用、政策遵从和对话质量。<br>
  智能体、流程与政策合规 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.522/)

### 2026-04

- 2026-04-20 · **NARS-Reasoning-v0.1** · [From Natural Language to Executable Narsese: A Neuro-Symbolic Benchmark and Pipeline for Reasoning with NARS](https://arxiv.org/abs/2604.18873)<br>
  将自然语言、一阶逻辑和可执行 Narsese 对齐，用非公理推理系统验证真、假、未知三类判断。<br>
  形式逻辑与语义转换 · `B` `M`

- 2026-04-16 · **PolicyBank** · [PolicyBank: Evolving Policy Understanding for LLM Agents](https://arxiv.org/abs/2604.15505)<br>
  在工具调用测试中控制政策文本与真实要求的偏差，用交互反馈更新按工具组织的规则记忆。<br>
  智能体、流程与政策合规 · `B` `M`

- 2026-04-14 · **CompliBench** · [CompliBench: Benchmarking LLM Judges for Compliance Violation Detection in Dialogue Systems](https://arxiv.org/abs/2604.12312)<br>
  在多轮业务对话中注入具有条款和轮次标注的错误，评测并训练模型定位具体违反的指南。<br>
  智能体、流程与政策合规 · `B` `M` · [GitHub](https://github.com/UCSB-NLP-Chang/CompliBench)

- 2026-04-14 · **PolicyBench / PolicyMoE** · [PolicyLLM: Towards Excellent Comprehension of Public Policy for Large Language Models](https://arxiv.org/abs/2604.12995)<br>
  在中美公共政策理解基准中设置真实场景应用子任务，并按记忆、理解和应用能力训练混合专家模型。<br>
  智能体、流程与政策合规 · `B` `M` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.107/) · [GitHub](https://github.com/wad3birch/PolicyLLM)

- 2026-04-10 · **SAGE** · [SAGE: A Service Agent Graph-guided Evaluation Benchmark](https://arxiv.org/abs/2604.09285)<br>
  把非结构化操作流程转成动态对话图，由规则引擎和判定智能体检查客服轨迹的逻辑合规性与路径覆盖。<br>
  智能体、流程与政策合规 · `B`

- 2026-04-06 · **DeonticBench** · [DeonticBench: A Benchmark for Reasoning over Rules](https://arxiv.org/abs/2604.04443)<br>
  覆盖税收、行李、移民和住房四域，既支持自然语言作答，也提供 Prolog 参考程序核查规则执行。<br>
  显式规则与多步执行 · `B` · [GitHub](https://github.com/guangyaodou/DeonticBench) · [Dataset](https://huggingface.co/datasets/gydou/DeonticBench)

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

- 2026-03-27 · **CALRK-Bench** · [CALRK-Bench: Evaluating Context-Aware Legal Reasoning in Korean Law](https://arxiv.org/abs/2603.26332)<br>
  在韩国法律案例中改变上下文并叠加规范，检查法律判断能否随之调整。<br>
  法律条款与法定推理 · `B` · [GitHub](https://github.com/jhCOR/CALRKBench)

- 2026-03-24 · **ARC-AGI-3** · [ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence](https://arxiv.org/abs/2603.24621)<br>
  让智能体在没有明确说明的回合制环境中探索操作、推断目标与转移规则，再据此规划行动。<br>
  规则归纳与交互发现 · `B` · [Project](https://arcprize.org/arc-agi/3)

- 2026-03-17 · **Clue** · [How Clued up are LLMs? Evaluating Multi-Step Deductive Reasoning in a Text-Based Game Environment](https://arxiv.org/abs/2603.17169)<br>
  用文字版多人推理游戏检查多轮证据排除，并检验结构化谜题微调能否迁移。<br>
  逻辑谜题与约束满足 · `B` `D`

- 2026-03-14 · **OmniCompliance-100K** · [OmniCompliance-100K: A Multi-Domain, Rule-Grounded, Real-World Safety Compliance Dataset](https://arxiv.org/abs/2603.13933)<br>
  将监管和平台规则与真实案例逐一配对，用于评测模型跨领域判断合规性的能力。<br>
  智能体、流程与政策合规 · `B` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.115/) · [GitHub](https://github.com/HKUST-KnowComp/OmniCompliance-100K)

- 2026-03-11 · **FinRule-Bench** · [FinRule-Bench: A Benchmark for Joint Reasoning over Financial Tables and Principles](https://arxiv.org/abs/2603.11339)<br>
  结合财务报表和原则，判断各条规则是否满足并定位相关单元格。<br>
  金融、医疗等行业规则 · `B`

- 2026-03-06 · **Wason Selection Task** · [Evaluation of Deontic Conditional Reasoning in Large Language Models: The Case of Wason's Selection Task](https://arxiv.org/abs/2603.06416)<br>
  构造包含道义条件与描述性条件的卡片选择题，检验规则类型、否定和词汇匹配对判断的影响。<br>
  默认、例外与义务逻辑 · `B` `D` · [EACL 2026](https://aclanthology.org/2026.eacl-short.42/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

- 2026-03-02 · **DriveCombo / Rule2Scene** · [DriveCombo: Benchmarking Compositional Traffic Rule Reasoning in Autonomous Driving](https://arxiv.org/abs/2603.01637)<br>
  从单条交通法规到多规则冲突逐级评估多模态模型，并将文本规则映射为动态场景。<br>
  金融、医疗等行业规则 · `B` `M`

- 2026-03-02 · **GMP** · [GMP: A Benchmark for Content Moderation under Co-occurring Violations and Dynamic Rules](https://arxiv.org/abs/2603.01724)<br>
  在平台规则变动与同一内容同时触犯多项规定的组合下，检验模型能否稳定适用审核规则。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/howarddong711/GMP-Benchmark) · [Dataset](https://huggingface.co/datasets/HowardDong/GMP-Benchmark)

- 2026-03-02 · **Pencil Puzzle Bench** · [Pencil Puzzle Bench: A Benchmark for Multi-Step Verifiable Reasoning](https://arxiv.org/abs/2603.02119)<br>
  以多类纸笔谜题检验逐步约束推理，对中间步骤提供确定性验证。<br>
  逻辑谜题与约束满足 · `B`

### 2026-02

- 2026-02-24 · **LogicGraph** · [LogicGraph: Benchmarking Multi-Path Logical Reasoning via Neuro-Symbolic Generation and Verification](https://arxiv.org/abs/2602.21044)<br>
  反向生成含干扰信息的多路径问题，穷举并验证最小证明集合以评估单条和多条证明的生成能力。<br>
  演绎证明与逐步验证 · `B` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.693/)

- 2026-02-23 · [Do Large Language Models Understand Data Visualization Rules?](https://arxiv.org/abs/2602.20137)<br>
  将 Draco 可视化约束转写为自然语言，用答案集程序验证模型对图表规范的判定。<br>
  金融、医疗等行业规则 · `B` `D`

- 2026-02-06 · **LogicSkills** · [LogicSkills: A Structured Benchmark for Formal Reasoning in Large Language Models](https://arxiv.org/abs/2602.06533)<br>
  分别测量形式化、有限反模型构造与有效性判断，用英语和无意义词版本控制语义线索。<br>
  形式逻辑与语义转换 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.98/) · [GitHub](https://github.com/brianrabern/LogicSkills)

- 2026-02-03 · **SNIC** · [Where Norms and References Collide: Evaluating LLMs on Normative Reasoning](https://arxiv.org/abs/2602.02975)<br>
  在具体场景中比较隐含与显式社会规范的识别和使用，检查规范与参照信息冲突时的判断。<br>
  默认、例外与义务逻辑 · `B` `D` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i36.40245)

### 2026-01

- 2026-01-24 · [A Syllogistic Probe: Tracing the Evolution of Logic Reasoning in Large Language Models](https://arxiv.org/abs/2601.17426)<br>
  用全称命题是否蕴含主项存在这一分歧，检验模型对传统和现代三段论有效性标准的偏好。<br>
  三段论与内容偏差 · `B` `D`

- 2026-01-19 · **OpenExempt** · [OpenExempt: A Diagnostic Benchmark for Legal Reasoning and a Framework for Creating Custom Benchmarks on Demand](https://arxiv.org/abs/2601.13183)<br>
  围绕法律豁免条件生成可控案例，分离法律规则应用时的不同错误来源。<br>
  法律条款与法定推理 · `B` `M` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1328/)

- 2026-01-13 · **LogiSafetyBench / LogiSafetyGen** · [Evaluating Implicit Regulatory Compliance in LLM Tool Invocation via Logic-Guided Synthesis](https://arxiv.org/abs/2601.08196)<br>
  从法规提取线性时序逻辑判定器，合成程序生成任务并单独检验工具调用是否满足隐含约束。<br>
  智能体、流程与政策合规 · `B` `M`

- 2026-01-07 · **PropLogic-MI** · [Towards a Mechanistic Understanding of Propositional Logical Reasoning in Large Language Models](https://arxiv.org/abs/2601.04260)<br>
  针对 11 条命题规则的一跳和两跳推理做因果干预，定位分层计算、事实回查和注意力头的作用。<br>
  形式逻辑与语义转换 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1260/)

- 2026-01-05 · **ChaosBench-Logic** · [ChaosBench-Logic: A Benchmark for Logical and Symbolic Reasoning on Chaotic Dynamical Systems](https://arxiv.org/abs/2601.01982)<br>
  在混沌动力系统的统一一阶逻辑本体上测试多跳蕴含、反事实与跨轮一致性。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/11NOel11/ChaosBench-Logic)

- 2026-01-05 · **COMPASS** · [COMPASS: A Framework for Evaluating Organization-Specific Policy Alignment in LLMs](https://arxiv.org/abs/2601.01836)<br>
  基于组织特有的允许和禁止清单生成例行与边界请求，测量两类规则的执行差异。<br>
  智能体、流程与政策合规 · `B` · [ACL 2026](https://aclanthology.org/2026.acl-long.2139/)

- 2026-01-02 · **JourneyBench / DPA** · [Beyond IVR: Benchmarking Customer Support LLM Agents for Business-Adherence](https://arxiv.org/abs/2601.00596)<br>
  用流程图生成客服场景，以用户流程覆盖率衡量多步政策遵从，并比较静态和动态提示。<br>
  智能体、流程与政策合规 · `B` `M` · [EACL Industry 2026](https://aclanthology.org/2026.eacl-industry.15/)

## 2025

### 2025-11

- 2025-11-18 · **ConInstruct** · [ConInstruct: Evaluating Large Language Models on Conflict Detection and Resolution in Instructions](https://arxiv.org/abs/2511.14342)<br>
  构造相互冲突的指令，分别测量冲突识别和实际解决能力。<br>
  规则变更、冲突与评测审计 · `B` `D` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i37.40356)

- 2025-11-14 · **UAVBench** · [UAVBench: An Open Benchmark Dataset for Autonomous and Agentic AI UAV Systems via LLM-Generated Flight Scenarios](https://arxiv.org/abs/2511.11252)<br>
  其中任务政策与合规子集要求模型结合飞行场景，判断空域限制、操作边界和任务规则是否得到遵守。<br>
  金融、医疗等行业规则 · `B` · [GitHub](https://github.com/maferrag/UAVBench)

- 2025-11-12 · [Toward Honest Language Models for Deductive Reasoning](https://arxiv.org/abs/2511.09222)<br>
  扰动图中的一条边制造前提不足的问题，考察模型在多步演绎中能否识别何时应当弃答。<br>
  演绎证明与逐步验证 · `B` `D`

- 2025-11-11 · **MSLR** · [Benchmarking Multi-Step Legal Reasoning and Analyzing Chain-of-Thought Effects in Large Language Models](https://arxiv.org/abs/2511.07979)<br>
  按争点、规则、适用与结论组织中文司法文书，逐步评估法律推理并分析思维链提示的影响。<br>
  法律条款与法定推理 · `B` `D` · [GitHub](https://github.com/yuwenhan07/MSLR-Bench)

- 2025-11-08 · **PRIME (grid puzzles)** · [Evaluating Implicit Biases in LLM Reasoning through Logic Grid Puzzles](https://arxiv.org/abs/2511.06160)<br>
  在逻辑网格题中系统操纵社会属性，检查刻板印象是否干扰由线索约束的推断。<br>
  逻辑谜题与约束满足 · `B` `D` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.571/) · [GitHub](https://github.com/FatimaJahara/PRIME)

- 2025-11-07 · **PBSUITE** · [Pluralistic Behavior Suite: Stress-Testing Multi-Turn Adherence to Custom Behavioral Policies](https://arxiv.org/abs/2511.05018)<br>
  在多轮交互中动态测试模型能否持续遵循行业与组织自定义的行为政策。<br>
  智能体、流程与政策合规 · `B`

- 2025-11-05 · **MultiZebraLogic** · [MultiZebraLogic: A Multilingual Logical Reasoning Benchmark](https://arxiv.org/abs/2511.03553)<br>
  用九种语言呈现斑马谜题，额外控制干扰线索和任务难度。<br>
  逻辑谜题与约束满足 · `B` · [RESOURCEFUL 2026](https://aclanthology.org/2026.resourceful-4.12/) · [GitHub](https://github.com/alexandrainst/zebra_puzzles)

- 2025-11 · [Benchmarking Knowledge Editing using Logical Rules](https://arxiv.org/abs/2606.10554)<br>
  从知识图谱抽取依赖被编辑事实的规则，生成多跳问题并对照直接记忆与逻辑后果更新的差异。<br>
  知识图谱与规则挖掘 · `B` · [ISWC 2025](https://ris.uni-paderborn.de/record/61041) · [GitHub](https://github.com/dice-group/Benchmarking-KE) · [Zenodo](https://doi.org/10.5281/zenodo.15697400)

- 2025-11 · **LPP / CLEAR** · [CLEAR: A Framework Enabling Large Language Models to Discern Confusing Legal Paragraphs](https://aclanthology.org/2025.findings-emnlp.475/)<br>
  要求模型从案件事实辨析易混淆的法律条款，通过检索规则、提炼要点和分析案例选择具体款项。<br>
  法律条款与法定推理 · `B` `M` · EMNLP Findings 2025

- 2025-11 · **DIRPP / IMSE** · [Exploring Deductive and Inductive Reasoning Capabilities of Large Language Models in Procedural Planning](https://aclanthology.org/2025.findings-emnlp.887/)<br>
  在流程规划中分测归纳与演绎，让模型先生成多个相似流程，再从中总结可复用的步骤模式。<br>
  规则归纳与交互发现 · `B` `M` · EMNLP Findings 2025

- 2025-11 · **MultiLogicNMR / MultiLogicNMRer** · [MultiLogicNMR(er): A Benchmark and Neural-Symbolic Framework for Non-monotonic Reasoning with Multiple Extensions](https://aclanthology.org/2025.emnlp-main.927/)<br>
  合成存在多个可接受扩展的非单调问题，结合神经解析与符号推理比较多个相容结论集。<br>
  默认、例外与义务逻辑 · `B` `M` · EMNLP 2025 · [GitHub](https://github.com/sysulic/MultiLogicNMRer)

- 2025-11 · **ProofGrid** · [Stress-Testing the Reasoning Competence of Language Models With Formal Proofs](https://aclanthology.org/2025.findings-emnlp.661/)<br>
  在命题与等式逻辑上测量证明书写、检查、遮蔽恢复及补全，2026 年扩展报告为 arXiv 2605.12524。<br>
  演绎证明与逐步验证 · `B` · EMNLP Findings 2025 · [另版](https://arxiv.org/abs/2605.12524) · [GitHub](https://github.com/System-2-Labs/ProofGrid)

### 2025-10

- 2025-10-30 · [Normative Reasoning in Large Language Models: A Comparative Benchmark from Logical and Modal Perspectives](https://arxiv.org/abs/2510.26606)<br>
  在同构推理模式下比较义务、许可等规范模态与认知模态，并加入非形式推断。<br>
  默认、例外与义务逻辑 · `B` `D` · [BlackboxNLP 2025](https://aclanthology.org/2025.blackboxnlp-1.17/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

- 2025-10-29 · [Are Language Models Efficient Reasoners? A Perspective from Logic Programming](https://arxiv.org/abs/2510.25626)<br>
  向应用题注入无关公理，将模型的自然语言证明与逻辑程序找到的最短证明对齐，衡量多余推断。<br>
  演绎证明与逐步验证 · `B` `D` · [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/62d8cb520f9ba0674daf95491ea60f81-Abstract-Conference.html) · [GitHub](https://github.com/rycolab/reasoning-efficiency)

- 2025-10-22 · **HSCodeComp** · [HSCodeComp: A Realistic and Expert-level Benchmark for Deep Search Agents in Hierarchical Rule Application](https://arxiv.org/abs/2510.19631)<br>
  依据分层海关规则把真实商品映射到细粒度编码，检查智能体的搜索和逐层判定。<br>
  金融、医疗等行业规则 · `B` · [ACL 2026](https://aclanthology.org/2026.acl-long.937/) · [Dataset](https://huggingface.co/datasets/AIDC-AI/HSCodeComp)

- 2025-10-20 · **LexChain** · [LexChain: Modeling Legal Reasoning Chains for Chinese Tort Case Analysis](https://arxiv.org/abs/2510.17602)<br>
  把中国民事侵权案件的法律适用过程拆为三个模块，分步评估并以提示或训练显式建模推理链。<br>
  法律条款与法定推理 · `B` `M` · [GitHub](https://github.com/thunlp/LexChain)

- 2025-10-14 · **HardcoreLogic** · [HardcoreLogic: Challenging Large Reasoning Models with Long-tail Logic Puzzle Games](https://arxiv.org/abs/2510.12563)<br>
  对常见游戏增加复杂度、改变规则和条件，测试模型解决陌生变体的能力。<br>
  逻辑谜题与约束满足 · `B`

- 2025-10-14 · **PricingLogic / CaR** · [PricingLogic: Evaluating LLMs Reasoning on Complex Tourism Pricing Tasks](https://arxiv.org/abs/2510.12409)<br>
  用中文旅游计价政策考查客户分类和组合折扣，将规则编译与订单参数抽取拆成两步执行。<br>
  显式规则与多步执行 · `B` `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.393/) · [GitHub](https://github.com/EIT-NLP/PricingLogic)

- 2025-10-13 · **CC-Gen / CAP-CPT** · [Analyzing and Internalizing Complex Policy Documents for LLM Agents](https://arxiv.org/abs/2510.11588)<br>
  生成不同复杂度的业务政策测试，并按事实、行为和条件分类开展持续预训练，检验政策内化效果。<br>
  智能体、流程与政策合规 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.767/)

- 2025-10-13 · **LogiNumSynth** · [LogiNumSynth: Synthesizing Joint Logical-Numerical Reasoning Problems for Language Models](https://arxiv.org/abs/2510.11031)<br>
  合成可调难度的逻辑与数值混合问题，控制规则结构和数值运算需求。<br>
  显式规则与多步执行 · `B` `M` · [GitHub](https://github.com/nju-websoft/LogiNumSynth)

- 2025-10-13 · **PHANTOM RECALL** · [PHANTOM RECALL: When Familiar Puzzles Fool Smart Models](https://arxiv.org/abs/2510.11812)<br>
  对熟悉的谜题做定向扰动，测试模型会否忽略修改后的条件并复现旧解。<br>
  逻辑谜题与约束满足 · `B` `D`

- 2025-10-10 · [Hybrid Models for Natural Language Reasoning: The Case of Syllogistic Logic](https://arxiv.org/abs/2510.09472)<br>
  用扩展三段论区分规则组合与递归应用，提出神经模块加速的符号证明器。<br>
  三段论与内容偏差 · `B` `M`

- 2025-10-10 · **SOP-Maze** · [SOP-Maze: Evaluating Large Language Models on Complicated Business Standard Operating Procedures](https://arxiv.org/abs/2510.08942)<br>
  把真实业务流程分解为任务与子任务，定位多分支流程中遗漏的步骤。<br>
  智能体、流程与政策合规 · `B` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.715/) · [GitHub](https://github.com/meituan-longcat/SOP-Maze)

### 2025-09

- 2025-09-30 · **MuSLR / LogiCAM** · [MuSLR: Multimodal Symbolic Logical Reasoning](https://arxiv.org/abs/2509.25851)<br>
  在多模态输入上测试给定形式规则的符号推断能力，并提出 LogiCAM 改善推理。<br>
  形式逻辑与语义转换 · `B` `M` · [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/4a69d58b1a64fd931ef72cd93b71dcbe-Abstract-Conference.html) · [Project](https://llm-symbol.github.io/MuSLR)

- 2025-09-29 · **RepublicQA / LogicAgent** · [Semantic-Aware Logical Reasoning via a Semiotic Framework](https://arxiv.org/abs/2509.24765)<br>
  联合控制命题的语义复杂度和推理深度，用多视角语义分析配合自动演绎及反思验证。<br>
  形式逻辑与语义转换 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.835/) · [GitHub](https://github.com/AI4SS/Logic-Agent)

- 2025-09-28 · **GEAR** · [GEAR: A General Evaluation Framework for Abductive Reasoning](https://arxiv.org/abs/2509.24096)<br>
  从解释观测的一致性、对新输入的泛化和候选假设多样性评估开放式溯因。<br>
  溯因与缺失前提 · `B` · [GitHub](https://github.com/KaiyuHe998/GEAR-Abduction_evaluation)

- 2025-09-26 · **Safety Compliance** · [Safety Compliance: Rethinking LLM Safety Reasoning through the Lens of Compliance](https://arxiv.org/abs/2509.22250)<br>
  从法规框架构建安全合规场景，并训练模型按规定对请求做合规推理。<br>
  智能体、流程与政策合规 · `B` `M`

- 2025-09-22 · **CogniLoad** · [CogniLoad: A Synthetic Natural Language Reasoning Benchmark With Tunable Length, Intrinsic Difficulty, and Distractor Density](https://arxiv.org/abs/2509.18458)<br>
  在合成推理任务中独立控制长度、推理难度与干扰密度。<br>
  显式规则与多步执行 · `B` · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/10b7e27c8eb9571fbbd2ae6a9f8c3855-Abstract-Conference.html)

- 2025-09-19 · **DivLogicEval** · [DivLogicEval: A Framework for Benchmarking Logical Reasoning Evaluation in Large Language Models](https://arxiv.org/abs/2509.15587)<br>
  用反直觉组合的自然语句构造经典逻辑题，并设计指标减弱答案偏好和随机命中的影响。<br>
  形式逻辑与语义转换 · `B` · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.47/) · [Project](https://ttchungc.github.io/projects/divlogiceval/)

- 2025-09-12 · **SIRBench-V1** · [On LLM-Based Scientific Inductive Reasoning Beyond Equations](https://arxiv.org/abs/2509.16226)<br>
  将规则归纳放入具体科学情境，测量模型能否从少量现象总结非方程形式的规律并迁移。<br>
  规则归纳与交互发现 · `B` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.476/) · [GitHub](https://github.com/thunlp/SIR-Bench)

- 2025-09-03 · **InAbHyD** · [Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning](https://arxiv.org/abs/2509.03345)<br>
  给定不完整的一阶逻辑世界和观测，同时衡量补全假设的正确性与简约性。<br>
  溯因与缺失前提 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2439/) · [GitHub](https://github.com/byrantwithyou/inabhyd)

- 2025-09 · **GeoLogicQA** · [A Benchmark for Evaluating Logical Reasoning in Georgian For Large Language Models](https://aclanthology.org/2025.lowresnlp-1.13/)<br>
  以人工筛选的 100 道格鲁吉亚语问题评估低资源语言下的逻辑判断与推断能力。<br>
  形式逻辑与语义转换 · `B` · LoResLM 2025

### 2025-08

- 2025-08-31 · **SATQuest** · [SATQuest: A Verifier for Logical Reasoning Evaluation and Reinforcement Fine-Tuning of LLMs](https://arxiv.org/abs/2509.00930)<br>
  从合取范式生成多种可满足性任务，用 PySAT 验证模型回答并为强化微调提供奖励。<br>
  形式逻辑与语义转换 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.96/) · [GitHub](https://github.com/sdpkjc/SATQuest)

- 2025-08-19 · [Generics and Default Reasoning in Large Language Models](https://arxiv.org/abs/2508.13718)<br>
  用二十种涉及泛称概括的可撤销推理模式，检验模型能否在例外出现时调整判断。<br>
  默认、例外与义务逻辑 · `B` `D`

- 2025-08-12 · **LogicIF / LogicIFGen** · [LogicIF: Towards Complex Logic Instruction Following](https://arxiv.org/abs/2508.09125)<br>
  从代码函数构造带条件、循环、嵌套和调用的可验证指令，测试模型能否逐步模拟。<br>
  显式规则与多步执行 · `B` `M` · [GitHub](https://github.com/mianzhang/LogicIF)

- 2025-08-02 · **XAI Challenge 2025** · [Bridging LLMs and Symbolic Reasoning in Educational QA Systems: Insights from the XAI Challenge at IJCNN 2025](https://arxiv.org/abs/2508.01263)<br>
  从经 Z3 验证的逻辑模板生成校园政策问答，要求参赛系统结合规定和学生情况给出可解释的结论。<br>
  智能体、流程与政策合规 · `B` · [Project](https://sites.google.com/view/trns-ai/challenge/)

### 2025-07

- 2025-07 · **Mystery-Zebra** · [Lexical Recall or Logical Reasoning: Probing the Limits of Reasoning Abilities in Large Language Models](https://aclanthology.org/2025.acl-long.664/)<br>
  对经典网格逻辑题混淆词汇，并用多种尺寸和难度的新题检验逻辑抽象能力。<br>
  形式逻辑与语义转换 · `B` · ACL 2025

- 2025-07 · **VANESSA** · [Verifying the Steps of Deductive Reasoning Chains](https://aclanthology.org/2025.findings-acl.25/)<br>
  逐步人工标注演绎链的有效性，比较语言模型、符号方法和神经符号验证基线。<br>
  演绎证明与逐步验证 · `B` `M` · ACL Findings 2025

### 2025-06

- 2025-06-27 · **DVidE** · [Can Video Large Multimodal Models Think Like Doubters-or Double-Down: A Study on Defeasible Video Entailment](https://arxiv.org/abs/2506.22385)<br>
  逐步揭示视频证据，检验多模态模型能否修正原先的蕴含判断。<br>
  默认、例外与义务逻辑 · `B` `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.116/)

- 2025-06-23 · **Baba is LLM** · [Baba is LLM: Reasoning in a Game with Dynamic Rules](https://arxiv.org/abs/2506.19095)<br>
  在可通过移动文字改变规则的游戏里，要求模型同时追踪规则变化与环境状态。<br>
  逻辑谜题与约束满足 · `B` · [GitHub](https://github.com/fien99/LLM_babaisyou)

- 2025-06-20 · **DREAM** · [Towards Advanced Mathematical Reasoning for LLMs via First-Order Logic Theorem Proving](https://arxiv.org/abs/2506.17104)<br>
  在 447 条 Lean 4 定理上评测多步一阶逻辑证明，以公理引导策略多样化并反馈子命题错误。<br>
  演绎证明与逐步验证 · `B` `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.628/)

- 2025-06-18 · **SLR-Bench / SLR** · [SLR: Automated Synthesis for Scalable Logical Reasoning](https://arxiv.org/abs/2506.15787)<br>
  同步合成隐藏规则、题目与可执行验证程序，在二十级课程中逐步提高关系、算术和递归复杂度。<br>
  规则归纳与交互发现 · `B` `M` · [GitHub](https://github.com/ml-research/ScalableLogicalReasoning)

- 2025-06-09 · **SOP-Bench** · [SOP-Bench: Complex Industrial SOPs for Evaluating LLM Agents](https://arxiv.org/abs/2506.08119)<br>
  以专家编写的工业流程评估跨业务领域的程序遵循及工具编排。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/amazon-science/sop-bench)

- 2025-06-09 · **τ²-bench** · [τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://arxiv.org/abs/2506.07982)<br>
  让用户和客服智能体共同改变环境状态，考察业务流程规则在协作式工具调用中的执行。<br>
  智能体、流程与政策合规 · `B` · [ICML 2026](https://proceedings.mlr.press/v306/barres26a.html) · [GitHub](https://github.com/sierra-research/tau2-bench)

- 2025-06-08 · **BIS Reasoning 1.0** · [BIS Reasoning 1.0: The First Large-Scale Japanese Benchmark for Belief-Inconsistent Syllogistic Reasoning](https://arxiv.org/abs/2506.06955)<br>
  构造日语三段论，使有效结论违背常识，测量模型依据常识而误判的倾向。<br>
  三段论与内容偏差 · `B` · [LREC 2026](https://aclanthology.org/2026.lrec-1.173/)

- 2025-06-05 · **SoLT / MenTaL** · [Are LLMs Stable Formal Logic Translators in Logical Reasoning Across Linguistically Diversified Texts?](https://arxiv.org/abs/2506.04575)<br>
  用多层等价改写测试概念的符号漂移，显式维护概念与符号对照表以统一规则中的指代。<br>
  形式逻辑与语义转换 · `B` `M` · [WWW 2026](https://doi.org/10.1145/3774904.3792161) · [GitHub](https://github.com/wufeiwuwoshihua/LinguDiver)

- 2025-06-05 · **FineLogic** · [Dissecting Logical Reasoning in LLMs: A Fine-Grained Evaluation and Supervision Study](https://arxiv.org/abs/2506.04810)<br>
  分开评估结果、单步有效性和内部表示，比较自然语言与三种符号监督对长链迁移的影响。<br>
  演绎证明与逐步验证 · `B` `M` `D` · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.926/) · [GitHub](https://github.com/YujunZhou/FineLogic)

### 2025-05

- 2025-05-30 · [Reasoning Can Hurt the Inductive Abilities of Large Language Models](https://arxiv.org/abs/2505.24225)<br>
  在四类隐藏规则游戏中对照直接作答与思维链推理，发现部分模型的规则归纳表现会因显式推理下降。<br>
  规则归纳与交互发现 · `B` `D` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/94f087ae1cc87511d7b098359fc4eaae-Abstract-Conference.html)

- 2025-05-29 · **HSE-Bench** · [LLM-based HSE Compliance Assessment: Benchmark, Performance, and Advancements](https://arxiv.org/abs/2505.22959)<br>
  用法规、案例等材料检验健康安全与环境领域的合规判断。<br>
  金融、医疗等行业规则 · `B`

- 2025-05-29 · **PBEBench** · [PBEBench: A Multi-Step Programming by Examples Reasoning Benchmark inspired by Historical Linguistics](https://arxiv.org/abs/2505.23126)<br>
  从输入输出样例恢复多步字符串改写程序，测试多个简单规则的顺序组合。<br>
  规则归纳与交互发现 · `B` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.432/)

- 2025-05-28 · **MultiStAR** · [Beyond Perception: Evaluating Abstract Visual Reasoning through Multi-Stage Task](https://arxiv.org/abs/2505.21850)<br>
  在 RAVEN 衍生题上分别评测基础视觉感知、规则发现等中间步骤和最终结果。<br>
  规则归纳与交互发现 · `B` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.2/)

- 2025-05-27 · **MME-Reasoning** · [MME-Reasoning: A Comprehensive Benchmark for Logical Reasoning in MLLMs](https://arxiv.org/abs/2505.21327)<br>
  分开构造多模态归纳、演绎和溯因问题，控制视觉感知和背景知识对规则推断测量的干扰。<br>
  规则归纳与交互发现 · `B` · [GitHub](https://github.com/Alpha-Innovator/MME-Reasoning) · [Dataset](https://huggingface.co/datasets/U4R/MME-Reasoning)

- 2025-05-26 · **Enigmata / Enigmata-Eval** · [Enigmata: Scaling Logical Reasoning in Large Language Models with Synthetic Verifiable Puzzles](https://arxiv.org/abs/2505.19914)<br>
  配对构造谜题生成器和验证器，支持多任务强化学习，并用独立评测题检验推断能力。<br>
  形式逻辑与语义转换 · `B` `M` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/058460c719f190500568b341bd06875f-Abstract-Conference.html) · [Project](https://seed-enigmata.github.io)

- 2025-05-24 · **BREX / ExIde** · [Business as Rulesual: A Benchmark and Framework for Business Rule Flow Modeling with LLMs](https://arxiv.org/abs/2505.18542)<br>
  从真实业务文档中提取包含条件分支、并行执行和依赖关系的规则流程，比较多种结构化提示。<br>
  金融、医疗等行业规则 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.1625/) · [GitHub](https://github.com/oYoungCo/Business-as-Rulesual)

- 2025-05-21 · **TurnaboutLLM** · [TurnaboutLLM: A Deductive Reasoning Benchmark from Detective Games](https://arxiv.org/abs/2505.15712)<br>
  从侦探游戏构造长叙事冲突检测题，要求模型定位证词与证据的矛盾。<br>
  形式逻辑与语义转换 · `B` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.101/) · [GitHub](https://github.com/zharry29/turnabout_llm)

- 2025-05-20 · **FOL-Traces** · [FOL-Traces: Verified First-Order Logic Reasoning Traces at Scale](https://arxiv.org/abs/2505.14932)<br>
  提供程序核验的一阶逻辑推导轨迹，用遮蔽操作预测和推导步骤补全评估过程可靠性。<br>
  演绎证明与逐步验证 · `B` · [EACL Findings 2026](https://aclanthology.org/2026.findings-eacl.115/) · [Dataset](https://huggingface.co/datasets/fol-traces/fol-traces)

- 2025-05-20 · **KORGym** · [KORGym: A Dynamic Game Platform for LLM Reasoning Evaluation](https://arxiv.org/abs/2505.14552)<br>
  将低领域知识依赖的推理任务扩展为动态游戏环境，按交互结果评价模型。<br>
  逻辑谜题与约束满足 · `B` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ebfa4297cd6419f64efe86f657ba49d0-Abstract-Conference.html) · [GitHub](https://github.com/multimodal-art-projection/KORGym)

- 2025-05-20 · **LRI** · [Legal Rule Induction: Towards Generalizable Principle Discovery from Analogous Judicial Precedents](https://arxiv.org/abs/2505.14104)<br>
  从相似中国司法判例中归纳共享前提、规范行为及法律后果，检验裁判原则能否泛化并避免过度概括。<br>
  规则归纳与交互发现 · `B` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.963/) · [GitHub](https://github.com/HKUST-KnowComp/Legal-Rule-Induction)

- 2025-05-20 · **SATBench** · [SATBench: Benchmarking LLMs' Logical Reasoning via Automated Puzzle Generation from SAT Formulas](https://arxiv.org/abs/2505.14615)<br>
  把布尔可满足性公式变成自然语言谜题，借助求解器控制逻辑结构与真值。<br>
  逻辑谜题与约束满足 · `B` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1716/) · [GitHub](https://github.com/Anjiang-Wei/SATBench)

- 2025-05-17 · **ARC-AGI-2** · [ARC-AGI-2: A New Challenge for Frontier AI Reasoning Systems](https://arxiv.org/abs/2505.11831)<br>
  用成对示例展示未知网格变换，测试模型能否发现并组合规则，在新输入上构造正确输出。<br>
  规则归纳与交互发现 · `B` · [GitHub](https://github.com/arcprize/ARC-AGI-2)

- 2025-05-17 · **LogiEval / LogiEval-Hard** · [Evaluating the Logical Reasoning Abilities of Large Reasoning Models](https://arxiv.org/abs/2505.11854)<br>
  根据人类考试题区分演绎、归纳、类比和溯因，在逻辑序列与论证分析中比较模型的表现。<br>
  规则归纳与交互发现 · `B`

- 2025-05-16 · **GuideBench** · [GuideBench: Benchmarking Domain-Oriented Guideline Following for LLM Agents](https://arxiv.org/abs/2505.11368)<br>
  从多样规则的遵从、规则更新的鲁棒性及与人类偏好的一致性三方面评估领域指南执行。<br>
  显式规则与多步执行 · `B` · [ACL 2025](https://aclanthology.org/2025.acl-long.557/) · [GitHub](https://github.com/Dlxxx/GuideBench)

- 2025-05-16 · **MedGUIDE** · [MedGUIDE: Benchmarking Clinical Decision-Making in Large Language Models](https://arxiv.org/abs/2505.11613)<br>
  从肿瘤诊疗指南决策树构造多选题，检验模型在给定或未给定指南时能否依分支作答。<br>
  金融、医疗等行业规则 · `B` · [Dataset](https://huggingface.co/datasets/MedGUIDE/MedGUIDE-MCQA-8K)

- 2025-05-02 · [Parameterized Argumentation-based Reasoning Tasks for Benchmarking Generative Language Models](https://arxiv.org/abs/2505.01539)<br>
  把证人证言中的论证关系参数化，生成有明确语义且难度可调的题目。<br>
  默认、例外与义务逻辑 · `B` `M` · [ICAIL 2025](https://doi.org/10.1145/3769126.3769230)

### 2025-04

- 2025-04-09 · **SmartyPat-Bench / SmartyPat** · [Socrates or Smartypants: Testing Logic Reasoning Capabilities of Large Language Models with Logic Programming-based Test Oracles](https://arxiv.org/abs/2504.12312)<br>
  以真实帖文构建逻辑谬误测试集，并由 Prolog 规则生成谬误样本交给模型润色。<br>
  形式逻辑与语义转换 · `B` `M` · [GitHub](https://github.com/ltroin/Smartybench)

- 2025-04-07 · [Do Large Language Models Truly Grasp Addition? A Rule-Focused Diagnostic Using Two-Integer Arithmetic](https://arxiv.org/abs/2504.05262)<br>
  借助交换律、数字符号重映射和长度变化，诊断模型能否在表面形式变化时保持加法规则。<br>
  规则归纳与交互发现 · `B` `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.681/) · [GitHub](https://github.com/kuri-leo/llm-arithmetic-diagnostic)

- 2025-04 · **DEFREASING** · [Evaluating Defeasible Reasoning in LLMs with DEFREASING](https://aclanthology.org/2025.naacl-long.529/)<br>
  以泛称句为可撤销规则，检验属性继承与例外信息如何影响子类和个体结论。<br>
  默认、例外与义务逻辑 · `B` · NAACL 2025

### 2025-03

- 2025-03-29 · **CodeARC** · [CodeARC: Benchmarking Reasoning Capabilities of LLM Agents for Inductive Program Synthesis](https://arxiv.org/abs/2503.23145)<br>
  允许智能体调用隐藏目标函数获得反馈，再以新输入测试归纳程序能否复现目标行为。<br>
  规则归纳与交互发现 · `B` · [COLM 2025](https://openreview.net/pdf?id=Q5pVZCrrKr) · [GitHub](https://github.com/Anjiang-Wei/CodeARC)

- 2025-03-28 · **QuestBench** · [QuestBench: Can LLMs ask the right question to acquire information in reasoning tasks?](https://arxiv.org/abs/2503.22674)<br>
  在约束问题中隐去必要变量，测试模型能否通过最少的澄清问题补齐前提。<br>
  逻辑谜题与约束满足 · `B` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c42c8d51556fabb4b57fc86d3d3d0d09-Abstract-Datasets_and_Benchmarks_Track.html)

- 2025-03-26 · [Abductive Reasoning with Syllogistic Forms in Large Language Models](https://arxiv.org/abs/2603.06428)<br>
  把三段论改为给定大前提和结论反推小前提的任务，分析模型选择解释时的偏差。<br>
  溯因与缺失前提 · `B` `D` · [HAR 2024](https://doi.org/10.1007/978-3-031-84595-6_1) · [GitHub](https://github.com/kmineshima/abduction-syllogism-llm)

- 2025-03-26 · **ShieldAgent / ShieldAgent-Bench** · [ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning](https://arxiv.org/abs/2503.22738)<br>
  将明文安全政策转为按动作组织的概率规则电路，检索并执行相关检查以判断智能体轨迹是否合规。<br>
  智能体、流程与政策合规 · `B` `M` · [ICML 2025](https://proceedings.mlr.press/v267/chen25ae.html)

- 2025-03-25 · **Rosetta-PL** · [Rosetta-PL: Propositional Logic as a Benchmark for Large Language Model Reasoning](https://arxiv.org/abs/2505.00001)<br>
  将 Lean 命题转换到自定义逻辑语言，研究转换时保留逻辑关系对模型泛化的影响。<br>
  形式逻辑与语义转换 · `B` · [NAACL SRW 2025](https://aclanthology.org/2025.naacl-srw.53/)

- 2025-03-11 · **SOPBench** · [SOPBench: Evaluating Language Agents at Following Standard Operating Procedures and Constraints](https://arxiv.org/abs/2503.08669)<br>
  在七类客服可执行环境中生成并核验测试案例，检查工具使用是否符合流程约束。<br>
  智能体、流程与政策合规 · `B` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.936/) · [GitHub](https://github.com/Leezekun/SOPBench)

### 2025-02

- 2025-02-27 · **FINEREASON** · [FINEREASON: Evaluating and Improving LLMs' Deliberate Reasoning through Reflective Puzzle Solving](https://arxiv.org/abs/2502.20238)<br>
  把逻辑谜题评估拆成状态检查与状态转移，并利用中间状态训练推理。<br>
  逻辑谜题与约束满足 · `B` `M` · [ACL 2025](https://aclanthology.org/2025.acl-long.333/)

- 2025-02-25 · **LR²Bench** · [LR²Bench: Evaluating Long-chain Reflective Reasoning Capabilities of Large Language Models via Constraint Satisfaction Problems](https://arxiv.org/abs/2502.17848)<br>
  用约束满足问题测量长链推理中的假设、回溯与修正。<br>
  逻辑谜题与约束满足 · `B` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.312/) · [GitHub](https://github.com/ZNLP/LR2Bench)

- 2025-02-25 · **TextGames** · [TextGames: Learning to Self-Play Text-Based Puzzle Games via Language Model Reasoning](https://arxiv.org/abs/2502.18431)<br>
  通过多轮文字谜题和自博弈训练，检验模型能否按游戏规则反思并修正决策。<br>
  逻辑谜题与约束满足 · `B` `M`

- 2025-02-24 · **AutoLogi** · [AutoLogi: Automated Generation of Logic Puzzles for Evaluating Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2502.16906)<br>
  将逻辑题转换为可执行验证条件，自动生成与筛选不同难度的谜题。<br>
  逻辑谜题与约束满足 · `B` `M` · [GitHub](https://github.com/8188zq/AutoLogi)

- 2025-02-24 · **EPF / EPR** · [Entailment-Preserving First-order Logic Representations in Natural Language Entailment](https://arxiv.org/abs/2502.16757)<br>
  将形式化质量定义为能否保留自然语言蕴含关系，设计无需参考公式的评估指标。<br>
  形式逻辑与语义转换 · `B` `D` · [ACL 2025](https://aclanthology.org/2025.acl-long.286/)

- 2025-02-24 · **Logic Haystacks** · [Logic Haystacks: Probing LLMs Long-Context Logical Reasoning (Without Easily Identifiable Unrelated Padding)](https://arxiv.org/abs/2502.17169)<br>
  生成含至多 2,048 个子句并配有一阶逻辑形式的长文本，要求模型定位证据和检测矛盾。<br>
  形式逻辑与语义转换 · `B` · [EACL 2026](https://aclanthology.org/2026.eacl-short.3/)

- 2025-02-22 · **Robust Rule Induction / SRR** · [Patterns Over Principles: The Fragility of Inductive Reasoning in LLMs under Noisy Observations](https://arxiv.org/abs/2502.16169)<br>
  引入带噪示例，分别测量答案准确率与规则一致性，用多样化采样和执行反馈修订假设。<br>
  规则归纳与交互发现 · `B` `M` `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1006/) · [GitHub](https://github.com/lcy2723/Robust-Rule-Induction)

- 2025-02-20 · **InductionBench** · [InductionBench: LLMs Fail in the Simplest Complexity Class](https://arxiv.org/abs/2502.15823)<br>
  按次正则函数层级控制字符串变换的复杂度，观察模型能否从示例恢复简单变换规则。<br>
  规则归纳与交互发现 · `B` · [ACL 2025](https://aclanthology.org/2025.acl-long.1287/) · [GitHub](https://github.com/Wenyueh/inductive_reasoning_benchmark)

- 2025-02-20 · [On the logical skills of large language models: evaluations using arbitrarily complex first-order logic problems](https://arxiv.org/abs/2502.14180)<br>
  生成复杂度可控的一阶逻辑集合论命题，用真假判定测试推理规划能力。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/bkuckuck/logical-skills-of-llms)

- 2025-02-16 · **LogiDynamics** · [LogiDynamics: Unraveling the Dynamics of Inductive, Abductive and Deductive Logical Inferences in LLM Reasoning](https://arxiv.org/abs/2502.11176)<br>
  在类比题上控制模态、难度和答案形式，对比直接归纳与先溯因再演绎的推理流程。<br>
  规则归纳与交互发现 · `B` `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1045/) · [GitHub](https://github.com/HKUST-KnowComp/LogiDynamics)

- 2025-02-15 · **NitiBench** · [NitiBench: A Comprehensive Study of LLM Framework Capabilities for Thai Legal Question Answering](https://arxiv.org/abs/2502.10868)<br>
  以泰国金融法与真实税法案例评估分条检索、交叉引用和长上下文对法规问答的影响。<br>
  法律条款与法定推理 · `B` · [GitHub](https://github.com/vistec-ai/nitibench) · [Dataset](https://huggingface.co/datasets/VISAI-AI/nitibench)

- 2025-02-14 · **MIR-Bench** · [MIR-Bench: Can Your LLM Recognize Complicated Patterns via Many-Shot In-Context Reasoning?](https://arxiv.org/abs/2502.09933)<br>
  用长上下文中大量输入输出示例测试模型能否归纳同一潜在函数并预测新样例。<br>
  规则归纳与交互发现 · `B` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/796076672b00f54fb01d05a2e5fde363-Abstract-Datasets_and_Benchmarks_Track.html) · [GitHub](https://github.com/KaiYan289/MIR-Bench)

- 2025-02-10 · **ProverQA / ProverGen** · [Large Language Models Meet Symbolic Provers for Logical Reasoning Evaluation](https://arxiv.org/abs/2502.06563)<br>
  结合语言模型与符号证明器生成多样的一阶逻辑问题及有证明依据的中间推导。<br>
  演绎证明与逐步验证 · `B` `M` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/862819c227b16f9af64dd6ad6cfdf275-Abstract-Conference.html) · [GitHub](https://github.com/opendatalab/ProverGen)

- 2025-02-04 · [Investigating the Robustness of Deductive Reasoning with Large Language Models](https://arxiv.org/abs/2502.04352)<br>
  生成七组含噪声或反事实陈述的扰动数据，对比直接推理与自动形式化方法的鲁棒性。<br>
  形式逻辑与语义转换 · `B` `D` · [ECAI 2025](https://doi.org/10.3233/FAIA251007)

- 2025-02-03 · **ZebraLogic** · [ZebraLogic: On the Scaling Limits of LLMs for Logical Reasoning](https://arxiv.org/abs/2502.01100)<br>
  由约束满足问题生成逻辑网格题，按搜索空间与复杂度检查推理扩展性。<br>
  逻辑谜题与约束满足 · `B` `D` · [ICML 2025](https://proceedings.mlr.press/v267/lin25i.html) · [Dataset](https://huggingface.co/datasets/allenai/ZebraLogicBench)

### 2025-01

- 2025-01-24 · **JustLogic** · [JustLogic: A Comprehensive Benchmark for Evaluating Deductive Reasoning in Large Language Models](https://arxiv.org/abs/2501.14851)<br>
  合成词汇、句法和论证结构可变的命题逻辑任务，降低先验知识对推导的影响。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/michaelchen-lab/JustLogic)

- 2025-01 · **UniADILR** · [Evaluating Generalization Capability of Language Models across Abductive, Deductive and Inductive Logical Reasoning](https://aclanthology.org/2025.coling-main.330/)<br>
  在共享逻辑成分的归纳、演绎和溯因任务上测试跨推理类型与未见规则泛化。<br>
  规则归纳与交互发现 · `B` · COLING 2025 · [GitHub](https://github.com/YuSheng-00/UniADILR)

## 2024

### 2024-12

- 2024-12-20 · [Can Input Attributions Explain Inductive Reasoning in In-Context Learning?](https://arxiv.org/abs/2412.15628)<br>
  让大多数示例同时符合多个规则，检验归因方法能否找出唯一消除歧义的关键示例。<br>
  规则归纳与交互发现 · `B` `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1092/) · [GitHub](https://github.com/muyo8692/input-attribution-icl)

- 2024-12-12 · **RuleArena** · [RuleArena: A Benchmark for Rule-Guided Reasoning with LLMs in Real-World Scenarios](https://arxiv.org/abs/2412.08972)<br>
  在航空行李、NBA 交易和税务文本上分别考察定位适用规则、组合条件与计算数值。<br>
  显式规则与多步执行 · `B` `D` · [ACL 2025](https://aclanthology.org/2025.acl-long.27/) · [GitHub](https://github.com/SkyRiver-2000/RuleArena)

- 2024-12-07 · **Black Swan** · [Black Swan: Abductive and Defeasible Video Reasoning in Unpredictable Events](https://arxiv.org/abs/2412.05725)<br>
  要求多模态模型解释意外视频事件，并根据后续证据修订早期推断。<br>
  溯因与缺失前提 · `B` · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/papers/Chinchure_Black_Swan_Abductive_and_Defeasible_Video_Reasoning_in_Unpredictable_Events_CVPR_2025_paper.pdf)

### 2024-11

- 2024-11 · [Attributed Question Answering for Preconditions in the Dutch Law](https://aclanthology.org/2024.nllp-1.12/)<br>
  围绕荷兰法中某项决定成立所需的先决条件建立问答集，并用检索增强生成追溯相关条文。<br>
  法律条款与法定推理 · `B` `M` · NLLP 2024

### 2024-10

- 2024-10-30 · **Knights and Knaves** · [On Memorization of Large Language Models in Logical Reasoning](https://arxiv.org/abs/2410.23123)<br>
  动态生成骑士与无赖谜题，用轻微改写测量模型记忆训练实例和泛化推理的差异。<br>
  形式逻辑与语义转换 · `B` `D` · [IJCNLP-AACL 2025](https://aclanthology.org/2025.ijcnlp-long.148/) · [Project](https://memkklogic.github.io)

- 2024-10-21 · **RULEBREAKERS** · [RULEBREAKERS: Challenging LLMs at the Crossroads between Formal Logic and Human-like Reasoning](https://arxiv.org/abs/2410.16502)<br>
  构造形式推演与人类常识判断相冲突的情况，比较模型遵循两种推理依据的表现。<br>
  默认、例外与义务逻辑 · `B` `D` · [ICML 2025](https://proceedings.mlr.press/v267/chan25a.html)

- 2024-10-18 · **SylloBio-NLI** · [SylloBio-NLI: Evaluating Large Language Models on Biomedical Syllogistic Reasoning](https://arxiv.org/abs/2410.14399)<br>
  以人类基因组通路知识实例化 28 种三段论模式，联合评估结论有效性和证据提取。<br>
  三段论与内容偏差 · `B` · [NAACL 2025](https://aclanthology.org/2025.naacl-long.371/) · [GitHub](https://github.com/neuro-symbolic-ai/SylloBio-NLI)

- 2024-10-16 · [Benchmarking Defeasible Reasoning with Large Language Models -- Initial Experiments and Future Directions](https://arxiv.org/abs/2410.12509)<br>
  将可废止逻辑推理器的基准转成文本，评估语言模型处理不同例外和冲突模式的能力。<br>
  默认、例外与义务逻辑 · `B` `D`

- 2024-10-15 · **RuleRAG** · [RuleRAG: Rule-Guided Retrieval-Augmented Generation with Language Models for Question Answering](https://arxiv.org/abs/2410.22353)<br>
  以显式规则共同引导检索与生成，并从知识图谱构建规则增强问答数据。<br>
  知识图谱与规则挖掘 · `B` `M` · [GitHub](https://github.com/chenzhongwu20/RuleRAG_ICL_FT)

- 2024-10-12 · **MuseD** · [Boosting Deductive Reasoning with Step Signals In RLHF](https://arxiv.org/abs/2410.09528)<br>
  自动合成难度可控的多步演绎训练和测试样本，并在 RLHF 中引入逐步反馈。<br>
  演绎证明与逐步验证 · `B` `M` · [GitHub](https://github.com/zhangyipin/mused)

- 2024-10-12 · **MIRAGE** · [MIRAGE: Evaluating and Explaining Inductive Reasoning Process in Language Models](https://arxiv.org/abs/2410.09542)<br>
  分别检查归纳出的规则与新样例答案，揭示模型可借邻近样例答对却未恢复正确规则。<br>
  规则归纳与交互发现 · `B` `D` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b782a3462ee9d566291cff148333ea9b-Abstract-Conference.html) · [GitHub](https://github.com/BugMakerzzz/mirage)

- 2024-10-11 · **P-FOLIO** · [P-FOLIO: Evaluating and Improving Logical Reasoning with Abundant Human-Written Reasoning Chains](https://arxiv.org/abs/2410.09207)<br>
  人工撰写一阶逻辑故事的逐步证明，评估单步规则分类和多路径推导，并研究示范与微调的收益。<br>
  演绎证明与逐步验证 · `B` `M` · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.966/) · [Dataset](https://huggingface.co/datasets/yale-nlp/P-FOLIO)

- 2024-10-10 · **Mars / Induction from Reflection** · [Mars: Situated Inductive Reasoning in an Open-World Environment](https://arxiv.org/abs/2410.08126)<br>
  改变游戏环境中的生存与任务依赖规则，要求模型从交互轨迹反思归纳并据此决策。<br>
  规则归纳与交互发现 · `B` `M` · [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/1fb6d0b52f5e41b11392841a66dbfe7d-Abstract.html) · [GitHub](https://github.com/XiaojuanTang/Mars)

- 2024-10-09 · **KOR-Bench** · [KOR-Bench: Benchmarking Language Models on Knowledge-Orthogonal Reasoning Tasks](https://arxiv.org/abs/2410.06526)<br>
  在运算、逻辑、密码题、谜题和反事实任务中用新规则减少对领域知识的依赖。<br>
  显式规则与多步执行 · `B` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c6f5851a0d9cb435ed8b50e87bd6a257-Abstract-Conference.html) · [Project](https://kor-bench.github.io/)

- 2024-10-03 · **MALR** · [Can Large Language Models Grasp Legal Theories? Enhance Legal Reasoning with Insights from Multi-Agent Collaboration](https://arxiv.org/abs/2410.02507)<br>
  通过易混淆罪名预测检验法律规则辨析，让多个智能体分解任务并从规则中提取判断依据。<br>
  法律条款与法定推理 · `B` `M` · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.445/) · [GitHub](https://github.com/yuanwk99/MALR)

### 2024-08

- 2024-08-28 · **LogicGame** · [LogicGame: Benchmarking Rule-Based Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2408.15778)<br>
  用明确的游戏规则分别评估模型执行既定步骤与规划可行步骤的能力。<br>
  显式规则与多步执行 · `B` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.77/) · [GitHub](https://github.com/Hypatiaalegra/LogicGame-Data)

- 2024-08-19 · **RULEARN / IDEA** · [IDEA: Enhancing the Rule Learning Ability of Large Language Model Agent through Induction, Deduction, and Abduction](https://arxiv.org/abs/2408.10455)<br>
  在交互任务中先溯因提出假设，再演绎制定验证计划，并用新观测归纳修订规则。<br>
  规则归纳与交互发现 · `B` `M` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.698/) · [GitHub](https://github.com/KaiyuHe998/RULEARN_IDEA)

- 2024-08-08 · **NeuBAROCO** · [Exploring Reasoning Biases in Large Language Models Through Syllogism: Insights from the NeuBAROCO Dataset](https://arxiv.org/abs/2408.04403)<br>
  用源自心理学实验的英日双语三段论，比较模型与人类的信念偏差及其他错误。<br>
  三段论与内容偏差 · `B` `D` · [ACL Findings 2024](https://aclanthology.org/2024.findings-acl.950/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

### 2024-07

- 2024-07-11 · **RuleBench / IRFT** · [Beyond Instruction Following: Evaluating Inferential Rule Following of Large Language Models](https://arxiv.org/abs/2407.08440)<br>
  区分执行指令和根据条件推出结论，改变规则数量、形式与反事实设置，并用合成任务训练规则遵循。<br>
  显式规则与多步执行 · `B` `M` · [CCL 2025](https://aclanthology.org/2025.ccl-1.79/) · [Gitee](https://gitee.com/forangel2014/llm-rule-following-code)

- 2024-07-06 · **LogicVista** · [LogicVista: Multimodal LLM Logical Reasoning Benchmark in Visual Contexts](https://arxiv.org/abs/2407.04973)<br>
  在视觉情境中构造覆盖五类逻辑任务的选择题，测试多模态模型联合识别信息和推断结论的能力。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/Yijia-Xiao/LogicVista)

### 2024-06

- 2024-06-30 · **KnowReason / Chain-of-Knowledge** · [Chain-of-Knowledge: Integrating Knowledge Reasoning into Large Language Models by Learning from Knowledge Graphs](https://arxiv.org/abs/2407.00653)<br>
  从图谱挖掘规则构造 KnowReason，再以试错训练缓解模型过拟合已有规则的问题。<br>
  知识图谱与规则挖掘 · `B` `M`
