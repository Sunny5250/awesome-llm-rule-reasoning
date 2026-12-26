# 规则归纳

[首页](../README.md) · [推理](reasoning.md) · [基准](benchmarks.md) · [方法](methods.md) · [分析](analysis.md) · [全部](all.md)

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-11

- [Why Policy Prompts Are Not Enough: Learning Decision Playbooks for Fair and Auditable LLM Governance](https://arxiv.org/abs/2611.36355)<br>
  从误判中学习政策决策表，先判断豁免再检查违规条件。

- [ALBI: LLM-Guided Inductive Logic Programming via Iterative Generate-Test-Constrain Refinement](https://arxiv.org/abs/2611.05039) · [GitHub](https://github.com/seddiqbenterki/albi)<br>
  大模型提出逻辑规则，用 Prolog 反例修订，并以匿名谓词检验泛化。

### 2026-10

- [Multimodal In-Context Learning with Explicit Rule Induction](https://arxiv.org/abs/2610.41754)<br>
  训练多模态模型从示例归纳隐含属性约束，再结合题中条件计数。

- [RuleForge: Inferring and Instantiating Latent Visual Rules as Executable Programs](https://arxiv.org/abs/2610.38737)<br>
  从图像正反例归纳合取条件，执行生成的场景程序检验规则是否满足。

- [Recovering Business Rules as Cascade Lookups for Enterprise Field Prediction](https://arxiv.org/abs/2610.34258) · [GitHub](https://github.com/Fireblossom/CascadER)<br>
  大模型从订单记录提出字段组合，经 SQL 验证后形成级联查表规则。

- [AdaExploreBench: Benchmarking LLM Agents for Proactive Exploration and Test-time Adaptation in Evolving Environments](https://arxiv.org/abs/2610.25950)<br>
  让智能体探索含合取、析取或优先级的决策规则，测试规则改变后的适应能力。

- [AuDQ: Auditable Data Quality through Agentic Rule Discovery](https://arxiv.org/abs/2610.26031)<br>
  大模型分表归纳数据质量约束，再比较自主发现和人工指定的规则。

- [Learning Probabilistic Logic Programs with Functional Gradient Guided Language Models](https://arxiv.org/abs/2610.12303)<br>
  用函数梯度引导大模型提出一阶规则，并组合成带权逻辑程序。

### 2026-09

- [Coding LLMs Can Be Harnessed to Learn Interpretable Models from Data](https://arxiv.org/abs/2610.14006) · [GitHub](https://github.com/Sylindril/CLIPPER)<br>
  让代码模型从标注样例逐条归纳分类规则，检验整套规则的预测误差。

- [Witness: Discovery, Deciphering, and Epiphany in Interactive Puzzle Environments](https://arxiv.org/abs/2609.32208) · [GitHub](https://github.com/fleet-ai/witnessbench) · [项目](https://witnessbench.ai)<br>
  比较智能体自行发现与直接获知网格游戏规则时的表现，分离归纳和执行。

- [Data Quality Rule Generation with LLMs](https://arxiv.org/abs/2609.06053)<br>
  从错误记录生成数据校验规则，过滤无法执行、错误或重复的条件。

### 2026-08

- [Structure-Internalized Rule Language Model for Faithful Knowledge Graph Reasoning](https://arxiv.org/abs/2608.17443) · [GitHub](https://github.com/lazyloafer/SIRLM)<br>
  训练模型生成图谱关系规则，用受规则约束的消息传播反馈执行结果。

### 2026-07

- [MirrorCraft: Paired Evaluation under Hidden Rule Changes in Minecraft](https://arxiv.org/abs/2607.29218)<br>
  对照正常和修改过的合成与掉落规则，检验智能体能否按新配方行动。

- [LLMs Can See the Smoke but not the Fire: Evaluating Abductive Reasoning with Elenchos](https://arxiv.org/abs/2607.12733)<br>
  对比形式系统变更前后的行为，检验模型能否反推出被修改的推导规则。

- [Think Through a Bottleneck: Hourglass Reasoning for Rigorous Induction](https://arxiv.org/abs/2607.11696) · [GitHub](https://github.com/ZhuHuan09/hourglass-reasoning)<br>
  让模型只在各阶段传递符号结构和规则，检验语言规则归纳与修订效果。

- [ADVENT: LLM-Driven Automatic Predicate Invention for ILP](https://arxiv.org/abs/2607.01585)<br>
  让模型提出描述牌型的辅助谓词，经 Prolog 验证后用于后续规则归纳。

- [Critic Rule Induction: Improving Temporal Knowledge Graph Forecasting with Generator-Critic Language Models](https://aclanthology.org/2026.findings-acl.1471/)<br>
  让大模型从历史路径归纳时序规则，经事实与时间约束筛选后预测新事件。

### 2026-06

- [Joint Learning of Experiential Rules and Policies for Large Language Model Agents](https://arxiv.org/abs/2606.27136)<br>
  智能体从成功与失败轨迹修订行动规则，再在相似情境中检索并应用。

- [Medical Heuristic Learning: An LLM-Driven Framework for Interpretable and Auditable Clinical Decision Rules](https://arxiv.org/abs/2606.16337)<br>
  让大模型将数据特征和领域知识写成可执行的临床决策规则并逐轮检验。

- [Distilling Answer-Set Programming Rules from LLMs for Neurosymbolic Visual Question Answering](https://arxiv.org/abs/2606.03269)<br>
  大模型从问答样例扩展视觉推理的答案集程序，用求解器反馈修正规则。

- [HERO'S JOURNEY: Testing Complex Rule Induction with Text Games](https://arxiv.org/abs/2606.02556) · [GitHub](https://github.com/asherz720/HerosJourney)<br>
  让模型从文本游戏演示中归纳属性和操作规则，分测多步执行的困难。

### 2026-04

- [CHAIRO: Contextual Hierarchical Analogical Induction and Reasoning Optimization for LLMs](https://arxiv.org/abs/2604.10502)<br>
  模型检索类似内容并归纳适用的审核规则，再据此判断新内容。

- [Failing to Falsify: Evaluating and Mitigating Confirmation Bias in Language Models](https://arxiv.org/abs/2604.02485) · [GitHub](https://github.com/ayushjhaveri/llm-confirmation-bias)<br>
  让模型猜测数字三元组的判定条件，再用反例提示缓解规则探索中的确认偏误。

### 2026-03

- [VERDICT: Verifiable Evolving Reasoning with Directive-Informed Collegial Teams for Legal Judgment Prediction](https://arxiv.org/abs/2603.19306) · [GitHub](https://github.com/luckyhui235/VERDICT)<br>
  从已核验的判例中提炼裁判准则，逐项核对新案事实与法定要件。

- [Rule Learning Based on Large Language Models: A Survey](https://doi.org/10.3724/2096-7004.di.2025.0161)<br>
  梳理大模型如何从知识图谱等数据学习规则，以及如何验证和使用规则。

### 2026-02

- [Causality by Abstraction: Symbolic Rule Learning in Multivariate Timeseries with Large Language Models](https://arxiv.org/abs/2602.17829)<br>
  模型从仿真轨迹提炼带延迟条件的时序规则，用反事实输入检验泛化。

### 2026-01

- [LLM-Assisted Logic Rule Learning: Scaling Human Expertise for Time Series Anomaly Detection](https://arxiv.org/abs/2601.19255)<br>
  让大模型把供应链异常判定经验写成检测规则，再根据标注反复修订。

## 2025

### 2025-12

- [RIMRULE: Improving Tool-Using Language Agents via MDL-Guided Rule Learning](https://arxiv.org/abs/2601.00086)<br>
  模型从工具调用失败中归纳使用规则，以最小描述长度合并后检索复用。

- [Learned-Rule-Augmented Large Language Model Evaluators](https://arxiv.org/abs/2512.01958)<br>
  模型用树搜索从评分数据提炼判分规则，再学习如何按规则评价新答案。

### 2025-11

- [SVBRD-LLM: Self-Verifying Behavioral Rule Discovery for Autonomous Vehicle Identification](https://arxiv.org/abs/2511.14977)<br>
  大模型从车辆轨迹提出带阈值的驾驶行为规则，再依据误判筛选识别规则。

### 2025-10

- [RLIE: Rule Generation with Logistic Regression, Iterative Refinement, and Evaluation for Large Language Models](https://arxiv.org/abs/2510.19698)<br>
  大模型生成并修订分类规则，用逻辑回归赋权，比较加权执行与提示推理。

### 2025-09

- [Cogito, Ergo Ludo: An Agent that Learns to Play by Reasoning and Planning](https://arxiv.org/abs/2509.25052)<br>
  智能体从每轮轨迹归纳网格游戏的状态变化规则，再据此规划行动。

- [Abductive Logical Rule Induction by Bridging Inductive Logic Programming and Multimodal Large Language Models](https://arxiv.org/abs/2509.21874) · [GitHub](https://github.com/future-item/ILP-CoT)<br>
  多模态模型提出逻辑规则骨架，约束归纳逻辑程序搜索并纠正感知错误。

- [Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning](https://arxiv.org/abs/2509.03345) · [GitHub](https://github.com/byrantwithyou/inabhyd)<br>
  让模型从观测反推本体中隐藏的一阶公理，分别衡量解释力与简洁性。

### 2025-07

- [LLMs model how humans induce logically structured rules](https://arxiv.org/abs/2507.03876)<br>
  对照模型和人的概念分类结果，分析双方从示例归纳的逻辑规则是否相同。

### 2025-06

- [SLR: Automated Synthesis for Scalable Logical Reasoning](https://arxiv.org/abs/2506.15787) · [GitHub](https://github.com/ml-research/ScalableLogicalReasoning)<br>
  自动合成含关系、算术和递归条件的逻辑题，以可执行验证器训练规则归纳。

### 2025-05

- [Reasoning Can Hurt the Inductive Abilities of Large Language Models](https://arxiv.org/abs/2505.24225)<br>
  隐藏棋类和牌局的合法行动或胜负条件，分析并干预模型归纳规则时的错误。

- [Legal Rule Induction: Towards Generalizable Principle Discovery from Analogous Judicial Precedents](https://arxiv.org/abs/2505.14104) · [GitHub](https://github.com/HKUST-KnowComp/Legal-Rule-Induction)<br>
  从同类裁判归纳适用条件、行为和法律后果，按专家标注检查过度概括。

### 2025-03

- [EditLord: Learning Code Transformation Rules for Code Editing](https://arxiv.org/abs/2504.15284)<br>
  模型从编辑前后的代码归纳变换规则，再将其用于提示、微调和迭代修改。

### 2025-02

- [InductionBench: LLMs Fail in the Simplest Complexity Class](https://arxiv.org/abs/2502.15823) · [GitHub](https://github.com/Wenyueh/inductive_reasoning_benchmark)<br>
  从输入输出字符串还原最简局部改写规则集，逐条核对条件与结果。

- [ARISE: Iterative Rule Induction and Synthetic Data Generation for Text Classification](https://arxiv.org/abs/2502.05923)<br>
  从句法片段归纳分类规则，与合成样本互相筛选，再用规则向模型解释标签。

- [SymAgent: A Neural-Symbolic Self-Learning Agent Framework for Complex Reasoning over Knowledge Graphs](https://arxiv.org/abs/2502.03283)<br>
  大模型从知识图谱提炼关系规则，按规则拆解复杂问题并寻找缺失事实。

### 2025-01

- [Rule-KBQA: Rule-Guided Reasoning for Complex Knowledge Base Question Answering with Large Language Models](https://aclanthology.org/2025.coling-main.562/)<br>
  让微调模型扩充问句解析规则库，再引导符号智能体逐步构建可执行查询。

## 2024

### 2024-12

- [On the Role of Model Prior in Real-World Inductive Reasoning](https://arxiv.org/abs/2412.13645)<br>
  比较有无示例和翻转标签时生成的分类条件，检验模型先验如何影响规则归纳。

### 2024-11

- [RuAG: Learned-rule-augmented Generation for Large Language Models](https://arxiv.org/abs/2411.03349) · [GitHub](https://github.com/microsoft/RuAG)<br>
  模型定义谓词，树搜索从数据中归纳逻辑规则，再把规则写入提示。

### 2024-10

- [Mars: Situated Inductive Reasoning in an Open-World Environment](https://arxiv.org/abs/2410.08126) · [GitHub](https://github.com/XiaojuanTang/Mars)<br>
  修改挖矿产出与合成配方，让智能体回顾交互轨迹归纳规则并规划行动。

- [WALL-E: World Alignment by Rule Learning Improves World Model-based LLM Agents](https://arxiv.org/abs/2410.07484) · [GitHub](https://github.com/elated-sawyer/WALL-E)<br>
  比较模型预测与实际轨迹，归纳、更新和删减环境变化规则以辅助规划。

### 2024-08

- [IDEA: Enhancing the Rule Learning Ability of Large Language Model Agent through Induction, Deduction, and Abduction](https://arxiv.org/abs/2408.10455) · [GitHub](https://github.com/KaiyuHe998/RULEARN_IDEA)<br>
  让智能体在交互谜题中猜测物品与密码的对应规则，经行动验证和修订后解题。

### 2024-07

- [Follow the Rules: Reasoning for Video Anomaly Detection with Large Language Models](https://arxiv.org/abs/2407.10299) · [GitHub](https://github.com/Yuchen413/AnomalyRuler)<br>
  模型从少量正常视频示例归纳场景规则，再按规则定位测试视频中的异常帧。
