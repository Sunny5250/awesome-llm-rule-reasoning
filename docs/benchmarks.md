# 规则推理基准

[首页](../README.md) · [推理](reasoning.md) · [方法](methods.md) · [分析](analysis.md) · [归纳](induction.md) · [全部](all.md)

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- [CRRBench: Benchmarking LLMs on Rule-Conditioned Contract Risk Review](https://arxiv.org/abs/2612.38322) · [GitHub](https://github.com/TimeOverflow/CRRBench)<br>
  逐份审查合同，检验模型能否按条款识别风险及豁免情形。

- [Towards Optimal Rule-Compliant Legal Decisions: Pairing Large Language Models with Numerical Solvers](https://arxiv.org/abs/2612.38286)<br>
  将法律资源分配规则译为整数约束，检验方案是否合规且最优。

- [CausalNarrative: Benchmarking Counterfactual Reasoning in Large Language Models with Corresponding Rules and Narratives](https://arxiv.org/abs/2612.07472)<br>
  同一因果关系写成规则或故事，比较模型能否推出反事实结果。

### 2026-11

- [Can an LLM Reason Like a Lawyer? Benchmarking the ability of LLMs to map the facts of a case to the elements of the applicable legal rule](https://arxiv.org/abs/2611.37706) · [GitHub](https://github.com/archon159/LegalReasoningBench) · [数据](https://huggingface.co/datasets/archon159/LegalReasoningBench)<br>
  将法院认定的个案事实逐项对应到集会自由条款的法律要件。

- [Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Data](https://arxiv.org/abs/2611.33303)<br>
  按指定推理规则核验最短证明，生成无法绕过关键步骤的训练题。

- [Grading Executable Legal Rules Against Independent Records: Transitional Provisions and Korean SME Status](https://arxiv.org/abs/2611.24055) · [GitHub](https://github.com/nepersoned/lextemporis)<br>
  用企业实际披露记录检验模型编写的中小企业认定规则及过渡条款。

- [AuDiR: Diagnosing Audio Reasoning with Rule and Percept Interventions](https://arxiv.org/abs/2611.12478)<br>
  分别给出声音线索和判定规则，区分听错、缺少规则和用错规则。

- [Follow the Policy, Fail the Benchmark: Auditing and Revising Policy-Based Decision Benchmarks](https://arxiv.org/abs/2611.07042) · [GitHub](https://github.com/SugarRuy/BAR-Policy-Decision)<br>
  对照政策原文重算九个基准的答案，修正漏掉的条件和计分错误。

### 2026-10

- [Deogen: Automatic Benchmark Generation for Reasoning over Policies](https://arxiv.org/abs/2610.38687)<br>
  把政策转为决策树，沿完整和截断路径生成可裁决与信息不足的题目。

- [R2A-Sales: A Policy-Atom-Matched Benchmark for Rule-to-Action Gaps in Goal-Directed Sales Agents](https://arxiv.org/abs/2610.34185) · [GitHub](https://github.com/qinyh10300/R2A-Sales-Benchmark)<br>
  固定销售条款和个案事实，对比静态规则判断与实际操作是否合规。

- [RuleTrek: Benchmarking Agentic Rule Reasoning in Complex Scenarios](https://arxiv.org/abs/2610.19698) · [GitHub](https://github.com/yuan247/RuleTrek)<br>
  从多个文件收集案例事实，分别考查找条款和用条款。

- [Probing for Long-Horizon Deductive Reasoning Capabilities in Language Models with Prolog](https://arxiv.org/abs/2610.11592) · [GitHub](https://github.com/halnegheimish/ProloNg)<br>
  在长上下文中逐层增加 Prolog 规则链深度，测试模型能否持续推导。

- [InsClaimBench: Benchmarking Insurance Claim Adjudication Across the Decision Chain](https://arxiv.org/abs/2610.09671)<br>
  逐条核查保险理赔条件，检验事实变动能否正确传递至赔付金额。

- [RULE-EDIT: Benchmarking Rule-Level Knowledge Editing in Large Language Models](https://aclanthology.org/2026.findings-emnlp.1924/)<br>
  改写一条数学规则，检验模型能否用新规则重算实例。

- [Selective Compliance in Financial Rule Reasoning: A Solver-Verified Chinese Benchmark and Empirical Analysis](https://aclanthology.org/2026.finnlp-1.44/)<br>
  以形式逻辑核验金融新规下的答案，检验模型能否区分适用条款与干扰条款。

- [T2ER: A Chinese Benchmark for Text-to-Executable-Rule Generation in Medical Insurance](https://aclanthology.org/2026.emnlp-main.2165/) · [GitHub](https://github.com/YHJ1223/T2ER)<br>
  把医保条文译为可执行规则，利用合成病历核验判定结果。

### 2026-09

- [ArgGYM: A Procedural, Engine-Verified Benchmark for Structured Defeasible Reasoning](https://arxiv.org/abs/2609.38409) · [GitHub](https://github.com/ieddeveci/ArgGYM)<br>
  给论证设定严格规则与可撤销规则，检验反驳何时推翻原结论。

- [RGDT-Bench: Benchmarking LLM Reasoning for Rule-Governed Decisions and Their Justifications](https://arxiv.org/abs/2609.34455)<br>
  逐项核对决策依据，用条件级标注训练奖励模型。

- [GRACE: Grounded Adversarial Reasoning over Canadian Law](https://arxiv.org/abs/2609.23726)<br>
  基于加拿大联邦法律构造场景题，要求组合多项条文得出判断。

### 2026-08

- [DERELAB: Probing Defeasible Reasoning and Confirmation Bias in LLMs with a Generative Benchmark](https://arxiv.org/abs/2608.30413) · [GitHub](https://github.com/Jayanta47/DeReLab)<br>
  对默认规则和属性继承逐轮加入反证，观察模型是否撤回结论。

- [Benchmarking Clinical Decision Pathway Adherence in Large Language Models](https://arxiv.org/abs/2608.26592)<br>
  给出临床指南与病例，对照参考路径检查模型是否按条件选择分支。

- [RuleWeaver: Benchmarking Rule-Centered Scenario Reasoning for Large Language Models](https://arxiv.org/abs/2608.26832) · [GitHub](https://github.com/SharkSpicy-NLP/RuleWeaver)<br>
  将多条条件规则编成场景题，同时核对结论和模型选用的规则。

- [Beyond Factual Knowledge: Benchmarking and Learning Step-Level Procedural Rule Reasoning in Large Language Models](https://arxiv.org/abs/2608.22753) · [GitHub](https://github.com/SharkSpicy-NLP/Beyond-Factual-Knowledge)<br>
  在每一步重新检索可用规则，比较单条、并行和多跳执行。

- [Rule-Compliant Visual Spatial Planning for Multimodal Large Language Models](https://arxiv.org/abs/2608.20237) · [GitHub](https://github.com/oceanflowlab/RuleMaze)<br>
  在迷宫中加入陌生的通行规则，检查模型规划的每一步能否通行。

- [Benchmarking and Enhancing LLMs for Rule-Intensive Review of National Standard Documents](https://arxiv.org/abs/2608.06312)<br>
  按国家标准编写规则构造文档错误，让模型定位违规措辞与跨节冲突。

### 2026-07

- [HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following](https://arxiv.org/abs/2607.25398) · [GitHub](https://github.com/surge-ai/handbook)<br>
  改写员工手册中的门槛，检查智能体办理业务时是否按新条件行动。

- [Confidently Wrong: Exception Chain Collapse in Frontier LLM Rule Evaluation](https://arxiv.org/abs/2607.23386) · [GitHub](https://github.com/Aethis-ai/confidently-wrong-benchmark)<br>
  以资格审查测试嵌套例外，比较直接作答与求解器执行模型所写规则。

- [NormWorlds-CF: Solver-Verified Counterfactual Normative Reasoning with Metamorphic-Relation GRPO](https://arxiv.org/abs/2607.03957)<br>
  成对修改规范和事实，按两次裁决应否一致给强化学习奖励。

- [Assessing Rule Adherence of LLM Adjudicators in Call of Cthulhu TRPG](https://arxiv.org/abs/2607.02802) · [GitHub](https://github.com/answerrtx/CoC-Seduce)<br>
  按桌游规则判断哪些行动需要检定，再改变玩家措辞观察裁判是否改判。

- [Immediate Inference: The Missing Foundation in Large Language Model Logical Reasoning](https://aclanthology.org/2026.acl-long.808/)<br>
  给出命题换位规则，检查模型能否区分有效变换和无效变换。

### 2026-06

- [HOLogicBench: Evaluating Higher-Order Logical Reasoning in LLMs](https://arxiv.org/abs/2606.23238) · [GitHub](https://github.com/wuyucheng2002/HOLMES)<br>
  在法律与金融案例中检验模型如何处理例外、规则优先级和高阶规则。

- [QMFOL: Benchmarking Large Language Model Reasoning via Quantifiable Monadic First-Order Logic Test Case Generation](https://arxiv.org/abs/2606.20227)<br>
  控制合取前件与析取后件的宽度，测量模型串联多条条件规则的能力。

- [DeFAb: A Dataset for Grounded Scientific Discovery through Defeasible Abduction](https://arxiv.org/abs/2606.18557)<br>
  让模型为反例补写例外，再检查哪些原有结论仍应成立。

- [From Statute to Control Flow: Span-Grounded Deontic Trees for Defeasible Scope Parsing](https://arxiv.org/abs/2606.08932) · [GitHub](https://github.com/AlexJJJChen/NormBench)<br>
  把中英文法条解析成可追溯到原文的条件树，检查模型遗漏的嵌套例外。

- [Beyond Single-Policy: Evaluating Composed Organization-Specific Policy Alignment in LLM Chatbots](https://arxiv.org/abs/2606.04394)<br>
  构造同时触发多条组织政策的请求，逐项检查回复应包含与应避免的内容。

- [Can I Take Another Dose? DoseBench: Evaluating LLM Decision-Making in OTC Dosing QA](https://arxiv.org/abs/2606.04262) · [GitHub](https://github.com/yibo-hu-lab/DoseBench)<br>
  依据用药间隔和累计剂量限制，检验模型能否识别条件缺失与不允许情形。

### 2026-05

- [Which Changes Matter? Towards Trustworthy Legal AI via Relevance-Sensitive Evaluation and Solver-Grounded Reasoning](https://arxiv.org/abs/2605.26530)<br>
  改动案件关键或无关事实，借助求解器核验模型是否依据法条改变结论。

- [PluRule: A Benchmark for Moderating Pluralistic Communities on Social Media](https://arxiv.org/abs/2605.17187) · [GitHub](https://github.com/Zoher15/PluRule)<br>
  给出社区版规和评论语境，要求模型指出具体违反的条款或判断无违规。

- [Reasoners or Translators? Contamination-aware Evaluation and Neuro-Symbolic Robustness in Tax Law](https://arxiv.org/abs/2605.16052) · [GitHub](https://github.com/HLR/Legal-Reasoning)<br>
  变更税法条文和案情，比较模型直接裁判与翻译成逻辑后求解的泛化能力。

- [DRIP-R: A Benchmark for Decision-Making and Reasoning Under Real-World Policy Ambiguity in the Retail Domain](https://arxiv.org/abs/2605.07699)<br>
  让模型解释含糊的零售退货条款，比较同一案情下不同处理决定。

### 2026-04

- [PolicyBank: Evolving Policy Understanding for LLM Agents](https://arxiv.org/abs/2604.15505)<br>
  人为删改工具授权条款，让模型根据纠错反馈补全权限条件。

- [CompliBench: Benchmarking LLM Judges for Compliance Violation Detection in Dialogue Systems](https://arxiv.org/abs/2604.12312) · [GitHub](https://github.com/UCSB-NLP-Chang/CompliBench)<br>
  在多轮客服对话中注入已知违规行为，训练模型定位违反的条款与轮次。

- [DeonticBench: A Benchmark for Reasoning over Rules](https://arxiv.org/abs/2604.04443) · [GitHub](https://github.com/guangyaodou/DeonticBench) · [数据](https://huggingface.co/datasets/gydou/DeonticBench)<br>
  给定税务、行李、移民和住房规定，从个案事实推导权益或义务。

### 2026-03

- [CALRK-Bench: Evaluating Context-Aware Legal Reasoning in Korean Law](https://arxiv.org/abs/2603.26332) · [GitHub](https://github.com/jhCOR/CALRKBench)<br>
  用韩国判例测试模型能否判断法条时效、依据是否充分及裁判变动原因。

- [OmniCompliance-100K: A Multi-Domain, Rule-Grounded, Real-World Safety Compliance Dataset](https://arxiv.org/abs/2603.13933) · [GitHub](https://github.com/HKUST-KnowComp/OmniCompliance-100K)<br>
  将近一万三千条合规规则与真实案例配对，要求模型判定行为是否获准。

- [FinRule-Bench: A Benchmark for Joint Reasoning over Financial Tables and Principles](https://arxiv.org/abs/2603.11339)<br>
  给定财务报表和会计原则，测试模型能否识别违规原则并定位多处错项。

- [Evaluation of Deontic Conditional Reasoning in Large Language Models: The Case of Wason's Selection Task](https://arxiv.org/abs/2603.06416) · [GitHub](https://github.com/kmineshima/NeuBAROCO)<br>
  用选卡任务检验模型能否找到违反条件规则的反例。

- [DriveCombo: Benchmarking Compositional Traffic Rule Reasoning in Autonomous Driving](https://arxiv.org/abs/2603.01637)<br>
  把交通规则转成动态道路场景，逐级测试多项规则同时适用和冲突时的判断。

- [GMP: A Benchmark for Content Moderation under Co-occurring Violations and Dynamic Rules](https://arxiv.org/abs/2603.01724) · [GitHub](https://github.com/howarddong711/GMP-Benchmark) · [数据](https://huggingface.co/datasets/HowardDong/GMP-Benchmark)<br>
  在同一帖子触犯多条规定及平台更新规则两种情况下测试审核判断。

### 2026-02

- [LogicGraph: Benchmarking Multi-Path Logical Reasoning via Neuro-Symbolic Generation and Verification](https://arxiv.org/abs/2602.21044)<br>
  枚举事实和规则支持的最小证明，检验模型能否找出多条有效推导路径。

### 2026-01

- [OpenExempt: A Diagnostic Benchmark for Legal Reasoning and a Framework for Creating Custom Benchmarks on Demand](https://arxiv.org/abs/2601.13183)<br>
  从美国破产法生成可求解的豁免判定题，区分长推理链和干扰陈述的影响。

- [Towards a Mechanistic Understanding of Propositional Logical Reasoning in Large Language Models](https://arxiv.org/abs/2601.04260)<br>
  围绕十一类命题推理规则，追踪模型完成单跳和双跳推断的内部机制。

## 2025

### 2025-12

- [Guideline-Based Medical Reasoning in LLMs](https://arxiv.org/abs/2512.03838)<br>
  按重症评分指南和本地例外生成推导链，训练模型从临床指标计算评分。

- [Do Large Language Models Understand Data Visualization Rules?](https://arxiv.org/abs/2602.20137)<br>
  将图表设计约束改写为自然语言，用逻辑求解结果校验模型的违规判断。

### 2025-11

- [Benchmarking Multi-Step Legal Reasoning and Analyzing Chain-of-Thought Effects in Large Language Models](https://arxiv.org/abs/2511.07979) · [GitHub](https://github.com/yuwenhan07/MSLR-Bench)<br>
  从中国裁判文书逐步标注争点、法条、适用与结论，评测法律推导质量。

- [CLEAR: A Framework Enabling Large Language Models to Discern Confusing Legal Paragraphs](https://aclanthology.org/2025.findings-emnlp.475/)<br>
  让模型提炼易混刑法条款的区别，再对照犯罪事实判定适用的具体款项。

- [MultiLogicNMR(er): A Benchmark and Neural-Symbolic Framework for Non-monotonic Reasoning with Multiple Extensions](https://aclanthology.org/2025.emnlp-main.927/) · [GitHub](https://github.com/sysulic/MultiLogicNMRer)<br>
  给定事实和默认规则，区分必然成立和仅在部分推法下成立的结论。

### 2025-10

- [Normative Reasoning in Large Language Models: A Comparative Benchmark from Logical and Modal Perspectives](https://arxiv.org/abs/2510.26606) · [GitHub](https://github.com/kmineshima/NeuBAROCO)<br>
  比较义务、许可和可能性判断，检查模型能否推出规范允许的结论。

- [HSCodeComp: A Realistic and Expert-level Benchmark for Deep Search Agents in Hierarchical Rule Application](https://arxiv.org/abs/2510.19631) · [GitHub](https://github.com/ATH-MaaS/Marco-DeepResearch/tree/main/Marco-DeepResearch-Family/HSCodeComp) · [数据](https://huggingface.co/datasets/AIDC-AI/HSCodeComp)<br>
  依据分层关税归类规则，从含噪商品描述推定十位商品编码。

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

### 2025-09

- [MuSLR: Multimodal Symbolic Logical Reasoning](https://arxiv.org/abs/2509.25851) · [GitHub](https://github.com/Aiden0526/MuSLR) · [项目](https://llm-symbol.github.io/MuSLR)<br>
  将三十五种原子规则组合成图文推理链，分模块核验跨模态规则应用。

- [Safety Compliance: Rethinking LLM Safety Reasoning through the Lens of Compliance](https://arxiv.org/abs/2509.22250)<br>
  要求模型指出适用的欧盟法规，据此判断行为是否合规。

### 2025-08

- [Generics and Default Reasoning in Large Language Models](https://arxiv.org/abs/2508.13718)<br>
  给“鸟会飞”等默认判断加入例外，考查何时该撤回推论。

- [Bridging LLMs and Symbolic Reasoning in Educational QA Systems: Insights from the XAI Challenge at IJCNN 2025](https://arxiv.org/abs/2508.01263) · [项目](https://sites.google.com/view/trns-ai/challenge/)<br>
  用求解器验证校规问答中的前提和结论，评测模型提供推理依据的能力。

### 2025-07

- [Using Large Language Models for Legal Decision-Making in Austrian Value-Added Tax Law: A Comparative Study](https://arxiv.org/abs/2507.08468)<br>
  根据奥地利增值税法判定货物或服务的供应地，核对模型给出的法律依据。

### 2025-06

- [Dissecting Logical Reasoning in LLMs: A Fine-Grained Evaluation and Supervision Study](https://arxiv.org/abs/2506.04810) · [GitHub](https://github.com/YujunZhou/FineLogic)<br>
  比较自然语言与符号监督下，模型每步能否只应用一条有效规则。

### 2025-05

- [LLM-based HSE Compliance Assessment: Benchmark, Performance, and Advancements](https://arxiv.org/abs/2505.22959)<br>
  在健康安全与环境合规案例中逐步评测争点识别、规则回忆、适用和结论。

- [GuideBench: Benchmarking Domain-Oriented Guideline Following for LLM Agents](https://arxiv.org/abs/2505.11368) · [GitHub](https://github.com/Dlxxx/GuideBench)<br>
  更新领域指南中的条款，比较智能体按新旧版本办事的表现。

- [MedGUIDE: Benchmarking Clinical Decision-Making in Large Language Models](https://arxiv.org/abs/2505.11613) · [数据](https://huggingface.co/datasets/MedGUIDE/MedGUIDE-MCQA-8K)<br>
  由五十五棵肿瘤诊疗决策树构造病例题，检验模型能否依指南选择诊疗分支。

### 2025-04

- [Evaluating Defeasible Reasoning in LLMs with DEFREASING](https://aclanthology.org/2025.naacl-long.529/)<br>
  检验一般属性能否传给子类和个体，以及哪些例外会阻断继承。

### 2025-03

- [ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning](https://arxiv.org/abs/2503.22738)<br>
  将安全条款提取为按动作组织的概率规则，检索适用规则并核验智能体轨迹。

- [SOPBench: Evaluating Language Agents at Following Standard Operating Procedures and Constraints](https://arxiv.org/abs/2503.08669) · [GitHub](https://github.com/Leezekun/SOPBench)<br>
  让智能体核实服务操作的单项、合取、析取和链式前提，用原程序核验调用。

### 2025-02

- [Large Language Models Meet Symbolic Provers for Logical Reasoning Evaluation](https://arxiv.org/abs/2502.06563) · [GitHub](https://github.com/opendatalab/ProverGen)<br>
  组合一阶逻辑规则与事实，生成逐步可核验的演绎题并用于微调。

### 2025-01

- [JustLogic: A Comprehensive Benchmark for Evaluating Deductive Reasoning in Large Language Models](https://arxiv.org/abs/2501.14851) · [GitHub](https://github.com/michaelchen-lab/JustLogic)<br>
  将肯定前件、否定后件等规则组合成多层论证，分析不同组合下的推断错误。

- [Evaluating Generalization Capability of Language Models across Abductive, Deductive and Inductive Logical Reasoning](https://aclanthology.org/2025.coling-main.330/) · [GitHub](https://github.com/YuSheng-00/UniADILR)<br>
  用同一套逻辑规则构造归纳、演绎和溯因任务，检验模型对未见规则的迁移。

## 2024

### 2024-12

- [RuleArena: A Benchmark for Rule-Guided Reasoning with LLMs in Real-World Scenarios](https://arxiv.org/abs/2412.08972) · [GitHub](https://github.com/SkyRiver-2000/RuleArena)<br>
  读航空、NBA 和税务手册，计算行李费、判断交易或核算税额。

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

- [KOR-Bench: Benchmarking Language Models on Knowledge-Orthogonal Reasoning Tasks](https://arxiv.org/abs/2410.06526) · [GitHub](https://github.com/KOR-Bench/KOR-Bench) · [项目](https://kor-bench.github.io/)<br>
  给出陌生的运算和游戏规则，减少解题对已有知识的依赖。

- [Driving with Regulation: Trustworthy and Interpretable Decision-Making for Autonomous Driving with Retrieval-Augmented Reasoning](https://arxiv.org/abs/2410.04759) · [GitHub](https://github.com/Vickycth/driving-with-regulation)<br>
  针对三个城市的驾驶情境检索当地交规，再判断备选动作是否安全合规。

- [Can Large Language Models Grasp Legal Theories? Enhance Legal Reasoning with Insights from Multi-Agent Collaboration](https://arxiv.org/abs/2410.02507) · [GitHub](https://github.com/yuanwk99/MALR)<br>
  将罪名规定拆成主体、主观、客体与行为四方面，结合案情辨别易混罪名。

### 2024-08

- [LogicGame: Benchmarking Rule-Based Reasoning Abilities of Large Language Models](https://arxiv.org/abs/2408.15778) · [GitHub](https://github.com/Hypatiaalegra/LogicGame-Data)<br>
  给定游戏规则，分别考查执行指定步骤和自行规划。

### 2024-07

- [Beyond Instruction Following: Evaluating Inferential Rule Following of Large Language Models](https://arxiv.org/abs/2407.08440) · [Gitee](https://gitee.com/forangel2014/llm-rule-following-code)<br>
  改变条件规则的数量和写法，考查模型能否从给定事实推出新结论。

### 2024-06

- [Chain-of-Knowledge: Integrating Knowledge Reasoning into Large Language Models by Learning from Knowledge Graphs](https://arxiv.org/abs/2407.00653)<br>
  按图谱关系组合规则构造推理链，训练模型通过试错泛化到未见规则。
