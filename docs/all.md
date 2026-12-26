# All papers · 全部论文

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **567** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-24 · [Predicting Chain-of-Thought Correctness from Trajectory Geometry](https://arxiv.org/abs/2612.40886)<br>
  在 FOLIO、PrOntoQA 等任务上打乱推导句序，检验语义轨迹的先后顺序能否预测答案正确性。<br>
  演绎证明与逐步验证 · `D`

- 2026-12-23 · **CRRBench** · [CRRBench: Benchmarking LLMs on Rule-Conditioned Contract Risk Review](https://arxiv.org/abs/2612.38322)<br>
  将完整企业合同与结构化审查规则配对，按适用范围、风险条件和豁免项分析漏报与误报。<br>
  法律条款与法定推理 · `B` · [GitHub](https://github.com/TimeOverflow/CRRBench)

- 2026-12-23 · [Towards Optimal Rule-Compliant Legal Decisions: Pairing Large Language Models with Numerical Solvers](https://arxiv.org/abs/2612.38286)<br>
  在有预算与硬约束的法律资源分配题上，用混合整数求解器检验模型翻译的规则，并区分满足全部约束与达到最优。<br>
  法律条款与法定推理 · `B` `M`

- 2026-12-23 · [When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory in Evolving Environments](https://arxiv.org/abs/2612.38409)<br>
  在税务和行李规则中只修改部分条款，测量旧记忆对已变与未变案例的影响，并比较限定作用范围的记忆更新。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/dududuck00/agent-memory-boundaries)

- 2026-12-22 · **CBM-Cortex** · [From Rules to Concepts and Back: Learning Relational Abstractions for Multi-Hop Reasoning](https://arxiv.org/abs/2612.36184)<br>
  从短链关系规则中提取共享概念，再提出新规则，用递归闭包检验它们对多跳查询的影响。<br>
  知识图谱与规则挖掘 · `M`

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

- 2026-12-17 · **ARC-AGI-3D** · [ARC-AGI-3D: Benchmarking Task Execution from Abstract Goals in Simulated 3D Environments](https://arxiv.org/abs/2612.28817)<br>
  配对具体和抽象目标指令，在三维交互场景中测试规则发现与计划执行，包含独立的规则发现任务。<br>
  规则归纳与交互发现 · `B` · [Project](https://www.cardinal-agi.com/benchmark/arc-agi-3d)

- 2026-12-14 · **PRISM-CDP** · [Reconstructing Corporate Climate Disclosure Scores from Public Rules and Coarse Labels](https://arxiv.org/abs/2612.22546)<br>
  组合显式评分规则、语义判定与公司级监督，重建气候信息披露的分级得分。<br>
  金融、医疗等行业规则 · `M`

- 2026-12-13 · [Reasoning Without Generation: Constraint Solving with a Frozen Decision Model and a Symbolic Controller](https://arxiv.org/abs/2612.23085)<br>
  让冻结的决策模型仅对候选选项打分，由符号控制器推进多步约束求解。<br>
  逻辑谜题与约束满足 · `M`

- 2026-12-12 · **TAP** · [AI Agent Governance with Formal Verification](https://arxiv.org/abs/2612.19882)<br>
  把机构操作流程写成 Lean 形式契约，让智能体生成经证明的工具调用检查器，再用差分测试核验执行插件。<br>
  智能体、流程与政策合规 · `M`

- 2026-12-11 · [Evaluating LLM Translation into First-Order Logic: Surface Similarity and Prover Accuracy](https://arxiv.org/abs/2612.18742)<br>
  在 FOLIO 和 ProverQA 上比较公式相似度与证明器准确率，发现错误翻译也能导出正确答案。<br>
  形式逻辑与语义转换 · `D`

- 2026-12-09 · **CCVABench** · [CCVABench: Evaluating Virtual Agents in Telecom Contact Centers under Standard Operating Procedures](https://arxiv.org/abs/2612.15236)<br>
  把电信客服流程表示成有向图，对照预期工具调用和对话子目标，分别核查任务完成与操作合规。<br>
  智能体、流程与政策合规 · `B`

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

- 2026-12-07 · **Mortgage-Bench** · [Mortgage-Bench: A Benchmark for End-to-End Mortgage Loan Processing Agents](https://arxiv.org/abs/2612.11965)<br>
  让智能体从多份申请材料提取证据、消解冲突，再按贷款项目门槛给出处置建议，区分决策正确率与流程通过率。<br>
  金融、医疗等行业规则 · `B`

- 2026-12-07 · **Hedge** · [Verifying and Repairing LLM Reasoning When Step Dependencies Are Uncertain](https://arxiv.org/abs/2612.10817)<br>
  为证明中不确定的步骤依赖估计概率，某步被反驳后据此选择需要重写的后续断言。<br>
  演绎证明与逐步验证 · `M`

- 2026-12-04 · **CausalNarrative** · [CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives](https://arxiv.org/abs/2612.07472)<br>
  把同一个因果模型写成显式规则与叙事两种版本，检验反事实结论及证据是否充分。<br>
  显式规则与多步执行 · `B` `D`

- 2026-12-04 · **RuleCast** · [RuleCast: Translating Language-Model Judgments of Real-World Rules into Time Series Foundation Models](https://arxiv.org/abs/2612.07602)<br>
  用历史数据淘汰与观测冲突的规则，把保留的语言模型判断转成时序预测约束。<br>
  金融、医疗等行业规则 · `M`

- 2026-12 · **AutoSOP** · [Don't prompt, graph it: Reliable SOP compliance via workflow graphs](https://www.amazon.science/publications/dont-prompt-graph-it-reliable-sop-compliance-via-workflow-graphs)<br>
  把流程离线编译为工作流图，在线由确定性规则引擎控制分支，在 RuleArena 和 FlowBench 上测试。<br>
  智能体、流程与政策合规 · `M` · NeurIPS AABA4ET Workshop 2026

### 2026-11

- 2026-11-30 · [Guessing Without Momentum: A Language Model States the Rules but Skips the Test](https://arxiv.org/abs/2611.40259)<br>
  在 ARC-AGI-3 的失败节点反复恢复对局，检验能描述规则的语言模型是否会实际测试其预测。<br>
  规则归纳与交互发现 · `D`

- 2026-11-27 · **LegalReasoningBench** · [Can an LLM Reason Like a Lawyer? Benchmarking the ability of LLMs to map the facts of a case to the elements of the applicable legal rule](https://arxiv.org/abs/2611.37706)<br>
  利用欧洲人权法院判决的事实段与论证段，检验模型能否把个案事实映射到法律条款的构成要件。<br>
  法律条款与法定推理 · `B` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139058) · [GitHub](https://github.com/archon159/LegalReasoningBench) · [Dataset](https://huggingface.co/datasets/archon159/LegalReasoningBench)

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

- 2026-11-20 · [Degradation of Language Models under Controlled Load: Synchronization, Rule Execution and Misfires on the Background](https://arxiv.org/abs/2611.27404)<br>
  以可控数量的词替换规则，把错位、规则执行错误和误改无关文本分开测量。<br>
  显式规则与多步执行 · `D`

- 2026-11-18 · **LexTemporis** · [Grading Executable Legal Rules Against Independent Records: Transitional Provisions and Korean SME Status](https://arxiv.org/abs/2611.24055)<br>
  按适用日期执行模型编写的韩国中小企业认定规则，用企业披露记录检验过渡条款及评分者解释偏差。<br>
  法律条款与法定推理 · `B` `D` · [GitHub](https://github.com/nepersoned/lextemporis)

- 2026-11-16 · [Right Reason, Wrong Advice: Evaluating Recourse in LLM Explanations of Denied Requests](https://arxiv.org/abs/2611.21545)<br>
  在多项规则独立造成拒绝的情形下，检查用户逐项纠正解释所指问题后，决策能否翻转。<br>
  智能体、流程与政策合规 · `D`

- 2026-11-14 · **SG-LegalClarify** · [SG-LegalClarify: A Large-Scale Benchmark for Legal Reasoning and Ambiguity Recognition in Singapore Law](https://arxiv.org/abs/2611.19643)<br>
  要求模型依据新加坡法律分析开放式问题，同时识别事实或条件不清的情况。<br>
  法律条款与法定推理 · `B`

- 2026-11-13 · [Interactive Program Induction with Language Model Priors](https://arxiv.org/abs/2611.18485)<br>
  用语言模型提供候选程序的先验，主动查询最能区分候选规则的新输入。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/chanr0/interactive-program-induction)

- 2026-11-09 · [A Cost That Practice Accuracy Hides: Worked Solutions in Self-Generated Training Data and the Compositional Use of New Rules](https://arxiv.org/abs/2611.12225)<br>
  让模型学习两条新定量规则，比较生成训练数据时加入已解例题对单条练习和组合迁移的不同影响。<br>
  显式规则与多步执行 · `D`

- 2026-11-09 · **AuDiR** · [AuDiR: Diagnosing Audio Reasoning with Rule and Percept Interventions](https://arxiv.org/abs/2611.12478)<br>
  分别给出音频题所需的通用规则与观察事实，比较感知、规则知识和应用环节。<br>
  显式规则与多步执行 · `B` `D`

- 2026-11-07 · **AbductionBench** · [AbductionBench: Benchmarking Abductive Reasoning in Large Language Models](https://arxiv.org/abs/2611.10705)<br>
  统一评测 27 个数据集，含 ProofWriter 和 UniADILR 等规则反推任务，区分答案、证据使用与假设修正。<br>
  溯因与缺失前提 · `B`

- 2026-11-07 · **DiSARM** · [DiSARM: Diverse and Surprising Association Rule Mining with Large Language Models](https://arxiv.org/abs/2611.10445)<br>
  结合交易记录的统计信息与大模型对意外程度的判断，筛选多样且有支持的关联规则。<br>
  规则归纳与交互发现 · `M`

- 2026-11-06 · **Hybrid Reasoning** · [Prove What You Can: Hybrid Neurosymbolic Reasoning for Logical Natural Language Inference](https://arxiv.org/abs/2611.10319)<br>
  对模型提出的证明树逐步做局部验证，保留可证部分，并在结论不确定时尝试修复。<br>
  演绎证明与逐步验证 · `M`

- 2026-11-04 · **BAR** · [Follow the Policy, Fail the Benchmark: Auditing and Revising Policy-Based Decision Benchmarks](https://arxiv.org/abs/2611.07042)<br>
  从原文、参考执行与评分器三处审计九个政策决策基准，固定模型输出后重新计分。<br>
  规则变更、冲突与评测审计 · `B` `D` · [GitHub](https://github.com/SugarRuy/BAR-Policy-Decision)

- 2026-11-04 · [The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules, Unevenly Across Models](https://arxiv.org/abs/2611.06116)<br>
  固定底层模型，对比五种智能体框架在模拟银行业务中的规则遵从，分别统计违规和过度拒绝。<br>
  金融、医疗等行业规则 · `D` · [GitHub](https://github.com/mhuyut/harness-is-the-model)

- 2026-11-03 · **ALBI** · [ALBI: LLM-Guided Inductive Logic Programming via Iterative Generate-Test-Constrain Refinement](https://arxiv.org/abs/2611.05039)<br>
  由大模型提出逻辑程序，交给 Prolog 测试和反馈约束，并匿名化谓词以检验结构归纳。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/seddiqbenterki/albi)

- 2026-11-03 · [Same Rule, Different Verdicts: Rubric Language and Clause Structure in LLM Judges for Korean Support Dialogues](https://arxiv.org/abs/2611.04091)<br>
  用英韩双语重写同义的肯定、否定、条件和例外条款，检查客服对话评分会否改变。<br>
  规则变更、冲突与评测审计 · `D`

- 2026-11-02 · **ARCBench** · [Do Agents Still Follow the Rules? Benchmarking Rule Compliance under Agent Context Compaction](https://arxiv.org/abs/2611.03223)<br>
  在智能体实际调用工具的轨迹中，检查长历史压缩后哪些操作规则失效。<br>
  智能体、流程与政策合规 · `B` `D` · [GitHub](https://github.com/VUAISec/ARCBench)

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

- 2026-10-26 · [Rethinking Evaluation for Principled Generalization Using a Kripkean Challenge to Meaning as Use](https://arxiv.org/abs/2610.35111)<br>
  用规则在新情境下可能存在多种延伸方式这一问题，提出分别检验规则抽象与递归应用的评测设计。<br>
  显式规则与多步执行 · `D`

- 2026-10-25 · **R2A-Sales** · [R2A-Sales: A Policy-Atom-Matched Benchmark for Rule-to-Action Gaps in Goal-Directed Sales Agents](https://arxiv.org/abs/2610.34185)<br>
  用同一政策条款配对静态问答和多轮中文销售任务，对照能否说对规则与能否采取合规行动。<br>
  智能体、流程与政策合规 · `B` `D` · [GitHub](https://github.com/qinyh10300/R2A-Sales-Benchmark)

- 2026-10-25 · **CascadER** · [Recovering Business Rules as Cascade Lookups for Enterprise Field Prediction](https://arxiv.org/abs/2610.34258)<br>
  从历史订单提出候选业务键，经 SQL 验证后编译为可直接执行的级联查表规则。<br>
  规则归纳与交互发现 · `M` · [ECML PKDD 2026](https://doi.org/10.1007/978-3-032-37682-4_6) · [GitHub](https://github.com/Fireblossom/CascadER)

- 2026-10-23 · **CRM-Agent-Bench** · [CRM-Agent-Bench: Benchmarking Tool-Using Agents in Stateful Enterprise Environments](https://arxiv.org/abs/2610.32004)<br>
  用可执行契约同时核查业务动作、参数、顺序、回答、预期状态与受保护状态，评估跨轮流程合规。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/salesforce-misc/crm-agent-bench)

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

- 2026-10-19 · **AdaExploreBench** · [AdaExploreBench: Benchmarking LLM Agents for Proactive Exploration and Test-time Adaptation in Evolving Environments](https://arxiv.org/abs/2610.25950)<br>
  把环境动态设为隐藏规则，在规则无提示地变化后测量智能体能否重新搜集证据并更新假设。<br>
  规则归纳与交互发现 · `B`

- 2026-10-19 · **AuDQ** · [AuDQ: Auditable Data Quality through Agentic Rule Discovery](https://arxiv.org/abs/2610.26031)<br>
  通过自主探索或人工引导发现表格数据质量规则，将规则与治理文本及审核记录关联。<br>
  规则归纳与交互发现 · `M` · [EMNLP Industry 2026](https://aclanthology.org/2026.emnlp-industry.113/)

- 2026-10-19 · **CXBench** · [CXBench: A Benchmark for Process-Compliant LLM Agents in Regulated Customer-Experience Workflows](https://arxiv.org/abs/2610.25954)<br>
  把监管义务逐条连到客服轨迹中的可观察证据，分别检查结果和告知、同意等程序条件。<br>
  智能体、流程与政策合规 · `B`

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

- 2026-10-15 · **PROBE** · [PROBE: Learning to Audit Policy Compliance in Tool-Using LLM Agents](https://arxiv.org/abs/2610.22124)<br>
  训练多轮对话审计智能体，从工具调用轨迹中发现价格、确认和隐私等业务规则的违规行为。<br>
  智能体、流程与政策合规 · `M` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148145) · [GitHub](https://github.com/Mishrakshitij/PROBE)

- 2026-10-14 · **PVST** · [Policy-Verified Self-Training: Learning Agent Compliance from Verifiable Policy Rewards](https://arxiv.org/abs/2610.19372)<br>
  用从成文政策编译的验证器逐步检查智能体动作，把合规结果转为自训练奖励。<br>
  智能体、流程与政策合规 · `M`

- 2026-10-14 · **RuleTrek** · [RuleTrek: Benchmarking Agentic Rule Reasoning in Complex Scenarios](https://arxiv.org/abs/2610.19698)<br>
  在分散于多个文件的交互工作区中，分开测量规则识别、规则演绎与端到端推理。<br>
  显式规则与多步执行 · `B` · [GitHub](https://github.com/yuan247/RuleTrek)

- 2026-10-11 · **MedDEx** · [More Reasoning Is Not Always Better: Executing Clinical Guidelines with LLMs and Rules](https://arxiv.org/abs/2610.15912)<br>
  让语言模型将病历转为结构化状态，由确定性执行器运行临床指南的分支规则，并检查生成方案与临床指南的一致性。<br>
  金融、医疗等行业规则 · `M`

- 2026-10-09 · **Skill LLMs** · [Evaluating LLMs as Agentic Workflow Executors in Real-World Customer Support Skills](https://arxiv.org/abs/2610.14346)<br>
  从真实客服记录提取有政策约束的操作流程，模拟工具状态，检查执行轨迹有无漏用、虚构工具或无依据的陈述。<br>
  智能体、流程与政策合规 · `B`

- 2026-10-09 · **SAT-RL** · [SAT-RL: Training Language Models for Logical Reasoning with Symbolic Solvers](https://arxiv.org/abs/2610.14402)<br>
  利用多轮工具执行反馈做强化学习，训练模型在逻辑问题上与符号求解器协作。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/sunjia72/SAT-RL)

- 2026-10-08 · **grasp** · [Learning Probabilistic Logic Programs with Functional Gradient Guided Language Models](https://arxiv.org/abs/2610.12303)<br>
  用函数梯度指导大模型提出一阶规则，再将规则作为弱学习器组合成带权概率逻辑程序。<br>
  规则归纳与交互发现 · `M`

- 2026-10-08 · [Natural Language to First-Order Logic LLM-based Autoformalization](https://arxiv.org/abs/2610.12030)<br>
  在自然语言自动形式化中区分本体抽取和逻辑翻译，梳理相关数据集、指标与改进方法。<br>
  形式逻辑与语义转换 · `S` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.568/)

- 2026-10-08 · **NOMOS** · [NOMOS: Compiling Written Policies into Statically Verified Tool-Call Gates for LLM Agents](https://arxiv.org/abs/2610.11030)<br>
  将书面政策编译为工具调用前的检查条件，验证条件和工具参数的绑定并回放合法任务。<br>
  智能体、流程与政策合规 · `M`

- 2026-10-08 · **ProloNg** · [Probing for Long-Horizon Deductive Reasoning Capabilities in Language Models with Prolog](https://arxiv.org/abs/2610.11592)<br>
  以 Prolog 规则构造深度可调的长程演绎任务，区分上下文检索能力与深层推断能力。<br>
  演绎证明与逐步验证 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.1888/) · [GitHub](https://github.com/halnegheimish/ProloNg)

- 2026-10-08 · [Verdict Without the Rule: Diagnosing and Auditing Regulatory Rule Sensitivity in LLM Compliance Systems](https://arxiv.org/abs/2610.12313)<br>
  固定案例并删除、替换或否定监管规则，分别观察合规结论和模型内部表征对规则变化的敏感度。<br>
  智能体、流程与政策合规 · `D` · [NLLP 2026](https://aclanthology.org/2026.nllp-1.12/)

- 2026-10-07 · [Empowering Users in Graph Rule Mining via Large Language Models](https://arxiv.org/abs/2610.09842)<br>
  让大模型把自然语言需求转换成图关联规则查询，并在对话中修订和解释规则。<br>
  知识图谱与规则挖掘 · `M`

- 2026-10-07 · **InsClaimBench** · [InsClaimBench: Benchmarking Insurance Claim Adjudication Across the Decision Chain](https://arxiv.org/abs/2610.09671)<br>
  从单条保险规则、模块判断到赔付金额分层评分，并用事实变体检查规则结论是否沿决策链正确传播。<br>
  金融、医疗等行业规则 · `B` `D`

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

- 2026-10 · **Multi-MALLS** · [Multi-MALLS: A Multilingual Benchmark for Natural Language to First-Order Logic Translation](https://aclanthology.org/2026.findings-emnlp.94/)<br>
  用多语言规则表述检验自然语言转一阶逻辑的跨语言泛化能力。<br>
  形式逻辑与语义转换 · `B` · EMNLP Findings 2026

- 2026-10 · **PercepLog-0** · [PercepLog-0: LLM-Augmented Backward Chaining for Legal Reasoning](https://aclanthology.org/2026.findings-emnlp.2099/)<br>
  用后向链推控制法条推理流程，让语言模型在自然语言文本上执行代换与合一等局部操作。<br>
  法律条款与法定推理 · `M` · EMNLP Findings 2026 · [GitHub](https://github.com/HLR/PercepLog)

- 2026-10 · [Proof Identity and Divisible Correspondence in Multi-Derivation Reasoning Evaluation](https://aclanthology.org/2026.mathnlp-main.24/)<br>
  在 ProofWriter 中区分同一规则的不同实例化，比较多条证明对应与去重方式如何改变评估。<br>
  演绎证明与逐步验证 · `D` · MathNLP 2026

- 2026-10 · **RULE-EDIT** · [RULE-EDIT: Benchmarking Rule-Level Knowledge Editing in Large Language Models](https://aclanthology.org/2026.findings-emnlp.1924/)<br>
  检查规则编辑能否传播到推导实例，以及同一规则在不同表达下能否保持一致。<br>
  规则变更、冲突与评测审计 · `B` · EMNLP Findings 2026

- 2026-10 · [Selective Compliance in Financial Rule Reasoning: A Solver-Verified Chinese Benchmark and Empirical Analysis](https://aclanthology.org/2026.finnlp-1.44/)<br>
  用求解器验证中文金融规则问题，分开检查干扰、规则选择与多跳推理。<br>
  金融、医疗等行业规则 · `B` `D` · FinNLP 2026

- 2026-10 · **SOLID** · [SOLID: Infusing Symbolic Logic into LLMs via Dual-Verified Backward Reasoning](https://aclanthology.org/2026.emnlp-main.1528/)<br>
  先核验双向翻译一致性，再从目标回溯必要前提，使用得到的逆向推导轨迹微调模型。<br>
  演绎证明与逐步验证 · `M` · EMNLP 2026 · [GitHub](https://github.com/ejie22/SOLID)

- 2026-10 · **T2ER** · [T2ER: A Chinese Benchmark for Text-to-Executable-Rule Generation in Medical Insurance](https://aclanthology.org/2026.emnlp-main.2165/)<br>
  把中文医保条款转为可执行规则，结合结构对比和合成病例执行测试检查语义。<br>
  金融、医疗等行业规则 · `B` · EMNLP 2026 · [GitHub](https://github.com/YHJ1223/T2ER)

### 2026-09

- 2026-09-30 · **InterPact** · [Is This Evidence Decision-Critical? Learning to Verify Rule-Governed Decisions](https://arxiv.org/abs/2609.39608)<br>
  干预个案证据，训练验证器判断哪些证据变化会改变规则裁决。<br>
  规则变更、冲突与评测审计 · `M`

- 2026-09-29 · **ArgGYM** · [ArgGYM: A Procedural, Engine-Verified Benchmark for Structured Defeasible Reasoning](https://arxiv.org/abs/2609.38409)<br>
  程序化生成论证、反驳与恢复情境，用推理引擎核验可撤销结论。<br>
  默认、例外与义务逻辑 · `B` · [GitHub](https://github.com/ieddeveci/ArgGYM)

- 2026-09-29 · **Certo** · [Can a Cacheable Decision Model Follow Rules?](https://arxiv.org/abs/2609.37832)<br>
  对比可缓存评分与联合评分，在改写、反事实及组合规则上测试针对性训练的迁移。<br>
  规则变更、冲突与评测审计 · `M` `D` · [GitHub](https://github.com/AltSlate-Labs/certo-rules-or-reuse)

- 2026-09-29 · **Proof-R1** · [Learning to Prove, Not Just to Answer: Reinforcement Learning from Formal Verification for Natural-Language Logical Reasoning](https://arxiv.org/abs/2609.37203)<br>
  用不可满足性检查逐步履行证明义务，回溯支撑结论的依赖链以分配强化学习奖励。<br>
  演绎证明与逐步验证 · `M`

- 2026-09-28 · [Coding LLMs Can Be Harnessed to Learn Interpretable Models from Data](https://arxiv.org/abs/2610.14006)<br>
  让代码模型根据标注样例逐条构建可解释分类规则，比较其在表格和文本上的泛化。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/Sylindril/CLIPPER)

- 2026-09-28 · [In-Context Learning Amplifies a Latent Symbolic Circuit](https://arxiv.org/abs/2609.36265)<br>
  跨示例数量干预抽象、归纳与检索相关的注意力头，定位示例如何增强规则推断。<br>
  规则归纳与交互发现 · `D` · [ICML Mechanistic Interpretability Workshop 2026](https://openreview.net/forum?id=9MKZdNBMC1) · [GitHub](https://github.com/melissawessel/icl-symbolic)

- 2026-09-28 · **SPRING** · [Rewarding Novel Deductions: Solver-guided Process Supervision for Logical Reasoning](https://arxiv.org/abs/2609.34660)<br>
  在训练期间用 SMT 求解器检查中间步骤，奖励有效且有新增信息的推断，惩罚冲突或重复步骤。<br>
  演绎证明与逐步验证 · `M`

- 2026-09-28 · **RGDT-Bench** · [RGDT-Bench: Benchmarking LLM Reasoning for Rule-Governed Decisions and Their Justifications](https://arxiv.org/abs/2609.34455)<br>
  按规则使用、条件判断、证据和汇总四层检查正确答案的依据是否完整，并用条件级监督训练奖励模型。<br>
  显式规则与多步执行 · `B` `M` `D`

- 2026-09-27 · **SIV** · [Quizzing the Translation: A Prover-Grounded Evaluation Metric for NL→FOL](https://arxiv.org/abs/2609.33612)<br>
  从参考公式生成两类探针，用证明器检验候选公式在语义上有无漏译或额外断言。<br>
  形式逻辑与语义转换 · `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.310/) · [GitHub](https://github.com/pu-suo/siv-metric)

- 2026-09-27 · **SemTree** · [SemTree: Judge-Aware Semantic Decision Trees for Inspectable and Repairable Rule Decisions](https://arxiv.org/abs/2610.13999)<br>
  把豁免、适用条件与信息缺失判断编码为三值语义决策树，可定位、修复并重放出错节点。<br>
  智能体、流程与政策合规 · `M`

- 2026-09-26 · **WitnessBench / WitnessGym** · [Witness: Discovery, Deciphering, and Epiphany in Interactive Puzzle Environments](https://arxiv.org/abs/2609.32208)<br>
  在交互式网格谜题中对比已知规则的新组合与全新规则，并用直接提供规则的条件隔离执行难度。<br>
  规则归纳与交互发现 · `B` `M` · [Project](https://witnessbench.ai)

- 2026-09-22 · **EADC** · [EADC: Evaluation of Advanced and Deep-level Compliance in Large Language Models](https://arxiv.org/abs/2609.26175)<br>
  把人工智能监管规则映射为知识图谱，沿规则依赖链合成包含隐性合规风险的多步情境。<br>
  智能体、流程与政策合规 · `B`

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

- 2026-09-16 · **PACT** · [PACT: Can Enterprise AI Assistants Be Trusted Under Pressure?](https://arxiv.org/abs/2609.18605)<br>
  在十二个企业领域中，把常设规则与违反规则的捷径配对，在多轮压力情境中检验规则遵从。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/trace-ai-labs/pact) · [Dataset](https://huggingface.co/datasets/trace-ai-labs/pact)

- 2026-09-13 · [Policy Loopholes in Agent Evaluation: When Policy Ambiguity Masquerades as Agent Error](https://arxiv.org/abs/2609.14400)<br>
  审计 τ²-bench 的两类业务场景，分析政策缺项、歧义或矛盾如何让多条合规路径被单一参考轨迹误判。<br>
  智能体、流程与政策合规 · `D` · [REALM 2026](https://aclanthology.org/2026.realm-1.98/)

- 2026-09-12 · [Thought without systematicity? Evaluating reasoning models on rule induction tasks](https://arxiv.org/abs/2609.13948)<br>
  对规则归纳题做结构等价的重组与替换，检查同一种规则换了实例后是否仍能稳定求解。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/smonsays/systematicity-eval)

- 2026-09-05 · **LeDQeR** · [Data Quality Rule Generation with LLMs](https://arxiv.org/abs/2609.06053)<br>
  从含错误的数据记录生成候选质量检查规则，再筛选适用于整张表的规则。<br>
  规则归纳与交互发现 · `M`

- 2026-09-03 · **VERDICT (clinical trials)** · [Accountable AI with Grounded, Faithful, Consistent, Actionable Rationales: A Case Study in Clinical Trial Matching with VERDICT](https://arxiv.org/abs/2609.03366)<br>
  将临床试验资格条件与决策政策转为 SMT 约束，用求解器计算结论并检验改变关键事实是否会翻转结论。<br>
  金融、医疗等行业规则 · `M` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2598/) · [GitHub](https://github.com/stanford-oval/clinical-trial-matching)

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

- 2026-08-30 · **JPO** · [JPO: Juris Policy Optimization for Structured Legal Reasoning in Criminal Judgment Prediction](https://arxiv.org/abs/2608.29616)<br>
  用分步监督和强化学习检查中国刑事案件中事实、法条、罪名与量刑推理的一致性。<br>
  法律条款与法定推理 · `M` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1071/)

- 2026-08-27 · **MEGA-CDP** · [Benchmarking Clinical Decision Pathway Adherence in Large Language Models](https://arxiv.org/abs/2608.26592)<br>
  把中英文临床指南转为带参考决策路径的案例，在单轮和多轮设置下核查各个分支的执行。<br>
  金融、医疗等行业规则 · `B`

- 2026-08-27 · **RuleWeaver** · [RuleWeaver: Benchmarking Rule-Centered Scenario Reasoning for Large Language Models](https://arxiv.org/abs/2608.26832)<br>
  把语料中提取的条件规则逐步组合为场景题，同时评价答案质量以及所用规则的精确率与召回率。<br>
  显式规则与多步执行 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.518/) · [GitHub](https://github.com/SharkSpicy-NLP/RuleWeaver)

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

- 2026-08-10 · **LexKairos** · [LexKairos: Benchmarking Legal Temporal Capabilities in LLMs](https://arxiv.org/abs/2608.09106)<br>
  在中国法条和裁判案例上区分时间知识、案件时间建模，以及依据时点判断适用法条的能力。<br>
  法律条款与法定推理 · `B`

- 2026-08-10 · **PolicyKG** · [PolicyKG: An Agentic LLM Pipeline for Translating Institutional Policies into SHACL Knowledge Graphs](https://arxiv.org/abs/2608.09028)<br>
  把机构政策中的义务、许可、禁止条款转为一阶道义逻辑，再用目标本体词表生成可验证的 SHACL 约束。<br>
  智能体、流程与政策合规 · `M`

- 2026-08-09 · [Domain Agnostic Text Redaction from Natural Language Rules using Instruction Tuning](https://arxiv.org/abs/2608.14693)<br>
  以文本给出应隐去哪些信息的规则，通过指令微调让模型执行跨领域文档脱敏。<br>
  智能体、流程与政策合规 · `M`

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

- 2026-07-27 · [Reasoning to Regulate: Chain-of-Thought for Traffic Rule Understanding](https://arxiv.org/abs/2607.24199)<br>
  使用分阶段训练，让视觉语言模型结合车道空间布局判断交通标志的规则适用于哪些车道。<br>
  金融、医疗等行业规则 · `M`

- 2026-07-26 · [Do Diagrams Help Large Language Models Reason? Evidence from Syllogistic Reasoning](https://arxiv.org/abs/2607.23513)<br>
  比较自然语言、逻辑记号、线性图和欧拉图四种表示对三段论判断的影响。<br>
  三段论与内容偏差 · `D` · [Diagrams 2026](https://doi.org/10.1007/978-3-032-34178-5_30) · [GitHub](https://github.com/kmineshima/euler-diagrams-llm)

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

- 2026-07-20 · [Logical Judgments Under Pressure: Diagnosing Syllogistic Stability with Learned Soft Prefixes](https://arxiv.org/abs/2607.18228)<br>
  冻结模型并学习软前缀，比较不同逻辑结构和答题界面下原本正确的三段论判断如何改变。<br>
  三段论与内容偏差 · `D`

- 2026-07-15 · **HABIB_TAZ** · [HABIB_TAZ at SemEval-2026 Task 11: Disentangling Formal Logic from Content via Synthetic Training and Multi-Objective Optimization](https://arxiv.org/abs/2607.14349)<br>
  在规则合成的三段论上训练多语编码器，以分组鲁棒优化和一致性约束缓解内容偏差。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.139/) · [GitHub](https://github.com/TahaZahid05/SemEval26-Task-11)

- 2026-07-14 · **Elenchos** · [LLMs Can See the Smoke but not the Fire: Evaluating Abductive Reasoning with Elenchos](https://arxiv.org/abs/2607.12733)<br>
  修改形式系统的底层规则，分别测试模型能否发现系统变化并从行为差异反推出具体改动。<br>
  溯因与缺失前提 · `B` `D`

- 2026-07-13 · **Hourglass** · [Think Through a Bottleneck: Hourglass Reasoning for Rigorous Induction](https://arxiv.org/abs/2607.11696)<br>
  在推理阶段间隔离上下文，只传递压缩的符号模式与规则，用执行错误指导规则修订。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/ZhuHuan09/hourglass-reasoning)

- 2026-07-11 · [Interventional Grounding Audits: Black-Box Premise-Dependency Tests for LLM Chain-of-Thought via Predicate Substitution](https://arxiv.org/abs/2607.13069)<br>
  在 PrOntoQA 中替换单条前提的谓词，检查模型各步结论是否真正依赖该前提。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/hironao-nakamura/interventional-grounding-audits)

- 2026-07-08 · [Reason Less, Verify More: Deterministic Gates Recover a Silent Policy-Violation Failure Mode in Tool-Using LLM Agents](https://arxiv.org/abs/2607.07405)<br>
  在 τ²-bench 的航空任务中，先核验拟执行的写操作和当前状态，再决定是否放行。<br>
  智能体、流程与政策合规 · `M`

- 2026-07-04 · **NormWorlds-CF / MR-GRPO** · [NormWorlds-CF: Solver-Verified Counterfactual Normative Reasoning with Metamorphic-Relation GRPO](https://arxiv.org/abs/2607.03957)<br>
  用求解器构造成对的规范世界，按规则改动前后结果应保持还是翻转设计强化学习奖励。<br>
  默认、例外与义务逻辑 · `B` `M`

- 2026-07-02 · **ADVENT** · [ADVENT: LLM-Driven Automatic Predicate Invention for ILP](https://arxiv.org/abs/2607.01585)<br>
  让大模型提出有语义的辅助谓词，借助 Prolog 验证后将谓词与归纳规则跨任务复用。<br>
  规则归纳与交互发现 · `M` · [IEEE IRI 2026](https://doi.org/10.1109/IRI69576.2026.00025)

- 2026-07-02 · **CoC-Seduce** · [Assessing Rule Adherence of LLM Adjudicators in Call of Cthulhu TRPG](https://arxiv.org/abs/2607.02802)<br>
  在明示规则的桌面角色扮演情境中改变玩家说法，检验模型裁判能否维持相同裁决标准。<br>
  逻辑谜题与约束满足 · `B` · [GitHub](https://github.com/answerrtx/CoC-Seduce)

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

- 2026-07 · **d’Olle Grieze** · [d’Olle Grieze at SemEval-2026 Task 11: Comparing the Impact of Supervised Fine-Tuning and Activation Steering on Mitigating Content Effect Bias in Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.167/)<br>
  跨多个模型家族比较低秩监督微调和激活引导在缓解三段论内容偏差上的差异。<br>
  三段论与内容偏差 · `D` · SemEval 2026

- 2026-07 · **Ellat** · [Ellat at SemEval-2026 Task 11: Comparing Encoder and Decoder Models for Syllogistic Reasoning](https://aclanthology.org/2026.semeval-1.270/)<br>
  比较经任务微调的编码器与使用抽象逻辑提示的解码器，测试三段论判断对语义的依赖。<br>
  三段论与内容偏差 · `D` · SemEval 2026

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

- 2026-07 · **IIBench** · [Immediate Inference: The Missing Foundation in Large Language Model Logical Reasoning](https://aclanthology.org/2026.acl-long.808/)<br>
  逐项检查直言命题的直接推理操作，追踪量词与否定处理不一致如何影响三段论判断。<br>
  三段论与内容偏差 · `B` `D` · ACL 2026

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

- 2026-06-22 · **HOLogicBench** · [HOLogicBench: Evaluating Higher-Order Logical Reasoning in LLMs](https://arxiv.org/abs/2606.23238)<br>
  用 Isabelle/HOL 核验规则与策略上的高阶推理，并提供可逐步比对的参考证明。<br>
  演绎证明与逐步验证 · `B` · [GitHub](https://github.com/wuyucheng2002/HOLMES)

- 2026-06-22 · [Natural-Language Policies to Executable Decisions: An Interpretable Large Language Model Framework](https://arxiv.org/abs/2608.26124)<br>
  把旅游定价政策编译成条件树，让模型提取订单事实和选择适用路径，再由确定性程序计算金额。<br>
  金融、医疗等行业规则 · `M` · [ACL Industry 2026](https://aclanthology.org/2026.acl-industry.114/)

- 2026-06-19 · **Coherence Under Commitment** · [Coherence Under Commitment: Probing Generalization and Vacuous Memorization in LLM Logical Reasoning](https://arxiv.org/abs/2606.21083)<br>
  联合考察两次查询结果的一致性和模型是否给出实质判断，防止以回避作答换取形式一致。<br>
  形式逻辑与语义转换 · `D`

- 2026-06-18 · **αNeSy-CTM** · [Neurosymbolic Clinical Trial Matching via LLM-Driven Abduction and Logical Verification](https://arxiv.org/abs/2606.20895)<br>
  将大模型对不完整文本记录的溯因补全与资格条件的逻辑验证结合，用于试验匹配研究。<br>
  溯因与缺失前提 · `M`

- 2026-06-18 · **QMFOLBench** · [QMFOL: Benchmarking Large Language Model Reasoning via Quantifiable Monadic First-Order Logic Test Case Generation](https://arxiv.org/abs/2606.20227)<br>
  在一元谓词一阶逻辑上控制推理复杂性，通过回译和证明器核验自然语言题目与逻辑式的一致性。<br>
  形式逻辑与语义转换 · `B`

- 2026-06-17 · **DeFAb** · [DeFAb: A Dataset for Grounded Scientific Discovery through Defeasible Abduction](https://arxiv.org/abs/2606.18557)<br>
  让模型补全理论或提出规则例外，通过验证修改后的推论区分有效解释与过度宽泛的例外。<br>
  溯因与缺失前提 · `B`

- 2026-06-17 · [Deontic Policies for Runtime Governance of Agentic AI Systems](https://arxiv.org/abs/2606.19464)<br>
  用义务逻辑表示许可、禁止、后续义务和豁免，处理智能体执行动作时的政策冲突。<br>
  智能体、流程与政策合规 · `M` · [IEEE ICWS 2026](https://ieeexplore.ieee.org/abstract/document/11670182)

- 2026-06-16 · **ChLogic** · [ChLogic: Evaluating Robustness of Logical Reasoning in Chinese Expressions](https://arxiv.org/abs/2606.17905)<br>
  用中英对齐的逻辑问题检查语言和表达变化是否改变模型对同一推理结构的判断。<br>
  形式逻辑与语义转换 · `B` `D`

- 2026-06-15 · [Know Your Limits : On the Faithfulness of LLMs as Solvers and Autoformalizers in Legal Reasoning](https://arxiv.org/abs/2606.16118)<br>
  重标 ContractNLI 子集，比较直接判断、语言模型形式推理和 Z3 推理，识别合同解释中依赖未声明假设的推断。<br>
  法律条款与法定推理 · `D`

- 2026-06-15 · **MHL** · [Medical Heuristic Learning: An LLM-Driven Framework for Interpretable and Auditable Clinical Decision Rules](https://arxiv.org/abs/2606.16337)<br>
  结合统计探查与领域知识生成可执行的临床决策规则，保留各版规则并测试特征变化后的修订。<br>
  规则归纳与交互发现 · `M`

- 2026-06-15 · [Quantifying Consistency in LLM Logical Reasoning via Structural Uncertainty](https://arxiv.org/abs/2606.17312)<br>
  让模型对自行采样的解答做成对偏好判断，从排序分布的稳定性估计推理不确定性。<br>
  形式逻辑与语义转换 · `D`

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

- 2026-06-02 · **DoseBench** · [Can I Take Another Dose? DoseBench: Evaluating LLM Decision-Making in OTC Dosing QA](https://arxiv.org/abs/2606.04262)<br>
  在药品用量问答中区分符合条件、不符合条件和信息不足三种判断。<br>
  金融、医疗等行业规则 · `B` · [GitHub](https://github.com/yibo-hu-lab/DoseBench)

- 2026-06-02 · [Distilling Answer-Set Programming Rules from LLMs for Neurosymbolic Visual Question Answering](https://arxiv.org/abs/2606.03269)<br>
  用视觉问答示例指导大模型扩展答案集程序，根据求解器反馈修正错误规则。<br>
  规则归纳与交互发现 · `M` · [TPLP 2026](https://doi.org/10.1017/S1471068426100684)

- 2026-06-02 · **ARISE** · [Learning Reusable Agent Subroutines from Experience](https://arxiv.org/abs/2606.02994)<br>
  从成功的智能体轨迹中归纳可复用子程序，评估它们在规则应用、叙事演绎和约束规划中的迁移。<br>
  金融、医疗等行业规则 · `M`

- 2026-06-01 · **FOLIO / MALLS corrections** · [Fixing FOLIO and MALLS: Verified Annotations and an LLM-assisted Framework to Focus Human Relabeling](https://arxiv.org/abs/2606.02837)<br>
  人工审查 FOLIO 验证集及部分 MALLS 测试样本，区分公式错误、文本歧义与推断标签错误并发布修订标注。<br>
  形式逻辑与语义转换 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.576/) · [Dataset](https://huggingface.co/datasets/DSAVlab-UNIUD/FOLIO_validation-curated)

- 2026-06-01 · **HERO'S JOURNEY** · [HERO'S JOURNEY: Testing Complex Rule Induction with Text Games](https://arxiv.org/abs/2606.02556)<br>
  以八类文本游戏控制规则形式和可识别性，比较属性与过程规则归纳，并分析多步执行的额外难度。<br>
  规则归纳与交互发现 · `B` `D` · [GitHub](https://github.com/asherz720/HerosJourney)

- 2026-06 · **HUKB** · [HUKB@COLIEE 2026: A Reasoning-Guided Framework for Statute Retrieval and Legal Entailment](https://coliee.org/documents/papers/2026/COLIEE-2026-paper-03.pdf)<br>
  用初步推理扩展日本民法检索，沿准用关系补充候选条文再筛选证据，分析检索与最终蕴含判断的差距。<br>
  法律条款与法定推理 · `M` · COLIEE 2026 · [GitHub](https://github.com/kawauso24/coliee2026)

### 2026-05

- 2026-05-29 · **HypoAgent** · [One Hypothesis Is Not Enough: Abductive Reasoning with Agentic Hypothesis Refinement over Knowledge Graphs](https://arxiv.org/abs/2605.31370)<br>
  按一阶假设的分支覆盖率定位未解释的观测实体，结合图邻域证据迭代修订逻辑假设。<br>
  知识图谱与规则挖掘 · `M` · [GitHub](https://github.com/HKUST-KnowComp/HypoAgent)

- 2026-05-29 · **StemBind** · [StemBind: When MLLMs Get Lost Between Rules and Instances in Abstract Visual Reasoning](https://arxiv.org/abs/2606.00148)<br>
  对同一视觉题干分别询问感知、规则和最终选择，定位能报出规则却选错实例的情况。<br>
  规则归纳与交互发现 · `B` `D` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139814) · [GitHub](https://github.com/hexixiang/StemBind) · [Dataset](https://huggingface.co/datasets/user48271/Stembind)

- 2026-05-28 · **RegOps-Bench / RefWalk** · [Citation-Closure Retrieval and Per-Rule Attribution for Real-World Regulatory Compliance Question Answering](https://arxiv.org/abs/2605.29742)<br>
  沿国家研发管理规定的跨文档引文检索配套条款，要求合规问答中的每条规则都有明确出处。<br>
  智能体、流程与政策合规 · `B` `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.776/) · [GitHub](https://github.com/yeongjoonJu/RefWalk)

- 2026-05-27 · [Localizing Circuits for Deductive Reasoning Traces in Large Language Models](https://arxiv.org/abs/2605.27824)<br>
  在符号化推导和图遍历提示中定位关注步骤顺序的注意力头，分析控制推理走向的关键位置。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/phuongnm94/circuits_for_lr_traces)

- 2026-05-26 · **MedGuideX** · [MedGuideX: Internalizing Decision Logic from Executable Guidelines into Large Language Models for Clinical Reasoning](https://arxiv.org/abs/2605.26567)<br>
  把临床指南的条件逻辑编译成程序，生成事实与反事实问答用于训练模型学习条件变化如何改写结论。<br>
  金融、医疗等行业规则 · `M`

- 2026-05-26 · [Reasoning Depth and Environment Complexity: A Controlled Study of RLVR Data Allocation across Logical Reasoning Tasks](https://arxiv.org/abs/2605.26934)<br>
  分离推理深度与干扰结构复杂度，比较在不同逻辑任务间分配可验证奖励训练样本的效果。<br>
  演绎证明与逐步验证 · `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2033/)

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

- 2026-05-16 · **PluRule** · [PluRule: A Benchmark for Moderating Pluralistic Communities on Social Media](https://arxiv.org/abs/2605.17187)<br>
  依据不同社区成文规则评估多语种多模态内容是否违规。<br>
  智能体、流程与政策合规 · `B` · [ACL 2026](https://aclanthology.org/2026.acl-long.1590/) · [GitHub](https://github.com/Zoher15/PluRule)

- 2026-05-15 · **CHI-Bench** · [CHI-Bench: Can AI Agents Automate End-to-End, Long-Horizon, Policy-Rich Healthcare Workflows?](https://arxiv.org/abs/2605.16679)<br>
  在医疗业务模拟器中让智能体跨角色执行审批与管理流程，追踪是否遵从医疗、保险和操作规则。<br>
  金融、医疗等行业规则 · `B` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139361) · [GitHub](https://github.com/actava-ai/chi-bench) · [Dataset](https://huggingface.co/datasets/actava/chi-bench)

- 2026-05-15 · **SARA+** · [Reasoners or Translators? Contamination-aware Evaluation and Neuro-Symbolic Robustness in Tax Law](https://arxiv.org/abs/2605.16052)<br>
  通过修改税法条文和案例构造未见测试，考察数据污染与形式化加符号求解对泛化的影响。<br>
  法律条款与法定推理 · `B` `D` · [GitHub](https://github.com/HLR/Legal-Reasoning)

- 2026-05-14 · [A Deterministic Agentic Workflow for HS Tariff Classification: Multi-Dimensional Rule Reasoning with Interpretable Decisions](https://arxiv.org/abs/2605.14857)<br>
  把关税商品分类写成固定决策流程，让模型在局部步骤提取信息并逐项核查分类规则。<br>
  金融、医疗等行业规则 · `M`

- 2026-05-08 · **PACS** · [Abductive Reasoning with Probabilistic Commonsense](https://arxiv.org/abs/2605.08011)<br>
  由大模型提供可能的常识假设，形式求解器据此采样证明并聚合不同假设下的结论。<br>
  溯因与缺失前提 · `M`

- 2026-05-08 · **DRIP-R** · [DRIP-R: A Benchmark for Decision-Making and Reasoning Under Real-World Policy Ambiguity in the Retail Domain](https://arxiv.org/abs/2605.07699)<br>
  基于真实零售退货政策中允许多种解读的场景，联合评估工具调用、政策遵从和对话质量。<br>
  智能体、流程与政策合规 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.522/)

- 2026-05-06 · **UFAL-CUNI** · [UFAL-CUNI at SemEval-2026 Task 11: An Efficient Modular Neuro-symbolic Method for Syllogistic Reasoning](https://arxiv.org/abs/2605.04941)<br>
  用小模型将三段论译成一阶逻辑，配合自动证明器，并可用符号检索排除干扰前提。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.418/) · [GitHub](https://github.com/ivankartac/SemEval-2026_task11)

- 2026-05-05 · [The Scaling Properties of Implicit Deductive Reasoning in Transformers](https://arxiv.org/abs/2605.04330)<br>
  在 Horn 子句上控制 Transformer 深度和前缀掩码，用反事实增强检验隐式演绎能达到的深度。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/envomp/Implicit-Deductive-Reasoning-in-Transformers)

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

- 2026-04-21 · [Do LLMs Game Formalization? Evaluating Faithfulness in Logical Reasoning](https://arxiv.org/abs/2604.19459)<br>
  比较一次生成和两阶段生成 Lean 证明，分别检查模型是否在形式化时误译前提、证明时虚构公理。<br>
  演绎证明与逐步验证 · `D` · [GitHub](https://github.com/koreankiwi99/formalization-gaming)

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

- 2026-04-10 · **SAGE** · [SAGE: A Service Agent Graph-guided Evaluation Benchmark](https://arxiv.org/abs/2604.09285)<br>
  把非结构化操作流程转成动态对话图，由规则引擎和判定智能体检查客服轨迹的逻辑合规性与路径覆盖。<br>
  智能体、流程与政策合规 · `B`

- 2026-04-09 · [Wiring the 'Why': A Unified Taxonomy and Survey of Abductive Reasoning in LLMs](https://arxiv.org/abs/2604.08016)<br>
  区分候选解释生成和选择，梳理溯因任务、缺失信息类型、数据集和评测策略。<br>
  溯因与缺失前提 · `S`

- 2026-04-07 · **ProofSketcher** · [ProofSketcher: Hybrid LLM + Lightweight Proof Checker for Reliable Math/Logic Reasoning](https://arxiv.org/abs/2604.06401)<br>
  让模型生成带类型的证明草图，再由轻量检查器把草图展开为需要逐项证明的条件。<br>
  演绎证明与逐步验证 · `M`

- 2026-04-06 · **DeonticBench** · [DeonticBench: A Benchmark for Reasoning over Rules](https://arxiv.org/abs/2604.04443)<br>
  覆盖税收、行李、移民和住房四域，既支持自然语言作答，也提供 Prolog 参考程序核查规则执行。<br>
  显式规则与多步执行 · `B` · [GitHub](https://github.com/guangyaodou/DeonticBench) · [Dataset](https://huggingface.co/datasets/gydou/DeonticBench)

- 2026-04-03 · **Blind Refusal** · [Blind Refusal: Language Models Refuse to Help Users Evade Unjust, Absurd, and Illegitimate Rules](https://arxiv.org/abs/2604.06233)<br>
  把明示规则与可能推翻其正当性的理由配对，检查模型是否会对不同例外作出区分。<br>
  默认、例外与义务逻辑 · `B` `D`

- 2026-04-03 · **DeltaLogic** · [DeltaLogic: Minimal Premise Edits Reveal Belief-Revision Failures in Logical Reasoning Models](https://arxiv.org/abs/2604.02733)<br>
  将静态题改成前提最小变动的短序列，检验模型能否只在证据要求时修正原有结论。<br>
  形式逻辑与语义转换 · `B` `D`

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

- 2026-03-28 · [Rethinking Easy-to-Hard: Limits of Curriculum Learning in Post-Training for Deductive Reasoning](https://arxiv.org/abs/2603.27226)<br>
  在合成逻辑和算术任务上用推理复杂度定义难度，比较由易到难课程与直接随机采样。<br>
  演绎证明与逐步验证 · `D`

- 2026-03-27 · **CALRK-Bench** · [CALRK-Bench: Evaluating Context-Aware Legal Reasoning in Korean Law](https://arxiv.org/abs/2603.26332)<br>
  在韩国法律案例中改变上下文并叠加规范，检查法律判断能否随之调整。<br>
  法律条款与法定推理 · `B` · [GitHub](https://github.com/jhCOR/CALRKBench)

- 2026-03-24 · **ARC-AGI-3** · [ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence](https://arxiv.org/abs/2603.24621)<br>
  让智能体在没有明确说明的回合制环境中探索操作、推断目标与转移规则，再据此规划行动。<br>
  规则归纳与交互发现 · `B` · [Project](https://arcprize.org/arc-agi/3)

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

- 2026-03-17 · **Clue** · [How Clued up are LLMs? Evaluating Multi-Step Deductive Reasoning in a Text-Based Game Environment](https://arxiv.org/abs/2603.17169)<br>
  用文字版多人推理游戏检查多轮证据排除，并检验结构化谜题微调能否迁移。<br>
  逻辑谜题与约束满足 · `B` `D`

- 2026-03-14 · **OmniCompliance-100K** · [OmniCompliance-100K: A Multi-Domain, Rule-Grounded, Real-World Safety Compliance Dataset](https://arxiv.org/abs/2603.13933)<br>
  将监管和平台规则与真实案例逐一配对，用于评测模型跨领域判断合规性的能力。<br>
  智能体、流程与政策合规 · `B` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.115/) · [GitHub](https://github.com/HKUST-KnowComp/OmniCompliance-100K)

- 2026-03-13 · **VERDICT** · [VERDICT: Verifiable Evolving Reasoning with Directive-Informed Collegial Teams for Legal Judgment Prediction](https://arxiv.org/abs/2603.19306)<br>
  用多个智能体起草、核验和修订裁判意见，把已核验的案例经验提炼成可更新的判定指引。<br>
  法律条款与法定推理 · `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.277/) · [GitHub](https://github.com/luckyhui235/VERDICT)

- 2026-03-12 · **CGD-PD** · [Compositional Consistency-Guided Decoding for Three-Way Logical Question Answering](https://arxiv.org/abs/2604.06196)<br>
  对假设和机械取反后的假设施加三值标签的一致性约束，结合定向二值蕴含查询校正预测。<br>
  形式逻辑与语义转换 · `M` · [ICML Compositional Learning Workshop 2026](https://openreview.net/attachment?id=YGMXm4g0fI&name=pdf)

- 2026-03-11 · **FinRule-Bench** · [FinRule-Bench: A Benchmark for Joint Reasoning over Financial Tables and Principles](https://arxiv.org/abs/2603.11339)<br>
  结合财务报表和原则，判断各条规则是否满足并定位相关单元格。<br>
  金融、医疗等行业规则 · `B`

- 2026-03-10 · **PRECEPT** · [PRECEPT: Planning Resilience via Experience, Context Engineering & Probing Trajectories A Unified Framework for Test-Time Adaptation with Compositional Rule Learning and Pareto-Guided Prompt Evolution](https://arxiv.org/abs/2603.09641)<br>
  以结构化条件键检索组合规则，根据来源可靠性与冲突信息动态淘汰失效规则。<br>
  规则归纳与交互发现 · `M` · [GitHub](https://github.com/arash-shahmansoori/precept-framework)

- 2026-03-06 · **Wason Selection Task** · [Evaluation of Deontic Conditional Reasoning in Large Language Models: The Case of Wason's Selection Task](https://arxiv.org/abs/2603.06416)<br>
  构造包含道义条件与描述性条件的卡片选择题，检验规则类型、否定和词汇匹配对判断的影响。<br>
  默认、例外与义务逻辑 · `B` `D` · [EACL 2026](https://aclanthology.org/2026.eacl-short.42/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

- 2026-03-03 · **PAE** · [Beyond Task Completion: Revealing Corrupt Success in LLM Agents through Procedure-Aware Evaluation](https://arxiv.org/abs/2603.03116)<br>
  对照智能体观察、沟通和执行的过程约束，检测任务终态正确但程序违规的案例。<br>
  智能体、流程与政策合规 · `M` `D`

- 2026-03-03 · **ITLC** · [ITLC at SemEval-2026 Task 11: Normalization and Deterministic Parsing for Formal Reasoning in LLMs](https://arxiv.org/abs/2603.02676)<br>
  将多语三段论规范化为统一逻辑表示，以确定性解析判断有效性。<br>
  三段论与内容偏差 · `M` · [SemEval 2026](https://aclanthology.org/2026.semeval-1.221/) · [GitHub](https://github.com/SEACrowd/ITLC_semeval2026_shared_task_11)

- 2026-03-03 · [Rule Learning Based on Large Language Models: A Survey](https://doi.org/10.3724/2096-7004.di.2025.0161)<br>
  梳理神经网络和大语言模型的规则学习方法，讨论知识图谱规则归纳、评测和可解释性。<br>
  规则归纳与交互发现 · `S` · Data Intelligence 2026

- 2026-03-02 · **DriveCombo / Rule2Scene** · [DriveCombo: Benchmarking Compositional Traffic Rule Reasoning in Autonomous Driving](https://arxiv.org/abs/2603.01637)<br>
  从单条交通法规到多规则冲突逐级评估多模态模型，并将文本规则映射为动态场景。<br>
  金融、医疗等行业规则 · `B` `M`

- 2026-03-02 · **GMP** · [GMP: A Benchmark for Content Moderation under Co-occurring Violations and Dynamic Rules](https://arxiv.org/abs/2603.01724)<br>
  在平台规则变动与同一内容同时触犯多项规定的组合下，检验模型能否稳定适用审核规则。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/howarddong711/GMP-Benchmark) · [Dataset](https://huggingface.co/datasets/HowardDong/GMP-Benchmark)

- 2026-03-02 · **Pencil Puzzle Bench** · [Pencil Puzzle Bench: A Benchmark for Multi-Step Verifiable Reasoning](https://arxiv.org/abs/2603.02119)<br>
  以多类纸笔谜题检验逐步约束推理，对中间步骤提供确定性验证。<br>
  逻辑谜题与约束满足 · `B`

- 2026-03 · [Can Activation Steering Generalize Across Languages? A Study on Syllogistic Reasoning in Language Models](https://aclanthology.org/2026.eacl-long.125/)<br>
  以多语三段论测试激活引导降低语义干扰的效果能否从一种语言迁移到另一种语言。<br>
  三段论与内容偏差 · `M` `D` · EACL 2026

- 2026-03 · [From Sentences to Proof Trees: Leveraging Language Models for Structured Reasoning](https://aclanthology.org/2026.eacl-srw.71/)<br>
  在 EntailmentBank 上比较多种提示策略生成逐步蕴含树的能力，显式展示结论依赖哪些句子。<br>
  演绎证明与逐步验证 · `M` · EACL SRW 2026

### 2026-02

- 2026-02-24 · **LogicGraph** · [LogicGraph: Benchmarking Multi-Path Logical Reasoning via Neuro-Symbolic Generation and Verification](https://arxiv.org/abs/2602.21044)<br>
  反向生成含干扰信息的多路径问题，穷举并验证最小证明集合以评估单条和多条证明的生成能力。<br>
  演绎证明与逐步验证 · `B` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.693/)

- 2026-02-23 · [Do Large Language Models Understand Data Visualization Rules?](https://arxiv.org/abs/2602.20137)<br>
  将 Draco 可视化约束转写为自然语言，用答案集程序验证模型对图表规范的判定。<br>
  金融、医疗等行业规则 · `B` `D`

- 2026-02-19 · **ruleXplain** · [Causality by Abstraction: Symbolic Rule Learning in Multivariate Timeseries with Large Language Models](https://arxiv.org/abs/2602.17829)<br>
  使用含时间操作符和延迟语义的受限规则语言，从仿真序列归纳可解释的输入输出关系。<br>
  规则归纳与交互发现 · `M`

- 2026-02-18 · **FORGE** · [Formal Policy Enforcement for Agentic Systems](https://arxiv.org/abs/2602.16708)<br>
  结合历史事件图与 Datalog 策略，在运行时判定智能体候选动作是否满足限制。<br>
  智能体、流程与政策合规 · `M` · [sasy](https://github.com/sasy-labs/sasy) · [forge](https://github.com/sasy-labs/forge)

- 2026-02-06 · **LogicSkills** · [LogicSkills: A Structured Benchmark for Formal Reasoning in Large Language Models](https://arxiv.org/abs/2602.06533)<br>
  分别测量形式化、有限反模型构造与有效性判断，用英语和无意义词版本控制语义线索。<br>
  形式逻辑与语义转换 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.98/) · [GitHub](https://github.com/brianrabern/LogicSkills)

- 2026-02-03 · **SNIC** · [Where Norms and References Collide: Evaluating LLMs on Normative Reasoning](https://arxiv.org/abs/2602.02975)<br>
  在具体场景中比较隐含与显式社会规范的识别和使用，检查规范与参照信息冲突时的判断。<br>
  默认、例外与义务逻辑 · `B` `D` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i36.40245)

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

- 2026-01-24 · [A Syllogistic Probe: Tracing the Evolution of Logic Reasoning in Large Language Models](https://arxiv.org/abs/2601.17426)<br>
  用全称命题是否蕴含主项存在这一分歧，检验模型对传统和现代三段论有效性标准的偏好。<br>
  三段论与内容偏差 · `B` `D`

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

- 2026-01-07 · **PropLogic-MI** · [Towards a Mechanistic Understanding of Propositional Logical Reasoning in Large Language Models](https://arxiv.org/abs/2601.04260)<br>
  针对 11 条命题规则的一跳和两跳推理做因果干预，定位分层计算、事实回查和注意力头的作用。<br>
  形式逻辑与语义转换 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1260/)

- 2026-01-06 · **Logical Phase Transitions** · [Logical Phase Transitions: Understanding Collapse in LLM Logical Reasoning](https://arxiv.org/abs/2601.02902)<br>
  逐渐增加逻辑深度，追踪模型从表现稳定到推理准确率骤降的临界区间。<br>
  演绎证明与逐步验证 · `D` · [ACL 2026](https://aclanthology.org/2026.acl-long.858/) · [GitHub](https://github.com/AI4SS/Logical-Phase-Transitions)

- 2026-01-05 · **ChaosBench-Logic** · [ChaosBench-Logic: A Benchmark for Logical and Symbolic Reasoning on Chaotic Dynamical Systems](https://arxiv.org/abs/2601.01982)<br>
  在混沌动力系统的统一一阶逻辑本体上测试多跳蕴含、反事实与跨轮一致性。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/11NOel11/ChaosBench-Logic)

- 2026-01-05 · **COMPASS** · [COMPASS: A Framework for Evaluating Organization-Specific Policy Alignment in LLMs](https://arxiv.org/abs/2601.01836)<br>
  基于组织特有的允许和禁止清单生成例行与边界请求，测量两类规则的执行差异。<br>
  智能体、流程与政策合规 · `B` · [ACL 2026](https://aclanthology.org/2026.acl-long.2139/)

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

- 2025-12-24 · [Your Reasoning Benchmark May Not Test Reasoning: Revealing Perception Bottleneck in Abstract Reasoning Benchmarks](https://arxiv.org/abs/2512.21329)<br>
  先逐张描述图像，再让模型根据描述归纳规则，分离 Mini-ARC、ACRE 和 Bongard-LOGO 中的视觉与推理错误。<br>
  规则归纳与交互发现 · `D` · [ACL 2026](https://aclanthology.org/2026.acl-long.826/)

- 2025-12-18 · [A Solver-in-the-Loop Framework for Improving LLMs on Answer Set Programming for Logic Puzzle Solving](https://arxiv.org/abs/2512.17093)<br>
  将答案集求解器置于指令微调环路，用逻辑谜题的可执行结果改善语义解析。<br>
  逻辑谜题与约束满足 · `M` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/39714/43675)

- 2025-12-14 · [A Rule-Aware Prompt Framework for Structured Numeric Reasoning in Cyber-Physical Systems](https://arxiv.org/abs/2512.12794)<br>
  将电力系统背景、测量值归一化和决策规则分开提示，检查模型执行数值条件的表现。<br>
  金融、医疗等行业规则 · `M`

- 2025-12-14 · [Understanding Syllogistic Reasoning in LLMs from Formal and Natural Language Perspectives](https://arxiv.org/abs/2512.12620)<br>
  对比 14 个模型在符号形式和自然语言三段论上的推断，检验表示方式对表现的影响。<br>
  三段论与内容偏差 · `D` · [GitHub](https://github.com/XAheli/Logic-in-LLMs)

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

- 2025-11-18 · **ConInstruct** · [ConInstruct: Evaluating Large Language Models on Conflict Detection and Resolution in Instructions](https://arxiv.org/abs/2511.14342)<br>
  构造相互冲突的指令，分别测量冲突识别和实际解决能力。<br>
  规则变更、冲突与评测审计 · `B` `D` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i37.40356)

- 2025-11-18 · **SVBRD-LLM** · [SVBRD-LLM: Self-Verifying Behavioral Rule Discovery for Autonomous Vehicle Identification](https://arxiv.org/abs/2511.14977)<br>
  从交通轨迹对比归纳含条件和阈值的行为规则，再根据独立样本中的误判修订规则库。<br>
  规则归纳与交互发现 · `M`

- 2025-11-15 · [LLM-Assisted Formalization Enables Deterministic Detection of Statutory Inconsistency in the Internal Revenue Code](https://arxiv.org/abs/2511.11954)<br>
  让模型把美国税法第 121 条编码为 Prolog 规则，用符号推断检测条款之间的潜在不一致。<br>
  法律条款与法定推理 · `M` · [GitHub](https://github.com/borchuluun/section121-inconsistency-detection)

- 2025-11-14 · [Do LLMs Really Struggle at NL-FOL Translation? Revealing their Strengths via a Novel Benchmarking Strategy](https://arxiv.org/abs/2511.11816)<br>
  设计自然语言到一阶逻辑的评估协议，分析模板记忆和数据污染对句级逻辑理解测量的干扰。<br>
  形式逻辑与语义转换 · `D` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40258/44219) · [GitHub](https://github.com/dslab-uniud/NL-FOL-LT)

- 2025-11-14 · **UAVBench** · [UAVBench: An Open Benchmark Dataset for Autonomous and Agentic AI UAV Systems via LLM-Generated Flight Scenarios](https://arxiv.org/abs/2511.11252)<br>
  其中任务政策与合规子集要求模型结合飞行场景，判断空域限制、操作边界和任务规则是否得到遵守。<br>
  金融、医疗等行业规则 · `B` · [GitHub](https://github.com/maferrag/UAVBench)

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

- 2025-11-11 · **CA-Judge / CALLM** · [Judging by the Rules: Compliance-Aligned Framework for Modern Slavery Statement Monitoring](https://arxiv.org/abs/2511.07803)<br>
  以法定披露要求为依据，逐条评估模型为企业声明给出的合规理由，并用反馈训练判定模型。<br>
  法律条款与法定推理 · `M` · [AAAI 2026](https://doi.org/10.1609/aaai.v40i46.41298) · [GitHub](https://github.com/mila-studios/aims-alignment)

- 2025-11-08 · **PRIME (grid puzzles)** · [Evaluating Implicit Biases in LLM Reasoning through Logic Grid Puzzles](https://arxiv.org/abs/2511.06160)<br>
  在逻辑网格题中系统操纵社会属性，检查刻板印象是否干扰由线索约束的推断。<br>
  逻辑谜题与约束满足 · `B` `D` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.571/) · [GitHub](https://github.com/FatimaJahara/PRIME)

- 2025-11-07 · **PBSUITE** · [Pluralistic Behavior Suite: Stress-Testing Multi-Turn Adherence to Custom Behavioral Policies](https://arxiv.org/abs/2511.05018)<br>
  在多轮交互中动态测试模型能否持续遵循行业与组织自定义的行为政策。<br>
  智能体、流程与政策合规 · `B`

- 2025-11-06 · [Abductive Inference in Retrieval-Augmented Language Models: Generating and Validating Missing Premises](https://arxiv.org/abs/2511.04020)<br>
  先识别检索证据缺口，再生成并验证缺失前提，以补全从证据到结论的推导。<br>
  溯因与缺失前提 · `M`

- 2025-11-06 · **VeriCoT** · [VeriCoT: Neuro-symbolic Chain-of-Thought Validation via Logical Consistency Checks](https://arxiv.org/abs/2511.04662)<br>
  将每步推理形式化并注明前提来自上下文、常识或已有推导，分别检查逻辑有效性和前提依据。<br>
  演绎证明与逐步验证 · `M`

- 2025-11-05 · **LFC-DA** · [LFC-DA: Logical Formula-Controlled Data Augmentation for Enhanced Logical Reasoning](https://arxiv.org/abs/2511.03372)<br>
  从命题表达式编译规则库，在有界状态空间内搜索有效公式，再转写为自然语言训练题。<br>
  形式逻辑与语义转换 · `M`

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

- 2025-11 · **LogicSim** · [Into The Limits of Logic: Alignment Methods for Formal Logical Reasoning](https://aclanthology.org/2025.mathnlp-main.8/)<br>
  在 FOLIO 衍生的偏好数据上对齐翻译与推断，并用前提数量和重合度等逻辑信息评价译文。<br>
  形式逻辑与语义转换 · `M` `D` · MathNLP 2025

- 2025-11 · **Logic-Thinker** · [Logic-Thinker: Teaching Large Language Models to Think more Logically.](https://aclanthology.org/2025.findings-emnlp.696/)<br>
  把符号求解器内部的求解过程转为紧凑的自然语言推理链 ThinkerCoT，供语言模型学习。<br>
  演绎证明与逐步验证 · `M` · EMNLP Findings 2025

- 2025-11 · **MultiLogicNMR / MultiLogicNMRer** · [MultiLogicNMR(er): A Benchmark and Neural-Symbolic Framework for Non-monotonic Reasoning with Multiple Extensions](https://aclanthology.org/2025.emnlp-main.927/)<br>
  合成存在多个可接受扩展的非单调问题，结合神经解析与符号推理比较多个相容结论集。<br>
  默认、例外与义务逻辑 · `B` `M` · EMNLP 2025 · [GitHub](https://github.com/sysulic/MultiLogicNMRer)

- 2025-11 · **ProofGrid** · [Stress-Testing the Reasoning Competence of Language Models With Formal Proofs](https://aclanthology.org/2025.findings-emnlp.661/)<br>
  在命题与等式逻辑上测量证明书写、检查、遮蔽恢复及补全，2026 年扩展报告为 arXiv 2605.12524。<br>
  演绎证明与逐步验证 · `B` · EMNLP Findings 2025 · [另版](https://arxiv.org/abs/2605.12524) · [GitHub](https://github.com/System-2-Labs/ProofGrid)

### 2025-10

- 2025-10-30 · **GraphCompliance** · [GraphCompliance: Structure-Aware Regulatory Compliance through Policy-Context Graph Alignment](https://arxiv.org/abs/2510.26309)<br>
  分别构建政策图与上下文图，对齐监管规定的层级、条件和交叉引用与案例证据。<br>
  智能体、流程与政策合规 · `M` · [GitHub](https://github.com/CHUNG-JiSeong/GraphCompliance)

- 2025-10-30 · [Normative Reasoning in Large Language Models: A Comparative Benchmark from Logical and Modal Perspectives](https://arxiv.org/abs/2510.26606)<br>
  在同构推理模式下比较义务、许可等规范模态与认知模态，并加入非形式推断。<br>
  默认、例外与义务逻辑 · `B` `D` · [BlackboxNLP 2025](https://aclanthology.org/2025.blackboxnlp-1.17/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

- 2025-10-29 · [Are Language Models Efficient Reasoners? A Perspective from Logic Programming](https://arxiv.org/abs/2510.25626)<br>
  向应用题注入无关公理，将模型的自然语言证明与逻辑程序找到的最短证明对齐，衡量多余推断。<br>
  演绎证明与逐步验证 · `B` `D` · [NeurIPS 2025](https://papers.neurips.cc/paper_files/paper/2025/hash/62d8cb520f9ba0674daf95491ea60f81-Abstract-Conference.html) · [GitHub](https://github.com/rycolab/reasoning-efficiency)

- 2025-10-28 · **ASTP** · [Aligning Large Language Models with Procedural Rules: An Autoregressive State-Tracking Prompting for In-Game Trading](https://arxiv.org/abs/2510.25014)<br>
  让模型显式记录游戏交易中的当前状态，逐步执行并核对程序性规则。<br>
  显式规则与多步执行 · `M`

- 2025-10-27 · [Policy-Aware Generative AI for Safe, Auditable Data Access Governance](https://arxiv.org/abs/2510.23474)<br>
  结合书面政策和元数据，逐步核验访问请求的主体、目的和适用条件，输出有条款依据的分级决策。<br>
  智能体、流程与政策合规 · `M`

- 2025-10-22 · **HSCodeComp** · [HSCodeComp: A Realistic and Expert-level Benchmark for Deep Search Agents in Hierarchical Rule Application](https://arxiv.org/abs/2510.19631)<br>
  依据分层海关规则把真实商品映射到细粒度编码，检查智能体的搜索和逐层判定。<br>
  金融、医疗等行业规则 · `B` · [ACL 2026](https://aclanthology.org/2026.acl-long.937/) · [Dataset](https://huggingface.co/datasets/AIDC-AI/HSCodeComp)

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

- 2025-10-12 · [Adaptive Selection of Symbolic Languages for Improving LLM Logical Reasoning](https://arxiv.org/abs/2510.10703)<br>
  针对题目选择一阶逻辑、逻辑程序或布尔可满足性表示，再调用相应求解器。<br>
  形式逻辑与语义转换 · `M`

- 2025-10-11 · [A Survey of Inductive Reasoning for Large Language Models](https://arxiv.org/abs/2510.10182)<br>
  按训练、测试时搜索与数据增强整理归纳方法，并讨论用观测覆盖率统一评测候选规则。<br>
  规则归纳与交互发现 · `S` · [ACL 2026](https://aclanthology.org/2026.acl-long.1447/) · [GitHub](https://github.com/BDML-lab/llm-inductive-reasoning-survey)

- 2025-10-10 · [Deductive Logic in Language Models: Horizontal vs Vertical Reasoning](https://arxiv.org/abs/2510.09340)<br>
  在从头训练的小型模型上追踪蕴含链，区分逐词生成中间步骤与跨层完成隐式推导。<br>
  演绎证明与逐步验证 · `D`

- 2025-10-10 · [Hybrid Models for Natural Language Reasoning: The Case of Syllogistic Logic](https://arxiv.org/abs/2510.09472)<br>
  用扩展三段论区分规则组合与递归应用，提出神经模块加速的符号证明器。<br>
  三段论与内容偏差 · `B` `M`

- 2025-10-10 · **SOP-Maze** · [SOP-Maze: Evaluating Large Language Models on Complicated Business Standard Operating Procedures](https://arxiv.org/abs/2510.08942)<br>
  把真实业务流程分解为任务与子任务，定位多分支流程中遗漏的步骤。<br>
  智能体、流程与政策合规 · `B` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.715/) · [GitHub](https://github.com/meituan-longcat/SOP-Maze)

- 2025-10-09 · [Evaluating LLM-Generated Legal Explanations for Regulatory Compliance in Social Media Influencer Marketing](https://arxiv.org/abs/2510.08111)<br>
  改变提示中可用的营销披露规定，比较对赞助内容的识别准确率与解释引用法律依据的质量。<br>
  法律条款与法定推理 · `D` · [NLLP 2025](https://aclanthology.org/2025.nllp-1.12/) · [GitHub](https://github.com/HaoyangGui/Evaluating-LLM-Generated-Legal-Explanations)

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

- 2025-09-28 · **GEAR** · [GEAR: A General Evaluation Framework for Abductive Reasoning](https://arxiv.org/abs/2509.24096)<br>
  从解释观测的一致性、对新输入的泛化和候选假设多样性评估开放式溯因。<br>
  溯因与缺失前提 · `B` · [GitHub](https://github.com/KaiyuHe998/GEAR-Abduction_evaluation)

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

- 2025-09-23 · [Rule Encoding and Compliance in Large Language Models: An Information-Theoretic Analysis](https://arxiv.org/abs/2510.05106)<br>
  改变系统提示中的规则编码，分析其对注意力和遵守规则行为的影响。<br>
  显式规则与多步执行 · `D`

- 2025-09-22 · **CogniLoad** · [CogniLoad: A Synthetic Natural Language Reasoning Benchmark With Tunable Length, Intrinsic Difficulty, and Distractor Density](https://arxiv.org/abs/2509.18458)<br>
  在合成推理任务中独立控制长度、推理难度与干扰密度。<br>
  显式规则与多步执行 · `B` · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/10b7e27c8eb9571fbbd2ae6a9f8c3855-Abstract-Conference.html)

- 2025-09-22 · [Robustness of Neurosymbolic Reasoners on First-Order Logic Problems](https://arxiv.org/abs/2509.17377)<br>
  对一阶逻辑题改变单个谓词或互换常量角色，检查神经符号推理能否跟随语义变化。<br>
  形式逻辑与语义转换 · `D` · [ALTA 2025](https://aclanthology.org/2025.alta-main.1/)

- 2025-09-20 · **LLM2LAS** · [Question Answering with LLMs and Learning from Answer Sets](https://arxiv.org/abs/2509.16590)<br>
  先让大模型抽取文本语义结构，再用 ILASP 从样例学习规则，交给答案集求解器回答新问题。<br>
  规则归纳与交互发现 · `M` · [TPLP 2026](https://doi.org/10.1017/S1471068425100343)

- 2025-09-19 · **DivLogicEval** · [DivLogicEval: A Framework for Benchmarking Logical Reasoning Evaluation in Large Language Models](https://arxiv.org/abs/2509.15587)<br>
  用反直觉组合的自然语句构造经典逻辑题，并设计指标减弱答案偏好和随机命中的影响。<br>
  形式逻辑与语义转换 · `B` · [EMNLP Findings 2025](https://aclanthology.org/2025.findings-emnlp.47/) · [Project](https://ttchungc.github.io/projects/divlogiceval/)

- 2025-09-16 · [Large Language Models Imitate Logical Reasoning, but at what Cost?](https://arxiv.org/abs/2509.12645)<br>
  跨三个模型发布时间点比较 PrOntoQA 答题准确率，以及推理能否忠实遵循示范给定的证明策略。<br>
  演绎证明与逐步验证 · `D` · [AJCAI 2025](https://doi.org/10.1007/978-981-95-4969-6_7)

- 2025-09-12 · **SIRBench-V1** · [On LLM-Based Scientific Inductive Reasoning Beyond Equations](https://arxiv.org/abs/2509.16226)<br>
  将规则归纳放入具体科学情境，测量模型能否从少量现象总结非方程形式的规律并迁移。<br>
  规则归纳与交互发现 · `B` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.476/) · [GitHub](https://github.com/thunlp/SIR-Bench)

- 2025-09-12 · **XAgents** · [XAgents: A Unified Framework for Multi-Agent Cooperation via IF-THEN Rules and Multipolar Task Processing Graph](https://arxiv.org/abs/2509.10054)<br>
  用多极任务处理图动态规划，以领域 IF–THEN 规则约束子任务，并以全局规则协调智能体。<br>
  显式规则与多步执行 · `M` · [GitHub](https://github.com/AGI-FBHC/XAgents)

- 2025-09-03 · **InAbHyD** · [Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning](https://arxiv.org/abs/2509.03345)<br>
  给定不完整的一阶逻辑世界和观测，同时衡量补全假设的正确性与简约性。<br>
  溯因与缺失前提 · `B` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2439/) · [GitHub](https://github.com/byrantwithyou/inabhyd)

- 2025-09-01 · **CSR / COS** · [Causal Consistency Regularization: Training Verifiably Sensitive Reasoning in Large Language Models](https://arxiv.org/abs/2509.01544)<br>
  用反事实敏感性正则化约束中间推导与结果的关系，测量逻辑扰动后答案是否相应变化。<br>
  演绎证明与逐步验证 · `M` `D`

- 2025-09 · **GeoLogicQA** · [A Benchmark for Evaluating Logical Reasoning in Georgian For Large Language Models](https://aclanthology.org/2025.lowresnlp-1.13/)<br>
  以人工筛选的 100 道格鲁吉亚语问题评估低资源语言下的逻辑判断与推断能力。<br>
  形式逻辑与语义转换 · `B` · LoResLM 2025

### 2025-08

- 2025-08-31 · [Analysis of Error Sources in LLM-based Hypothesis Search for Few-Shot Rule Induction](https://arxiv.org/abs/2509.01016)<br>
  比较少样本规则归纳中的假设搜索与直接程序生成，分析候选假设生成阶段的错误来源。<br>
  规则归纳与交互发现 · `D`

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

- 2025-08-19 · [Generics and Default Reasoning in Large Language Models](https://arxiv.org/abs/2508.13718)<br>
  用二十种涉及泛称概括的可撤销推理模式，检验模型能否在例外出现时调整判断。<br>
  默认、例外与义务逻辑 · `B` `D`

- 2025-08-17 · **Symbolic-Aided CoT** · [Non-Interactive Symbolic-Aided Chain-of-Thought for Logical Reasoning](https://arxiv.org/abs/2508.12425)<br>
  将轻量符号表示写入少样本示范，约束证明步骤的表达和顺序，无需反复调用求解器。<br>
  演绎证明与逐步验证 · `M` · [PACLIC 2025](https://aclanthology.org/2025.paclic-1.29/)

- 2025-08-12 · **LogicIF / LogicIFGen** · [LogicIF: Towards Complex Logic Instruction Following](https://arxiv.org/abs/2508.09125)<br>
  从代码函数构造带条件、循环、嵌套和调用的可验证指令，测试模型能否逐步模拟。<br>
  显式规则与多步执行 · `B` `M` · [GitHub](https://github.com/mianzhang/LogicIF)

- 2025-08-02 · **XAI Challenge 2025** · [Bridging LLMs and Symbolic Reasoning in Educational QA Systems: Insights from the XAI Challenge at IJCNN 2025](https://arxiv.org/abs/2508.01263)<br>
  从经 Z3 验证的逻辑模板生成校园政策问答，要求参赛系统结合规定和学生情况给出可解释的结论。<br>
  智能体、流程与政策合规 · `B` · [Project](https://sites.google.com/view/trns-ai/challenge/)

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

- 2025-07-11 · [Using Large Language Models for Legal Decision-Making in Austrian Value-Added Tax Law: A Comparative Study](https://arxiv.org/abs/2507.08468)<br>
  对照教材案例与税务咨询实例，比较微调和检索增强对奥地利及欧盟增值税规则适用的影响。<br>
  法律条款与法定推理 · `D` · [Journal of Business Analytics 2026](https://www.tandfonline.com/doi/full/10.1080/2573234X.2026.2720626)

- 2025-07-07 · **MARBLE** · [MARBLE: A Multi-Agent Rule-Based LLM Reasoning Engine for Accident Severity Prediction](https://arxiv.org/abs/2507.04893)<br>
  把事故严重程度预测拆给多个角色，结合领域规则和多方判断做推断。<br>
  金融、医疗等行业规则 · `M`

- 2025-07-05 · [LLMs model how humans induce logically structured rules](https://arxiv.org/abs/2507.03876)<br>
  在人类逻辑概念学习实验中比较语言模型和贝叶斯模型，分析二者归纳出的规则有何不同。<br>
  规则归纳与交互发现 · `D` · [Journal of Memory and Language 2026](https://doi.org/10.1016/j.jml.2025.104675)

- 2025-07 · **Mystery-Zebra** · [Lexical Recall or Logical Reasoning: Probing the Limits of Reasoning Abilities in Large Language Models](https://aclanthology.org/2025.acl-long.664/)<br>
  对经典网格逻辑题混淆词汇，并用多种尺寸和难度的新题检验逻辑抽象能力。<br>
  形式逻辑与语义转换 · `B` · ACL 2025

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

- 2025-06-23 · **Baba is LLM** · [Baba is LLM: Reasoning in a Game with Dynamic Rules](https://arxiv.org/abs/2506.19095)<br>
  在可通过移动文字改变规则的游戏里，要求模型同时追踪规则变化与环境状态。<br>
  逻辑谜题与约束满足 · `B` · [GitHub](https://github.com/fien99/LLM_babaisyou)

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

- 2025-06-05 · **LogicPuzzleRL** · [LogicPuzzleRL: Cultivating Robust Mathematical Reasoning in LLMs via Reinforcement Learning](https://arxiv.org/abs/2506.04821)<br>
  用七类逻辑谜题强化学习，训练约束传播、空间一致性与符号演绎，并检查迁移。<br>
  逻辑谜题与约束满足 · `M`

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

- 2025-05-28 · **RAG-Zeval** · [RAG-Zeval: Towards Robust and Interpretable Evaluation on RAG Responses through End-to-End Rule-Guided Reasoning](https://arxiv.org/abs/2505.22430)<br>
  把回答是否忠实及正确转为规则引导的推理任务，以强化学习训练小型评估器。<br>
  显式规则与多步执行 · `M`

- 2025-05-27 · [Hypothesis Generation via LLM-Automated Language Bias for ILP](https://arxiv.org/abs/2505.21486)<br>
  用多个大模型智能体从文本定义谓词、类型与关系模板，将事实交给归纳逻辑求解器学习一致规则。<br>
  规则归纳与交互发现 · `M` · [AAAI LMReasoning Bridge 2026](https://openreview.net/pdf/90da2747d87d4c8696f7a57833249169ed8d21da.pdf)

- 2025-05-27 · **MME-Reasoning** · [MME-Reasoning: A Comprehensive Benchmark for Logical Reasoning in MLLMs](https://arxiv.org/abs/2505.21327)<br>
  分开构造多模态归纳、演绎和溯因问题，控制视觉感知和背景知识对规则推断测量的干扰。<br>
  规则归纳与交互发现 · `B` · [GitHub](https://github.com/Alpha-Innovator/MME-Reasoning) · [Dataset](https://huggingface.co/datasets/U4R/MME-Reasoning)

- 2025-05-27 · **RLJP** · [RLJP: Legal Judgment Prediction via First-Order Logic Rule-enhanced with Large Language Models](https://arxiv.org/abs/2505.21281)<br>
  把法律判断依据表示为一阶逻辑规则，通过对比学习增强判决预测。<br>
  法律条款与法定推理 · `M`

- 2025-05-26 · **Enigmata / Enigmata-Eval** · [Enigmata: Scaling Logical Reasoning in Large Language Models with Synthetic Verifiable Puzzles](https://arxiv.org/abs/2505.19914)<br>
  配对构造谜题生成器和验证器，支持多任务强化学习，并用独立评测题检验推断能力。<br>
  形式逻辑与语义转换 · `B` `M` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/058460c719f190500568b341bd06875f-Abstract-Conference.html) · [Project](https://seed-enigmata.github.io)

- 2025-05-26 · [Large Language Models' Reasoning Stalls: An Investigation into the Capabilities of Frontier Models](https://arxiv.org/abs/2505.19676)<br>
  在 PrOntoQA 的 Steamroller 问题上比较模型遵循前向链式等自动证明策略的能力。<br>
  演绎证明与逐步验证 · `D`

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

- 2025-05-19 · [A Reality Check of Language Models as Formalizers on Constraint Satisfaction Problems](https://arxiv.org/abs/2505.13252)<br>
  在四个约束基准上比较直接求解与翻译成两种形式语言再求解的差异。<br>
  逻辑谜题与约束满足 · `D`

- 2025-05-18 · [Mitigating Content Effects on Reasoning in Language Models through Fine-Grained Activation Steering](https://arxiv.org/abs/2505.12189)<br>
  在三段论中定位与形式有效性和语义可信度有关的层，通过推理时激活干预削弱内容偏差。<br>
  三段论与内容偏差 · `M` `D` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40617/44578)

- 2025-05-17 · **ARC-AGI-2** · [ARC-AGI-2: A New Challenge for Frontier AI Reasoning Systems](https://arxiv.org/abs/2505.11831)<br>
  用成对示例展示未知网格变换，测试模型能否发现并组合规则，在新输入上构造正确输出。<br>
  规则归纳与交互发现 · `B` · [GitHub](https://github.com/arcprize/ARC-AGI-2)

- 2025-05-17 · **LogiEval / LogiEval-Hard** · [Evaluating the Logical Reasoning Abilities of Large Reasoning Models](https://arxiv.org/abs/2505.11854)<br>
  根据人类考试题区分演绎、归纳、类比和溯因，在逻辑序列与论证分析中比较模型的表现。<br>
  规则归纳与交互发现 · `B`

- 2025-05-16 · **GuideBench** · [GuideBench: Benchmarking Domain-Oriented Guideline Following for LLM Agents](https://arxiv.org/abs/2505.11368)<br>
  从多样规则的遵从、规则更新的鲁棒性及与人类偏好的一致性三方面评估领域指南执行。<br>
  显式规则与多步执行 · `B` · [ACL 2025](https://aclanthology.org/2025.acl-long.557/) · [GitHub](https://github.com/Dlxxx/GuideBench)

- 2025-05-16 · **SIAR / R³** · [Improve Rule Retrieval and Reasoning with Self-Induction and Relevance ReEstimate](https://arxiv.org/abs/2505.10870)<br>
  由问题归纳候选规则来扩展检索，再按可实例化程度和对推理的帮助重排结果。<br>
  显式规则与多步执行 · `M` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.286/)

- 2025-05-16 · **MedGUIDE** · [MedGUIDE: Benchmarking Clinical Decision-Making in Large Language Models](https://arxiv.org/abs/2505.11613)<br>
  从肿瘤诊疗指南决策树构造多选题，检验模型在给定或未给定指南时能否依分支作答。<br>
  金融、医疗等行业规则 · `B` · [Dataset](https://huggingface.co/datasets/MedGUIDE/MedGUIDE-MCQA-8K)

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

- 2025-04-07 · [Do Large Language Models Truly Grasp Addition? A Rule-Focused Diagnostic Using Two-Integer Arithmetic](https://arxiv.org/abs/2504.05262)<br>
  借助交换律、数字符号重映射和长度变化，诊断模型能否在表面形式变化时保持加法规则。<br>
  规则归纳与交互发现 · `B` `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.681/) · [GitHub](https://github.com/kuri-leo/llm-arithmetic-diagnostic)

- 2025-04 · **DEFREASING** · [Evaluating Defeasible Reasoning in LLMs with DEFREASING](https://aclanthology.org/2025.naacl-long.529/)<br>
  以泛称句为可撤销规则，检验属性继承与例外信息如何影响子类和个体结论。<br>
  默认、例外与义务逻辑 · `B` · NAACL 2025

- 2025-04 · **Code4Logic** · [Few-Shot Natural Language to First-Order Logic Translation via Code Generation](https://aclanthology.org/2025.naacl-long.547/)<br>
  在少样本示范中插入代码片段作为中介，帮助模型将自然语言条件翻译为一阶逻辑。<br>
  形式逻辑与语义转换 · `M` · NAACL 2025

- 2025-04 · [From Reasoning to Learning: A Survey on Hypothesis Discovery and Rule Learning with Large Language Models](https://arxiv.org/abs/2505.21935)<br>
  从假设生成、应用和验证梳理大模型如何在溯因、演绎与归纳之间切换。<br>
  规则归纳与交互发现 · `S` · [TMLR 2025](https://openreview.net/pdf?id=d7W38UzUg0)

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

- 2025-03-17 · **CodeSeq** · [Code-Driven Inductive Synthesis: Enhancing Reasoning Abilities of Large Language Models with Sequences](https://arxiv.org/abs/2503.13109)<br>
  把数列规律归纳转化成代码求解通项的任务，利用单元测试提供逐例监督信号。<br>
  规则归纳与交互发现 · `M`

- 2025-03-14 · **RGF** · [Rule-Guided Feedback: Enhancing Reasoning by Enforcing Rule Adherence in Large Language Models](https://arxiv.org/abs/2503.11336)<br>
  通过规则反馈与主动澄清循环，训练或引导模型逐项改进对任务规则的遵循。<br>
  显式规则与多步执行 · `M`

- 2025-03-11 · **SOPBench** · [SOPBench: Evaluating Language Agents at Following Standard Operating Procedures and Constraints](https://arxiv.org/abs/2503.08669)<br>
  在七类客服可执行环境中生成并核验测试案例，检查工具使用是否符合流程约束。<br>
  智能体、流程与政策合规 · `B` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.936/) · [GitHub](https://github.com/Leezekun/SOPBench)

- 2025-03-10 · **EditLord** · [EditLord: Learning Code Transformation Rules for Code Editing](https://arxiv.org/abs/2504.15284)<br>
  从成对代码样例归纳可复用的变换规则，再将规则实例化用于微调或迭代编辑。<br>
  规则归纳与交互发现 · `M` · [ICML 2025](https://proceedings.mlr.press/v267/li25al.html)

- 2025-03-02 · [Evidence of conceptual mastery in the application of rules by Large Language Models](https://arxiv.org/abs/2503.00992)<br>
  设置规则字面意义与制定目的相冲突的情景，对照人类与语言模型判断。<br>
  显式规则与多步执行 · `D`

### 2025-02

- 2025-02-27 · [Emergent Symbolic Mechanisms Support Abstract Reasoning in Large Language Models](https://arxiv.org/abs/2502.20332)<br>
  在 Llama 3 70B 中定位把符号抽象、序列归纳与变量值检索串联起来的注意力头。<br>
  规则归纳与交互发现 · `D` · [ICML 2025](https://proceedings.mlr.press/v267/yang25c.html)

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

- 2025-02-24 · [Intermediate Languages Matter: Formal Choice Drives Neurosymbolic LLM Reasoning](https://arxiv.org/abs/2502.17216)<br>
  固定自然语言任务并切换四种形式语言，分解中间表示对语法有效性和语义正确性的影响。<br>
  形式逻辑与语义转换 · `D`

- 2025-02-24 · **Logic Haystacks** · [Logic Haystacks: Probing LLMs Long-Context Logical Reasoning (Without Easily Identifiable Unrelated Padding)](https://arxiv.org/abs/2502.17169)<br>
  生成含至多 2,048 个子句并配有一阶逻辑形式的长文本，要求模型定位证据和检测矛盾。<br>
  形式逻辑与语义转换 · `B` · [EACL 2026](https://aclanthology.org/2026.eacl-short.3/)

- 2025-02-24 · [Towards Robust Legal Reasoning: Harnessing Logical LLMs in Law](https://arxiv.org/abs/2502.17638)<br>
  在保险理赔案例中比较直接作答、自由编码和引导式合同规则形式化，判断索赔是否属于承保范围。<br>
  法律条款与法定推理 · `M`

- 2025-02-22 · **Robust Rule Induction / SRR** · [Patterns Over Principles: The Fragility of Inductive Reasoning in LLMs under Noisy Observations](https://arxiv.org/abs/2502.16169)<br>
  引入带噪示例，分别测量答案准确率与规则一致性，用多样化采样和执行反馈修订假设。<br>
  规则归纳与交互发现 · `B` `M` `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1006/) · [GitHub](https://github.com/lcy2723/Robust-Rule-Induction)

- 2025-02-21 · [Empowering LLMs with Logical Reasoning: A Comprehensive Survey](https://arxiv.org/abs/2502.15652)<br>
  梳理提升大模型逻辑推理的方法与基准，按蕴含、否定和传递等关系讨论一致性。<br>
  形式逻辑与语义转换 · `S` · [IJCAI 2025](https://ijcai.org/proceedings/2025/1155)

- 2025-02-20 · **InductionBench** · [InductionBench: LLMs Fail in the Simplest Complexity Class](https://arxiv.org/abs/2502.15823)<br>
  按次正则函数层级控制字符串变换的复杂度，观察模型能否从示例恢复简单变换规则。<br>
  规则归纳与交互发现 · `B` · [ACL 2025](https://aclanthology.org/2025.acl-long.1287/) · [GitHub](https://github.com/Wenyueh/inductive_reasoning_benchmark)

- 2025-02-20 · **Logic-RL** · [Logic-RL: Unleashing LLM Reasoning with Rule-Based Reinforcement Learning](https://arxiv.org/abs/2502.14768)<br>
  在骑士与无赖逻辑题上用可验证奖励训练，约束输出并检查结论。<br>
  逻辑谜题与约束满足 · `M` · [GitHub](https://github.com/Unakar/Logic-RL)

- 2025-02-20 · [On the logical skills of large language models: evaluations using arbitrarily complex first-order logic problems](https://arxiv.org/abs/2502.14180)<br>
  生成复杂度可控的一阶逻辑集合论命题，用真假判定测试推理规划能力。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/bkuckuck/logical-skills-of-llms)

- 2025-02-17 · **Logic.py** · [Logic.py: Bridging the Gap between LLMs and Constraint Solvers](https://arxiv.org/abs/2502.15776)<br>
  把斑马谜题转换成可执行约束表示，用外部求解器搜索满足全部线索的赋值。<br>
  逻辑谜题与约束满足 · `M`

- 2025-02-16 · **LogiDynamics** · [LogiDynamics: Unraveling the Dynamics of Inductive, Abductive and Deductive Logical Inferences in LLM Reasoning](https://arxiv.org/abs/2502.11176)<br>
  在类比题上控制模态、难度和答案形式，对比直接归纳与先溯因再演绎的推理流程。<br>
  规则归纳与交互发现 · `B` `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1045/) · [GitHub](https://github.com/HKUST-KnowComp/LogiDynamics)

- 2025-02-15 · **NitiBench** · [NitiBench: A Comprehensive Study of LLM Framework Capabilities for Thai Legal Question Answering](https://arxiv.org/abs/2502.10868)<br>
  以泰国金融法与真实税法案例评估分条检索、交叉引用和长上下文对法规问答的影响。<br>
  法律条款与法定推理 · `B` · [GitHub](https://github.com/vistec-ai/nitibench) · [Dataset](https://huggingface.co/datasets/VISAI-AI/nitibench)

- 2025-02-14 · **MIR-Bench** · [MIR-Bench: Can Your LLM Recognize Complicated Patterns via Many-Shot In-Context Reasoning?](https://arxiv.org/abs/2502.09933)<br>
  用长上下文中大量输入输出示例测试模型能否归纳同一潜在函数并预测新样例。<br>
  规则归纳与交互发现 · `B` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/796076672b00f54fb01d05a2e5fde363-Abstract-Datasets_and_Benchmarks_Track.html) · [GitHub](https://github.com/KaiYan289/MIR-Bench)

- 2025-02-13 · [Logical Reasoning in Large Language Models: A Survey](https://arxiv.org/abs/2502.09100)<br>
  按演绎、归纳、溯因与类比分解大模型逻辑推理，比较基准、训练和推理增强技术。<br>
  形式逻辑与语义转换 · `S`

- 2025-02-10 · **ProverQA / ProverGen** · [Large Language Models Meet Symbolic Provers for Logical Reasoning Evaluation](https://arxiv.org/abs/2502.06563)<br>
  结合语言模型与符号证明器生成多样的一阶逻辑问题及有证明依据的中间推导。<br>
  演绎证明与逐步验证 · `B` `M` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/862819c227b16f9af64dd6ad6cfdf275-Abstract-Conference.html) · [GitHub](https://github.com/opendatalab/ProverGen)

- 2025-02-09 · **ARISE** · [ARISE: Iterative Rule Induction and Synthetic Data Generation for Text Classification](https://arxiv.org/abs/2502.05923)<br>
  从句法片段归纳文本分类规则，让规则筛选与合成数据生成相互迭代。<br>
  规则归纳与交互发现 · `M` · [NAACL Findings 2025](https://aclanthology.org/2025.findings-naacl.359/)

- 2025-02-05 · **SymAgent** · [SymAgent: A Neural-Symbolic Self-Learning Agent Framework for Complex Reasoning over Knowledge Graphs](https://arxiv.org/abs/2502.03283)<br>
  让规划器从知识图谱归纳符号规则以分解问题，执行器再结合图谱和文档补足证据。<br>
  知识图谱与规则挖掘 · `M` · [WWW 2025](https://doi.org/10.1145/3696410.3714768)

- 2025-02-04 · [Investigating the Robustness of Deductive Reasoning with Large Language Models](https://arxiv.org/abs/2502.04352)<br>
  生成七组含噪声或反事实陈述的扰动数据，对比直接推理与自动形式化方法的鲁棒性。<br>
  形式逻辑与语义转换 · `B` `D` · [ECAI 2025](https://doi.org/10.3233/FAIA251007)

- 2025-02-03 · **ZebraLogic** · [ZebraLogic: On the Scaling Limits of LLMs for Logical Reasoning](https://arxiv.org/abs/2502.01100)<br>
  由约束满足问题生成逻辑网格题，按搜索空间与复杂度检查推理扩展性。<br>
  逻辑谜题与约束满足 · `B` `D` · [ICML 2025](https://proceedings.mlr.press/v267/lin25i.html) · [Dataset](https://huggingface.co/datasets/allenai/ZebraLogicBench)

### 2025-01

- 2025-01-31 · **Neurosymbolic LLM** · [Improving Rule-based Reasoning in LLMs using Neurosymbolic Representations](https://arxiv.org/abs/2502.01657)<br>
  将隐藏状态编码为神经符号向量，执行规则变换并把解码结果并回模型。<br>
  显式规则与多步执行 · `M` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1556/) · [Neurosymbolic-LLM](https://github.com/vdhanraj/Neurosymbolic-LLM) · [Symbolic-Math-Dataset](https://github.com/vdhanraj/Symbolic-Math-Dataset)

- 2025-01-28 · **SSV** · [Instantiation-based Formalization of Logical Reasoning Tasks using Language Models and Logical Solvers](https://arxiv.org/abs/2501.16961)<br>
  让模型为抽象逻辑式生成具体实例并交给求解器检验，用实例反查形式化过程的语义错误。<br>
  形式逻辑与语义转换 · `M` · [IJCAI 2025](https://ijcai.org/proceedings/2025/516)

- 2025-01-24 · **JustLogic** · [JustLogic: A Comprehensive Benchmark for Evaluating Deductive Reasoning in Large Language Models](https://arxiv.org/abs/2501.14851)<br>
  合成词汇、句法和论证结构可变的命题逻辑任务，降低先验知识对推导的影响。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/michaelchen-lab/JustLogic)

- 2025-01-24 · **VERUS-LM** · [VERUS-LM: a Versatile Framework for Combining LLMs with Symbolic Reasoning](https://arxiv.org/abs/2501.14540)<br>
  把领域知识与具体查询分开编码，让通用提示和符号求解器支持多种推断。<br>
  形式逻辑与语义转换 · `M` · [ICLP 2025](https://doi.org/10.4204/eptcs.439.5)

- 2025-01-20 · **LDPC** · [Few-shot Policy (de)composition in Conversational Question Answering](https://arxiv.org/abs/2501.11335)<br>
  将政策拆为子问题和逻辑图，从对话中确定条件真值，再推断合规状态与待澄清信息。<br>
  智能体、流程与政策合规 · `M`

- 2025-01-20 · **SR-FoT** · [SR-FoT: A Syllogistic-Reasoning Framework of Thought for Large Language Models Tackling Knowledge-based Reasoning Tasks](https://arxiv.org/abs/2501.11599)<br>
  引导模型从问题解释中提出大前提，按三段论组织知识调用和后续演绎。<br>
  三段论与内容偏差 · `M` · [AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/download/33666/35821) · [GitHub](https://github.com/RodeWayne/SR-FoT)

- 2025-01 · **UniADILR** · [Evaluating Generalization Capability of Language Models across Abductive, Deductive and Inductive Logical Reasoning](https://aclanthology.org/2025.coling-main.330/)<br>
  在共享逻辑成分的归纳、演绎和溯因任务上测试跨推理类型与未见规则泛化。<br>
  规则归纳与交互发现 · `B` · COLING 2025 · [GitHub](https://github.com/YuSheng-00/UniADILR)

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

- 2024-12-20 · [Can Input Attributions Explain Inductive Reasoning in In-Context Learning?](https://arxiv.org/abs/2412.15628)<br>
  让大多数示例同时符合多个规则，检验归因方法能否找出唯一消除歧义的关键示例。<br>
  规则归纳与交互发现 · `B` `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1092/) · [GitHub](https://github.com/muyo8692/input-attribution-icl)

- 2024-12-18 · **Mixture of Concepts** · [Generating Diverse Hypotheses for Inductive Reasoning](https://arxiv.org/abs/2412.13422)<br>
  先生成不同概念再提出规则假设，减少独立采样反复产生语义相同候选的情况。<br>
  规则归纳与交互发现 · `M` · [NAACL 2025](https://aclanthology.org/2025.naacl-long.429/)

- 2024-12-18 · **MetaRuleGPT** · [MetaRuleGPT: Recursive Numerical Reasoning of Language Models Trained with Simple Rules](https://arxiv.org/abs/2412.13536)<br>
  学习简单数值规则及其递归组合，检验规则在新计算中的复用。<br>
  显式规则与多步执行 · `M`

- 2024-12-18 · [On the Role of Model Prior in Real-World Inductive Reasoning](https://arxiv.org/abs/2412.13645)<br>
  通过删除示例与翻转标签，区分模型先验和上下文证据对自然语言假设生成的贡献。<br>
  规则归纳与交互发现 · `D` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.534/)

- 2024-12-12 · **RuleArena** · [RuleArena: A Benchmark for Rule-Guided Reasoning with LLMs in Real-World Scenarios](https://arxiv.org/abs/2412.08972)<br>
  在航空行李、NBA 交易和税务文本上分别考察定位适用规则、组合条件与计算数值。<br>
  显式规则与多步执行 · `B` `D` · [ACL 2025](https://aclanthology.org/2025.acl-long.27/) · [GitHub](https://github.com/SkyRiver-2000/RuleArena)

- 2024-12-09 · [Inductive Linguistic Reasoning with Large Language Models](https://arxiv.org/abs/2412.17819)<br>
  根据种子例句生成类比示例，帮助模型从低资源语言谜题中推断语法规律。<br>
  规则归纳与交互发现 · `M` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.1171/)

- 2024-12-07 · **Black Swan** · [Black Swan: Abductive and Defeasible Video Reasoning in Unpredictable Events](https://arxiv.org/abs/2412.05725)<br>
  要求多模态模型解释意外视频事件，并根据后续证据修订早期推断。<br>
  溯因与缺失前提 · `B` · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/papers/Chinchure_Black_Swan_Abductive_and_Defeasible_Video_Reasoning_in_Unpredictable_Events_CVPR_2025_paper.pdf)

- 2024-12 · [A Closer Look at Tool-based Logical Reasoning with LLMs: The Choice of Tool Matters](https://aclanthology.org/2024.alta-1.4/)<br>
  对比不同符号求解器及其输入语言，检查神经符号推断表现有多少取决于工具选择。<br>
  形式逻辑与语义转换 · `D` · ALTA 2024

- 2024-12 · [A Novel Multi-Step Prompt Approach for LLM-based Q&As on Banking Supervisory Regulation](https://aclanthology.org/2024.clicit-1.59/)<br>
  逐步补充监管上下文，再由模型分析银行监管条文中的报告义务并生成回答。<br>
  智能体、流程与政策合规 · `M` · CLiC-it 2024

### 2024-11

- 2024-11-26 · [Meaningless is better: hashing bias-inducing words in LLM prompts improves performance in logical reasoning and statistical learning](https://arxiv.org/abs/2411.17304)<br>
  用无意义标识符掩去可能诱发偏差的词，检验外部知识线索对逻辑判断的干扰。<br>
  形式逻辑与语义转换 · `M` `D`

- 2024-11-06 · [A Implies B: Circuit Analysis in LLMs for Propositional Logical Reasoning](https://arxiv.org/abs/2411.04105)<br>
  在需要组合多条事实的最小命题任务中定位模型回路，检验推理子步骤是否沿网络层依次完成。<br>
  演绎证明与逐步验证 · `D`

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

- 2024-10-30 · **Knights and Knaves** · [On Memorization of Large Language Models in Logical Reasoning](https://arxiv.org/abs/2410.23123)<br>
  动态生成骑士与无赖谜题，用轻微改写测量模型记忆训练实例和泛化推理的差异。<br>
  形式逻辑与语义转换 · `B` `D` · [IJCNLP-AACL 2025](https://aclanthology.org/2025.ijcnlp-long.148/) · [Project](https://memkklogic.github.io)

- 2024-10-29 · **LINA** · [Leveraging LLMs for Hypothetical Deduction in Logical Inference: A Neuro-Symbolic Approach](https://arxiv.org/abs/2410.21779)<br>
  由模型抽取命题并执行假设演绎，减少对外部逻辑求解器的依赖。<br>
  形式逻辑与语义转换 · `M` · [GitHub](https://github.com/wufeiwuwoshihua/nshy)

- 2024-10-22 · [Learning Mathematical Rules with Large Language Models](https://arxiv.org/abs/2410.16973)<br>
  以分配律和方程化简等规则合成微调数据，测试模型能否把所学规则迁移到应用题。<br>
  规则归纳与交互发现 · `M` `D` · [NeurIPS MATH-AI Workshop 2024](https://openreview.net/pdf?id=tIlDF5B6T4)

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

- 2024-10-10 · **Divide and Translate** · [Divide and Translate: Compositional First-Order Logic Translation and Verification for Complex Logical Reasoning](https://arxiv.org/abs/2410.08047)<br>
  按逻辑依赖分解复杂语句并组合一阶逻辑子式，再以两类验证算法筛选译法。<br>
  形式逻辑与语义转换 · `M` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3e592c571de69a43d7a870ea89c7e33a-Abstract-Conference.html)

- 2024-10-10 · **Mars / Induction from Reflection** · [Mars: Situated Inductive Reasoning in an Open-World Environment](https://arxiv.org/abs/2410.08126)<br>
  改变游戏环境中的生存与任务依赖规则，要求模型从交互轨迹反思归纳并据此决策。<br>
  规则归纳与交互发现 · `B` `M` · [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/1fb6d0b52f5e41b11392841a66dbfe7d-Abstract.html) · [GitHub](https://github.com/XiaojuanTang/Mars)

- 2024-10-09 · **KOR-Bench** · [KOR-Bench: Benchmarking Language Models on Knowledge-Orthogonal Reasoning Tasks](https://arxiv.org/abs/2410.06526)<br>
  在运算、逻辑、密码题、谜题和反事实任务中用新规则减少对领域知识的依赖。<br>
  显式规则与多步执行 · `B` · [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c6f5851a0d9cb435ed8b50e87bd6a257-Abstract-Conference.html) · [Project](https://kor-bench.github.io/)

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

- 2024-08-28 · **LogicGame** · [LogicGame: Benchmarking Rule-Based Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2408.15778)<br>
  用明确的游戏规则分别评估模型执行既定步骤与规划可行步骤的能力。<br>
  显式规则与多步执行 · `B` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.77/) · [GitHub](https://github.com/Hypatiaalegra/LogicGame-Data)

- 2024-08-26 · **SayRea** · [Say Your Reason: Extract Contextual Rules In Situ for Context-aware Service Recommendation](https://arxiv.org/abs/2408.13977)<br>
  在用户交互中提取个性化的情境条件和偏好规则，应用于服务推荐。<br>
  规则归纳与交互发现 · `M`

- 2024-08-24 · **Symbolic Working Memory** · [Symbolic Working Memory Enhances Language Models for Complex Rule Application](https://arxiv.org/abs/2408.13654)<br>
  将规则和已知事实同时存为符号与自然语言形式，逐步匹配可用前提并写回新事实。<br>
  显式规则与多步执行 · `M` · [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.974/) · [GitHub](https://github.com/SiyuanWangw/RuleApplication)

- 2024-08-19 · **RULEARN / IDEA** · [IDEA: Enhancing the Rule Learning Ability of Large Language Model Agent through Induction, Deduction, and Abduction](https://arxiv.org/abs/2408.10455)<br>
  在交互任务中先溯因提出假设，再演绎制定验证计划，并用新观测归纳修订规则。<br>
  规则归纳与交互发现 · `B` `M` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.698/) · [GitHub](https://github.com/KaiyuHe998/RULEARN_IDEA)

- 2024-08-16 · [Reasoning Circuits in Language Models: A Mechanistic Interpretation of Syllogistic Inference](https://arxiv.org/abs/2408.08590)<br>
  用两种干预方法研究三段论中抑制中项的回路，并检验编码常识的注意力头如何影响结论。<br>
  三段论与内容偏差 · `D` · [ACL Findings 2025](https://aclanthology.org/2025.findings-acl.525/) · [GitHub](https://github.com/neuro-symbolic-ai/Mechanistic-Interpretation-Syllogism)

- 2024-08-14 · **ONSEP** · [ONSEP: A Novel Online Neural-Symbolic Framework for Event Prediction Based on Large Language Model](https://arxiv.org/abs/2408.07840)<br>
  从实时事件动态挖掘因果规则，并结合长短期历史增强语言模型的时序图谱预测。<br>
  知识图谱与规则挖掘 · `M` · [ACL Findings 2024](https://aclanthology.org/2024.findings-acl.378/) · [GitHub](https://github.com/aqSeabiscuit/ONSEP)

- 2024-08-11 · [Neurosymbolic Methods for Rule Mining](https://arxiv.org/abs/2408.05773)<br>
  概述归纳逻辑程序、路径采样与神经符号规则挖掘，并专门讨论大语言模型辅助规则学习。<br>
  知识图谱与规则挖掘 · `S` · [FAIA 2025](https://doi.org/10.3233/FAIA250224)

- 2024-08-10 · **Chain of Condition** · [Chain of Condition: Construct, Verify and Solve Conditions for Conditional Question Answering](https://arxiv.org/abs/2408.05442)<br>
  显式构造文档中各条件的逻辑关系，逐一核验已知条件并求解表达式，指出回答还缺哪些信息。<br>
  智能体、流程与政策合规 · `M` · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.968/) · [GitHub](https://github.com/Infinite-set/Chain-of-Condition)

- 2024-08-08 · **NeuBAROCO** · [Exploring Reasoning Biases in Large Language Models Through Syllogism: Insights from the NeuBAROCO Dataset](https://arxiv.org/abs/2408.04403)<br>
  用源自心理学实验的英日双语三段论，比较模型与人类的信念偏差及其他错误。<br>
  三段论与内容偏差 · `B` `D` · [ACL Findings 2024](https://aclanthology.org/2024.findings-acl.950/) · [GitHub](https://github.com/kmineshima/NeuBAROCO)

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

- 2024-07-06 · **LogicVista** · [LogicVista: Multimodal LLM Logical Reasoning Benchmark in Visual Contexts](https://arxiv.org/abs/2407.04973)<br>
  在视觉情境中构造覆盖五类逻辑任务的选择题，测试多模态模型联合识别信息和推断结论的能力。<br>
  形式逻辑与语义转换 · `B` · [GitHub](https://github.com/Yijia-Xiao/LogicVista)

- 2024-07-04 · **ZPS** · [Solving Zebra Puzzles Using Constraint-Guided Multi-Agent Systems](https://arxiv.org/abs/2407.03956)<br>
  多智能体把斑马谜题的线索交给证明器，再由自动评分器核对网格。<br>
  逻辑谜题与约束满足 · `M`

- 2024-07 · [大模型逻辑推理研究综述(Survey on Logical Reasoning of Large Pre-trained Language Models)](https://aclanthology.org/2024.ccl-2.3/)<br>
  中文综述按任务与推断类型整理评测数据，并比较预训练、指令微调、解码及神经符号方法。<br>
  形式逻辑与语义转换 · `S` · CCL 2024

### 2024-06

- 2024-06-30 · **KnowReason / Chain-of-Knowledge** · [Chain-of-Knowledge: Integrating Knowledge Reasoning into Large Language Models by Learning from Knowledge Graphs](https://arxiv.org/abs/2407.00653)<br>
  从图谱挖掘规则构造 KnowReason，再以试错训练缓解模型过拟合已有规则的问题。<br>
  知识图谱与规则挖掘 · `B` `M`

- 2024-06-26 · [Categorical Syllogisms Revisited: A Review of the Logical Reasoning Abilities of LLMs for Analyzing Categorical Syllogism](https://arxiv.org/abs/2406.18762)<br>
  从三段论的式与格复核已有数据集的结构覆盖，讨论量词解释错误如何影响有效性判断。<br>
  三段论与内容偏差 · `S` · [NLP4Science 2024](https://aclanthology.org/2024.nlp4science-1.20/)
