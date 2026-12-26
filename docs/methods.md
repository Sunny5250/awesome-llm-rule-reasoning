# Methods · 推理方法

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **353** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-23 · [Towards Optimal Rule-Compliant Legal Decisions: Pairing Large Language Models with Numerical Solvers](https://arxiv.org/abs/2612.38286)<br>
  在有预算与硬约束的法律资源分配题上，用混合整数求解器检验模型翻译的规则，并区分满足全部约束与达到最优。<br>
  法律条款与法定推理 · `B` `M`

- 2026-12-23 · [When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory in Evolving Environments](https://arxiv.org/abs/2612.38409)<br>
  在税务和行李规则中只修改部分条款，测量旧记忆对已变与未变案例的影响，并比较限定作用范围的记忆更新。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/dududuck00/agent-memory-boundaries)

- 2026-12-22 · **CBM-Cortex** · [From Rules to Concepts and Back: Learning Relational Abstractions for Multi-Hop Reasoning](https://arxiv.org/abs/2612.36184)<br>
  从短链关系规则中提取共享概念，再提出新规则，用递归闭包检验它们对多跳查询的影响。<br>
  知识图谱与规则挖掘 · `M`

- 2026-12-19 · **WitnessPlay** · [WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR](https://arxiv.org/abs/2612.32032)<br>
  修改可执行验证器中的规则开关，寻找能解释模型错误的反事实，用于自博弈训练。<br>
  规则变更、冲突与评测审计 · `M` `D`

- 2026-12-14 · **PRISM-CDP** · [Reconstructing Corporate Climate Disclosure Scores from Public Rules and Coarse Labels](https://arxiv.org/abs/2612.22546)<br>
  组合显式评分规则、语义判定与公司级监督，重建气候信息披露的分级得分。<br>
  金融、医疗等行业规则 · `M`

- 2026-12-13 · [Reasoning Without Generation: Constraint Solving with a Frozen Decision Model and a Symbolic Controller](https://arxiv.org/abs/2612.23085)<br>
  让冻结的决策模型仅对候选选项打分，由符号控制器推进多步约束求解。<br>
  逻辑谜题与约束满足 · `M`

- 2026-12-12 · **TAP** · [AI Agent Governance with Formal Verification](https://arxiv.org/abs/2612.19882)<br>
  把机构操作流程写成 Lean 形式契约，让智能体生成经证明的工具调用检查器，再用差分测试核验执行插件。<br>
  智能体、流程与政策合规 · `M`

- 2026-12-09 · **ChEBI2Logic** · [ChEBI2Logic: Natural Language to Logic Translation for Chemical Classification](https://arxiv.org/abs/2612.15625)<br>
  把自然语言类别定义翻译成可解释的形式分类规则，检查不同模型的转换精度。<br>
  金融、医疗等行业规则 · `M`

- 2026-12-09 · **Remit** · [Which Rules Govern Which Actions: Specification Modeling of Agent Skills](https://arxiv.org/abs/2612.14628)<br>
  把技能交互、书面规则、适用动作与源证据对齐，测试对动作约束的查询。<br>
  智能体、流程与政策合规 · `M`

- 2026-12-07 · **Folio** · [Folio: Retractable Nogoods and Shared Lemmas for Multi-Branch LLM Reasoning](https://arxiv.org/abs/2612.10848)<br>
  跨分支复用前提一致的引理，记录冲突子集并允许审计后恢复误剪分支，在 ProofWriter 等任务上验证。<br>
  演绎证明与逐步验证 · `M`

- 2026-12-07 · **VERST / VERS** · [Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure](https://arxiv.org/abs/2612.10679)<br>
  把原子事实和推断写成可以转为 SMT-LIB 的逐步结构，用求解器判定构造过程奖励。<br>
  演绎证明与逐步验证 · `M` · [GitHub](https://github.com/NJUNLP/VERST)

- 2026-12-07 · **Hedge** · [Verifying and Repairing LLM Reasoning When Step Dependencies Are Uncertain](https://arxiv.org/abs/2612.10817)<br>
  为证明中不确定的步骤依赖估计概率，某步被反驳后据此选择需要重写的后续断言。<br>
  演绎证明与逐步验证 · `M`

- 2026-12-04 · **RuleCast** · [RuleCast: Translating Language-Model Judgments of Real-World Rules into Time Series Foundation Models](https://arxiv.org/abs/2612.07602)<br>
  用历史数据淘汰与观测冲突的规则，把保留的语言模型判断转成时序预测约束。<br>
  金融、医疗等行业规则 · `M`

- 2026-12 · **AutoSOP** · [Don't prompt, graph it: Reliable SOP compliance via workflow graphs](https://www.amazon.science/publications/dont-prompt-graph-it-reliable-sop-compliance-via-workflow-graphs)<br>
  把流程离线编译为工作流图，在线由确定性规则引擎控制分支，在 RuleArena 和 FlowBench 上测试。<br>
  智能体、流程与政策合规 · `M` · NeurIPS AABA4ET Workshop 2026

### 2026-11

- 2026-11-26 · **LEDGER** · [Why Policy Prompts Are Not Enough: Learning Decision Playbooks for Fair and Auditable LLM Governance](https://arxiv.org/abs/2611.36355)<br>
  保持原始政策不变，从分类错误学习分条决策表，先检验豁免条件再判断是否违规。<br>
  智能体、流程与政策合规 · `M`

- 2026-11-24 · [Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Data](https://arxiv.org/abs/2611.33303)<br>
  固定可用推理规则，计算最短证明、不可少的前提和各证明必经的步骤，用证书排查深度捷径。<br>
  演绎证明与逐步验证 · `M` `D`

- 2026-11-24 · **FOL-Proof** · [FOL-Proof: Verifying LLM Text-to-Logic Translations via Deterministic Semantics](https://arxiv.org/abs/2611.33078)<br>
  用独立语义分析产生候选解释，再由 SMT 求解器检验模型翻译的一阶逻辑公式是否与其等价。<br>
  形式逻辑与语义转换 · `M`

- 2026-11-24 · **VerClin** · [Refining and Aligning Clinical Reasoning with Health Guidelines via Formal Constraints](https://arxiv.org/abs/2611.32247)<br>
  分开表示指南的生效条件、排除项、优先级和患者个案，用可执行约束校验建议。<br>
  金融、医疗等行业规则 · `M`

- 2026-11-23 · [Aligning Judge Models to Be Logically Consistent Multi-Rule Interpreters](https://arxiv.org/abs/2611.29975)<br>
  对比逐条与联合判定的差异，用一致性训练和迭代改写减少多条规则一起呈现时的判定漂移。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/princeton-polaris-lab/inconsistent-judges) · [Dataset](https://huggingface.co/datasets/ai-law-society-lab/inconsistent-judges)

- 2026-11-13 · [Interactive Program Induction with Language Model Priors](https://arxiv.org/abs/2611.18485)<br>
  用语言模型提供候选程序的先验，主动查询最能区分候选规则的新输入。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/chanr0/interactive-program-induction)

- 2026-11-07 · **DiSARM** · [DiSARM: Diverse and Surprising Association Rule Mining with Large Language Models](https://arxiv.org/abs/2611.10445)<br>
  结合交易记录的统计信息与大模型对意外程度的判断，筛选多样且有支持的关联规则。<br>
  规则归纳与交互发现 · `M`

- 2026-11-06 · **Hybrid Reasoning** · [Prove What You Can: Hybrid Neurosymbolic Reasoning for Logical Natural Language Inference](https://arxiv.org/abs/2611.10319)<br>
  对模型提出的证明树逐步做局部验证，保留可证部分，并在结论不确定时尝试修复。<br>
  演绎证明与逐步验证 · `M`

- 2026-11-03 · **ALBI** · [ALBI: LLM-Guided Inductive Logic Programming via Iterative Generate-Test-Constrain Refinement](https://arxiv.org/abs/2611.05039)<br>
  由大模型提出逻辑程序，交给 Prolog 测试和反馈约束，并匿名化谓词以检验结构归纳。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/seddiqbenterki/albi)

- 2026-11-02 · [From Natural Language to Exact Cover: A Neuro-Symbolic Approach to Zebra Puzzles](https://arxiv.org/abs/2611.03641)<br>
  把自然语言斑马谜题解析为精确覆盖问题，由确定性求解器完成组合搜索。<br>
  逻辑谜题与约束满足 · `M`

### 2026-10

- 2026-10-31 · **SkillCDG** · [Constraint Dependency Graph Retrieval for Compliance Detection on Long SKILL Documents](https://arxiv.org/abs/2611.01042)<br>
  在长流程文档中检索相互依赖的约束，检查执行操作前的必要条件。<br>
  智能体、流程与政策合规 · `M`

- 2026-10-30 · **ERIM** · [Multimodal In-Context Learning with Explicit Rule Induction](https://arxiv.org/abs/2610.41754)<br>
  显式标注多模态示例背后的规则，结合监督微调和强化学习训练模型先归纳再作答。<br>
  规则归纳与交互发现 · `M`

- 2026-10-28 · **DeoGen** · [Deogen: Automatic Benchmark Generation for Reasoning over Policies](https://arxiv.org/abs/2610.38687)<br>
  将政策形式化为一阶逻辑并生成决策树，分别沿完整路径与截断路径构造可裁决和信息不足的样例。<br>
  智能体、流程与政策合规 · `B` `M`

- 2026-10-28 · **GUIDER** · [Latent Decision Flow Rewards for Clinical Guideline Reasoning](https://arxiv.org/abs/2610.38709)<br>
  用多条可能的临床指南路径计算过程奖励，并以最终答案是否正确决定是否发放该奖励。<br>
  金融、医疗等行业规则 · `M` · [GitHub](https://github.com/mims-harvard/GUIDER)

- 2026-10-28 · **Bongard-Forge100k / RuleForge** · [RuleForge: Inferring and Instantiating Latent Visual Rules as Executable Programs](https://arxiv.org/abs/2610.38737)<br>
  从视觉正反例归纳规则，再生成可执行场景程序，用未见规则组合和多次执行检查泛化。<br>
  规则归纳与交互发现 · `B` `M`

- 2026-10-25 · **CascadER** · [Recovering Business Rules as Cascade Lookups for Enterprise Field Prediction](https://arxiv.org/abs/2610.34258)<br>
  从历史订单提出候选业务键，经 SQL 验证后编译为可直接执行的级联查表规则。<br>
  规则归纳与交互发现 · `M` · [ECML PKDD 2026](https://doi.org/10.1007/978-3-032-37682-4_6) · [GitHub](https://github.com/Fireblossom/CascadER)

- 2026-10-23 · **LGMT** · [LGMT: A Tool for Testing the Logical Reasoning Reliability of LLMs](https://arxiv.org/abs/2610.32627)<br>
  用一阶逻辑等价变换构造对照题，检查同一蕴含关系改写后模型判断是否一致。<br>
  形式逻辑与语义转换 · `M` `D` · [GitHub](https://github.com/MaxwelsDonc/lgmt-tool)

- 2026-10-22 · [From Clinical Judgment to Checkable Rules: Clinician-Led Guardrails for Mental-Health Chatbots](https://arxiv.org/abs/2610.30690)<br>
  将临床专家给出的检查项编为可验证规则，与使用相同规则文本的模型裁判比较。<br>
  金融、医疗等行业规则 · `M` `D`

- 2026-10-22 · [Spinning Straw into Gold: Small Amounts of Synthetic Derivations Improve Reasoning in Instruction-Tuned Models](https://arxiv.org/abs/2612.04365)<br>
  向指令微调数据混入程序生成的多跳演绎示范，比较有无逻辑结构的过程数据对迁移的影响。<br>
  演绎证明与逐步验证 · `M` · [GitHub](https://github.com/Thiggel/Spinning-Straw-into-Gold) · [HF](https://huggingface.co/collections/flaitenberger/spinning-straw-into-gold-6b05f61d73d00487840ef9a6)

- 2026-10-20 · **AgenTest** · [AgenTest: Mining Business Rules to Test LLM Agents for Business Logic Bugs](https://arxiv.org/abs/2610.28116)<br>
  从提示、工具说明和领域知识提取业务规则，转成前提、动作、预期三段式规范并核查执行轨迹。<br>
  智能体、流程与政策合规 · `M`

- 2026-10-19 · **AuDQ** · [AuDQ: Auditable Data Quality through Agentic Rule Discovery](https://arxiv.org/abs/2610.26031)<br>
  通过自主探索或人工引导发现表格数据质量规则，将规则与治理文本及审核记录关联。<br>
  规则归纳与交互发现 · `M` · [EMNLP Industry 2026](https://aclanthology.org/2026.emnlp-industry.113/)

- 2026-10-18 · **LoGIST** · [When Form Changes but Logic Doesn't: Building Logic-invariant LLMs through Logical Structure](https://arxiv.org/abs/2610.25402)<br>
  把逻辑结构编码为决策图嵌入，引导模型在等价改写与未见逻辑形式下保持一致。<br>
  形式逻辑与语义转换 · `M` `D` · [GitHub](https://github.com/GraphmindDartmouth/LoGIST)

- 2026-10-15 · **PROBE** · [PROBE: Learning to Audit Policy Compliance in Tool-Using LLM Agents](https://arxiv.org/abs/2610.22124)<br>
  训练多轮对话审计智能体，从工具调用轨迹中发现价格、确认和隐私等业务规则的违规行为。<br>
  智能体、流程与政策合规 · `M` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148145) · [GitHub](https://github.com/Mishrakshitij/PROBE)

- 2026-10-14 · **PVST** · [Policy-Verified Self-Training: Learning Agent Compliance from Verifiable Policy Rewards](https://arxiv.org/abs/2610.19372)<br>
  用从成文政策编译的验证器逐步检查智能体动作，把合规结果转为自训练奖励。<br>
  智能体、流程与政策合规 · `M`

- 2026-10-11 · **MedDEx** · [More Reasoning Is Not Always Better: Executing Clinical Guidelines with LLMs and Rules](https://arxiv.org/abs/2610.15912)<br>
  让语言模型将病历转为结构化状态，由确定性执行器运行临床指南的分支规则，并检查生成方案与临床指南的一致性。<br>
  金融、医疗等行业规则 · `M`

- 2026-10-09 · **SAT-RL** · [SAT-RL: Training Language Models for Logical Reasoning with Symbolic Solvers](https://arxiv.org/abs/2610.14402)<br>
  利用多轮工具执行反馈做强化学习，训练模型在逻辑问题上与符号求解器协作。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/sunjia72/SAT-RL)

- 2026-10-08 · **grasp** · [Learning Probabilistic Logic Programs with Functional Gradient Guided Language Models](https://arxiv.org/abs/2610.12303)<br>
  用函数梯度指导大模型提出一阶规则，再将规则作为弱学习器组合成带权概率逻辑程序。<br>
  规则归纳与交互发现 · `M`

- 2026-10-08 · **NOMOS** · [NOMOS: Compiling Written Policies into Statically Verified Tool-Call Gates for LLM Agents](https://arxiv.org/abs/2610.11030)<br>
  将书面政策编译为工具调用前的检查条件，验证条件和工具参数的绑定并回放合法任务。<br>
  智能体、流程与政策合规 · `M`

- 2026-10-07 · [Empowering Users in Graph Rule Mining via Large Language Models](https://arxiv.org/abs/2610.09842)<br>
  让大模型把自然语言需求转换成图关联规则查询，并在对话中修订和解释规则。<br>
  知识图谱与规则挖掘 · `M`

- 2026-10-06 · **AdaGuard** · [AdaGuard: Enhancing Safety and Policy Compliance with Reasoning-Enabled LLM-As-A-Judge Guardrails](https://arxiv.org/abs/2610.08923)<br>
  让裁判模型根据给定政策检查合规性，并动态分配判断所需的推理预算。<br>
  智能体、流程与政策合规 · `M`

- 2026-10-05 · **Cascade-Balanced Optimization** · [Cascade-Balanced Optimization: Learning to Interact with Rules for E-commerce Relevance Modeling](https://arxiv.org/abs/2612.22992)<br>
  先从规则索引选择适用条款，再读取正文分阶段判断商品与查询的相关性。<br>
  金融、医疗等行业规则 · `M`

- 2026-10-01 · **ARCCS** · [ARCCS: An Automated Regulatory Compliance Checking System](https://arxiv.org/abs/2610.01345)<br>
  把监管条文拆成可追溯的原子义务，逐项检索文档证据并生成合规判断、置信度和理由。<br>
  法律条款与法定推理 · `M` · [EMNLP Demos 2026](https://aclanthology.org/2026.emnlp-demos.10/) · [GitHub](https://github.com/geofila/ARCCS)

- 2026-10 · **ABED** · [ABED: Assumption-Based Bidirectional Entailment Diagnosis for Open-World Logical Reasoning](https://aclanthology.org/2026.emnlp-main.2193/)<br>
  分别诊断目标及其否定尚缺的假设是已满足、与前提冲突还是仍开放，据此决定三值蕴含标签。<br>
  演绎证明与逐步验证 · `M` · EMNLP 2026

- 2026-10 · **CRAFT** · [Correct Prediction, Wrong Steps? Consensus Reasoning Knowledge Graph for Robust Chain-of-Thought Synthesis](https://aclanthology.org/2026.emnlp-main.502/)<br>
  将多条候选推理链汇聚成知识图谱，提取共有推断重建推导过程，并在逻辑推理基准上评估。<br>
  演绎证明与逐步验证 · `M` · EMNLP 2026

- 2026-10 · **GLINT** · [Internalizing Negation-Gated Logical Rules into LLMs for Document-Level Relation Extraction](https://aclanthology.org/2026.findings-emnlp.2463/)<br>
  通过可学习的否定门控制规则原子，纠正文档级关系抽取中大模型过度预测的隐含关系。<br>
  知识图谱与规则挖掘 · `M` · EMNLP Findings 2026 · [GitHub](https://github.com/hyeyoon100/GLINT)

- 2026-10 · **PercepLog-0** · [PercepLog-0: LLM-Augmented Backward Chaining for Legal Reasoning](https://aclanthology.org/2026.findings-emnlp.2099/)<br>
  用后向链推控制法条推理流程，让语言模型在自然语言文本上执行代换与合一等局部操作。<br>
  法律条款与法定推理 · `M` · EMNLP Findings 2026 · [GitHub](https://github.com/HLR/PercepLog)

- 2026-10 · **SOLID** · [SOLID: Infusing Symbolic Logic into LLMs via Dual-Verified Backward Reasoning](https://aclanthology.org/2026.emnlp-main.1528/)<br>
  先核验双向翻译一致性，再从目标回溯必要前提，使用得到的逆向推导轨迹微调模型。<br>
  演绎证明与逐步验证 · `M` · EMNLP 2026 · [GitHub](https://github.com/ejie22/SOLID)

### 2026-09

- 2026-09-30 · **InterPact** · [Is This Evidence Decision-Critical? Learning to Verify Rule-Governed Decisions](https://arxiv.org/abs/2609.39608)<br>
  干预个案证据，训练验证器判断哪些证据变化会改变规则裁决。<br>
  规则变更、冲突与评测审计 · `M`

- 2026-09-29 · **Certo** · [Can a Cacheable Decision Model Follow Rules?](https://arxiv.org/abs/2609.37832)<br>
  对比可缓存评分与联合评分，在改写、反事实及组合规则上测试针对性训练的迁移。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/AltSlate-Labs/certo-rules-or-reuse)

- 2026-09-29 · **Proof-R1** · [Learning to Prove, Not Just to Answer: Reinforcement Learning from Formal Verification for Natural-Language Logical Reasoning](https://arxiv.org/abs/2609.37203)<br>
  用不可满足性检查逐步履行证明义务，回溯支撑结论的依赖链以分配强化学习奖励。<br>
  演绎证明与逐步验证 · `M`

- 2026-09-28 · [Coding LLMs Can Be Harnessed to Learn Interpretable Models from Data](https://arxiv.org/abs/2610.14006)<br>
  让代码模型根据标注样例逐条构建可解释分类规则，比较其在表格和文本上的泛化。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/Sylindril/CLIPPER)

- 2026-09-28 · **SPRING** · [Rewarding Novel Deductions: Solver-guided Process Supervision for Logical Reasoning](https://arxiv.org/abs/2609.34660)<br>
  在训练期间用 SMT 求解器检查中间步骤，奖励有效且有新增信息的推断，惩罚冲突或重复步骤。<br>
  演绎证明与逐步验证 · `M`

- 2026-09-28 · **RGDT-Bench** · [RGDT-Bench: Benchmarking LLM Reasoning for Rule-Governed Decisions and Their Justifications](https://arxiv.org/abs/2609.34455)<br>
  按规则使用、条件判断、证据和汇总四层检查正确答案的依据是否完整，并用条件级监督训练奖励模型。<br>
  显式规则与多步执行 · `B` `M` `D`

- 2026-09-27 · **SemTree** · [SemTree: Judge-Aware Semantic Decision Trees for Inspectable and Repairable Rule Decisions](https://arxiv.org/abs/2610.13999)<br>
  把豁免、适用条件与信息缺失判断编码为三值语义决策树，可定位、修复并重放出错节点。<br>
  智能体、流程与政策合规 · `M`

- 2026-09-26 · **WitnessBench / WitnessGym** · [Witness: Discovery, Deciphering, and Epiphany in Interactive Puzzle Environments](https://arxiv.org/abs/2609.32208)<br>
  在交互式网格谜题中对比已知规则的新组合与全新规则，并用直接提供规则的条件隔离执行难度。<br>
  规则归纳与交互发现 · `B` `M` · [Project](https://witnessbench.ai)

- 2026-09-22 · **Policy-as-Skill** · [Policy-as-Skill: Governed LLM Decision Support with Evidence, Deterministic Control, and Audit](https://arxiv.org/abs/2609.27087)<br>
  将政策封装成可执行、带版本的模块，比较证据核验、人工复核分流和确定性规则控制对决策的影响。<br>
  智能体、流程与政策合规 · `M` · [GitHub](https://github.com/vtavakkoli/policy-as-skill)

- 2026-09-21 · **Spectra** · [Spectra: A Rules-Driven LLM Pipeline for Automated KYC Document Processing](https://arxiv.org/abs/2609.25474)<br>
  把客户尽职调查政策编码为可查询的规则库，为文档分类、字段抽取与合规核验逐步提供适用条款。<br>
  金融、医疗等行业规则 · `M`

- 2026-09-20 · **GRACE / CLeAR-4B** · [GRACE: Grounded Adversarial Reasoning over Canadian Law](https://arxiv.org/abs/2609.23726)<br>
  依据加拿大联邦法构造需要组合多条规定、处理事实不全或辩护立场的问题，并训练轻量法律模型。<br>
  法律条款与法定推理 · `B` `M` · [NLLP 2026](https://aclanthology.org/2026.nllp-1.3/)

- 2026-09-16 · [Clueing up LLMs with Tool-Augmented Deductive Reasoning](https://arxiv.org/abs/2609.18736)<br>
  将多轮游戏中尚未排除的可能性记录为矩阵，辅助模型按演绎约束更新候选。<br>
  逻辑谜题与约束满足 · `M`

- 2026-09-16 · **Code-as-Auditor** · [Code-as-Auditor: Executable Compliance Reasoning via Regulation-to-Code](https://arxiv.org/abs/2609.19199)<br>
  将隐私法规转成检查表和可执行决策树，围绕每一项提出事实与反事实问题来核查个案证据。<br>
  智能体、流程与政策合规 · `M` · [CIKM 2026](https://doi.org/10.1145/3799682.3840569)

- 2026-09-05 · **LeDQeR** · [Data Quality Rule Generation with LLMs](https://arxiv.org/abs/2609.06053)<br>
  从含错误的数据记录生成候选质量检查规则，再筛选适用于整张表的规则。<br>
  规则归纳与交互发现 · `M`

- 2026-09-03 · **VERDICT (clinical trials)** · [Accountable AI with Grounded, Faithful, Consistent, Actionable Rationales: A Case Study in Clinical Trial Matching with VERDICT](https://arxiv.org/abs/2609.03366)<br>
  将临床试验资格条件与决策政策转为 SMT 约束，用求解器计算结论并检验改变关键事实是否会翻转结论。<br>
  金融、医疗等行业规则 · `M` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2598/) · [GitHub](https://github.com/stanford-oval/clinical-trial-matching)

### 2026-08

- 2026-08-31 · [Beyond Surface Forms: Symbolic Edits as a Test for Logical Reasoning with LLMs](https://arxiv.org/abs/2608.30256)<br>
  在一阶逻辑与约束表示中施加保持标签的编辑，再转回自然语言测鲁棒性。<br>
  规则变更、冲突与评测审计 · `M` `D` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1879/)

- 2026-08-30 · **JPO** · [JPO: Juris Policy Optimization for Structured Legal Reasoning in Criminal Judgment Prediction](https://arxiv.org/abs/2608.29616)<br>
  用分步监督和强化学习检查中国刑事案件中事实、法条、罪名与量刑推理的一致性。<br>
  法律条款与法定推理 · `M` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1071/)

- 2026-08-27 · **SymbolLKG** · [SymbolLKG: Towards Verifiable Logical Reasoning via Logical Knowledge Graph and Symbolic Solvers](https://arxiv.org/abs/2608.26836)<br>
  把规则与约束作为逻辑知识图谱节点，沿依赖关系检索并将问题分派给符号求解器。<br>
  知识图谱与规则挖掘 · `M`

- 2026-08-24 · **RuleWorld / DynaRule** · [Beyond Factual Knowledge: Benchmarking and Learning Step-Level Procedural Rule Reasoning in Large Language Models](https://arxiv.org/abs/2608.22753)<br>
  把可复用规则注入键值缓存，训练模型每一步重新定位适用规则，并在大规则池中测检索和答题。<br>
  显式规则与多步执行 · `B` `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.435/) · [GitHub](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge)

- 2026-08-20 · **VCRT** · [From Reasoning Strings to Partial Orders: Verifier-Certified Rule Transport through Quotient Policy Optimization](https://arxiv.org/abs/2609.27833)<br>
  回放相邻推理操作，用验证器识别可交换步骤，在 ProofWriter 等环境检验规则迁移。<br>
  演绎证明与逐步验证 · `M`

- 2026-08-20 · **PolicyGuide** · [PolicyGuide: From Guarding One Action to Guiding the Whole Workflow for Policy-Compliant LLM Agents](https://arxiv.org/abs/2608.19861)<br>
  将客服政策编译成工作流图，每轮根据图状态提示下一合规步骤，兼顾禁做动作和遗漏的必要程序。<br>
  智能体、流程与政策合规 · `M`

- 2026-08-20 · **RuleMaze** · [Rule-Compliant Visual Spatial Planning for Multimodal Large Language Models](https://arxiv.org/abs/2608.20237)<br>
  把语言规则、逻辑和函数结合生成迷宫，测试多模态模型规划时是否遵守附加条件。<br>
  逻辑谜题与约束满足 · `B` `M` · [GitHub](https://github.com/oceanflowlab/RuleMaze)

- 2026-08-18 · **SIRLM** · [Structure-Internalized Rule Language Model for Faithful Knowledge Graph Reasoning](https://arxiv.org/abs/2608.17443)<br>
  用结构关系记忆辅助大模型生成规则，再经规则约束的消息传播验证图谱推理证据。<br>
  知识图谱与规则挖掘 · `M` · [GitHub](https://github.com/lazyloafer/SIRLM)

- 2026-08-15 · **SkillCommit** · [SkillCommit: Evolving Agent Skills through Behaviorally Validated Scope Expansion](https://arxiv.org/abs/2608.15165)<br>
  把经验组织成层次技能库，用行为验证控制规则型任务中技能适用范围的扩大。<br>
  规则变更、冲突与评测审计 · `M`

- 2026-08-14 · **CEDAR-GRPO** · [CEDAR-GRPO: Process-Aware Reinforcement Learning for General Abductive Reasoning in LLMs](https://arxiv.org/abs/2608.14791)<br>
  在强化学习中分别奖励证据覆盖和从证据到解释的方向性，测试缺失事实生成与可废止推理迁移。<br>
  溯因与缺失前提 · `M` · [GitHub](https://github.com/cedar-grpo/cedar-grpo)

- 2026-08-12 · **Policy-as-Logic** · [Policy-as-logic for robust reasoning over rules](https://arxiv.org/abs/2608.11905)<br>
  由语言模型提取个案事实并实例化谓词，用答案集求解器执行税收与行李等政策规则。<br>
  显式规则与多步执行 · `M`

- 2026-08-10 · **PolicyKG** · [PolicyKG: An Agentic LLM Pipeline for Translating Institutional Policies into SHACL Knowledge Graphs](https://arxiv.org/abs/2608.09028)<br>
  把机构政策中的义务、许可、禁止条款转为一阶道义逻辑，再用目标本体词表生成可验证的 SHACL 约束。<br>
  智能体、流程与政策合规 · `M`

- 2026-08-09 · [Domain Agnostic Text Redaction from Natural Language Rules using Instruction Tuning](https://arxiv.org/abs/2608.14693)<br>
  以文本给出应隐去哪些信息的规则，通过指令微调让模型执行跨领域文档脱敏。<br>
  智能体、流程与政策合规 · `M`

- 2026-08-06 · **GB/T-Bench** · [Benchmarking and Enhancing LLMs for Rule-Intensive Review of National Standard Documents](https://arxiv.org/abs/2608.06312)<br>
  围绕国标文本的范围、术语、规范措辞和引用构造可追溯反例，检验文档审查能力。<br>
  金融、医疗等行业规则 · `B` `M`

### 2026-07

- 2026-07-27 · [Reasoning to Regulate: Chain-of-Thought for Traffic Rule Understanding](https://arxiv.org/abs/2607.24199)<br>
  使用分阶段训练，让视觉语言模型结合车道空间布局判断交通标志的规则适用于哪些车道。<br>
  金融、医疗等行业规则 · `M`

- 2026-07-25 · **Aethis Eligibility Module** · [Confidently Wrong: Exception Chain Collapse in Frontier LLM Rule Evaluation](https://arxiv.org/abs/2607.23386)<br>
  用多层例外与反例外测试资格判断，比较直接回答和由模型编写、SMT 求解器执行的规则。<br>
  金融、医疗等行业规则 · `B` `M` `D` · [GitHub](https://github.com/Aethis-ai/confidently-wrong-benchmark)

- 2026-07-25 · **Reason Popper-ly** · [Reason Popper-ly: Patching In-Context Reasoning with Inductive Logic Programming](https://arxiv.org/abs/2607.23019)<br>
  用归纳逻辑程序设计从推理轨迹学习亲属关系组合规则，在线检错、重写错误步骤并续写。<br>
  规则归纳与交互发现 · `M` · [NeSy 2026](https://openreview.net/pdf?id=wzAIodeIW3)

- 2026-07-25 · **SymStep** · [SymStep: Symbolic Step Verification for Logical Reasoning](https://arxiv.org/abs/2607.23055)<br>
  要求模型逐次提交原子断言，由约束传播器拒绝冲突并补全蕴含事实，可再提示优先处理候选最少的变量。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/Zangir/SymStep)

- 2026-07-24 · **HexLogicAgent** · [Semiotic logical hexagon theory for LLM logical reasoning](https://arxiv.org/abs/2607.21933)<br>
  按逻辑六边形组织自然语言陈述间的语义关系，再分步验证后续逻辑推导。<br>
  形式逻辑与语义转换 · `M`

- 2026-07-23 · **Euclid-MCP** · [Euclid-MCP: A Model Context Protocol Server for Deterministic Logical Reasoning via Prolog](https://arxiv.org/abs/2607.21412)<br>
  用中间语言 Euclid-IR 表示 Horn 子句，再编译为 Prolog 并通过 MCP 提供确定性推断。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/meob/Euclid-MCP)

- 2026-07-22 · **SEF / CLGC** · [Are you Talking Logic to Me? Assessing Language Models Syllogistic Reasoning Capabilities](https://arxiv.org/abs/2608.12374)<br>
  扩充 FOLIO 与 P-FOLIO 的逻辑表示，按三段论类型为小模型提供相应的推理定义。<br>
  三段论与内容偏差 · `B` `M` · [GitHub](https://github.com/HannaAbiAkl/clgc)

- 2026-07-15 · **HABIB_TAZ** · [HABIB_TAZ at SemEval-2026 Task 11: Disentangling Formal Logic from Content via Synthetic Training and Multi-Objective Optimization](https://arxiv.org/abs/2607.14349)<br>
  在规则合成的三段论上训练多语编码器，以分组鲁棒优化和一致性约束缓解内容偏差。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.139/) · [GitHub](https://github.com/TahaZahid05/SemEval26-Task-11)

- 2026-07-13 · **Hourglass** · [Think Through a Bottleneck: Hourglass Reasoning for Rigorous Induction](https://arxiv.org/abs/2607.11696)<br>
  在推理阶段间隔离上下文，只传递压缩的符号模式与规则，用执行错误指导规则修订。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/ZhuHuan09/hourglass-reasoning)

- 2026-07-08 · [Reason Less, Verify More: Deterministic Gates Recover a Silent Policy-Violation Failure Mode in Tool-Using LLM Agents](https://arxiv.org/abs/2607.07405)<br>
  在 τ²-bench 的航空任务中，先核验拟执行的写操作和当前状态，再决定是否放行。<br>
  智能体、流程与政策合规 · `M`

- 2026-07-04 · **NormWorlds-CF / MR-GRPO** · [NormWorlds-CF: Solver-Verified Counterfactual Normative Reasoning with Metamorphic-Relation GRPO](https://arxiv.org/abs/2607.03957)<br>
  用求解器构造成对的规范世界，按规则改动前后结果应保持还是翻转设计强化学习奖励。<br>
  默认、例外与义务逻辑 · `B` `M`

- 2026-07-02 · **ADVENT** · [ADVENT: LLM-Driven Automatic Predicate Invention for ILP](https://arxiv.org/abs/2607.01585)<br>
  让大模型提出有语义的辅助谓词，借助 Prolog 验证后将谓词与归纳规则跨任务复用。<br>
  规则归纳与交互发现 · `M` · [IEEE IRI 2026](https://doi.org/10.1109/IRI69576.2026.00025)

- 2026-07-01 · **AgentLTL** · [AgentLTL: A Trace-Verification Framework for Measuring, Enforcing, and Training Procedural Compliance in Tool-Using LLM Agents](https://arxiv.org/abs/2607.02599)<br>
  把顺序、分支、循环与参数绑定写成时序逻辑，对工具调用轨迹做验证和在线干预。<br>
  智能体、流程与政策合规 · `B` `M` · [GitHub](https://github.com/AgentLTL/AgentLTL)

- 2026-07 · **0704mis** · [0704mis at SemEval-2026 Task 11: Single-Call Joint Abstraction for Robust Neuro-Symbolic Retrieval](https://aclanthology.org/2026.semeval-1.244/)<br>
  在一次模型调用中联合抽象所有前提和结论，保持变量映射一致以检索有用前提。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **AICOE-Tredence** · [AICOE-Tredence at SemEval-2026 Task 11: Mitigating Content Bias in Syllogisms via Symbolic Logic-Language Decoupling](https://aclanthology.org/2026.semeval-1.229/)<br>
  将论证抽象为亚里士多德三段论的式与格后分类，并考察将结构知识蒸馏到小模型的可行性。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **AMATI** · [AMATI at BEA 2026 Shared Task 2: Automatic Short Answer Grading with Inductive Logic Programming and a Large Language Model](https://aclanthology.org/2026.bea-1.89/)<br>
  结合归纳逻辑程序学到的评分规则和 Mistral 对德语简答题评分，比较两类与三类判分效果。<br>
  规则归纳与交互发现 · `M` · BEA 2026

- 2026-07 · **CRI** · [Critic Rule Induction: Improving Temporal Knowledge Graph Forecasting with Generator-Critic Language Models](https://aclanthology.org/2026.findings-acl.1471/)<br>
  从历史图路径泛化时序规则，用事实证据、时间约束和统计信息筛选后进行可追溯预测。<br>
  知识图谱与规则挖掘 · `M` · ACL Findings 2026

- 2026-07 · **CUETLuminaries** · [CUETLuminaries at SemEval-2026 Task 11 Disentangling Logical Validity from Semantic Plausibility through Canonical Abstraction](https://aclanthology.org/2026.semeval-1.70/)<br>
  采用规范化抽象、交叉验证和结构化聚合，联合评估三段论分类准确率与信念偏差。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **0704mis dual-view** · [Dual-View Consistency Testing for Content-Invariant Multilingual Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.224/)<br>
  分别解析多语三段论的原文和掩去实义词的版本，用两次解析的一致性校准有效性判断。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **dutirshlee** · [dutirshlee at SemEval-2026 Task 11: Symbolic Augmentation for Content-Bias-Resistant Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.73/)<br>
  用占位符替换现实实体构造保留逻辑结构的示范，配合 LoRA 微调英语三段论分类器。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **Fact-FOLX-KG / FOLX Prover** · [Extending First-Order Logic for Factual Reasoning over Knowledge Graphs](https://aclanthology.org/2026.acl-long.1230/)<br>
  扩展一阶逻辑的比较谓词和计数量词，用可执行程序验证知识图谱中的复杂事实命题。<br>
  形式逻辑与语义转换 · `B` `M` · ACL 2026

- 2026-07 · **GheGheGhe** · [GheGheGhe at SemEval-2026 Task 11: Decoupling Logic from Belief with Bias-Targeted Fine-Tuning and Neuro-Symbolic Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.390/)<br>
  对比偏差定向微调后的多模型投票与规范逻辑式求解，并将符号方案拓展到前提检索。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **GigitAI** · [GigitAI at SemEval-2026 Task 11: Hybrid Symbolic-Neural Approach for Syllogistic Validity Classification](https://aclanthology.org/2026.semeval-1.425/)<br>
  模型抽取结构后用双向前提检查和否定处理规则验证有效性，并为双重否定设置回退逻辑。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **GIL-Zaragoza** · [GIL-Zaragoza at SemEval 2026 Task 11: Comparing Classification, Autoformalization, and Ontologies for Formal Reasoning Capabilities](https://aclanthology.org/2026.semeval-1.308/)<br>
  比较编码器分类、一阶逻辑配合 Prover9 和 OWL 本体求解三条路线，区分翻译不一致与内容偏差。<br>
  三段论与内容偏差 · `M` `D` · SemEval 2026

- 2026-07 · **RGCWM** · [Guidelines as Environments: A World Model Approach to Rule Following](https://aclanthology.org/2026.acl-long.741/)<br>
  用指南定义状态空间，显式记录规则间依赖，反事实比较候选回复对规则满足状态的影响。<br>
  显式规则与多步执行 · `M` · ACL 2026

- 2026-07 · **HCMUSDroneBoys** · [HCMUSDroneBoys at SemEval-2026 Task 11: Asymmetric Counterfactual Debiasing and Rank-Sensitive Logical Invariance Adaptation for Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.95/)<br>
  只从有效式生成无效反事实样本，并测试适配器秩对消除语义捷径的影响。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **HHU-SyLo** · [HHU-SyLo at SemEval-2026 Task 11: Logic in the Loop – Hybridizing LLMs and Theorem Provers for Robust Formal Reasoning](https://aclanthology.org/2026.semeval-1.400/)<br>
  对比直接预测、翻为一阶逻辑和翻为三段论三元组三种方式的内容偏差。<br>
  三段论与内容偏差 · `M` `D` · SemEval 2026

- 2026-07 · **Hidetsune** · [Hidetsune at SemEval-2026 Task 11: Adapting Pretrained Reasoning Models with Deep Supervision and Inference Refinement for Content-Independent Validity Classification](https://aclanthology.org/2026.semeval-1.28/)<br>
  比较逐层深监督、上下文示范和已接受逻辑训练的模型对三段论有效性分类的影响。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **SituW** · [Injecting Context via Situation Working Memory for Logical Reasoning with LLMs](https://aclanthology.org/2026.acl-long.1499/)<br>
  沿时间、空间、因果等维度更新情境记忆，帮助模型跟踪多步推理后仍成立的事实。<br>
  形式逻辑与语义转换 · `M` · ACL 2026

- 2026-07 · **lakshadvani** · [lakshadvani at SemEval-2026 Task 11: A Neuro-Symbolic Approach to Content-Independent Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.80/)<br>
  让模型仅把自然语言映射为抽象变量，交由确定性程序完成三段论推断。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **Leibniz** · [Leibniz: Theory-of-Mind Driven Neuro-Symbolic Logical Reasoning via Multi-Agent Collaboration](https://aclanthology.org/2026.acl-long.924/)<br>
  安排两个智能体分别向前转化命题和从目标逆向归约，通过双向推理处理规则冲突。<br>
  演绎证明与逐步验证 · `M` · ACL 2026

- 2026-07 · **MATSIR** · [LLM Inductive Reasoning Through Multi-Agent Enhanced Monte Carlo Tree Search](https://aclanthology.org/2026.findings-acl.1178/)<br>
  将多智能体协作与蒙特卡洛树搜索结合，通过双重奖励引导候选规则的实质性修订。<br>
  规则归纳与交互发现 · `M` · ACL Findings 2026 · [GitHub](https://github.com/SolarWindRider/MATSIR)

- 2026-07 · **MAC-Reasoner** · [MAC-Reasoner: A Multi-Agent Collaborative Framework for Enhancing Logical Reasoning in Large Language Models](https://aclanthology.org/2026.findings-acl.233/)<br>
  把求解器运行结果转成含逻辑约束的上下文，由多个智能体协作定位并处理冲突。<br>
  形式逻辑与语义转换 · `M` · ACL Findings 2026

- 2026-07 · **ModusPonens** · [ModusPonens at SemEval-2026 Task 11: Breaking the Plausibility Trap in LLMs via Conflict-Aware Ensembling](https://aclanthology.org/2026.semeval-1.10/)<br>
  将常规训练模型与专门过采样冲突样本的模型做软投票，平衡逻辑准确率和内容偏差。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **pamaldi** · [pamaldi at SemEval-2026 Task 11: Neuro-Symbolic Syllogistic Reasoning via LLM-Guided Structure Extraction and Deterministic Validation](https://aclanthology.org/2026.semeval-1.186/)<br>
  先让模型识别四类直言命题及三个项，再确定性计算三段论的格并校验有效式。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **PrefRAG / SemanticPref** · [PrefRAG: Correcting Semantic Errors in Auto-Formalization for Logical Reasoning with Program Preference RAG](https://aclanthology.org/2026.findings-acl.795/)<br>
  合成包含语义错误的程序偏好对并检索相关示例，修复能执行但含义有误的形式化结果。<br>
  形式逻辑与语义转换 · `M` · ACL Findings 2026 · [GitHub](https://github.com/sysulic/PrefRAG)

- 2026-07 · **Proofbusters** · [Proofbusters at SemEval-2026 Task 11: Neuro-Symbolic Syllogistic Reasoning via LLM-Guided Structure Extraction and Deterministic Validation](https://aclanthology.org/2026.semeval-1.182/)<br>
  比较模板、对象约束与集合论三种抽象方式，在集合表示中显式纳入存在性条件。<br>
  三段论与内容偏差 · `M` · SemEval 2026

- 2026-07 · **RvH-40** · [RvH-40 at SemEval-2026 Task 11: Disentangling Reasoning from Belief through Symbolic Abstraction](https://aclanthology.org/2026.semeval-1.65/)<br>
  分别用变量和伪词代替三段论术语，测试模型在语义线索减弱后的推理表现。<br>
  三段论与内容偏差 · `M` `D` · SemEval 2026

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

- 2026-06-30 · **PolicyGuard (document review)** · [PolicyGuard: From Organizational Policies to Neuro-Symbolic Compliance Review Engines](https://arxiv.org/abs/2606.32004)<br>
  把组织的合同审查政策形式化为类型化关系规则，让模型回答局部证据问题，再由符号执行器判断保密协议是否合规。<br>
  法律条款与法定推理 · `M`

- 2026-06-28 · **PolicyGuard** · [PolicyGuard: A Dialogue-Grounded Sub-Agent Verifier for Policy Adherence in LLM Agents](https://arxiv.org/abs/2606.29225)<br>
  由验证智能体通读对话与客服政策，在调用工具前核对前置查询、用户确认等跨轮条件。<br>
  智能体、流程与政策合规 · `M`

- 2026-06-25 · [Autoformalization of Agent Instructions into Policy-as-Code](https://arxiv.org/abs/2606.26649)<br>
  通过生成与批评循环，把智能体提示、工具说明和政策文件转为可验证的 Cedar 授权规则。<br>
  智能体、流程与政策合规 · `M`

- 2026-06-25 · **JERP** · [Joint Learning of Experiential Rules and Policies for Large Language Model Agents](https://arxiv.org/abs/2606.27136)<br>
  从同一批交互轨迹同步更新经验规则库与智能体策略，再按当前任务检索规则辅助决策。<br>
  规则归纳与交互发现 · `M`

- 2026-06-24 · **Narration-of-Thought** · [Narration-of-Thought: Inference-Time Scaffolding for Defeasible Ethical Reasoning in Large Language Models](https://arxiv.org/abs/2606.26366)<br>
  通过角色、利益相关者、后果与不确定性等分段提示，检验新增信息对伦理判断的影响。<br>
  默认、例外与义务逻辑 · `M`

- 2026-06-23 · **AutoSpec** · [AutoSpec: Safety Rule Evolution for LLM Agents via Inductive Logic Programming](https://arxiv.org/abs/2606.24245)<br>
  从带标签的智能体轨迹中提取误报和漏报反例，用归纳逻辑程序迭代修订安全规则。<br>
  规则归纳与交互发现 · `M`

- 2026-06-22 · [Natural-Language Policies to Executable Decisions: An Interpretable Large Language Model Framework](https://arxiv.org/abs/2608.26124)<br>
  把旅游定价政策编译成条件树，让模型提取订单事实和选择适用路径，再由确定性程序计算金额。<br>
  金融、医疗等行业规则 · `M` · [ACL Industry 2026](https://aclanthology.org/2026.acl-industry.114/)

- 2026-06-18 · **αNeSy-CTM** · [Neurosymbolic Clinical Trial Matching via LLM-Driven Abduction and Logical Verification](https://arxiv.org/abs/2606.20895)<br>
  将大模型对不完整文本记录的溯因补全与资格条件的逻辑验证结合，用于试验匹配研究。<br>
  溯因与缺失前提 · `M`

- 2026-06-17 · [Deontic Policies for Runtime Governance of Agentic AI Systems](https://arxiv.org/abs/2606.19464)<br>
  用义务逻辑表示许可、禁止、后续义务和豁免，处理智能体执行动作时的政策冲突。<br>
  智能体、流程与政策合规 · `M` · [IEEE ICWS 2026](https://ieeexplore.ieee.org/abstract/document/11670182)

- 2026-06-15 · **MHL** · [Medical Heuristic Learning: An LLM-Driven Framework for Interpretable and Auditable Clinical Decision Rules](https://arxiv.org/abs/2606.16337)<br>
  结合统计探查与领域知识生成可执行的临床决策规则，保留各版规则并测试特征变化后的修订。<br>
  规则归纳与交互发现 · `M`

- 2026-06-15 · [When Rules Learn: A Self-Evolving Agent for Legal Case Retrieval](https://arxiv.org/abs/2606.17220)<br>
  让智能体生成法律检索的查询改写规则，测试不同组合并根据历史反馈删除无效规则。<br>
  规则归纳与交互发现 · `M` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.2152/)

- 2026-06-10 · **SGR-BIM** · [Automating Geometry-Intensive Compliance Checking in BIM: Graph-Based Semantic Reasoning Framework](https://arxiv.org/abs/2606.12065)<br>
  用跨模态知识图谱连接建筑消防规范与构件几何关系，执行涉及多跳空间依赖的合规检查。<br>
  金融、医疗等行业规则 · `M` · [Automation in Construction 2026](https://www.sciencedirect.com/science/article/pii/S0926580526002797)

- 2026-06-08 · **NormBench / SG-DT** · [From Statute to Control Flow: Span-Grounded Deontic Trees for Defeasible Scope Parsing](https://arxiv.org/abs/2606.08932)<br>
  用锚定原文片段的道义树标注中英文法规，检验嵌套例外、反例外和适用范围是否被遗漏。<br>
  法律条款与法定推理 · `B` `M` `D` · [GitHub](https://github.com/AlexJJJChen/NormBench)

- 2026-06-08 · **SEF-CLGC** · [SEF-CLGC at SemEval-2026 Task 11: Logical Notation Impact on Language Model Performance](https://arxiv.org/abs/2606.09157)<br>
  用自然语言和形式记号混合训练小模型，在三段论有效性判断中测试内容偏差。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.285/)

- 2026-06-03 · **COPAL** · [Beyond Single-Policy: Evaluating Composed Organization-Specific Policy Alignment in LLM Chatbots](https://arxiv.org/abs/2606.04394)<br>
  围绕组织政策的交互模式生成同时触发多条规则的请求，检查聊天系统是否满足组合要求。<br>
  智能体、流程与政策合规 · `M` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.254/)

- 2026-06-03 · **DAR** · [DAR: Deontic Reasoning with Agentic Harnesses](https://arxiv.org/abs/2606.05009)<br>
  允许模型按需查询交叉引用的法规，在 DeonticBench 难题上比较不同智能体框架的收益与开销。<br>
  显式规则与多步执行 · `M` `D` · [GitHub](https://github.com/guangyaodou/harbor-deonticbench) · [Dataset](https://huggingface.co/datasets/gydou/DeonticBench)

- 2026-06-02 · [Distilling Answer-Set Programming Rules from LLMs for Neurosymbolic Visual Question Answering](https://arxiv.org/abs/2606.03269)<br>
  用视觉问答示例指导大模型扩展答案集程序，根据求解器反馈修正错误规则。<br>
  规则归纳与交互发现 · `M` · [TPLP 2026](https://doi.org/10.1017/S1471068426100684)

- 2026-06-02 · **ARISE** · [Learning Reusable Agent Subroutines from Experience](https://arxiv.org/abs/2606.02994)<br>
  从成功的智能体轨迹中归纳可复用子程序，评估它们在规则应用、叙事演绎和约束规划中的迁移。<br>
  金融、医疗等行业规则 · `M`

- 2026-06 · **HUKB** · [HUKB@COLIEE 2026: A Reasoning-Guided Framework for Statute Retrieval and Legal Entailment](https://coliee.org/documents/papers/2026/COLIEE-2026-paper-03.pdf)<br>
  用初步推理扩展日本民法检索，沿准用关系补充候选条文再筛选证据，分析检索与最终蕴含判断的差距。<br>
  法律条款与法定推理 · `M` · COLIEE 2026 · [GitHub](https://github.com/kawauso24/coliee2026)

### 2026-05

- 2026-05-29 · **HypoAgent** · [One Hypothesis Is Not Enough: Abductive Reasoning with Agentic Hypothesis Refinement over Knowledge Graphs](https://arxiv.org/abs/2605.31370)<br>
  按一阶假设的分支覆盖率定位未解释的观测实体，结合图邻域证据迭代修订逻辑假设。<br>
  知识图谱与规则挖掘 · `M` · [GitHub](https://github.com/HKUST-KnowComp/HypoAgent)

- 2026-05-28 · **RegOps-Bench / RefWalk** · [Citation-Closure Retrieval and Per-Rule Attribution for Real-World Regulatory Compliance Question Answering](https://arxiv.org/abs/2605.29742)<br>
  沿国家研发管理规定的跨文档引文检索配套条款，要求合规问答中的每条规则都有明确出处。<br>
  智能体、流程与政策合规 · `B` `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.776/) · [GitHub](https://github.com/yeongjoonJu/RefWalk)

- 2026-05-26 · **MedGuideX** · [MedGuideX: Internalizing Decision Logic from Executable Guidelines into Large Language Models for Clinical Reasoning](https://arxiv.org/abs/2605.26567)<br>
  把临床指南的条件逻辑编译成程序，生成事实与反事实问答用于训练模型学习条件变化如何改写结论。<br>
  金融、医疗等行业规则 · `M`

- 2026-05-26 · **LexGuard** · [Which Changes Matter? Towards Trustworthy Legal AI via Relevance-Sensitive Evaluation and Solver-Grounded Reasoning](https://arxiv.org/abs/2605.26530)<br>
  对照应改变和不应改变结论的案件扰动，利用多智能体与 SMT 求解器核验事实是否满足法条。<br>
  法律条款与法定推理 · `B` `M`

- 2026-05-25 · **SSR** · [Symbolic-Neural Soft-Logic Reasoning: Towards Robust and Verifiable Thinking Chains via Cooperative Evolution](https://arxiv.org/abs/2605.25618)<br>
  将硬性逻辑判断放宽为软逻辑推理，协同语言模型和符号组件生成可验证的训练推导链。<br>
  形式逻辑与语义转换 · `M`

- 2026-05-23 · **A\* Post-Training** · [Learning to Reason Efficiently with A\* Post-Training](https://arxiv.org/abs/2605.24597)<br>
  用 A\* 搜索轨迹做监督微调或训练过程奖励模型，让语言模型生成正确且精简的演绎证明。<br>
  演绎证明与逐步验证 · `M`

- 2026-05-17 · **A2RBench** · [A2RBench: An Automatic Paradigm for Formally Verifiable Abstract Reasoning Benchmark Generation](https://arxiv.org/abs/2605.17278)<br>
  用模型生成抽象规则题，在保留规则时扩展输入，并用正逆运算的循环一致性检查生成结果。<br>
  规则归纳与交互发现 · `B` `M` · [ICML 2026](https://proceedings.mlr.press/v306/ma26y.html) · [GitHub](https://github.com/MAC-AutoML/A2Rbench)

- 2026-05-17 · **LPG** · [LPG: Balancing Efficiency and Policy Reasoning in Latent Policy Guardrails](https://arxiv.org/abs/2605.17329)<br>
  把意图理解与动态政策匹配压缩进连续隐状态，用决策相关语义监督合规推理。<br>
  智能体、流程与政策合规 · `M` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154458) · [GitHub](https://github.com/SaFo-Lab/Latent_Policy_Guard)

- 2026-05-14 · [A Deterministic Agentic Workflow for HS Tariff Classification: Multi-Dimensional Rule Reasoning with Interpretable Decisions](https://arxiv.org/abs/2605.14857)<br>
  把关税商品分类写成固定决策流程，让模型在局部步骤提取信息并逐项核查分类规则。<br>
  金融、医疗等行业规则 · `M`

- 2026-05-08 · **PACS** · [Abductive Reasoning with Probabilistic Commonsense](https://arxiv.org/abs/2605.08011)<br>
  由大模型提供可能的常识假设，形式求解器据此采样证明并聚合不同假设下的结论。<br>
  溯因与缺失前提 · `M`

- 2026-05-06 · **UFAL-CUNI** · [UFAL-CUNI at SemEval-2026 Task 11: An Efficient Modular Neuro-symbolic Method for Syllogistic Reasoning](https://arxiv.org/abs/2605.04941)<br>
  用小模型将三段论译成一阶逻辑，配合自动证明器，并可用符号检索排除干扰前提。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.418/) · [GitHub](https://github.com/ivankartac/SemEval-2026_task11)

### 2026-04

- 2026-04-30 · [Knowledge Graph Representations for LLM-Based Policy Compliance Reasoning](https://arxiv.org/abs/2604.27713)<br>
  从多份人工智能风险政策建立知识图谱，比较预定义与模型发现的本体对跨政策推断的作用。<br>
  智能体、流程与政策合规 · `M`

- 2026-04-30 · **LLM+ASP** · [LLMs as ASP Programmers: Self-Correction Enables Task-Agnostic Nonmonotonic Reasoning](https://arxiv.org/abs/2604.27960)<br>
  将自然语言翻译成答案集程序，用求解反馈自纠，表达默认规则和例外。<br>
  默认、例外与义务逻辑 · `M` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1151/) · [GitHub](https://github.com/azreasoners/llm-asp-programmer)

- 2026-04-27 · [Faithful Autoformalization via Roundtrip Verification and Repair](https://arxiv.org/abs/2604.25031)<br>
  将法规形式化后译回自然语言并再次形式化，通过逻辑等价检查定位和修复翻译偏差。<br>
  法律条款与法定推理 · `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.469/) · [GitHub](https://github.com/daneshvar-amrollahi/roundtrip-autoformalization)

- 2026-04-26 · [Knowledge Vector of Logical Reasoning in Large Language Models](https://arxiv.org/abs/2604.23877)<br>
  比较不同逻辑推理类型的表示向量，用互补损失与子空间约束改进向量干预。<br>
  形式逻辑与语义转换 · `M` `D` · [ACL 2026](https://aclanthology.org/2026.acl-long.2021/) · [GitHub](https://github.com/lei-nlp-lab/knowledge_vector_acl_2026)

- 2026-04-22 · **PDS** · [Escaping the Agreement Trap: Defensibility Signals for Evaluating Rule-Governed AI](https://arxiv.org/abs/2604.20972)<br>
  让审计模型核验政策能否推出指定决定，根据输出概率估计依据的稳定性。<br>
  智能体、流程与政策合规 · `M` `D`

- 2026-04-21 · [Discovering a Shared Logical Subspace: Steering LLM Logical Reasoning via Alignment of Natural-Language and Symbolic Views](https://arxiv.org/abs/2604.19716)<br>
  对齐自然语言和符号推理轨迹的残差激活，提取共享子空间并沿该方向干预模型推理。<br>
  演绎证明与逐步验证 · `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.1806/)

- 2026-04-20 · **FregeLogic** · [FregeLogic at SemEval 2026 Task 11: A Hybrid Neuro-Symbolic Architecture for Content-Robust Syllogistic Validity Prediction](https://arxiv.org/abs/2604.18328)<br>
  把多个分类器间的分歧作为可能受语义偏差影响的信号，交由 Z3 裁决争议样本。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.329/)

- 2026-04-20 · **NARS-Reasoning-v0.1** · [From Natural Language to Executable Narsese: A Neuro-Symbolic Benchmark and Pipeline for Reasoning with NARS](https://arxiv.org/abs/2604.18873)<br>
  将自然语言、一阶逻辑和可执行 Narsese 对齐，用非公理推理系统验证真、假、未知三类判断。<br>
  形式逻辑与语义转换 · `B` `M`

- 2026-04-17 · [Structured Abductive-Deductive-Inductive Reasoning for LLMs via Algebraic Invariants](https://arxiv.org/abs/2604.15727)<br>
  把提出解释、推出预测与检验假设分阶段处理，用代数不变量限制结论的可信度传播。<br>
  溯因与缺失前提 · `M` · [ICLR LLM Reasoning Workshop 2026](https://openreview.net/forum?id=zy6HdcsJ9V)

- 2026-04-16 · **PolicyBank** · [PolicyBank: Evolving Policy Understanding for LLM Agents](https://arxiv.org/abs/2604.15505)<br>
  在工具调用测试中控制政策文本与真实要求的偏差，用交互反馈更新按工具组织的规则记忆。<br>
  智能体、流程与政策合规 · `B` `M`

- 2026-04-14 · **CompliBench** · [CompliBench: Benchmarking LLM Judges for Compliance Violation Detection in Dialogue Systems](https://arxiv.org/abs/2604.12312)<br>
  在多轮业务对话中注入具有条款和轮次标注的错误，评测并训练模型定位具体违反的指南。<br>
  智能体、流程与政策合规 · `B` `M` · [GitHub](https://github.com/UCSB-NLP-Chang/CompliBench)

- 2026-04-14 · **PolicyBench / PolicyMoE** · [PolicyLLM: Towards Excellent Comprehension of Public Policy for Large Language Models](https://arxiv.org/abs/2604.12995)<br>
  在中美公共政策理解基准中设置真实场景应用子任务，并按记忆、理解和应用能力训练混合专家模型。<br>
  智能体、流程与政策合规 · `B` `M` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.107/) · [GitHub](https://github.com/wad3birch/PolicyLLM)

- 2026-04-12 · **CHAIRO** · [CHAIRO: Contextual Hierarchical Analogical Induction and Reasoning Optimization for LLMs](https://arxiv.org/abs/2604.10502)<br>
  联合优化相似示例检索、规则归纳和内容审核分类，针对新语境生成适用的审核规则。<br>
  规则归纳与交互发现 · `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.1692/)

- 2026-04-10 · **NSHA** · [Hierarchical Alignment: Enforcing Hierarchical Instruction-Following in LLMs through Logical Consistency](https://arxiv.org/abs/2604.09075)<br>
  把分层指令之间的冲突表示为约束满足问题，在优先级下求可兼容的指令集。<br>
  规则变更、冲突与评测审计 · `M`

- 2026-04-07 · **ProofSketcher** · [ProofSketcher: Hybrid LLM + Lightweight Proof Checker for Reliable Math/Logic Reasoning](https://arxiv.org/abs/2604.06401)<br>
  让模型生成带类型的证明草图，再由轻量检查器把草图展开为需要逐项证明的条件。<br>
  演绎证明与逐步验证 · `M`

- 2026-04-02 · **De Jure** · [De Jure: Iterative LLM Self-Refinement for Structured Extraction of Regulatory Rules](https://arxiv.org/abs/2604.02276)<br>
  从多领域监管文本迭代抽取结构化规则，用自我精化减少对人工标注的需求。<br>
  法律条款与法定推理 · `M`

- 2026-04-02 · [Failing to Falsify: Evaluating and Mitigating Confirmation Bias in Language Models](https://arxiv.org/abs/2604.02485)<br>
  借助数列三元组的交互规则发现任务检验确认偏误，并将主动寻找反例的行为蒸馏进模型。<br>
  规则归纳与交互发现 · `B` `M` `D` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152161) · [GitHub](https://github.com/ayushjhaveri/llm-confirmation-bias)

### 2026-03

- 2026-03-31 · **PRoSFI** · [Learning to Generate Formally Verifiable Step-by-Step Logic Reasoning via Structured Formal Intermediaries](https://arxiv.org/abs/2603.29500)<br>
  为每步推理生成结构化中间表示并交由证明器验证，只有全部步骤通过时给予高奖励。<br>
  演绎证明与逐步验证 · `M`

- 2026-03-31 · **Near-Miss** · [Near-Miss: Latent Policy Failure Detection in Agentic Workflows](https://arxiv.org/abs/2603.29665)<br>
  用可执行规则回查工具调用轨迹，定位跳过必要条件检查却碰巧得到正确终态的行为。<br>
  智能体、流程与政策合规 · `M` `D` · [GEM 2026](https://aclanthology.org/2026.gem-main.30/) · [GitHub](https://github.com/AgentToolkit/toolguard-violation-analysis)

- 2026-03-30 · **World2Rules** · [World2Rules: A Neuro-Symbolic Framework for Learning World-Governing Safety Rules for Aviation](https://arxiv.org/abs/2603.28952)<br>
  从多模态飞行数据与事件报告提议候选事实，再用归纳逻辑程序筛选一致的规则。<br>
  规则归纳与交互发现 · `M`

- 2026-03-22 · **Graph of States** · [Graph of States: Solving Abductive Tasks with Large Language Models](https://arxiv.org/abs/2603.21250)<br>
  用因果图表示解释依赖，用状态机限制合法转移，减少溯因搜索中丢失证据或回溯失败。<br>
  溯因与缺失前提 · `M` · [ICML 2026](https://proceedings.mlr.press/v306/luo26f.html) · [GitHub](https://github.com/gaorch85/Graph-of-States)

- 2026-03-20 · **ABPR** · [Procedural Refinement by LLM-driven Algorithmic Debugging for ARC-AGI-2](https://arxiv.org/abs/2603.20334)<br>
  把 ARC-AGI-2 的候选变换写成 Prolog 程序，沿证明树定位错误子目标并修订背后的抽象规则。<br>
  规则归纳与交互发现 · `M`

- 2026-03-20 · [Solver-Aided Verification of Policy Compliance in Tool-Augmented LLM Agents](https://arxiv.org/abs/2603.20449)<br>
  在人类指导下把自然语言工具政策转为 SMT 约束，由 Z3 在动作执行前核查当前状态与参数。<br>
  智能体、流程与政策合规 · `M`

- 2026-03-18 · **Draft-and-Prune** · [Draft-and-Prune: Improving the Reliability of Auto-formalization for Logical Reasoning](https://arxiv.org/abs/2603.17233)<br>
  生成多种候选形式化方案，验证并剪去不可靠路径，再对剩余方案的求解结果投票。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/zyni2001/draft-and-prune)

- 2026-03-18 · **RPMS** · [RPMS: Enhancing LLM-Based Embodied Planning through Rule-Augmented Memory Synergy](https://arxiv.org/abs/2603.17831)<br>
  检索结构化动作规则，检查记忆的适用条件，以减少具身规划中的状态漂移与非法动作。<br>
  智能体、流程与政策合规 · `M`

- 2026-03-13 · **VERDICT** · [VERDICT: Verifiable Evolving Reasoning with Directive-Informed Collegial Teams for Legal Judgment Prediction](https://arxiv.org/abs/2603.19306)<br>
  用多个智能体起草、核验和修订裁判意见，把已核验的案例经验提炼成可更新的判定指引。<br>
  法律条款与法定推理 · `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.277/) · [GitHub](https://github.com/luckyhui235/VERDICT)

- 2026-03-12 · **CGD-PD** · [Compositional Consistency-Guided Decoding for Three-Way Logical Question Answering](https://arxiv.org/abs/2604.06196)<br>
  对假设和机械取反后的假设施加三值标签的一致性约束，结合定向二值蕴含查询校正预测。<br>
  形式逻辑与语义转换 · `M` · [ICML Compositional Learning Workshop 2026](https://openreview.net/attachment?id=YGMXm4g0fI&name=pdf)

- 2026-03-10 · **PRECEPT** · [PRECEPT: Planning Resilience via Experience, Context Engineering & Probing Trajectories A Unified Framework for Test-Time Adaptation with Compositional Rule Learning and Pareto-Guided Prompt Evolution](https://arxiv.org/abs/2603.09641)<br>
  以结构化条件键检索组合规则，根据来源可靠性与冲突信息动态淘汰失效规则。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/arash-shahmansoori/precept-framework)

- 2026-03-03 · **PAE** · [Beyond Task Completion: Revealing Corrupt Success in LLM Agents through Procedure-Aware Evaluation](https://arxiv.org/abs/2603.03116)<br>
  对照智能体观察、沟通和执行的过程约束，检测任务终态正确但程序违规的案例。<br>
  智能体、流程与政策合规 · `M` `D`

- 2026-03-03 · **ITLC** · [ITLC at SemEval-2026 Task 11: Normalization and Deterministic Parsing for Formal Reasoning in LLMs](https://arxiv.org/abs/2603.02676)<br>
  将多语三段论规范化为统一逻辑表示，以确定性解析判断有效性。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.221/) · [GitHub](https://github.com/SEACrowd/ITLC_semeval2026_shared_task_11)

- 2026-03-02 · **DriveCombo / Rule2Scene** · [DriveCombo: Benchmarking Compositional Traffic Rule Reasoning in Autonomous Driving](https://arxiv.org/abs/2603.01637)<br>
  从单条交通法规到多规则冲突逐级评估多模态模型，并将文本规则映射为动态场景。<br>
  金融、医疗等行业规则 · `B` `M`

- 2026-03 · [Can Activation Steering Generalize Across Languages? A Study on Syllogistic Reasoning in Language Models](https://aclanthology.org/2026.eacl-long.125/)<br>
  以多语三段论测试激活引导降低语义干扰的效果能否从一种语言迁移到另一种语言。<br>
  三段论与内容偏差 · `M` `D` · EACL 2026

- 2026-03 · [From Sentences to Proof Trees: Leveraging Language Models for Structured Reasoning](https://aclanthology.org/2026.eacl-srw.71/)<br>
  在 EntailmentBank 上比较多种提示策略生成逐步蕴含树的能力，显式展示结论依赖哪些句子。<br>
  演绎证明与逐步验证 · `M` · EACL SRW 2026

### 2026-02

- 2026-02-19 · **ruleXplain** · [Causality by Abstraction: Symbolic Rule Learning in Multivariate Timeseries with Large Language Models](https://arxiv.org/abs/2602.17829)<br>
  使用含时间操作符和延迟语义的受限规则语言，从仿真序列归纳可解释的输入输出关系。<br>
  规则归纳与交互发现 · `M`

- 2026-02-18 · **FORGE** · [Formal Policy Enforcement for Agentic Systems](https://arxiv.org/abs/2602.16708)<br>
  结合历史事件图与 Datalog 策略，在运行时判定智能体候选动作是否满足限制。<br>
  智能体、流程与政策合规 · `M` · [sasy](https://github.com/sasy-labs/sasy) · [forge](https://github.com/sasy-labs/forge)

- 2026-02-02 · **SIEVE** · [SIEVE: Sample-Efficient Parametric Learning from Natural Language](https://arxiv.org/abs/2604.02339)<br>
  由少量提问与长规则文本生成训练信号，测试将包括 RuleArena 在内的上下文知识写入模型参数。<br>
  显式规则与多步执行 · `M`

### 2026-01

- 2026-01-29 · **NL2LOGIC** · [NL2LOGIC: AST-Guided Translation of Natural Language into First-Order Logic with Large Language Models](https://arxiv.org/abs/2602.13237)<br>
  递归分析自然语言子句，用抽象语法树确定性生成供求解器执行的一阶逻辑代码。<br>
  形式逻辑与语义转换 · `M` · [EACL Findings 2026](https://aclanthology.org/2026.findings-eacl.317/) · [GitHub](https://github.com/peng-gao-lab/nl2logic)

- 2026-01-27 · [LLM-Assisted Logic Rule Learning: Scaling Human Expertise for Time Series Anomaly Detection](https://arxiv.org/abs/2601.19255)<br>
  用专家知识指导时间序列标注，由大模型生成并迭代改进异常检测的符号逻辑规则。<br>
  规则归纳与交互发现 · `M`

- 2026-01-26 · [A Balanced Neuro-Symbolic Approach for Commonsense Abductive Logic](https://arxiv.org/abs/2601.18595)<br>
  根据形式求解器的反馈搜索能够补全证明的常识关系，测试缺少前提时的推理能力。<br>
  溯因与缺失前提 · `M` · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html)

- 2026-01-23 · **Scaling the Scaling Logic** · [Scaling the Scaling Logic: Agentic Meta-Synthesis of Logic Reasoning](https://arxiv.org/abs/2602.13218)<br>
  让智能体迭代生成任务族规范，筛选可验证样本用于训练，并测量在 KOR-Bench 等任务上的迁移。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/AdAstraAbyssoque/Scaling-the-Scaling-Logic)

- 2026-01-19 · **OpenExempt** · [OpenExempt: A Diagnostic Benchmark for Legal Reasoning and a Framework for Creating Custom Benchmarks on Demand](https://arxiv.org/abs/2601.13183)<br>
  围绕法律豁免条件生成可控案例，分离法律规则应用时的不同错误来源。<br>
  法律条款与法定推理 · `B` `M` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.1328/)

- 2026-01-16 · **POLARIS** · [POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation](https://arxiv.org/abs/2601.11816)<br>
  在金融后台任务中生成多个带类型的有向无环计划图，按规则选择合规方案并在执行前检查动作影响。<br>
  智能体、流程与政策合规 · `M`

- 2026-01-15 · **MatrixCoT** · [Matrix as Plan: Structured Logical Reasoning with Feedback-Driven Replanning](https://arxiv.org/abs/2601.10101)<br>
  把语句规范化并标注类型与引用，用矩阵记录推理计划，根据反馈调整后续推断。<br>
  演绎证明与逐步验证 · `M` · [WWW 2026](https://doi.org/10.1145/3774904.3792213)

- 2026-01-14 · **AAI** · [Improving Chain-of-Thought for Logical Reasoning via Attention-Aware Intervention](https://arxiv.org/abs/2601.09805)<br>
  根据少样本提示识别与逻辑运算符相关的注意力头，在推理时调整这些头的注意力分数。<br>
  演绎证明与逐步验证 · `M` · [EACL Findings 2026](https://aclanthology.org/2026.findings-eacl.152/) · [GitHub](https://github.com/phuongnm94/aai_for_logical_reasoning)

- 2026-01-14 · **Incremental inference** · [Improving Symbolic Translation of Language Models for Logical Reasoning](https://arxiv.org/abs/2601.09446)<br>
  先生成谓词再翻译为一阶逻辑，将错误分型后用合成数据微调小模型。<br>
  形式逻辑与语义转换 · `M`

- 2026-01-13 · **LogiSafetyBench / LogiSafetyGen** · [Evaluating Implicit Regulatory Compliance in LLM Tool Invocation via Logic-Guided Synthesis](https://arxiv.org/abs/2601.08196)<br>
  从法规提取线性时序逻辑判定器，合成程序生成任务并单独检验工具调用是否满足隐含约束。<br>
  智能体、流程与政策合规 · `B` `M`

- 2026-01-12 · **IFDNS** · [IFDNS: An Iterative Feedback-Driven Neuro-Symbolic Method for Faithful Logical Reasoning](https://arxiv.org/abs/2601.07464)<br>
  在逻辑抽取和翻译阶段多轮反馈，逐步修正自然语言条件关系的形式表示。<br>
  形式逻辑与语义转换 · `M`

- 2026-01-07 · **STAR-S** · [STAR-S: Improving Safety Alignment through Self-Taught Reasoning on Safety Rules](https://arxiv.org/abs/2601.03537)<br>
  在自训练循环中生成安全规则的推理过程，再用这些过程提升规则判定与响应。<br>
  智能体、流程与政策合规 · `M` · [GitHub](https://github.com/pikepokenew/STAR_S)

- 2026-01-03 · [From Policy to Logic for Efficient and Interpretable Coverage Assessment](https://arxiv.org/abs/2601.01266)<br>
  联合覆盖范围检索与符号规则推理，把医疗保障政策条款组织为可追溯的事实和规则。<br>
  金融、医疗等行业规则 · `M` · [AAAI Bridge AIMedHealth 2026](https://proceedings.mlr.press/v317/pokharel26a.html)

- 2026-01-02 · **JourneyBench / DPA** · [Beyond IVR: Benchmarking Customer Support LLM Agents for Business-Adherence](https://arxiv.org/abs/2601.00596)<br>
  用流程图生成客服场景，以用户流程覆盖率衡量多步政策遵从，并比较静态和动态提示。<br>
  智能体、流程与政策合规 · `B` `M` · [EACL Industry 2026](https://aclanthology.org/2026.eacl-industry.15/)

## 2025

### 2025-12

- 2025-12-31 · **RIMRULE** · [RIMRULE: Improving Tool-Using Language Agents via MDL-Guided Rule Learning](https://arxiv.org/abs/2601.00086)<br>
  从工具调用失败记录归纳规则，以最小描述长度合并候选规则，在推理时检索注入。<br>
  规则归纳与交互发现 · `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.1599/)

- 2025-12-29 · **MATP** · [Beyond Correctness: Exposing LLM-generated Logical Flaws in Reasoning via Multi-step Automated Theorem Proving](https://arxiv.org/abs/2512.23511)<br>
  把自然语言的多步推理转换为一阶逻辑，用自动定理证明器识别被正确答案遮蔽的推理错误。<br>
  演绎证明与逐步验证 · `M` `D` · [GitHub](https://github.com/zxyhp/MATP)

- 2025-12-24 · **Logic Sketch Prompting** · [Logic Sketch Prompting (LSP): A Deterministic and Interpretable Prompting Method](https://arxiv.org/abs/2512.22258)<br>
  用类型变量、确定性条件判断和规则验证器处理药理合规任务，给出可复查记录。<br>
  金融、医疗等行业规则 · `M`

- 2025-12-18 · [A Solver-in-the-Loop Framework for Improving LLMs on Answer Set Programming for Logic Puzzle Solving](https://arxiv.org/abs/2512.17093)<br>
  将答案集求解器置于指令微调环路，用逻辑谜题的可执行结果改善语义解析。<br>
  逻辑谜题与约束满足 · `M` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/39714/43675)

- 2025-12-14 · [A Rule-Aware Prompt Framework for Structured Numeric Reasoning in Cyber-Physical Systems](https://arxiv.org/abs/2512.12794)<br>
  将电力系统背景、测量值归一化和决策规则分开提示，检查模型执行数值条件的表现。<br>
  金融、医疗等行业规则 · `M`

- 2025-12-08 · **NeSTR** · [NeSTR: A Neuro-Symbolic Abductive Framework for Temporal Reasoning in Large Language Models](https://arxiv.org/abs/2512.07218)<br>
  用符号编码保留时序关系，通过一致性检查和溯因式修正处理错误的时间推断。<br>
  溯因与缺失前提 · `M` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40460/44421) · [GitHub](https://github.com/fungloeng/NeSTR)

- 2025-12-06 · **Conflict-Aware Fusion** · [Conflict-Aware Fusion: Mitigating Logic Inertia in Large Language Models via Structured Cognitive Priors](https://arxiv.org/abs/2512.06393)<br>
  删除必要或冗余规则、加入矛盾或保持逻辑改写，检验并缓解规则变化后的答案惯性。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/14H034160212/lemo)

- 2025-12-04 · **Policy-to-Tests** · [Executable Governance for AI: Translating Policies into Rules Using LLMs](https://arxiv.org/abs/2512.04408)<br>
  用专用语言分别表示政策的适用范围、条件、例外和证据要求，把规范条文转成可执行检查。<br>
  智能体、流程与政策合规 · `M` · [GitHub](https://github.com/gautamvarmadatla/Policy-Tests-P2T-for-operationalizing-AI-governance)

- 2025-12-04 · **ARIEL** · [Personalizing Agent Privacy Decisions via Logical Entailment](https://arxiv.org/abs/2512.05065)<br>
  把个人隐私偏好转为可推导的共享条件，结合语言模型和规则逻辑做信息分享决策。<br>
  智能体、流程与政策合规 · `M`

- 2025-12-03 · **HBLR** · [From Hypothesis to Premises: LLM-based Backward Logical Reasoning with Selective Symbolic Translation](https://arxiv.org/abs/2512.03360)<br>
  只将高置信片段译为符号，保留其余自然语言，从待证假设向后寻找所需前提。<br>
  演绎证明与逐步验证 · `M` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40434/44395) · [GitHub](https://github.com/wufeiwuwoshihua/HBLR)

- 2025-12-03 · [Guideline-Based Medical Reasoning in LLMs](https://arxiv.org/abs/2512.03838)<br>
  将多套临床指南应用于同一病历库，分别检查推导步骤与例外处理是否正确。<br>
  金融、医疗等行业规则 · `M` `D`

- 2025-12-01 · **Chain-of-Rule / RuAE** · [Learned-Rule-Augmented Large Language Model Evaluators](https://arxiv.org/abs/2512.01958)<br>
  从评分数据中用树搜索蒸馏评判规则，再通过引导推理或强化学习训练裁判应用规则。<br>
  规则归纳与交互发现 · `M`

- 2025-12 · [Are LLMs Rigorous Logical Reasoners? Empowering Natural Language Proof Generation by Stepwise Decoding with Contrastive Learning](https://aclanthology.org/2025.ijcnlp-long.91/)<br>
  将对比学习和困难负例用于逐步解码，提高自然语言证明生成过程中候选推断的可靠性。<br>
  演绎证明与逐步验证 · `M` · IJCNLP-AACL 2025

- 2025-12 · **S4L** · [Structured Four-Stage Legal Translation: From Natural-Language Traffic Rules to PROLOG](https://arxiv.org/abs/2609.20334)<br>
  依次抽取语义角色、补全场景、映射逻辑并生成 Prolog 规则，评估自然语言交通法规的形式化。<br>
  法律条款与法定推理 · `M` · [NLL2FR 2025](https://jurisinformaticscenter.github.io/NLL2FR2025/NLL2FR2025proceedings.pdf#page=75) · [GitHub](https://github.com/mtproleg/NLL2FR2025)

### 2025-11

- 2025-11-18 · **SVBRD-LLM** · [SVBRD-LLM: Self-Verifying Behavioral Rule Discovery for Autonomous Vehicle Identification](https://arxiv.org/abs/2511.14977)<br>
  从交通轨迹对比归纳含条件和阈值的行为规则，再根据独立样本中的误判修订规则库。<br>
  规则归纳与交互发现 · `M`

- 2025-11-15 · [LLM-Assisted Formalization Enables Deterministic Detection of Statutory Inconsistency in the Internal Revenue Code](https://arxiv.org/abs/2511.11954)<br>
  让模型把美国税法第 121 条编码为 Prolog 规则，用符号推断检测条款之间的潜在不一致。<br>
  法律条款与法定推理 · `M` · [GitHub](https://github.com/borchuluun/section121-inconsistency-detection)

- 2025-11-11 · **CA-Judge / CALLM** · [Judging by the Rules: Compliance-Aligned Framework for Modern Slavery Statement Monitoring](https://arxiv.org/abs/2511.07803)<br>
  以法定披露要求为依据，逐条评估模型为企业声明给出的合规理由，并用反馈训练判定模型。<br>
  法律条款与法定推理 · `M` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i46.41298) · [GitHub](https://github.com/mila-studios/aims-alignment)

- 2025-11-06 · [Abductive Inference in Retrieval-Augmented Language Models: Generating and Validating Missing Premises](https://arxiv.org/abs/2511.04020)<br>
  先识别检索证据缺口，再生成并验证缺失前提，以补全从证据到结论的推导。<br>
  溯因与缺失前提 · `M`

- 2025-11-06 · **VeriCoT** · [VeriCoT: Neuro-symbolic Chain-of-Thought Validation via Logical Consistency Checks](https://arxiv.org/abs/2511.04662)<br>
  将每步推理形式化并注明前提来自上下文、常识或已有推导，分别检查逻辑有效性和前提依据。<br>
  演绎证明与逐步验证 · `M`

- 2025-11-05 · **LFC-DA** · [LFC-DA: Logical Formula-Controlled Data Augmentation for Enhanced Logical Reasoning](https://arxiv.org/abs/2511.03372)<br>
  从命题表达式编译规则库，在有界状态空间内搜索有效公式，再转写为自然语言训练题。<br>
  形式逻辑与语义转换 · `M`

- 2025-11 · **LPP / CLEAR** · [CLEAR: A Framework Enabling Large Language Models to Discern Confusing Legal Paragraphs](https://aclanthology.org/2025.findings-emnlp.475/)<br>
  要求模型从案件事实辨析易混淆的法律条款，通过检索规则、提炼要点和分析案例选择具体款项。<br>
  法律条款与法定推理 · `B` `M` · EMNLP Findings 2025

- 2025-11 · **DIRPP / IMSE** · [Exploring Deductive and Inductive Reasoning Capabilities of Large Language Models in Procedural Planning](https://aclanthology.org/2025.findings-emnlp.887/)<br>
  在流程规划中分测归纳与演绎，让模型先生成多个相似流程，再从中总结可复用的步骤模式。<br>
  规则归纳与交互发现 · `B` `M` · EMNLP Findings 2025

- 2025-11 · **LogicSim** · [Into The Limits of Logic: Alignment Methods for Formal Logical Reasoning](https://aclanthology.org/2025.mathnlp-main.8/)<br>
  在 FOLIO 衍生的偏好数据上对齐翻译与推断，并用前提数量和重合度等逻辑信息评价译文。<br>
  形式逻辑与语义转换 · `M` `D` · MathNLP 2025

- 2025-11 · **Logic-Thinker** · [Logic-Thinker: Teaching Large Language Models to Think more Logically.](https://aclanthology.org/2025.findings-emnlp.696/)<br>
  把符号求解器内部的求解过程转为紧凑的自然语言推理链 ThinkerCoT，供语言模型学习。<br>
  演绎证明与逐步验证 · `M` · EMNLP Findings 2025

- 2025-11 · **MultiLogicNMR / MultiLogicNMRer** · [MultiLogicNMR(er): A Benchmark and Neural-Symbolic Framework for Non-monotonic Reasoning with Multiple Extensions](https://aclanthology.org/2025.emnlp-main.927/)<br>
  合成存在多个可接受扩展的非单调问题，结合神经解析与符号推理比较多个相容结论集。<br>
  默认、例外与义务逻辑 · `B` `M` · EMNLP 2025 · [GitHub](https://github.com/sysulic/MultiLogicNMRer)

### 2025-10

- 2025-10-30 · **GraphCompliance** · [GraphCompliance: Structure-Aware Regulatory Compliance through Policy-Context Graph Alignment](https://arxiv.org/abs/2510.26309)<br>
  分别构建政策图与上下文图，对齐监管规定的层级、条件和交叉引用与案例证据。<br>
  智能体、流程与政策合规 · `M` · [GitHub](https://github.com/CHUNG-JiSeong/GraphCompliance)

- 2025-10-28 · **ASTP** · [Aligning Large Language Models with Procedural Rules: An Autoregressive State-Tracking Prompting for In-Game Trading](https://arxiv.org/abs/2510.25014)<br>
  让模型显式记录游戏交易中的当前状态，逐步执行并核对程序性规则。<br>
  显式规则与多步执行 · `M`

- 2025-10-27 · [Policy-Aware Generative AI for Safe, Auditable Data Access Governance](https://arxiv.org/abs/2510.23474)<br>
  结合书面政策和元数据，逐步核验访问请求的主体、目的和适用条件，输出有条款依据的分级决策。<br>
  智能体、流程与政策合规 · `M`

- 2025-10-22 · **RLIE** · [RLIE: Rule Generation with Logistic Regression, Iterative Refinement, and Evaluation for Large Language Models](https://arxiv.org/abs/2510.19698)<br>
  让模型提出自然语言规则，用逻辑回归学习规则权重并按预测错误迭代修订。<br>
  规则归纳与交互发现 · `M`

- 2025-10-21 · **ActivationReasoning** · [ActivationReasoning: Logical Reasoning in Latent Activation Spaces](https://arxiv.org/abs/2510.18184)<br>
  把模型内部激活的概念映射为命题，在其上应用显式规则组合出新概念并引导生成。<br>
  形式逻辑与语义转换 · `M` · [ICLR 2026](https://openreview.net/pdf?id=gGJh5AZTG7)

- 2025-10-20 · **LexChain** · [LexChain: Modeling Legal Reasoning Chains for Chinese Tort Case Analysis](https://arxiv.org/abs/2510.17602)<br>
  把中国民事侵权案件的法律适用过程拆为三个模块，分步评估并以提示或训练显式建模推理链。<br>
  法律条款与法定推理 · `B` `M` · [GitHub](https://github.com/thunlp/LexChain)

- 2025-10-16 · **CodeSeq** · [Code-driven Number Sequence Calculation: Enhancing the inductive Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2510.14620)<br>
  从数列归纳可执行通项，用失败测试的修正轨迹和自主生成测试用例的反馈训练模型。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/141forever/CodeSeq)

- 2025-10-14 · **PricingLogic / CaR** · [PricingLogic: Evaluating LLMs Reasoning on Complex Tourism Pricing Tasks](https://arxiv.org/abs/2510.12409)<br>
  用中文旅游计价政策考查客户分类和组合折扣，将规则编译与订单参数抽取拆成两步执行。<br>
  显式规则与多步执行 · `B` `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.393/) · [GitHub](https://github.com/EIT-NLP/PricingLogic)

- 2025-10-13 · **CC-Gen / CAP-CPT** · [Analyzing and Internalizing Complex Policy Documents for LLM Agents](https://arxiv.org/abs/2510.11588)<br>
  生成不同复杂度的业务政策测试，并按事实、行为和条件分类开展持续预训练，检验政策内化效果。<br>
  智能体、流程与政策合规 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.767/)

- 2025-10-13 · **LogiNumSynth** · [LogiNumSynth: Synthesizing Joint Logical-Numerical Reasoning Problems for Language Models](https://arxiv.org/abs/2510.11031)<br>
  合成可调难度的逻辑与数值混合问题，控制规则结构和数值运算需求。<br>
  显式规则与多步执行 · `B` `M` · [GitHub](https://github.com/nju-websoft/LogiNumSynth)

- 2025-10-12 · [Adaptive Selection of Symbolic Languages for Improving LLM Logical Reasoning](https://arxiv.org/abs/2510.10703)<br>
  针对题目选择一阶逻辑、逻辑程序或布尔可满足性表示，再调用相应求解器。<br>
  形式逻辑与语义转换 · `M`

- 2025-10-10 · [Hybrid Models for Natural Language Reasoning: The Case of Syllogistic Logic](https://arxiv.org/abs/2510.09472)<br>
  用扩展三段论区分规则组合与递归应用，提出神经模块加速的符号证明器。<br>
  三段论与内容偏差 · `B` `M`

- 2025-10-02 · **Advisor Models** · [How to Train Your Advisor: Steering Black-Box LLMs with Advisor Models](https://arxiv.org/abs/2510.02453)<br>
  训练小模型为具体问题生成建议，检验黑盒模型在 RuleArena 税务等任务上的收益。<br>
  显式规则与多步执行 · `M` · [ICML 2026](https://proceedings.mlr.press/v306/asawa26a.html)

- 2025-10-01 · **DAT** · [Structuring Reasoning for Complex Rules Beyond Flat Representations](https://arxiv.org/abs/2510.05134)<br>
  先分析上下文，再按动态模板填入证据并对照规则核验，最后汇总裁决。<br>
  显式规则与多步执行 · `M`

### 2025-09

- 2025-09-30 · **MuSLR / LogiCAM** · [MuSLR: Multimodal Symbolic Logical Reasoning](https://arxiv.org/abs/2509.25851)<br>
  在多模态输入上测试给定形式规则的符号推断能力，并提出 LogiCAM 改善推理。<br>
  形式逻辑与语义转换 · `B` `M` · [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/4a69d58b1a64fd931ef72cd93b71dcbe-Abstract-Conference.html) · [Project](https://llm-symbol.github.io/MuSLR)

- 2025-09-29 · **CEL** · [Cogito, Ergo Ludo: An Agent that Learns to Play by Reasoning and Planning](https://arxiv.org/abs/2509.25052)<br>
  在网格游戏中反思每局轨迹，分别更新环境规则和行动策略，测试从零发现玩法的能力。<br>
  规则归纳与交互发现 · `M`

- 2025-09-29 · **RepublicQA / LogicAgent** · [Semantic-Aware Logical Reasoning via a Semiotic Framework](https://arxiv.org/abs/2509.24765)<br>
  联合控制命题的语义复杂度和推理深度，用多视角语义分析配合自动演绎及反思验证。<br>
  形式逻辑与语义转换 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.835/) · [GitHub](https://github.com/AI4SS/Logic-Agent)

- 2025-09-27 · **PRT** · [Scaling Policy Compliance Assessment in Language Models with Policy Reasoning Traces](https://arxiv.org/abs/2509.23291)<br>
  生成引用政策条款的推理轨迹，训练模型把合规决定与依据关联起来。<br>
  智能体、流程与政策合规 · `M`

- 2025-09-26 · **ILP-CoT** · [Abductive Logical Rule Induction by Bridging Inductive Logic Programming and Multimodal Large Language Models](https://arxiv.org/abs/2509.21874)<br>
  多模态模型先提议规则结构以缩小搜索空间，归纳逻辑程序再校正事实并求出规则。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/future-item/ILP-CoT)

- 2025-09-26 · [Advancing Natural Language Formalization to First Order Logic with Fine-tuned LLMs](https://arxiv.org/abs/2509.22338)<br>
  在 MALLS、Willow 和 FOLIO 等数据上检验给定谓词列表等训练策略能否提高规则形式化的准确性。<br>
  形式逻辑与语义转换 · `M` `D`

- 2025-09-26 · **Safety Compliance** · [Safety Compliance: Rethinking LLM Safety Reasoning through the Lens of Compliance](https://arxiv.org/abs/2509.22250)<br>
  从法规框架构建安全合规场景，并训练模型按规定对请求做合规推理。<br>
  智能体、流程与政策合规 · `B` `M`

- 2025-09-20 · **LLM2LAS** · [Question Answering with LLMs and Learning from Answer Sets](https://arxiv.org/abs/2509.16590)<br>
  先让大模型抽取文本语义结构，再用 ILASP 从样例学习规则，交给答案集求解器回答新问题。<br>
  规则归纳与交互发现 · `M` · [TPLP 2026](https://doi.org/10.1017/S1471068425100343)

- 2025-09-12 · **XAgents** · [XAgents: A Unified Framework for Multi-Agent Cooperation via IF-THEN Rules and Multipolar Task Processing Graph](https://arxiv.org/abs/2509.10054)<br>
  用多极任务处理图动态规划，以领域 IF–THEN 规则约束子任务，并以全局规则协调智能体。<br>
  显式规则与多步执行 · `M` · [GitHub](https://github.com/AGI-FBHC/XAgents)

- 2025-09-01 · **CSR / COS** · [Causal Consistency Regularization: Training Verifiably Sensitive Reasoning in Large Language Models](https://arxiv.org/abs/2509.01544)<br>
  用反事实敏感性正则化约束中间推导与结果的关系，测量逻辑扰动后答案是否相应变化。<br>
  演绎证明与逐步验证 · `M` `D`

### 2025-08

- 2025-08-31 · **SOLAR** · [On Verifiable Legal Reasoning: A Multi-Agent Framework with Formalized Knowledge Representations](https://arxiv.org/abs/2509.00710)<br>
  让智能体先抽取税法概念和形式规则，再将案件事实映射到本体并调用符号推断和计算程序。<br>
  法律条款与法定推理 · `M` · [CIKM 2025](https://doi.org/10.1145/3746252.3761057) · [GitHub](https://github.com/albsadowski/solar)

- 2025-08-31 · **SATQuest** · [SATQuest: A Verifier for Logical Reasoning Evaluation and Reinforcement Fine-Tuning of LLMs](https://arxiv.org/abs/2509.00930)<br>
  从合取范式生成多种可满足性任务，用 PySAT 验证模型回答并为强化微调提供奖励。<br>
  形式逻辑与语义转换 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.96/) · [GitHub](https://github.com/sdpkjc/SATQuest)

- 2025-08-28 · [Language Models and Logic Programs for Trustworthy Tax Reasoning](https://arxiv.org/abs/2508.21051)<br>
  预先把税法转为逻辑程序，再结合语言模型处理个案，在 SARA 上同时衡量税额计算和出错成本。<br>
  法律条款与法定推理 · `M` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i45.41212) · [GitHub](https://github.com/wjurayj/legal_logic_programs)

- 2025-08-27 · **LogicORM** · [Logical Reasoning with Outcome Reward Models for Test-Time Scaling](https://arxiv.org/abs/2508.19903)<br>
  诱导模型复述错误假设以扩充负例，训练结果奖励模型在测试时筛选演绎推理答案。<br>
  演绎证明与逐步验证 · `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1326/) · [GitHub](https://github.com/RamyaKeerthy/LogicORM)

- 2025-08-17 · **Symbolic-Aided CoT** · [Non-Interactive Symbolic-Aided Chain-of-Thought for Logical Reasoning](https://arxiv.org/abs/2508.12425)<br>
  将轻量符号表示写入少样本示范，约束证明步骤的表达和顺序，无需反复调用求解器。<br>
  演绎证明与逐步验证 · `M` · [PACLIC 2025](https://aclanthology.org/2025.paclic-1.29/)

- 2025-08-12 · **LogicIF / LogicIFGen** · [LogicIF: Towards Complex Logic Instruction Following](https://arxiv.org/abs/2508.09125)<br>
  从代码函数构造带条件、循环、嵌套和调用的可验证指令，测试模型能否逐步模拟。<br>
  显式规则与多步执行 · `B` `M` · [GitHub](https://github.com/mianzhang/LogicIF)

- 2025-08 · [In the Mood for Inference: Logic-Based Natural Language Inference with Large Language Models](https://aclanthology.org/2025.naloma-1.4/)<br>
  让模型以元提示抽取逻辑表示后交由 Prover9 推理，并单独测量注入常识公理的影响。<br>
  形式逻辑与语义转换 · `M` `D` · NALOMA 2025

### 2025-07

- 2025-07-31 · **Rule2Text** · [Rule2Text: A Framework for Generating and Evaluating Natural Language Explanations of Knowledge Graph Rules](https://arxiv.org/abs/2508.10971)<br>
  让模型把知识图谱中挖出的逻辑规则转述为自然语言，结合人工和模型评估语义准确性与幻觉。<br>
  知识图谱与规则挖掘 · `M` `D` · [另版](https://arxiv.org/abs/2507.23740) · [GitHub](https://github.com/idirlab/KGRule2NL)

- 2025-07-22 · **ToolGuard** · [Towards Enforcing Company Policy Adherence in Agentic Workflows](https://arxiv.org/abs/2507.16459)<br>
  把企业政策离线编译成按工具组织的检查代码，运行时逐次核验航空客服智能体的行动。<br>
  智能体、流程与政策合规 · `M` · [EMNLP Industry 2025](https://aclanthology.org/2025.emnlp-industry.41/) · [GitHub](https://github.com/IBM-Labs/tool_guard)

- 2025-07-11 · **ChainEdit** · [ChainEdit: Propagating Ripple Effects in LLM Knowledge Editing through Logical Rule-Guided Chains](https://arxiv.org/abs/2507.08427)<br>
  从知识图谱抽取逻辑规则，将单条事实编辑沿推理链传递到相关事实，并检查更新的一致性。<br>
  知识图谱与规则挖掘 · `M` · [ACL 2025](https://aclanthology.org/2025.acl-long.665/) · [GitHub](https://github.com/NUSTM/ChainEdit)

- 2025-07-07 · **MARBLE** · [MARBLE: A Multi-Agent Rule-Based LLM Reasoning Engine for Accident Severity Prediction](https://arxiv.org/abs/2507.04893)<br>
  把事故严重程度预测拆给多个角色，结合领域规则和多方判断做推断。<br>
  金融、医疗等行业规则 · `M`

- 2025-07 · **Logical DA** · [Logical DA: Enhancing Data Augmentation for Logical Reasoning via a Multi-Agent System](https://aclanthology.org/2025.findings-acl.356/)<br>
  让多个智能体配合合成数据和检查标签一致性，以降低少样本逻辑推理增强数据中的噪声。<br>
  形式逻辑与语义转换 · `M` · ACL Findings 2025

- 2025-07 · **LTRAG** · [LTRAG: Enhancing Autoformalization and Self-refinement for Logical Reasoning with Thought-Guided RAG](https://aclanthology.org/2025.findings-acl.126/)<br>
  检索带有思考过程的形式化示例，为逻辑问题的程序生成和错误修订提供参考。<br>
  形式逻辑与语义转换 · `M` · ACL Findings 2025 · [GitHub](https://github.com/sysulic/LTRAG)

- 2025-07 · **VANESSA** · [Verifying the Steps of Deductive Reasoning Chains](https://aclanthology.org/2025.findings-acl.25/)<br>
  逐步人工标注演绎链的有效性，比较语言模型、符号方法和神经符号验证基线。<br>
  演绎证明与逐步验证 · `B` `M` · ACL Findings 2025

### 2025-06

- 2025-06-27 · **DVidE** · [Can Video Large Multimodal Models Think Like Doubters-or Double-Down: A Study on Defeasible Video Entailment](https://arxiv.org/abs/2506.22385)<br>
  逐步揭示视频证据，检验多模态模型能否修正原先的蕴含判断。<br>
  默认、例外与义务逻辑 · `B` `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.116/)

- 2025-06-20 · **DREAM** · [Towards Advanced Mathematical Reasoning for LLMs via First-Order Logic Theorem Proving](https://arxiv.org/abs/2506.17104)<br>
  在 447 条 Lean 4 定理上评测多步一阶逻辑证明，以公理引导策略多样化并反馈子命题错误。<br>
  演绎证明与逐步验证 · `B` `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.628/)

- 2025-06-19 · [Explainable Rule Application via Structured Prompting: A Neural-Symbolic Approach](https://arxiv.org/abs/2506.16335)<br>
  将传闻证据判定拆成实体识别、属性抽取及符号规则执行，逐步检查例外条款的适用。<br>
  法律条款与法定推理 · `M` · [KES 2025](https://www.sciencedirect.com/science/article/pii/S1877050925030108) · [GitHub](https://github.com/albsadowski/structured-decomposition)

- 2025-06-18 · **SLR-Bench / SLR** · [SLR: Automated Synthesis for Scalable Logical Reasoning](https://arxiv.org/abs/2506.15787)<br>
  同步合成隐藏规则、题目与可执行验证程序，在二十级课程中逐步提高关系、算术和递归复杂度。<br>
  规则归纳与交互发现 · `B` `M` · [GitHub](https://github.com/ml-research/ScalableLogicalReasoning)

- 2025-06-10 · **RuleReasoner** · [RuleReasoner: Reinforced Rule-based Reasoning via Domain-aware Dynamic Sampling](https://arxiv.org/abs/2506.08672)<br>
  根据历史奖励更新各类规则任务的采样权重，训练模型跨规则领域推理。<br>
  显式规则与多步执行 · `M` · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/732c5757aa5577de9b103332cf7ac0bf-Abstract-Conference.html) · [GitHub](https://github.com/bigai-nlco/RuleReasoner) · [Dataset](https://huggingface.co/datasets/RuleReasoner/RuleCollection-32K) · [HF](https://huggingface.co/RuleReasoner/RuleReasoner-4B)

- 2025-06-10 · [Toward Robust Legal Text Formalization into Defeasible Deontic Logic using LLMs](https://arxiv.org/abs/2506.08899)<br>
  把法律文本分阶段转换为可废止义务逻辑，增加精化步骤并检查形式化的完整性。<br>
  法律条款与法定推理 · `M`

- 2025-06-05 · **SoLT / MenTaL** · [Are LLMs Stable Formal Logic Translators in Logical Reasoning Across Linguistically Diversified Texts?](https://arxiv.org/abs/2506.04575)<br>
  用多层等价改写测试概念的符号漂移，显式维护概念与符号对照表以统一规则中的指代。<br>
  形式逻辑与语义转换 · `B` `M` · [WWW 2026](https://doi.org/10.1145/3774904.3792161) · [GitHub](https://github.com/wufeiwuwoshihua/LinguDiver)

- 2025-06-05 · **FineLogic** · [Dissecting Logical Reasoning in LLMs: A Fine-Grained Evaluation and Supervision Study](https://arxiv.org/abs/2506.04810)<br>
  分开评估结果、单步有效性和内部表示，比较自然语言与三种符号监督对长链迁移的影响。<br>
  演绎证明与逐步验证 · `B` `M` `D` · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.926/) · [GitHub](https://github.com/YujunZhou/FineLogic)

- 2025-06-05 · **LogicPuzzleRL** · [LogicPuzzleRL: Cultivating Robust Mathematical Reasoning in LLMs via Reinforcement Learning](https://arxiv.org/abs/2506.04821)<br>
  用七类逻辑谜题强化学习，训练约束传播、空间一致性与符号演绎，并检查迁移。<br>
  逻辑谜题与约束满足 · `M`

### 2025-05

- 2025-05-28 · **RAG-Zeval** · [RAG-Zeval: Towards Robust and Interpretable Evaluation on RAG Responses through End-to-End Rule-Guided Reasoning](https://arxiv.org/abs/2505.22430)<br>
  把回答是否忠实及正确转为规则引导的推理任务，以强化学习训练小型评估器。<br>
  显式规则与多步执行 · `M`

- 2025-05-27 · [Hypothesis Generation via LLM-Automated Language Bias for ILP](https://arxiv.org/abs/2505.21486)<br>
  用多个大模型智能体从文本定义谓词、类型与关系模板，将事实交给归纳逻辑求解器学习一致规则。<br>
  规则归纳与交互发现 · `M` · [AAAI LMReasoning Bridge 2026](https://openreview.net/pdf/90da2747d87d4c8696f7a57833249169ed8d21da.pdf)

- 2025-05-27 · **RLJP** · [RLJP: Legal Judgment Prediction via First-Order Logic Rule-enhanced with Large Language Models](https://arxiv.org/abs/2505.21281)<br>
  把法律判断依据表示为一阶逻辑规则，通过对比学习增强判决预测。<br>
  法律条款与法定推理 · `M`

- 2025-05-26 · **Enigmata / Enigmata-Eval** · [Enigmata: Scaling Logical Reasoning in Large Language Models with Synthetic Verifiable Puzzles](https://arxiv.org/abs/2505.19914)<br>
  配对构造谜题生成器和验证器，支持多任务强化学习，并用独立评测题检验推断能力。<br>
  形式逻辑与语义转换 · `B` `M` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/058460c719f190500568b341bd06875f-Abstract-Conference.html) · [Project](https://seed-enigmata.github.io)

- 2025-05-26 · **SynLogic** · [SynLogic: Synthesizing Verifiable Reasoning Data at Scale for Learning Logical Reasoning and Beyond](https://arxiv.org/abs/2505.19641)<br>
  用面向 35 类逻辑任务的合成器和自动验证器生成可用于强化学习的训练样本。<br>
  形式逻辑与语义转换 · `M` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/926ec82c83afe07db613956ae48c6700-Abstract-Conference.html) · [GitHub](https://github.com/MiniMax-AI/SynLogic)

- 2025-05-24 · **BREX / ExIde** · [Business as Rulesual: A Benchmark and Framework for Business Rule Flow Modeling with LLMs](https://arxiv.org/abs/2505.18542)<br>
  从真实业务文档中提取包含条件分支、并行执行和依赖关系的规则流程，比较多种结构化提示。<br>
  金融、医疗等行业规则 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.1625/) · [GitHub](https://github.com/oYoungCo/Business-as-Rulesual)

- 2025-05-22 · **FormalEval** · [Do Large Language Models Excel in Complex Logical Reasoning with Formal Language?](https://arxiv.org/abs/2505.16998)<br>
  比较不同形式语言和推理轨迹的迁移效果，筛选训练样本以提升小模型跨表示泛化能力。<br>
  形式逻辑与语义转换 · `M` `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.855/) · [GitHub](https://github.com/jiangjin1999/FormalEval)

- 2025-05-21 · **Mixture-of-Thought** · [Learning to Reason via Mixture-of-Thought for Logical Reasoning](https://arxiv.org/abs/2505.15817)<br>
  联合训练自然语言、代码与真值表三种推理表示，让模型借助枚举逻辑情形求解。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/zhengkid/Truth_Table_Logical_Reasoning)

- 2025-05-18 · [Mitigating Content Effects on Reasoning in Language Models through Fine-Grained Activation Steering](https://arxiv.org/abs/2505.12189)<br>
  在三段论中定位与形式有效性和语义可信度有关的层，通过推理时激活干预削弱内容偏差。<br>
  三段论与内容偏差 · `M` `D` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40617/44578)

- 2025-05-16 · **SIAR / R³** · [Improve Rule Retrieval and Reasoning with Self-Induction and Relevance ReEstimate](https://arxiv.org/abs/2505.10870)<br>
  由问题归纳候选规则来扩展检索，再按可实例化程度和对推理的帮助重排结果。<br>
  显式规则与多步执行 · `M` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.286/)

- 2025-05-02 · [Parameterized Argumentation-based Reasoning Tasks for Benchmarking Generative Language Models](https://arxiv.org/abs/2505.01539)<br>
  把证人证言中的论证关系参数化，生成有明确语义且难度可调的题目。<br>
  默认、例外与义务逻辑 · `B` `M` · [ICAIL 2025](https://doi.org/10.1145/3769126.3769230)

### 2025-04

- 2025-04-18 · **LogicTree** · [LogicTree: Structured Proof Exploration for Coherent and Rigorous Logical Reasoning with Large Language Models](https://arxiv.org/abs/2504.14089)<br>
  把多前提组合搜索拆成顺序选择，用缓存复用已知推导，减少重复探索。<br>
  演绎证明与逐步验证 · `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1054/) · [GitHub](https://github.com/kang-ml/LogicTree)

- 2025-04-14 · **ReDis** · [Improving In-Context Learning with Reasoning Distillation](https://arxiv.org/abs/2504.10647)<br>
  通过数据增强、过滤和推理蒸馏，帮助模型从列表函数与网格示例中归纳输入输出规则。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/NafisSadeq/reasoning-distillation)

- 2025-04-09 · **SmartyPat-Bench / SmartyPat** · [Socrates or Smartypants: Testing Logic Reasoning Capabilities of Large Language Models with Logic Programming-based Test Oracles](https://arxiv.org/abs/2504.12312)<br>
  以真实帖文构建逻辑谬误测试集，并由 Prolog 规则生成谬误样本交给模型润色。<br>
  形式逻辑与语义转换 · `B` `M` · [GitHub](https://github.com/ltroin/Smartybench)

- 2025-04 · **Code4Logic** · [Few-Shot Natural Language to First-Order Logic Translation via Code Generation](https://aclanthology.org/2025.naacl-long.547/)<br>
  在少样本示范中插入代码片段作为中介，帮助模型将自然语言条件翻译为一阶逻辑。<br>
  形式逻辑与语义转换 · `M` · NAACL 2025

### 2025-03

- 2025-03-26 · **ShieldAgent / ShieldAgent-Bench** · [ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning](https://arxiv.org/abs/2503.22738)<br>
  将明文安全政策转为按动作组织的概率规则电路，检索并执行相关检查以判断智能体轨迹是否合规。<br>
  智能体、流程与政策合规 · `B` `M` · [ICML 2025](https://proceedings.mlr.press/v267/chen25ae.html)

- 2025-03-17 · **CodeSeq** · [Code-Driven Inductive Synthesis: Enhancing Reasoning Abilities of Large Language Models with Sequences](https://arxiv.org/abs/2503.13109)<br>
  把数列规律归纳转化成代码求解通项的任务，利用单元测试提供逐例监督信号。<br>
  规则归纳与交互发现 · `M`

- 2025-03-14 · **RGF** · [Rule-Guided Feedback: Enhancing Reasoning by Enforcing Rule Adherence in Large Language Models](https://arxiv.org/abs/2503.11336)<br>
  通过规则反馈与主动澄清循环，训练或引导模型逐项改进对任务规则的遵循。<br>
  显式规则与多步执行 · `M`

- 2025-03-10 · **EditLord** · [EditLord: Learning Code Transformation Rules for Code Editing](https://arxiv.org/abs/2504.15284)<br>
  从成对代码样例归纳可复用的变换规则，再将规则实例化用于微调或迭代编辑。<br>
  规则归纳与交互发现 · `M` · [ICML 2025](https://proceedings.mlr.press/v267/li25al.html)

### 2025-02

- 2025-02-27 · **FINEREASON** · [FINEREASON: Evaluating and Improving LLMs' Deliberate Reasoning through Reflective Puzzle Solving](https://arxiv.org/abs/2502.20238)<br>
  把逻辑谜题评估拆成状态检查与状态转移，并利用中间状态训练推理。<br>
  逻辑谜题与约束满足 · `B` `M` · [ACL 2025](https://aclanthology.org/2025.acl-long.333/)

- 2025-02-25 · **TextGames** · [TextGames: Learning to Self-Play Text-Based Puzzle Games via Language Model Reasoning](https://arxiv.org/abs/2502.18431)<br>
  通过多轮文字谜题和自博弈训练，检验模型能否按游戏规则反思并修正决策。<br>
  逻辑谜题与约束满足 · `B` `M`

- 2025-02-24 · **AutoLogi** · [AutoLogi: Automated Generation of Logic Puzzles for Evaluating Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2502.16906)<br>
  将逻辑题转换为可执行验证条件，自动生成与筛选不同难度的谜题。<br>
  逻辑谜题与约束满足 · `B` `M` · [GitHub](https://github.com/8188zq/AutoLogi)

- 2025-02-24 · [Towards Robust Legal Reasoning: Harnessing Logical LLMs in Law](https://arxiv.org/abs/2502.17638)<br>
  在保险理赔案例中比较直接作答、自由编码和引导式合同规则形式化，判断索赔是否属于承保范围。<br>
  法律条款与法定推理 · `M`

- 2025-02-22 · **Robust Rule Induction / SRR** · [Patterns Over Principles: The Fragility of Inductive Reasoning in LLMs under Noisy Observations](https://arxiv.org/abs/2502.16169)<br>
  引入带噪示例，分别测量答案准确率与规则一致性，用多样化采样和执行反馈修订假设。<br>
  规则归纳与交互发现 · `B` `M` `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1006/) · [GitHub](https://github.com/lcy2723/Robust-Rule-Induction)

- 2025-02-20 · **Logic-RL** · [Logic-RL: Unleashing LLM Reasoning with Rule-Based Reinforcement Learning](https://arxiv.org/abs/2502.14768)<br>
  在骑士与无赖逻辑题上用可验证奖励训练，约束输出并检查结论。<br>
  逻辑谜题与约束满足 · `M` · [GitHub](https://github.com/Unakar/Logic-RL)

- 2025-02-17 · **Logic.py** · [Logic.py: Bridging the Gap between LLMs and Constraint Solvers](https://arxiv.org/abs/2502.15776)<br>
  把斑马谜题转换成可执行约束表示，用外部求解器搜索满足全部线索的赋值。<br>
  逻辑谜题与约束满足 · `M`

- 2025-02-10 · **ProverQA / ProverGen** · [Large Language Models Meet Symbolic Provers for Logical Reasoning Evaluation](https://arxiv.org/abs/2502.06563)<br>
  结合语言模型与符号证明器生成多样的一阶逻辑问题及有证明依据的中间推导。<br>
  演绎证明与逐步验证 · `B` `M` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/862819c227b16f9af64dd6ad6cfdf275-Abstract-Conference.html) · [GitHub](https://github.com/opendatalab/ProverGen)

- 2025-02-09 · **ARISE** · [ARISE: Iterative Rule Induction and Synthetic Data Generation for Text Classification](https://arxiv.org/abs/2502.05923)<br>
  从句法片段归纳文本分类规则，让规则筛选与合成数据生成相互迭代。<br>
  规则归纳与交互发现 · `M` · [NAACL Findings 2025](https://aclanthology.org/2025.findings-naacl.359/)

- 2025-02-05 · **SymAgent** · [SymAgent: A Neural-Symbolic Self-Learning Agent Framework for Complex Reasoning over Knowledge Graphs](https://arxiv.org/abs/2502.03283)<br>
  让规划器从知识图谱归纳符号规则以分解问题，执行器再结合图谱和文档补足证据。<br>
  知识图谱与规则挖掘 · `M` · [WWW 2025](https://doi.org/10.1145/3696410.3714768)

### 2025-01

- 2025-01-31 · **Neurosymbolic LLM** · [Improving Rule-based Reasoning in LLMs using Neurosymbolic Representations](https://arxiv.org/abs/2502.01657)<br>
  将隐藏状态编码为神经符号向量，执行规则变换并把解码结果并回模型。<br>
  显式规则与多步执行 · `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1556/) · [Neurosymbolic-LLM](https://github.com/vdhanraj/Neurosymbolic-LLM) · [Symbolic-Math-Dataset](https://github.com/vdhanraj/Symbolic-Math-Dataset)

- 2025-01-28 · **SSV** · [Instantiation-based Formalization of Logical Reasoning Tasks using Language Models and Logical Solvers](https://arxiv.org/abs/2501.16961)<br>
  让模型为抽象逻辑式生成具体实例并交给求解器检验，用实例反查形式化过程的语义错误。<br>
  形式逻辑与语义转换 · `M` · [IJCAI 2025](https://ijcai.org/proceedings/2025/516)

- 2025-01-24 · **VERUS-LM** · [VERUS-LM: a Versatile Framework for Combining LLMs with Symbolic Reasoning](https://arxiv.org/abs/2501.14540)<br>
  把领域知识与具体查询分开编码，让通用提示和符号求解器支持多种推断。<br>
  形式逻辑与语义转换 · `M` · [ICLP 2025](https://doi.org/10.4204/eptcs.439.5)

- 2025-01-20 · **LDPC** · [Few-shot Policy (de)composition in Conversational Question Answering](https://arxiv.org/abs/2501.11335)<br>
  将政策拆为子问题和逻辑图，从对话中确定条件真值，再推断合规状态与待澄清信息。<br>
  智能体、流程与政策合规 · `M`

- 2025-01-20 · **SR-FoT** · [SR-FoT: A Syllogistic-Reasoning Framework of Thought for Large Language Models Tackling Knowledge-based Reasoning Tasks](https://arxiv.org/abs/2501.11599)<br>
  引导模型从问题解释中提出大前提，按三段论组织知识调用和后续演绎。<br>
  三段论与内容偏差 · `M` · [AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/download/33666/35821) · [GitHub](https://github.com/RodeWayne/SR-FoT)

- 2025-01 · **Rule-KBQA** · [Rule-KBQA: Rule-Guided Reasoning for Complex Knowledge Base Question Answering with Large Language Models](https://aclanthology.org/2025.coling-main.562/)<br>
  从样例抽取规则并由微调模型补充规则库，再指导符号智能体构造可执行的知识库查询。<br>
  知识图谱与规则挖掘 · `M` · COLING 2025

## 2024

### 2024-12

- 2024-12-24 · **ICM-Assistant** · [ICM-Assistant: Instruction-tuning Multimodal Large Language Models for Rule-based Explainable Image Content Moderation](https://arxiv.org/abs/2412.18216)<br>
  把人工审核规则拆成可解释的图像判据，合成训练样本学习依规审核。<br>
  智能体、流程与政策合规 · `M` · [AAAI 2025](https://doi.org/10.1609/aaai.v39i8.32908) · [GitHub](https://github.com/zhaoyuzhi/ICM-Assistant)

- 2024-12-22 · **Aristotle** · [Aristotle: Mastering Logical Reasoning with A Logic-Complete Decompose-Search-Resolve Framework](https://arxiv.org/abs/2412.16953)<br>
  在问题分解、搜索路由与求解三个环节都显式使用逻辑表达式和规则。<br>
  演绎证明与逐步验证 · `M` · [ACL 2025](https://aclanthology.org/2025.acl-long.153/) · [GitHub](https://github.com/Aiden0526/Aristotle)

- 2024-12-18 · **Mixture of Concepts** · [Generating Diverse Hypotheses for Inductive Reasoning](https://arxiv.org/abs/2412.13422)<br>
  先生成不同概念再提出规则假设，减少独立采样反复产生语义相同候选的情况。<br>
  规则归纳与交互发现 · `M` · [NAACL 2025](https://aclanthology.org/2025.naacl-long.429/)

- 2024-12-18 · **MetaRuleGPT** · [MetaRuleGPT: Recursive Numerical Reasoning of Language Models Trained with Simple Rules](https://arxiv.org/abs/2412.13536)<br>
  学习简单数值规则及其递归组合，检验规则在新计算中的复用。<br>
  显式规则与多步执行 · `M`

- 2024-12-09 · [Inductive Linguistic Reasoning with Large Language Models](https://arxiv.org/abs/2412.17819)<br>
  根据种子例句生成类比示例，帮助模型从低资源语言谜题中推断语法规律。<br>
  规则归纳与交互发现 · `M` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1171/)

- 2024-12 · [A Novel Multi-Step Prompt Approach for LLM-based Q&As on Banking Supervisory Regulation](https://aclanthology.org/2024.clicit-1.59/)<br>
  逐步补充监管上下文，再由模型分析银行监管条文中的报告义务并生成回答。<br>
  智能体、流程与政策合规 · `M` · CLiC-it 2024

### 2024-11

- 2024-11-26 · [Meaningless is better: hashing bias-inducing words in LLM prompts improves performance in logical reasoning and statistical learning](https://arxiv.org/abs/2411.17304)<br>
  用无意义标识符掩去可能诱发偏差的词，检验外部知识线索对逻辑判断的干扰。<br>
  形式逻辑与语义转换 · `M` `D`

- 2024-11-04 · **RuAG** · [RuAG: Learned-rule-augmented Generation for Large Language Models](https://arxiv.org/abs/2411.03349)<br>
  用语言模型定义谓词，以蒙特卡洛树搜索从离线数据中提炼一阶规则，再转为自然语言加入下游推理提示。<br>
  规则归纳与交互发现 · `M` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5d7e8991f75f3e5af14edf7aebb5be5e-Abstract-Conference.html) · [GitHub](https://github.com/microsoft/RuAG)

- 2024-11 · [Attributed Question Answering for Preconditions in the Dutch Law](https://aclanthology.org/2024.nllp-1.12/)<br>
  围绕荷兰法中某项决定成立所需的先决条件建立问答集，并用检索增强生成追溯相关条文。<br>
  法律条款与法定推理 · `B` `M` · NLLP 2024

- 2024-11 · **LLM-TRes** · [Verifiable, Debuggable, and Repairable Commonsense Logical Reasoning via LLM-based Theory Resolution](https://aclanthology.org/2024.emnlp-main.379/)<br>
  以理论归结将模型提供的常识纳入可验证推理，支持调试与修复导致错误的公理。<br>
  演绎证明与逐步验证 · `M` · EMNLP 2024

### 2024-10

- 2024-10-29 · **LINA** · [Leveraging LLMs for Hypothetical Deduction in Logical Inference: A Neuro-Symbolic Approach](https://arxiv.org/abs/2410.21779)<br>
  由模型抽取命题并执行假设演绎，减少对外部逻辑求解器的依赖。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/wufeiwuwoshihua/nshy)

- 2024-10-22 · [Learning Mathematical Rules with Large Language Models](https://arxiv.org/abs/2410.16973)<br>
  以分配律和方程化简等规则合成微调数据，测试模型能否把所学规则迁移到应用题。<br>
  规则归纳与交互发现 · `M` `D` · [NeurIPS MATH-AI Workshop 2024](https://openreview.net/pdf?id=tIlDF5B6T4)

- 2024-10-15 · **RuleRAG** · [RuleRAG: Rule-Guided Retrieval-Augmented Generation with Language Models for Question Answering](https://arxiv.org/abs/2410.22353)<br>
  以显式规则共同引导检索与生成，并从知识图谱构建规则增强问答数据。<br>
  知识图谱与规则挖掘 · `B` `M` · [GitHub](https://github.com/chenzhongwu20/RuleRAG_ICL_FT)

- 2024-10-12 · **MuseD** · [Boosting Deductive Reasoning with Step Signals In RLHF](https://arxiv.org/abs/2410.09528)<br>
  自动合成难度可控的多步演绎训练和测试样本，并在 RLHF 中引入逐步反馈。<br>
  演绎证明与逐步验证 · `B` `M` · [GitHub](https://github.com/zhangyipin/mused)

- 2024-10-11 · **P-FOLIO** · [P-FOLIO: Evaluating and Improving Logical Reasoning with Abundant Human-Written Reasoning Chains](https://arxiv.org/abs/2410.09207)<br>
  人工撰写一阶逻辑故事的逐步证明，评估单步规则分类和多路径推导，并研究示范与微调的收益。<br>
  演绎证明与逐步验证 · `B` `M` · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.966/) · [Dataset](https://huggingface.co/datasets/yale-nlp/P-FOLIO)

- 2024-10-10 · **Divide and Translate** · [Divide and Translate: Compositional First-Order Logic Translation and Verification for Complex Logical Reasoning](https://arxiv.org/abs/2410.08047)<br>
  按逻辑依赖分解复杂语句并组合一阶逻辑子式，再以两类验证算法筛选译法。<br>
  形式逻辑与语义转换 · `M` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3e592c571de69a43d7a870ea89c7e33a-Abstract-Conference.html)

- 2024-10-10 · **Mars / Induction from Reflection** · [Mars: Situated Inductive Reasoning in an Open-World Environment](https://arxiv.org/abs/2410.08126)<br>
  改变游戏环境中的生存与任务依赖规则，要求模型从交互轨迹反思归纳并据此决策。<br>
  规则归纳与交互发现 · `B` `M` · [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/1fb6d0b52f5e41b11392841a66dbfe7d-Abstract.html) · [GitHub](https://github.com/XiaojuanTang/Mars)

- 2024-10-09 · **WALL-E** · [WALL-E: World Alignment by Rule Learning Improves World Model-based LLM Agents](https://arxiv.org/abs/2410.07484)<br>
  根据世界模型预测和环境反馈的差异，迭代归纳、更新和删减描述环境动态的规则。<br>
  规则归纳与交互发现 · `M` · [NeurIPS 2025](https://papers.nips.cc/paper_files/paper/2025/hash/5e772a13ccba5255331240dcd99aa38b-Abstract-Conference.html) · [GitHub](https://github.com/elated-sawyer/WALL-E)

- 2024-10-07 · **DriveReg** · [Driving with Regulation: Trustworthy and Interpretable Decision-Making for Autonomous Driving with Retrieval-Augmented Reasoning](https://arxiv.org/abs/2410.04759)<br>
  按驾驶情境检索地区交通规定，再由推理智能体判断备选动作是否符合法规与安全要求。<br>
  金融、医疗等行业规则 · `M` · [GitHub](https://github.com/Vickycth/driving-with-regulation)

- 2024-10-03 · **MALR** · [Can Large Language Models Grasp Legal Theories? Enhance Legal Reasoning with Insights from Multi-Agent Collaboration](https://arxiv.org/abs/2410.02507)<br>
  通过易混淆罪名预测检验法律规则辨析，让多个智能体分解任务并从规则中提取判断依据。<br>
  法律条款与法定推理 · `B` `M` · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.445/) · [GitHub](https://github.com/yuanwk99/MALR)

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

- 2024-09-13 · [Safeguarding Decentralized Social Media: LLM Agents for Automating Community Rule Compliance](https://arxiv.org/abs/2409.08963)<br>
  以不同社群的独立规则为依据，测试智能体判断帖子违规和适应社群差异的能力。<br>
  智能体、流程与政策合规 · `M` `D`

- 2024-09-12 · [Learning Rules from KGs Guided by Language Models](https://arxiv.org/abs/2409.07869)<br>
  用预训练语言模型辅助排序从不完整知识图谱学得的规则，考察统计置信度受事实缺失影响时的收益。<br>
  知识图谱与规则挖掘 · `M` `D` · [Computing Conference 2025](https://doi.org/10.1007/978-3-031-92602-0_20) · [GitHub](https://github.com/pzh97/Learning-Rules-from-KGs-Guided-by-Language-Models)

- 2024-09-10 · **RNR** · [RNR: Teaching Large Language Models to Follow Roles and Rules](https://arxiv.org/abs/2409.13733)<br>
  以开发者指定的角色和行为规则构造指令微调数据，检验多轮对话中的角色约束。<br>
  智能体、流程与政策合规 · `M`

### 2024-08

- 2024-08-26 · **SayRea** · [Say Your Reason: Extract Contextual Rules In Situ for Context-aware Service Recommendation](https://arxiv.org/abs/2408.13977)<br>
  在用户交互中提取个性化的情境条件和偏好规则，应用于服务推荐。<br>
  规则归纳与交互发现 · `M`

- 2024-08-24 · **Symbolic Working Memory** · [Symbolic Working Memory Enhances Language Models for Complex Rule Application](https://arxiv.org/abs/2408.13654)<br>
  将规则和已知事实同时存为符号与自然语言形式，逐步匹配可用前提并写回新事实。<br>
  显式规则与多步执行 · `M` · [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.974/) · [GitHub](https://github.com/SiyuanWangw/RuleApplication)

- 2024-08-19 · **RULEARN / IDEA** · [IDEA: Enhancing the Rule Learning Ability of Large Language Model Agent through Induction, Deduction, and Abduction](https://arxiv.org/abs/2408.10455)<br>
  在交互任务中先溯因提出假设，再演绎制定验证计划，并用新观测归纳修订规则。<br>
  规则归纳与交互发现 · `B` `M` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.698/) · [GitHub](https://github.com/KaiyuHe998/RULEARN_IDEA)

- 2024-08-14 · **ONSEP** · [ONSEP: A Novel Online Neural-Symbolic Framework for Event Prediction Based on Large Language Model](https://arxiv.org/abs/2408.07840)<br>
  从实时事件动态挖掘因果规则，并结合长短期历史增强语言模型的时序图谱预测。<br>
  知识图谱与规则挖掘 · `M` · [ACL Findings 2024](https://aclanthology.org/2024.findings-acl.378/) · [GitHub](https://github.com/aqSeabiscuit/ONSEP)

- 2024-08-10 · **Chain of Condition** · [Chain of Condition: Construct, Verify and Solve Conditions for Conditional Question Answering](https://arxiv.org/abs/2408.05442)<br>
  显式构造文档中各条件的逻辑关系，逐一核验已知条件并求解表达式，指出回答还缺哪些信息。<br>
  智能体、流程与政策合规 · `M` · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.968/) · [GitHub](https://github.com/Infinite-set/Chain-of-Condition)

- 2024-08-07 · [Automated Theorem Provers Help Improve Large Language Model Reasoning](https://arxiv.org/abs/2408.03492)<br>
  在 PrOntoQA 的 Steamroller 问题上将语言模型用作翻译器，交由逻辑程序或自动证明器求解。<br>
  演绎证明与逐步验证 · `M`

### 2024-07

- 2024-07-31 · **SolverLearner** · [Inductive or Deductive? Rethinking the Fundamental Reasoning Abilities of LLMs](https://arxiv.org/abs/2408.00114)<br>
  让语言模型从样例推断函数，将执行交给外部求解过程，以隔离归纳和演绎错误。<br>
  规则归纳与交互发现 · `M` `D`

- 2024-07-28 · **Logic Distillation** · [Logic Distillation: Learning from Code Function by Function for Decision-making Tasks](https://arxiv.org/abs/2407.19405)<br>
  把复杂指令拆成可检索函数，蒸馏决策逻辑并按当前状态调用相关函数。<br>
  显式规则与多步执行 · `M`

- 2024-07-14 · **AnomalyRuler** · [Follow the Rules: Reasoning for Video Anomaly Detection with Large Language Models](https://arxiv.org/abs/2407.10299)<br>
  从正常视频片段归纳场景规则，再依据这些规则推断新视频中的异常。<br>
  规则归纳与交互发现 · `M` · [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/10568.pdf) · [GitHub](https://github.com/Yuchen413/AnomalyRuler)

- 2024-07-11 · **RuleBench / IRFT** · [Beyond Instruction Following: Evaluating Inferential Rule Following of Large Language Models](https://arxiv.org/abs/2407.08440)<br>
  区分执行指令和根据条件推出结论，改变规则数量、形式与反事实设置，并用合成任务训练规则遵循。<br>
  显式规则与多步执行 · `B` `M` · [CCL 2025](https://aclanthology.org/2025.ccl-1.79/) · [Gitee](https://gitee.com/forangel2014/llm-rule-following-code)

- 2024-07-04 · **ZPS** · [Solving Zebra Puzzles Using Constraint-Guided Multi-Agent Systems](https://arxiv.org/abs/2407.03956)<br>
  多智能体把斑马谜题的线索交给证明器，再由自动评分器核对网格。<br>
  逻辑谜题与约束满足 · `M`

### 2024-06

- 2024-06-30 · **KnowReason / Chain-of-Knowledge** · [Chain-of-Knowledge: Integrating Knowledge Reasoning into Large Language Models by Learning from Knowledge Graphs](https://arxiv.org/abs/2407.00653)<br>
  从图谱挖掘规则构造 KnowReason，再以试错训练缓解模型过拟合已有规则的问题。<br>
  知识图谱与规则挖掘 · `B` `M`
