# 金融、医疗等行业规则

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **41** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-14 · **PRISM-CDP** · [Reconstructing Corporate Climate Disclosure Scores from Public Rules and Coarse Labels](https://arxiv.org/abs/2612.22546)<br>
  组合显式评分规则、语义判定与公司级监督，重建气候信息披露的分级得分。<br>
  金融、医疗等行业规则 · `M`

- 2026-12-09 · **ChEBI2Logic** · [ChEBI2Logic: Natural Language to Logic Translation for Chemical Classification](https://arxiv.org/abs/2612.15625)<br>
  把自然语言类别定义翻译成可解释的形式分类规则，检查不同模型的转换精度。<br>
  金融、医疗等行业规则 · `M`

- 2026-12-07 · **Mortgage-Bench** · [Mortgage-Bench: A Benchmark for End-to-End Mortgage Loan Processing Agents](https://arxiv.org/abs/2612.11965)<br>
  让智能体从多份申请材料提取证据、消解冲突，再按贷款项目门槛给出处置建议，区分决策正确率与流程通过率。<br>
  金融、医疗等行业规则 · `B`

- 2026-12-04 · **RuleCast** · [RuleCast: Translating Language-Model Judgments of Real-World Rules into Time Series Foundation Models](https://arxiv.org/abs/2612.07602)<br>
  用历史数据淘汰与观测冲突的规则，把保留的语言模型判断转成时序预测约束。<br>
  金融、医疗等行业规则 · `M`

### 2026-11

- 2026-11-24 · **VerClin** · [Refining and Aligning Clinical Reasoning with Health Guidelines via Formal Constraints](https://arxiv.org/abs/2611.32247)<br>
  分开表示指南的生效条件、排除项、优先级和患者个案，用可执行约束校验建议。<br>
  金融、医疗等行业规则 · `M`

- 2026-11-04 · [The Harness Is the Model: Agent Scaffolding Changes a Fixed LLM's Compliance with Banking Conduct Rules, Unevenly Across Models](https://arxiv.org/abs/2611.06116)<br>
  固定底层模型，对比五种智能体框架在模拟银行业务中的规则遵从，分别统计违规和过度拒绝。<br>
  金融、医疗等行业规则 · `D` · [GitHub](https://github.com/mhuyut/harness-is-the-model)

### 2026-10

- 2026-10-28 · **GUIDER** · [Latent Decision Flow Rewards for Clinical Guideline Reasoning](https://arxiv.org/abs/2610.38709)<br>
  用多条可能的临床指南路径计算过程奖励，并以最终答案是否正确决定是否发放该奖励。<br>
  金融、医疗等行业规则 · `M` · [GitHub](https://github.com/mims-harvard/GUIDER)

- 2026-10-22 · [From Clinical Judgment to Checkable Rules: Clinician-Led Guardrails for Mental-Health Chatbots](https://arxiv.org/abs/2610.30690)<br>
  将临床专家给出的检查项编为可验证规则，与使用相同规则文本的模型裁判比较。<br>
  金融、医疗等行业规则 · `M` `D`

- 2026-10-11 · **MedDEx** · [More Reasoning Is Not Always Better: Executing Clinical Guidelines with LLMs and Rules](https://arxiv.org/abs/2610.15912)<br>
  让语言模型将病历转为结构化状态，由确定性执行器运行临床指南的分支规则，并检查生成方案与临床指南的一致性。<br>
  金融、医疗等行业规则 · `M`

- 2026-10-07 · **InsClaimBench** · [InsClaimBench: Benchmarking Insurance Claim Adjudication Across the Decision Chain](https://arxiv.org/abs/2610.09671)<br>
  从单条保险规则、模块判断到赔付金额分层评分，并用事实变体检查规则结论是否沿决策链正确传播。<br>
  金融、医疗等行业规则 · `B` `D`

- 2026-10-05 · **Cascade-Balanced Optimization** · [Cascade-Balanced Optimization: Learning to Interact with Rules for E-commerce Relevance Modeling](https://arxiv.org/abs/2612.22992)<br>
  先从规则索引选择适用条款，再读取正文分阶段判断商品与查询的相关性。<br>
  金融、医疗等行业规则 · `M`

- 2026-10 · [Selective Compliance in Financial Rule Reasoning: A Solver-Verified Chinese Benchmark and Empirical Analysis](https://aclanthology.org/2026.finnlp-1.44/)<br>
  用求解器验证中文金融规则问题，分开检查干扰、规则选择与多跳推理。<br>
  金融、医疗等行业规则 · `B` `D` · FinNLP 2026

- 2026-10 · **T2ER** · [T2ER: A Chinese Benchmark for Text-to-Executable-Rule Generation in Medical Insurance](https://aclanthology.org/2026.emnlp-main.2165/)<br>
  把中文医保条款转为可执行规则，结合结构对比和合成病例执行测试检查语义。<br>
  金融、医疗等行业规则 · `B` · EMNLP 2026 · [GitHub](https://github.com/YHJ1223/T2ER)

### 2026-09

- 2026-09-21 · **Spectra** · [Spectra: A Rules-Driven LLM Pipeline for Automated KYC Document Processing](https://arxiv.org/abs/2609.25474)<br>
  把客户尽职调查政策编码为可查询的规则库，为文档分类、字段抽取与合规核验逐步提供适用条款。<br>
  金融、医疗等行业规则 · `M`

- 2026-09-03 · **VERDICT (clinical trials)** · [Accountable AI with Grounded, Faithful, Consistent, Actionable Rationales: A Case Study in Clinical Trial Matching with VERDICT](https://arxiv.org/abs/2609.03366)<br>
  将临床试验资格条件与决策政策转为 SMT 约束，用求解器计算结论并检验改变关键事实是否会翻转结论。<br>
  金融、医疗等行业规则 · `M` · [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2598/) · [GitHub](https://github.com/stanford-oval/clinical-trial-matching)

### 2026-08

- 2026-08-27 · **MEGA-CDP** · [Benchmarking Clinical Decision Pathway Adherence in Large Language Models](https://arxiv.org/abs/2608.26592)<br>
  把中英文临床指南转为带参考决策路径的案例，在单轮和多轮设置下核查各个分支的执行。<br>
  金融、医疗等行业规则 · `B`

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

### 2026-06

- 2026-06-22 · [Natural-Language Policies to Executable Decisions: An Interpretable Large Language Model Framework](https://arxiv.org/abs/2608.26124)<br>
  把旅游定价政策编译成条件树，让模型提取订单事实和选择适用路径，再由确定性程序计算金额。<br>
  金融、医疗等行业规则 · `M` · [ACL Industry 2026](https://aclanthology.org/2026.acl-industry.114/)

- 2026-06-10 · **SGR-BIM** · [Automating Geometry-Intensive Compliance Checking in BIM: Graph-Based Semantic Reasoning Framework](https://arxiv.org/abs/2606.12065)<br>
  用跨模态知识图谱连接建筑消防规范与构件几何关系，执行涉及多跳空间依赖的合规检查。<br>
  金融、医疗等行业规则 · `M` · [Automation in Construction 2026](https://www.sciencedirect.com/science/article/pii/S0926580526002797)

- 2026-06-04 · [When Better Codebooks Are Not Enough: Predictive Performance and Rule Adherence in LLM Political Event Coding](https://arxiv.org/abs/2606.06781)<br>
  改变事件编码手册的表达，区分分类预测准确和逐项遵守编码规则。<br>
  金融、医疗等行业规则 · `D`

- 2026-06-02 · **DoseBench** · [Can I Take Another Dose? DoseBench: Evaluating LLM Decision-Making in OTC Dosing QA](https://arxiv.org/abs/2606.04262)<br>
  在药品用量问答中区分符合条件、不符合条件和信息不足三种判断。<br>
  金融、医疗等行业规则 · `B` · [GitHub](https://github.com/yibo-hu-lab/DoseBench)

- 2026-06-02 · **ARISE** · [Learning Reusable Agent Subroutines from Experience](https://arxiv.org/abs/2606.02994)<br>
  从成功的智能体轨迹中归纳可复用子程序，评估它们在规则应用、叙事演绎和约束规划中的迁移。<br>
  金融、医疗等行业规则 · `M`

### 2026-05

- 2026-05-26 · **MedGuideX** · [MedGuideX: Internalizing Decision Logic from Executable Guidelines into Large Language Models for Clinical Reasoning](https://arxiv.org/abs/2605.26567)<br>
  把临床指南的条件逻辑编译成程序，生成事实与反事实问答用于训练模型学习条件变化如何改写结论。<br>
  金融、医疗等行业规则 · `M`

- 2026-05-15 · **CHI-Bench** · [CHI-Bench: Can AI Agents Automate End-to-End, Long-Horizon, Policy-Rich Healthcare Workflows?](https://arxiv.org/abs/2605.16679)<br>
  在医疗业务模拟器中让智能体跨角色执行审批与管理流程，追踪是否遵从医疗、保险和操作规则。<br>
  金融、医疗等行业规则 · `B` · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139361) · [GitHub](https://github.com/actava-ai/chi-bench) · [Dataset](https://huggingface.co/datasets/actava/chi-bench)

- 2026-05-14 · [A Deterministic Agentic Workflow for HS Tariff Classification: Multi-Dimensional Rule Reasoning with Interpretable Decisions](https://arxiv.org/abs/2605.14857)<br>
  把关税商品分类写成固定决策流程，让模型在局部步骤提取信息并逐项核查分类规则。<br>
  金融、医疗等行业规则 · `M`

### 2026-03

- 2026-03-11 · **FinRule-Bench** · [FinRule-Bench: A Benchmark for Joint Reasoning over Financial Tables and Principles](https://arxiv.org/abs/2603.11339)<br>
  结合财务报表和原则，判断各条规则是否满足并定位相关单元格。<br>
  金融、医疗等行业规则 · `B`

- 2026-03-02 · **DriveCombo / Rule2Scene** · [DriveCombo: Benchmarking Compositional Traffic Rule Reasoning in Autonomous Driving](https://arxiv.org/abs/2603.01637)<br>
  从单条交通法规到多规则冲突逐级评估多模态模型，并将文本规则映射为动态场景。<br>
  金融、医疗等行业规则 · `B` `M`

### 2026-02

- 2026-02-23 · [Do Large Language Models Understand Data Visualization Rules?](https://arxiv.org/abs/2602.20137)<br>
  将 Draco 可视化约束转写为自然语言，用答案集程序验证模型对图表规范的判定。<br>
  金融、医疗等行业规则 · `B` `D`

### 2026-01

- 2026-01-03 · [From Policy to Logic for Efficient and Interpretable Coverage Assessment](https://arxiv.org/abs/2601.01266)<br>
  联合覆盖范围检索与符号规则推理，把医疗保障政策条款组织为可追溯的事实和规则。<br>
  金融、医疗等行业规则 · `M` · [AAAI Bridge AIMedHealth 2026](https://proceedings.mlr.press/v317/pokharel26a.html)

## 2025

### 2025-12

- 2025-12-24 · **Logic Sketch Prompting** · [Logic Sketch Prompting (LSP): A Deterministic and Interpretable Prompting Method](https://arxiv.org/abs/2512.22258)<br>
  用类型变量、确定性条件判断和规则验证器处理药理合规任务，给出可复查记录。<br>
  金融、医疗等行业规则 · `M`

- 2025-12-14 · [A Rule-Aware Prompt Framework for Structured Numeric Reasoning in Cyber-Physical Systems](https://arxiv.org/abs/2512.12794)<br>
  将电力系统背景、测量值归一化和决策规则分开提示，检查模型执行数值条件的表现。<br>
  金融、医疗等行业规则 · `M`

- 2025-12-03 · [Guideline-Based Medical Reasoning in LLMs](https://arxiv.org/abs/2512.03838)<br>
  将多套临床指南应用于同一病历库，分别检查推导步骤与例外处理是否正确。<br>
  金融、医疗等行业规则 · `M` `D`

### 2025-11

- 2025-11-14 · **UAVBench** · [UAVBench: An Open Benchmark Dataset for Autonomous and Agentic AI UAV Systems via LLM-Generated Flight Scenarios](https://arxiv.org/abs/2511.11252)<br>
  其中任务政策与合规子集要求模型结合飞行场景，判断空域限制、操作边界和任务规则是否得到遵守。<br>
  金融、医疗等行业规则 · `B` · [GitHub](https://github.com/maferrag/UAVBench)

### 2025-10

- 2025-10-22 · **HSCodeComp** · [HSCodeComp: A Realistic and Expert-level Benchmark for Deep Search Agents in Hierarchical Rule Application](https://arxiv.org/abs/2510.19631)<br>
  依据分层海关规则把真实商品映射到细粒度编码，检查智能体的搜索和逐层判定。<br>
  金融、医疗等行业规则 · `B` · [ACL 2026](https://aclanthology.org/2026.acl-long.937/) · [Dataset](https://huggingface.co/datasets/AIDC-AI/HSCodeComp)

### 2025-07

- 2025-07-07 · **MARBLE** · [MARBLE: A Multi-Agent Rule-Based LLM Reasoning Engine for Accident Severity Prediction](https://arxiv.org/abs/2507.04893)<br>
  把事故严重程度预测拆给多个角色，结合领域规则和多方判断做推断。<br>
  金融、医疗等行业规则 · `M`

### 2025-05

- 2025-05-29 · **HSE-Bench** · [LLM-based HSE Compliance Assessment: Benchmark, Performance, and Advancements](https://arxiv.org/abs/2505.22959)<br>
  用法规、案例等材料检验健康安全与环境领域的合规判断。<br>
  金融、医疗等行业规则 · `B`

- 2025-05-24 · **BREX / ExIde** · [Business as Rulesual: A Benchmark and Framework for Business Rule Flow Modeling with LLMs](https://arxiv.org/abs/2505.18542)<br>
  从真实业务文档中提取包含条件分支、并行执行和依赖关系的规则流程，比较多种结构化提示。<br>
  金融、医疗等行业规则 · `B` `M` · [ACL 2026](https://aclanthology.org/2026.acl-long.1625/) · [GitHub](https://github.com/oYoungCo/Business-as-Rulesual)

- 2025-05-16 · **MedGUIDE** · [MedGUIDE: Benchmarking Clinical Decision-Making in Large Language Models](https://arxiv.org/abs/2505.11613)<br>
  从肿瘤诊疗指南决策树构造多选题，检验模型在给定或未给定指南时能否依分支作答。<br>
  金融、医疗等行业规则 · `B` · [Dataset](https://huggingface.co/datasets/MedGUIDE/MedGUIDE-MCQA-8K)

## 2024

### 2024-10

- 2024-10-07 · **DriveReg** · [Driving with Regulation: Trustworthy and Interpretable Decision-Making for Autonomous Driving with Retrieval-Augmented Reasoning](https://arxiv.org/abs/2410.04759)<br>
  按驾驶情境检索地区交通规定，再由推理智能体判断备选动作是否符合法规与安全要求。<br>
  金融、医疗等行业规则 · `M` · [GitHub](https://github.com/Vickycth/driving-with-regulation)
