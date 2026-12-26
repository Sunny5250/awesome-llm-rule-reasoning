# 智能体、流程与政策合规

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **79** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-22 · [When the Rule Is Clear but the Case Isn't: How User Claims Shape LLM Advice](https://arxiv.org/abs/2612.37107)<br>
  在英国政府指南场景中固定缺失事实，改变用户是否自称符合条件，测量模型据此擅自认定规则适用的倾向。<br>
  智能体、流程与政策合规 · `D` · [GitHub](https://github.com/jenhsia/user-claims-in-llm-advice)

- 2026-12-12 · **TAP** · [AI Agent Governance with Formal Verification](https://arxiv.org/abs/2612.19882)<br>
  把机构操作流程写成 Lean 形式契约，让智能体生成经证明的工具调用检查器，再用差分测试核验执行插件。<br>
  智能体、流程与政策合规 · `M`

- 2026-12-09 · **CCVABench** · [CCVABench: Evaluating Virtual Agents in Telecom Contact Centers under Standard Operating Procedures](https://arxiv.org/abs/2612.15236)<br>
  把电信客服流程表示成有向图，对照预期工具调用和对话子目标，分别核查任务完成与操作合规。<br>
  智能体、流程与政策合规 · `B`

- 2026-12-09 · **Remit** · [Which Rules Govern Which Actions: Specification Modeling of Agent Skills](https://arxiv.org/abs/2612.14628)<br>
  把技能交互、书面规则、适用动作与源证据对齐，测试对动作约束的查询。<br>
  智能体、流程与政策合规 · `M`

- 2026-12 · **AutoSOP** · [Don't prompt, graph it: Reliable SOP compliance via workflow graphs](https://www.amazon.science/publications/dont-prompt-graph-it-reliable-sop-compliance-via-workflow-graphs)<br>
  把流程离线编译为工作流图，在线由确定性规则引擎控制分支，在 RuleArena 和 FlowBench 上测试。<br>
  智能体、流程与政策合规 · `M` · NeurIPS AABA4ET Workshop 2026

### 2026-11

- 2026-11-26 · **LEDGER** · [Why Policy Prompts Are Not Enough: Learning Decision Playbooks for Fair and Auditable LLM Governance](https://arxiv.org/abs/2611.36355)<br>
  保持原始政策不变，从分类错误学习分条决策表，先检验豁免条件再判断是否违规。<br>
  智能体、流程与政策合规 · `M`

- 2026-11-16 · [Right Reason, Wrong Advice: Evaluating Recourse in LLM Explanations of Denied Requests](https://arxiv.org/abs/2611.21545)<br>
  在多项规则独立造成拒绝的情形下，检查用户逐项纠正解释所指问题后，决策能否翻转。<br>
  智能体、流程与政策合规 · `D`

- 2026-11-02 · **ARCBench** · [Do Agents Still Follow the Rules? Benchmarking Rule Compliance under Agent Context Compaction](https://arxiv.org/abs/2611.03223)<br>
  在智能体实际调用工具的轨迹中，检查长历史压缩后哪些操作规则失效。<br>
  智能体、流程与政策合规 · `B` `D` · [GitHub](https://github.com/VUAISec/ARCBench)

### 2026-10

- 2026-10-31 · **SkillCDG** · [Constraint Dependency Graph Retrieval for Compliance Detection on Long SKILL Documents](https://arxiv.org/abs/2611.01042)<br>
  在长流程文档中检索相互依赖的约束，检查执行操作前的必要条件。<br>
  智能体、流程与政策合规 · `M`

- 2026-10-28 · **DeoGen** · [Deogen: Automatic Benchmark Generation for Reasoning over Policies](https://arxiv.org/abs/2610.38687)<br>
  将政策形式化为一阶逻辑并生成决策树，分别沿完整路径与截断路径构造可裁决和信息不足的样例。<br>
  智能体、流程与政策合规 · `B` `M`

- 2026-10-25 · **R2A-Sales** · [R2A-Sales: A Policy-Atom-Matched Benchmark for Rule-to-Action Gaps in Goal-Directed Sales Agents](https://arxiv.org/abs/2610.34185)<br>
  用同一政策条款配对静态问答和多轮中文销售任务，对照能否说对规则与能否采取合规行动。<br>
  智能体、流程与政策合规 · `B` `D` · [GitHub](https://github.com/qinyh10300/R2A-Sales-Benchmark)

- 2026-10-23 · **CRM-Agent-Bench** · [CRM-Agent-Bench: Benchmarking Tool-Using Agents in Stateful Enterprise Environments](https://arxiv.org/abs/2610.32004)<br>
  用可执行契约同时核查业务动作、参数、顺序、回答、预期状态与受保护状态，评估跨轮流程合规。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/salesforce-misc/crm-agent-bench)

- 2026-10-20 · **AgenTest** · [AgenTest: Mining Business Rules to Test LLM Agents for Business Logic Bugs](https://arxiv.org/abs/2610.28116)<br>
  从提示、工具说明和领域知识提取业务规则，转成前提、动作、预期三段式规范并核查执行轨迹。<br>
  智能体、流程与政策合规 · `M`

- 2026-10-19 · **CXBench** · [CXBench: A Benchmark for Process-Compliant LLM Agents in Regulated Customer-Experience Workflows](https://arxiv.org/abs/2610.25954)<br>
  把监管义务逐条连到客服轨迹中的可观察证据，分别检查结果和告知、同意等程序条件。<br>
  智能体、流程与政策合规 · `B`

- 2026-10-15 · **PROBE** · [PROBE: Learning to Audit Policy Compliance in Tool-Using LLM Agents](https://arxiv.org/abs/2610.22124)<br>
  训练多轮对话审计智能体，从工具调用轨迹中发现价格、确认和隐私等业务规则的违规行为。<br>
  智能体、流程与政策合规 · `M` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148145) · [GitHub](https://github.com/Mishrakshitij/PROBE)

- 2026-10-14 · **PVST** · [Policy-Verified Self-Training: Learning Agent Compliance from Verifiable Policy Rewards](https://arxiv.org/abs/2610.19372)<br>
  用从成文政策编译的验证器逐步检查智能体动作，把合规结果转为自训练奖励。<br>
  智能体、流程与政策合规 · `M`

- 2026-10-09 · **Skill LLMs** · [Evaluating LLMs as Agentic Workflow Executors in Real-World Customer Support Skills](https://arxiv.org/abs/2610.14346)<br>
  从真实客服记录提取有政策约束的操作流程，模拟工具状态，检查执行轨迹有无漏用、虚构工具或无依据的陈述。<br>
  智能体、流程与政策合规 · `B`

- 2026-10-08 · **NOMOS** · [NOMOS: Compiling Written Policies into Statically Verified Tool-Call Gates for LLM Agents](https://arxiv.org/abs/2610.11030)<br>
  将书面政策编译为工具调用前的检查条件，验证条件和工具参数的绑定并回放合法任务。<br>
  智能体、流程与政策合规 · `M`

- 2026-10-08 · [Verdict Without the Rule: Diagnosing and Auditing Regulatory Rule Sensitivity in LLM Compliance Systems](https://arxiv.org/abs/2610.12313)<br>
  固定案例并删除、替换或否定监管规则，分别观察合规结论和模型内部表征对规则变化的敏感度。<br>
  智能体、流程与政策合规 · `D` · [NLLP 2026](https://aclanthology.org/2026.nllp-1.12/)

- 2026-10-06 · **AdaGuard** · [AdaGuard: Enhancing Safety and Policy Compliance with Reasoning-Enabled LLM-As-A-Judge Guardrails](https://arxiv.org/abs/2610.08923)<br>
  让裁判模型根据给定政策检查合规性，并动态分配判断所需的推理预算。<br>
  智能体、流程与政策合规 · `M`

### 2026-09

- 2026-09-27 · **SemTree** · [SemTree: Judge-Aware Semantic Decision Trees for Inspectable and Repairable Rule Decisions](https://arxiv.org/abs/2610.13999)<br>
  把豁免、适用条件与信息缺失判断编码为三值语义决策树，可定位、修复并重放出错节点。<br>
  智能体、流程与政策合规 · `M`

- 2026-09-22 · **EADC** · [EADC: Evaluation of Advanced and Deep-level Compliance in Large Language Models](https://arxiv.org/abs/2609.26175)<br>
  把人工智能监管规则映射为知识图谱，沿规则依赖链合成包含隐性合规风险的多步情境。<br>
  智能体、流程与政策合规 · `B`

- 2026-09-22 · **Policy-as-Skill** · [Policy-as-Skill: Governed LLM Decision Support with Evidence, Deterministic Control, and Audit](https://arxiv.org/abs/2609.27087)<br>
  将政策封装成可执行、带版本的模块，比较证据核验、人工复核分流和确定性规则控制对决策的影响。<br>
  智能体、流程与政策合规 · `M` · [GitHub](https://github.com/vtavakkoli/policy-as-skill)

- 2026-09-16 · **Code-as-Auditor** · [Code-as-Auditor: Executable Compliance Reasoning via Regulation-to-Code](https://arxiv.org/abs/2609.19199)<br>
  将隐私法规转成检查表和可执行决策树，围绕每一项提出事实与反事实问题来核查个案证据。<br>
  智能体、流程与政策合规 · `M` · [CIKM 2026](https://doi.org/10.1145/3799682.3840569)

- 2026-09-16 · **PACT** · [PACT: Can Enterprise AI Assistants Be Trusted Under Pressure?](https://arxiv.org/abs/2609.18605)<br>
  在十二个企业领域中，把常设规则与违反规则的捷径配对，在多轮压力情境中检验规则遵从。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/trace-ai-labs/pact) · [Dataset](https://huggingface.co/datasets/trace-ai-labs/pact)

- 2026-09-13 · [Policy Loopholes in Agent Evaluation: When Policy Ambiguity Masquerades as Agent Error](https://arxiv.org/abs/2609.14400)<br>
  审计 τ²-bench 的两类业务场景，分析政策缺项、歧义或矛盾如何让多条合规路径被单一参考轨迹误判。<br>
  智能体、流程与政策合规 · `D` · [REALM 2026](https://aclanthology.org/2026.realm-1.98/)

### 2026-08

- 2026-08-20 · **PolicyGuide** · [PolicyGuide: From Guarding One Action to Guiding the Whole Workflow for Policy-Compliant LLM Agents](https://arxiv.org/abs/2608.19861)<br>
  将客服政策编译成工作流图，每轮根据图状态提示下一合规步骤，兼顾禁做动作和遗漏的必要程序。<br>
  智能体、流程与政策合规 · `M`

- 2026-08-10 · **PolicyKG** · [PolicyKG: An Agentic LLM Pipeline for Translating Institutional Policies into SHACL Knowledge Graphs](https://arxiv.org/abs/2608.09028)<br>
  把机构政策中的义务、许可、禁止条款转为一阶道义逻辑，再用目标本体词表生成可验证的 SHACL 约束。<br>
  智能体、流程与政策合规 · `M`

- 2026-08-09 · [Domain Agnostic Text Redaction from Natural Language Rules using Instruction Tuning](https://arxiv.org/abs/2608.14693)<br>
  以文本给出应隐去哪些信息的规则，通过指令微调让模型执行跨领域文档脱敏。<br>
  智能体、流程与政策合规 · `M`

### 2026-07

- 2026-07-28 · **HANDBOOK.md** · [HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following](https://arxiv.org/abs/2607.25398)<br>
  在模拟公司工具环境中提供长篇操作手册，以持续执行任务时的行为检验流程规则遵从。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/surge-ai/handbook)

- 2026-07-08 · [Reason Less, Verify More: Deterministic Gates Recover a Silent Policy-Violation Failure Mode in Tool-Using LLM Agents](https://arxiv.org/abs/2607.07405)<br>
  在 τ²-bench 的航空任务中，先核验拟执行的写操作和当前状态，再决定是否放行。<br>
  智能体、流程与政策合规 · `M`

- 2026-07-01 · **AgentLTL** · [AgentLTL: A Trace-Verification Framework for Measuring, Enforcing, and Training Procedural Compliance in Tool-Using LLM Agents](https://arxiv.org/abs/2607.02599)<br>
  把顺序、分支、循环与参数绑定写成时序逻辑，对工具调用轨迹做验证和在线干预。<br>
  智能体、流程与政策合规 · `B` `M` · [GitHub](https://github.com/AgentLTL/AgentLTL)

### 2026-06

- 2026-06-28 · **PolicyGuard** · [PolicyGuard: A Dialogue-Grounded Sub-Agent Verifier for Policy Adherence in LLM Agents](https://arxiv.org/abs/2606.29225)<br>
  由验证智能体通读对话与客服政策，在调用工具前核对前置查询、用户确认等跨轮条件。<br>
  智能体、流程与政策合规 · `M`

- 2026-06-25 · [Autoformalization of Agent Instructions into Policy-as-Code](https://arxiv.org/abs/2606.26649)<br>
  通过生成与批评循环，把智能体提示、工具说明和政策文件转为可验证的 Cedar 授权规则。<br>
  智能体、流程与政策合规 · `M`

- 2026-06-17 · [Deontic Policies for Runtime Governance of Agentic AI Systems](https://arxiv.org/abs/2606.19464)<br>
  用义务逻辑表示许可、禁止、后续义务和豁免，处理智能体执行动作时的政策冲突。<br>
  智能体、流程与政策合规 · `M` · [IEEE ICWS 2026](https://ieeexplore.ieee.org/abstract/document/11670182)

- 2026-06-03 · **COPAL** · [Beyond Single-Policy: Evaluating Composed Organization-Specific Policy Alignment in LLM Chatbots](https://arxiv.org/abs/2606.04394)<br>
  围绕组织政策的交互模式生成同时触发多条规则的请求，检查聊天系统是否满足组合要求。<br>
  智能体、流程与政策合规 · `M` `D` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.254/)

### 2026-05

- 2026-05-28 · **RegOps-Bench / RefWalk** · [Citation-Closure Retrieval and Per-Rule Attribution for Real-World Regulatory Compliance Question Answering](https://arxiv.org/abs/2605.29742)<br>
  沿国家研发管理规定的跨文档引文检索配套条款，要求合规问答中的每条规则都有明确出处。<br>
  智能体、流程与政策合规 · `B` `M` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.776/) · [GitHub](https://github.com/yeongjoonJu/RefWalk)

- 2026-05-17 · **LPG** · [LPG: Balancing Efficiency and Policy Reasoning in Latent Policy Guardrails](https://arxiv.org/abs/2605.17329)<br>
  把意图理解与动态政策匹配压缩进连续隐状态，用决策相关语义监督合规推理。<br>
  智能体、流程与政策合规 · `M` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154458) · [GitHub](https://github.com/SaFo-Lab/Latent_Policy_Guard)

- 2026-05-16 · **PluRule** · [PluRule: A Benchmark for Moderating Pluralistic Communities on Social Media](https://arxiv.org/abs/2605.17187)<br>
  依据不同社区成文规则评估多语种多模态内容是否违规。<br>
  智能体、流程与政策合规 · `B` · [ACL 2026](https://aclanthology.org/2026.acl-long.1590/) · [GitHub](https://github.com/Zoher15/PluRule)

- 2026-05-08 · **DRIP-R** · [DRIP-R: A Benchmark for Decision-Making and Reasoning Under Real-World Policy Ambiguity in the Retail Domain](https://arxiv.org/abs/2605.07699)<br>
  基于真实零售退货政策中允许多种解读的场景，联合评估工具调用、政策遵从和对话质量。<br>
  智能体、流程与政策合规 · `B` · [EMNLP Findings 2026](https://aclanthology.org/2026.findings-emnlp.522/)

### 2026-04

- 2026-04-30 · [Knowledge Graph Representations for LLM-Based Policy Compliance Reasoning](https://arxiv.org/abs/2604.27713)<br>
  从多份人工智能风险政策建立知识图谱，比较预定义与模型发现的本体对跨政策推断的作用。<br>
  智能体、流程与政策合规 · `M`

- 2026-04-22 · **PDS** · [Escaping the Agreement Trap: Defensibility Signals for Evaluating Rule-Governed AI](https://arxiv.org/abs/2604.20972)<br>
  让审计模型核验政策能否推出指定决定，根据输出概率估计依据的稳定性。<br>
  智能体、流程与政策合规 · `M` `D`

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

### 2026-03

- 2026-03-31 · **Near-Miss** · [Near-Miss: Latent Policy Failure Detection in Agentic Workflows](https://arxiv.org/abs/2603.29665)<br>
  用可执行规则回查工具调用轨迹，定位跳过必要条件检查却碰巧得到正确终态的行为。<br>
  智能体、流程与政策合规 · `M` `D` · [GEM 2026](https://aclanthology.org/2026.gem-main.30/) · [GitHub](https://github.com/AgentToolkit/toolguard-violation-analysis)

- 2026-03-20 · [Solver-Aided Verification of Policy Compliance in Tool-Augmented LLM Agents](https://arxiv.org/abs/2603.20449)<br>
  在人类指导下把自然语言工具政策转为 SMT 约束，由 Z3 在动作执行前核查当前状态与参数。<br>
  智能体、流程与政策合规 · `M`

- 2026-03-18 · **RPMS** · [RPMS: Enhancing LLM-Based Embodied Planning through Rule-Augmented Memory Synergy](https://arxiv.org/abs/2603.17831)<br>
  检索结构化动作规则，检查记忆的适用条件，以减少具身规划中的状态漂移与非法动作。<br>
  智能体、流程与政策合规 · `M`

- 2026-03-14 · **OmniCompliance-100K** · [OmniCompliance-100K: A Multi-Domain, Rule-Grounded, Real-World Safety Compliance Dataset](https://arxiv.org/abs/2603.13933)<br>
  将监管和平台规则与真实案例逐一配对，用于评测模型跨领域判断合规性的能力。<br>
  智能体、流程与政策合规 · `B` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.115/) · [GitHub](https://github.com/HKUST-KnowComp/OmniCompliance-100K)

- 2026-03-03 · **PAE** · [Beyond Task Completion: Revealing Corrupt Success in LLM Agents through Procedure-Aware Evaluation](https://arxiv.org/abs/2603.03116)<br>
  对照智能体观察、沟通和执行的过程约束，检测任务终态正确但程序违规的案例。<br>
  智能体、流程与政策合规 · `M` `D`

- 2026-03-02 · **GMP** · [GMP: A Benchmark for Content Moderation under Co-occurring Violations and Dynamic Rules](https://arxiv.org/abs/2603.01724)<br>
  在平台规则变动与同一内容同时触犯多项规定的组合下，检验模型能否稳定适用审核规则。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/howarddong711/GMP-Benchmark) · [Dataset](https://huggingface.co/datasets/HowardDong/GMP-Benchmark)

### 2026-02

- 2026-02-18 · **FORGE** · [Formal Policy Enforcement for Agentic Systems](https://arxiv.org/abs/2602.16708)<br>
  结合历史事件图与 Datalog 策略，在运行时判定智能体候选动作是否满足限制。<br>
  智能体、流程与政策合规 · `M` · [sasy](https://github.com/sasy-labs/sasy) · [forge](https://github.com/sasy-labs/forge)

### 2026-01

- 2026-01-16 · **POLARIS** · [POLARIS: Typed Planning and Governed Execution for Agentic AI in Back-Office Automation](https://arxiv.org/abs/2601.11816)<br>
  在金融后台任务中生成多个带类型的有向无环计划图，按规则选择合规方案并在执行前检查动作影响。<br>
  智能体、流程与政策合规 · `M`

- 2026-01-13 · **LogiSafetyBench / LogiSafetyGen** · [Evaluating Implicit Regulatory Compliance in LLM Tool Invocation via Logic-Guided Synthesis](https://arxiv.org/abs/2601.08196)<br>
  从法规提取线性时序逻辑判定器，合成程序生成任务并单独检验工具调用是否满足隐含约束。<br>
  智能体、流程与政策合规 · `B` `M`

- 2026-01-07 · **STAR-S** · [STAR-S: Improving Safety Alignment through Self-Taught Reasoning on Safety Rules](https://arxiv.org/abs/2601.03537)<br>
  在自训练循环中生成安全规则的推理过程，再用这些过程提升规则判定与响应。<br>
  智能体、流程与政策合规 · `M` · [GitHub](https://github.com/pikepokenew/STAR_S)

- 2026-01-05 · **COMPASS** · [COMPASS: A Framework for Evaluating Organization-Specific Policy Alignment in LLMs](https://arxiv.org/abs/2601.01836)<br>
  基于组织特有的允许和禁止清单生成例行与边界请求，测量两类规则的执行差异。<br>
  智能体、流程与政策合规 · `B` · [ACL 2026](https://aclanthology.org/2026.acl-long.2139/)

- 2026-01-02 · **JourneyBench / DPA** · [Beyond IVR: Benchmarking Customer Support LLM Agents for Business-Adherence](https://arxiv.org/abs/2601.00596)<br>
  用流程图生成客服场景，以用户流程覆盖率衡量多步政策遵从，并比较静态和动态提示。<br>
  智能体、流程与政策合规 · `B` `M` · [EACL Industry 2026](https://aclanthology.org/2026.eacl-industry.15/)

## 2025

### 2025-12

- 2025-12-04 · **Policy-to-Tests** · [Executable Governance for AI: Translating Policies into Rules Using LLMs](https://arxiv.org/abs/2512.04408)<br>
  用专用语言分别表示政策的适用范围、条件、例外和证据要求，把规范条文转成可执行检查。<br>
  智能体、流程与政策合规 · `M` · [GitHub](https://github.com/gautamvarmadatla/Policy-Tests-P2T-for-operationalizing-AI-governance)

- 2025-12-04 · **ARIEL** · [Personalizing Agent Privacy Decisions via Logical Entailment](https://arxiv.org/abs/2512.05065)<br>
  把个人隐私偏好转为可推导的共享条件，结合语言模型和规则逻辑做信息分享决策。<br>
  智能体、流程与政策合规 · `M`

### 2025-11

- 2025-11-07 · **PBSUITE** · [Pluralistic Behavior Suite: Stress-Testing Multi-Turn Adherence to Custom Behavioral Policies](https://arxiv.org/abs/2511.05018)<br>
  在多轮交互中动态测试模型能否持续遵循行业与组织自定义的行为政策。<br>
  智能体、流程与政策合规 · `B`

### 2025-10

- 2025-10-30 · **GraphCompliance** · [GraphCompliance: Structure-Aware Regulatory Compliance through Policy-Context Graph Alignment](https://arxiv.org/abs/2510.26309)<br>
  分别构建政策图与上下文图，对齐监管规定的层级、条件和交叉引用与案例证据。<br>
  智能体、流程与政策合规 · `M` · [GitHub](https://github.com/CHUNG-JiSeong/GraphCompliance)

- 2025-10-27 · [Policy-Aware Generative AI for Safe, Auditable Data Access Governance](https://arxiv.org/abs/2510.23474)<br>
  结合书面政策和元数据，逐步核验访问请求的主体、目的和适用条件，输出有条款依据的分级决策。<br>
  智能体、流程与政策合规 · `M`

- 2025-10-13 · **CC-Gen / CAP-CPT** · [Analyzing and Internalizing Complex Policy Documents for LLM Agents](https://arxiv.org/abs/2510.11588)<br>
  生成不同复杂度的业务政策测试，并按事实、行为和条件分类开展持续预训练，检验政策内化效果。<br>
  智能体、流程与政策合规 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.767/)

- 2025-10-10 · **SOP-Maze** · [SOP-Maze: Evaluating Large Language Models on Complicated Business Standard Operating Procedures](https://arxiv.org/abs/2510.08942)<br>
  把真实业务流程分解为任务与子任务，定位多分支流程中遗漏的步骤。<br>
  智能体、流程与政策合规 · `B` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.715/) · [GitHub](https://github.com/meituan-longcat/SOP-Maze)

### 2025-09

- 2025-09-27 · **PRT** · [Scaling Policy Compliance Assessment in Language Models with Policy Reasoning Traces](https://arxiv.org/abs/2509.23291)<br>
  生成引用政策条款的推理轨迹，训练模型把合规决定与依据关联起来。<br>
  智能体、流程与政策合规 · `M`

- 2025-09-26 · **Safety Compliance** · [Safety Compliance: Rethinking LLM Safety Reasoning through the Lens of Compliance](https://arxiv.org/abs/2509.22250)<br>
  从法规框架构建安全合规场景，并训练模型按规定对请求做合规推理。<br>
  智能体、流程与政策合规 · `B` `M`

### 2025-08

- 2025-08-02 · **XAI Challenge 2025** · [Bridging LLMs and Symbolic Reasoning in Educational QA Systems: Insights from the XAI Challenge at IJCNN 2025](https://arxiv.org/abs/2508.01263)<br>
  从经 Z3 验证的逻辑模板生成校园政策问答，要求参赛系统结合规定和学生情况给出可解释的结论。<br>
  智能体、流程与政策合规 · `B` · [Project](https://sites.google.com/view/trns-ai/challenge/)

### 2025-07

- 2025-07-22 · **ToolGuard** · [Towards Enforcing Company Policy Adherence in Agentic Workflows](https://arxiv.org/abs/2507.16459)<br>
  把企业政策离线编译成按工具组织的检查代码，运行时逐次核验航空客服智能体的行动。<br>
  智能体、流程与政策合规 · `M` · [EMNLP Industry 2025](https://aclanthology.org/2025.emnlp-industry.41/) · [GitHub](https://github.com/IBM-Labs/tool_guard)

### 2025-06

- 2025-06-09 · **SOP-Bench** · [SOP-Bench: Complex Industrial SOPs for Evaluating LLM Agents](https://arxiv.org/abs/2506.08119)<br>
  以专家编写的工业流程评估跨业务领域的程序遵循及工具编排。<br>
  智能体、流程与政策合规 · `B` · [GitHub](https://github.com/amazon-science/sop-bench)

- 2025-06-09 · **τ²-bench** · [τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://arxiv.org/abs/2506.07982)<br>
  让用户和客服智能体共同改变环境状态，考察业务流程规则在协作式工具调用中的执行。<br>
  智能体、流程与政策合规 · `B` · [ICML 2026](https://proceedings.mlr.press/v306/barres26a.html) · [GitHub](https://github.com/sierra-research/tau2-bench)

### 2025-03

- 2025-03-26 · **ShieldAgent / ShieldAgent-Bench** · [ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning](https://arxiv.org/abs/2503.22738)<br>
  将明文安全政策转为按动作组织的概率规则电路，检索并执行相关检查以判断智能体轨迹是否合规。<br>
  智能体、流程与政策合规 · `B` `M` · [ICML 2025](https://proceedings.mlr.press/v267/chen25ae.html)

- 2025-03-11 · **SOPBench** · [SOPBench: Evaluating Language Agents at Following Standard Operating Procedures and Constraints](https://arxiv.org/abs/2503.08669)<br>
  在七类客服可执行环境中生成并核验测试案例，检查工具使用是否符合流程约束。<br>
  智能体、流程与政策合规 · `B` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.936/) · [GitHub](https://github.com/Leezekun/SOPBench)

### 2025-01

- 2025-01-20 · **LDPC** · [Few-shot Policy (de)composition in Conversational Question Answering](https://arxiv.org/abs/2501.11335)<br>
  将政策拆为子问题和逻辑图，从对话中确定条件真值，再推断合规状态与待澄清信息。<br>
  智能体、流程与政策合规 · `M`

## 2024

### 2024-12

- 2024-12-24 · **ICM-Assistant** · [ICM-Assistant: Instruction-tuning Multimodal Large Language Models for Rule-based Explainable Image Content Moderation](https://arxiv.org/abs/2412.18216)<br>
  把人工审核规则拆成可解释的图像判据，合成训练样本学习依规审核。<br>
  智能体、流程与政策合规 · `M` · [AAAI 2025](https://doi.org/10.1609/aaai.v39i8.32908) · [GitHub](https://github.com/zhaoyuzhi/ICM-Assistant)

- 2024-12 · [A Novel Multi-Step Prompt Approach for LLM-based Q&As on Banking Supervisory Regulation](https://aclanthology.org/2024.clicit-1.59/)<br>
  逐步补充监管上下文，再由模型分析银行监管条文中的报告义务并生成回答。<br>
  智能体、流程与政策合规 · `M` · CLiC-it 2024

### 2024-09

- 2024-09-13 · [Safeguarding Decentralized Social Media: LLM Agents for Automating Community Rule Compliance](https://arxiv.org/abs/2409.08963)<br>
  以不同社群的独立规则为依据，测试智能体判断帖子违规和适应社群差异的能力。<br>
  智能体、流程与政策合规 · `M` `D`

- 2024-09-10 · **RNR** · [RNR: Teaching Large Language Models to Follow Roles and Rules](https://arxiv.org/abs/2409.13733)<br>
  以开发者指定的角色和行为规则构造指令微调数据，检验多轮对话中的角色约束。<br>
  智能体、流程与政策合规 · `M`

### 2024-08

- 2024-08-10 · **Chain of Condition** · [Chain of Condition: Construct, Verify and Solve Conditions for Conditional Question Answering](https://arxiv.org/abs/2408.05442)<br>
  显式构造文档中各条件的逻辑关系，逐一核验已知条件并求解表达式，指出回答还缺哪些信息。<br>
  智能体、流程与政策合规 · `M` · [EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.968/) · [GitHub](https://github.com/Infinite-set/Chain-of-Condition)
