# 规则推理分析

[首页](../README.md) · [推理](reasoning.md) · [基准](benchmarks.md) · [方法](methods.md) · [归纳](induction.md) · [全部](all.md)

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- [When Useful Experience Fails Silently: Applicability Boundaries and Selective Adaptation of Agent Memory in Evolving Environments](https://arxiv.org/abs/2612.38409) · [GitHub](https://github.com/dududuck00/agent-memory-boundaries)<br>
  只改一条税务或行李规定，检查模型能否更新相关记忆并保留其余判断。

- [When the Rule Is Clear but the Case Isn't: How User Claims Shape LLM Advice](https://arxiv.org/abs/2612.37107) · [GitHub](https://github.com/jenhsia/user-claims-in-llm-advice)<br>
  资格材料不全时，用户自称符合条件会改变模型的建议吗？

### 2026-11

- [Certify What You Plant: Shortcut-Free Proof Depth in Logical Reasoning Data](https://arxiv.org/abs/2611.33303)<br>
  按指定推理规则核验最短证明，生成无法绕过关键步骤的训练题。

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

- [Same Rule, Different Verdicts: Rubric Language and Clause Structure in LLM Judges for Korean Support Dialogues](https://arxiv.org/abs/2611.04091)<br>
  用韩语和英语改写等价的条件与例外条款，比较对同一段对话的判分。

### 2026-10

- [R2A-Sales: A Policy-Atom-Matched Benchmark for Rule-to-Action Gaps in Goal-Directed Sales Agents](https://arxiv.org/abs/2610.34185) · [GitHub](https://github.com/qinyh10300/R2A-Sales-Benchmark)<br>
  固定销售条款和个案事实，对比静态规则判断与实际操作是否合规。

- [From Clinical Judgment to Checkable Rules: Clinician-Led Guardrails for Mental-Health Chatbots](https://arxiv.org/abs/2610.30690)<br>
  用四项安全规则逐一复核模型的判断，追查它在哪些条件上误判。

- [Spinning Straw into Gold: Small Amounts of Synthetic Derivations Improve Reasoning in Instruction-Tuned Models](https://arxiv.org/abs/2612.04365) · [GitHub](https://github.com/Thiggel/Spinning-Straw-into-Gold) · [模型](https://huggingface.co/collections/flaitenberger/spinning-straw-into-gold-6b05f61d73d00487840ef9a6)<br>
  程序生成多跳蕴含链，检验微调后的模型能否反复应用肯定前件规则。

- [Probing for Long-Horizon Deductive Reasoning Capabilities in Language Models with Prolog](https://arxiv.org/abs/2610.11592) · [GitHub](https://github.com/halnegheimish/ProloNg)<br>
  在长上下文中逐层增加 Prolog 规则链深度，测试模型能否持续推导。

- [Verdict Without the Rule: Diagnosing and Auditing Regulatory Rule Sensitivity in LLM Compliance Systems](https://arxiv.org/abs/2610.12313)<br>
  固定案例并删除、替换或否定监管规定，测试模型结论是否随之改变。

- [InsClaimBench: Benchmarking Insurance Claim Adjudication Across the Decision Chain](https://arxiv.org/abs/2610.09671)<br>
  逐条核查保险理赔条件，检验事实变动能否正确传递至赔付金额。

### 2026-09

- [Can a Cacheable Decision Model Follow Rules?](https://arxiv.org/abs/2609.37832) · [GitHub](https://github.com/AltSlate-Labs/certo-rules-or-reuse)<br>
  将候选动作单独编码，检验模型能否随规则变化改选动作。

- [RGDT-Bench: Benchmarking LLM Reasoning for Rule-Governed Decisions and Their Justifications](https://arxiv.org/abs/2609.34455)<br>
  逐项核对决策依据，用条件级标注训练奖励模型。

- [Policy Loopholes in Agent Evaluation: When Policy Ambiguity Masquerades as Agent Error](https://arxiv.org/abs/2609.14400)<br>
  逐条排查航空与零售政策的歧义，分析合理解释为何被误判为错误。

- [LLMs Learn Better In-Context from Rules than from Examples](https://arxiv.org/abs/2609.03213) · [GitHub](https://github.com/tinlaboratory/rules-vs-examples)<br>
  同一任务分别给文字规则和输入输出示范，比较模型在新样例上的表现。

### 2026-08

- [DERELAB: Probing Defeasible Reasoning and Confirmation Bias in LLMs with a Generative Benchmark](https://arxiv.org/abs/2608.30413) · [GitHub](https://github.com/Jayanta47/DeReLab)<br>
  对默认规则和属性继承逐轮加入反证，观察模型是否撤回结论。

### 2026-07

- [Confidently Wrong: Exception Chain Collapse in Frontier LLM Rule Evaluation](https://arxiv.org/abs/2607.23386) · [GitHub](https://github.com/Aethis-ai/confidently-wrong-benchmark)<br>
  以资格审查测试嵌套例外，比较直接作答与求解器执行模型所写规则。

- [Immediate Inference: The Missing Foundation in Large Language Model Logical Reasoning](https://aclanthology.org/2026.acl-long.808/)<br>
  给出命题换位规则，检查模型能否区分有效变换和无效变换。

### 2026-06

- [HOLogicBench: Evaluating Higher-Order Logical Reasoning in LLMs](https://arxiv.org/abs/2606.23238) · [GitHub](https://github.com/wuyucheng2002/HOLMES)<br>
  在法律与金融案例中检验模型如何处理例外、规则优先级和高阶规则。

- [Know Your Limits : On the Faithfulness of LLMs as Solvers and Autoformalizers in Legal Reasoning](https://arxiv.org/abs/2606.16118)<br>
  对照合同条款和求解结果，检查模型是否忽略约束或偷偷补入假设。

- [From Statute to Control Flow: Span-Grounded Deontic Trees for Defeasible Scope Parsing](https://arxiv.org/abs/2606.08932) · [GitHub](https://github.com/AlexJJJChen/NormBench)<br>
  把中英文法条解析成可追溯到原文的条件树，检查模型遗漏的嵌套例外。

- [DAR: Deontic Reasoning with Agentic Harnesses](https://arxiv.org/abs/2606.05009) · [GitHub](https://github.com/guangyaodou/harbor-deonticbench) · [数据](https://huggingface.co/datasets/gydou/DeonticBench)<br>
  让模型在推理时按需查阅法条，追踪跨条款引用。

### 2026-05

- [Localizing Circuits for Deductive Reasoning Traces in Large Language Models](https://arxiv.org/abs/2605.27824) · [GitHub](https://github.com/phuongnm94/circuits_for_lr_traces)<br>
  干预注意力头，定位模型逐步挑选前提和决定应用哪条规则的机制。

- [LPG: Balancing Efficiency and Policy Reasoning in Latent Policy Guardrails](https://arxiv.org/abs/2605.17329) · [GitHub](https://github.com/SaFo-Lab/Latent_Policy_Guard)<br>
  训练模型按临时给定的安全条款判定违规，并删除触发条款检查结论翻转。

- [Reasoners or Translators? Contamination-aware Evaluation and Neuro-Symbolic Robustness in Tax Law](https://arxiv.org/abs/2605.16052) · [GitHub](https://github.com/HLR/Legal-Reasoning)<br>
  变更税法条文和案情，比较模型直接裁判与翻译成逻辑后求解的泛化能力。

### 2026-03

- [Near-Miss: Latent Policy Failure Detection in Agentic Workflows](https://arxiv.org/abs/2603.29665) · [GitHub](https://github.com/AgentToolkit/toolguard-violation-analysis)<br>
  检查智能体取消机票前是否查过预订时间，识别碰巧符合时限的决定。

- [Evaluation of Deontic Conditional Reasoning in Large Language Models: The Case of Wason's Selection Task](https://arxiv.org/abs/2603.06416) · [GitHub](https://github.com/kmineshima/NeuBAROCO)<br>
  用选卡任务检验模型能否找到违反条件规则的反例。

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

- [Conflict-Aware Fusion: Mitigating Logic Inertia in Large Language Models via Structured Cognitive Priors](https://arxiv.org/abs/2512.06393) · [GitHub](https://github.com/14H034160212/lemo)<br>
  删掉必要或冗余规则，检验模型能否只在答案应变时改判。

- [Do Large Language Models Understand Data Visualization Rules?](https://arxiv.org/abs/2602.20137)<br>
  将图表设计约束改写为自然语言，用逻辑求解结果校验模型的违规判断。

### 2025-11

- [Benchmarking Multi-Step Legal Reasoning and Analyzing Chain-of-Thought Effects in Large Language Models](https://arxiv.org/abs/2511.07979) · [GitHub](https://github.com/yuwenhan07/MSLR-Bench)<br>
  从中国裁判文书逐步标注争点、法条、适用与结论，评测法律推导质量。

### 2025-10

- [Normative Reasoning in Large Language Models: A Comparative Benchmark from Logical and Modal Perspectives](https://arxiv.org/abs/2510.26606) · [GitHub](https://github.com/kmineshima/NeuBAROCO)<br>
  比较义务、许可和可能性判断，检查模型能否推出规范允许的结论。

- [SOP-Maze: Evaluating Large Language Models on Complicated Business Standard Operating Procedures](https://arxiv.org/abs/2510.08942) · [GitHub](https://github.com/meituan-longcat/SOP-Maze)<br>
  让模型依据多轮对话选择业务规则分支，区分选项过多与嵌套过深的影响。

- [Evaluating LLM-Generated Legal Explanations for Regulatory Compliance in Social Media Influencer Marketing](https://arxiv.org/abs/2510.08111) · [GitHub](https://github.com/HaoyangGui/Evaluating-LLM-Generated-Legal-Explanations)<br>
  增减荷兰广告准则及解释，检查模型能否识别赞助帖并准确引用相关条款。

### 2025-09

- [MuSLR: Multimodal Symbolic Logical Reasoning](https://arxiv.org/abs/2509.25851) · [GitHub](https://github.com/Aiden0526/MuSLR) · [项目](https://llm-symbol.github.io/MuSLR)<br>
  将三十五种原子规则组合成图文推理链，分模块核验跨模态规则应用。

- [Large Language Models Imitate Logical Reasoning, but at what Cost?](https://arxiv.org/abs/2509.12645)<br>
  比较不同时期的模型会否按示范逐条匹配事实与规则，并评估执行成本。

### 2025-08

- [Generics and Default Reasoning in Large Language Models](https://arxiv.org/abs/2508.13718)<br>
  给“鸟会飞”等默认判断加入例外，考查何时该撤回推论。

### 2025-07

- [Using Large Language Models for Legal Decision-Making in Austrian Value-Added Tax Law: A Comparative Study](https://arxiv.org/abs/2507.08468)<br>
  根据奥地利增值税法判定货物或服务的供应地，核对模型给出的法律依据。

### 2025-06

- [Baba is LLM: Reasoning in a Game with Dynamic Rules](https://arxiv.org/abs/2506.19095) · [GitHub](https://github.com/fien99/LLM_babaisyou)<br>
  游戏中文字的位置决定物体属性，模型要随规则变化重做行动计划。

- [Dissecting Logical Reasoning in LLMs: A Fine-Grained Evaluation and Supervision Study](https://arxiv.org/abs/2506.04810) · [GitHub](https://github.com/YujunZhou/FineLogic)<br>
  比较自然语言与符号监督下，模型每步能否只应用一条有效规则。

### 2025-05

- [Large Language Models' Reasoning Stalls: An Investigation into the Capabilities of Frontier Models](https://arxiv.org/abs/2505.19676)<br>
  在多跳条件推理题中，检查模型会否按前向链式策略逐条应用规则。

### 2025-03

- [Evidence of conceptual mastery in the application of rules by Large Language Models](https://arxiv.org/abs/2503.00992)<br>
  当规则的字面含义与制定目的冲突时，比较模型与人的裁决。

### 2025-01

- [JustLogic: A Comprehensive Benchmark for Evaluating Deductive Reasoning in Large Language Models](https://arxiv.org/abs/2501.14851) · [GitHub](https://github.com/michaelchen-lab/JustLogic)<br>
  将肯定前件、否定后件等规则组合成多层论证，分析不同组合下的推断错误。

- [Evaluating Generalization Capability of Language Models across Abductive, Deductive and Inductive Logical Reasoning](https://aclanthology.org/2025.coling-main.330/) · [GitHub](https://github.com/YuSheng-00/UniADILR)<br>
  用同一套逻辑规则构造归纳、演绎和溯因任务，检验模型对未见规则的迁移。

## 2024

### 2024-11

- [A Implies B: Circuit Analysis in LLMs for Propositional Logical Reasoning](https://arxiv.org/abs/2411.04105)<br>
  追踪模型在命题推理中如何从查询定位蕴含规则，再检索匹配事实。

### 2024-10

- [RULEBREAKERS: Challenging LLMs at the Crossroads between Formal Logic and Human-like Reasoning](https://arxiv.org/abs/2410.16502)<br>
  比较常识和形式规则发生冲突时，模型与人如何使用推理规则。

- [SylloBio-NLI: Evaluating Large Language Models on Biomedical Syllogistic Reasoning](https://arxiv.org/abs/2410.14399) · [GitHub](https://github.com/neuro-symbolic-ai/SylloBio-NLI)<br>
  用生物医学事实构造三段论，核查模型的结论和所引前提。

- [Benchmarking Defeasible Reasoning with Large Language Models -- Initial Experiments and Future Directions](https://arxiv.org/abs/2410.12509)<br>
  将可撤销规则转写成自然语言，测试例外和冲突如何改变结论。

- [P-FOLIO: Evaluating and Improving Logical Reasoning with Abundant Human-Written Reasoning Chains](https://arxiv.org/abs/2410.09207) · [数据](https://huggingface.co/datasets/yale-nlp/P-FOLIO)<br>
  对人工书写的证明逐步标注推理规则，测试模型的规则识别并用于微调。

### 2024-09

- [Safeguarding Decentralized Social Media: LLM Agents for Automating Community Rule Compliance](https://arxiv.org/abs/2409.08963)<br>
  对照各服务器公布的社区规则，评估模型识别违规帖和解释判断的能力。
