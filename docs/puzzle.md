# 逻辑谜题与约束满足

[首页](../README.md) · [全部论文](all.md) · [基准](benchmarks.md) · [方法](methods.md) · [诊断](diagnostics.md) · [综述](surveys.md)

共 **26** 篇，按日期倒序。B 基准，M 方法，D 诊断，S 综述。只知月份的记录置于该月末尾。详见[日期和收录规则](../METHODOLOGY.md)。

[2026](#2026) · [2025](#2025) · [2024](#2024)

## 2026

### 2026-12

- 2026-12-13 · [Reasoning Without Generation: Constraint Solving with a Frozen Decision Model and a Symbolic Controller](https://arxiv.org/abs/2612.23085)<br>
  让冻结的决策模型仅对候选选项打分，由符号控制器推进多步约束求解。<br>
  逻辑谜题与约束满足 · `M`

### 2026-11

- 2026-11-02 · [From Natural Language to Exact Cover: A Neuro-Symbolic Approach to Zebra Puzzles](https://arxiv.org/abs/2611.03641)<br>
  把自然语言斑马谜题解析为精确覆盖问题，由确定性求解器完成组合搜索。<br>
  逻辑谜题与约束满足 · `M`

### 2026-09

- 2026-09-16 · [Clueing up LLMs with Tool-Augmented Deductive Reasoning](https://arxiv.org/abs/2609.18736)<br>
  将多轮游戏中尚未排除的可能性记录为矩阵，辅助模型按演绎约束更新候选。<br>
  逻辑谜题与约束满足 · `M`

### 2026-08

- 2026-08-20 · **RuleMaze** · [Rule-Compliant Visual Spatial Planning for Multimodal Large Language Models](https://arxiv.org/abs/2608.20237)<br>
  把语言规则、逻辑和函数结合生成迷宫，测试多模态模型规划时是否遵守附加条件。<br>
  逻辑谜题与约束满足 · `B` `M` · [GitHub](https://github.com/oceanflowlab/RuleMaze)

### 2026-07

- 2026-07-02 · **CoC-Seduce** · [Assessing Rule Adherence of LLM Adjudicators in Call of Cthulhu TRPG](https://arxiv.org/abs/2607.02802)<br>
  在明示规则的桌面角色扮演情境中改变玩家说法，检验模型裁判能否维持相同裁决标准。<br>
  逻辑谜题与约束满足 · `B` · [GitHub](https://github.com/answerrtx/CoC-Seduce)

### 2026-03

- 2026-03-17 · **Clue** · [How Clued up are LLMs? Evaluating Multi-Step Deductive Reasoning in a Text-Based Game Environment](https://arxiv.org/abs/2603.17169)<br>
  用文字版多人推理游戏检查多轮证据排除，并检验结构化谜题微调能否迁移。<br>
  逻辑谜题与约束满足 · `B` `D`

- 2026-03-02 · **Pencil Puzzle Bench** · [Pencil Puzzle Bench: A Benchmark for Multi-Step Verifiable Reasoning](https://arxiv.org/abs/2603.02119)<br>
  以多类纸笔谜题检验逐步约束推理，对中间步骤提供确定性验证。<br>
  逻辑谜题与约束满足 · `B`

## 2025

### 2025-12

- 2025-12-18 · [A Solver-in-the-Loop Framework for Improving LLMs on Answer Set Programming for Logic Puzzle Solving](https://arxiv.org/abs/2512.17093)<br>
  将答案集求解器置于指令微调环路，用逻辑谜题的可执行结果改善语义解析。<br>
  逻辑谜题与约束满足 · `M` · [AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/39714/43675)

### 2025-11

- 2025-11-08 · **PRIME (grid puzzles)** · [Evaluating Implicit Biases in LLM Reasoning through Logic Grid Puzzles](https://arxiv.org/abs/2511.06160)<br>
  在逻辑网格题中系统操纵社会属性，检查刻板印象是否干扰由线索约束的推断。<br>
  逻辑谜题与约束满足 · `B` `D` · [ACL Findings 2026](https://aclanthology.org/2026.findings-acl.571/) · [GitHub](https://github.com/FatimaJahara/PRIME)

- 2025-11-05 · **MultiZebraLogic** · [MultiZebraLogic: A Multilingual Logical Reasoning Benchmark](https://arxiv.org/abs/2511.03553)<br>
  用九种语言呈现斑马谜题，额外控制干扰线索和任务难度。<br>
  逻辑谜题与约束满足 · `B` · [RESOURCEFUL 2026](https://aclanthology.org/2026.resourceful-4.12/) · [GitHub](https://github.com/alexandrainst/zebra_puzzles)

### 2025-10

- 2025-10-14 · **HardcoreLogic** · [HardcoreLogic: Challenging Large Reasoning Models with Long-tail Logic Puzzle Games](https://arxiv.org/abs/2510.12563)<br>
  对常见游戏增加复杂度、改变规则和条件，测试模型解决陌生变体的能力。<br>
  逻辑谜题与约束满足 · `B`

- 2025-10-13 · **PHANTOM RECALL** · [PHANTOM RECALL: When Familiar Puzzles Fool Smart Models](https://arxiv.org/abs/2510.11812)<br>
  对熟悉的谜题做定向扰动，测试模型会否忽略修改后的条件并复现旧解。<br>
  逻辑谜题与约束满足 · `B` `D`

### 2025-06

- 2025-06-23 · **Baba is LLM** · [Baba is LLM: Reasoning in a Game with Dynamic Rules](https://arxiv.org/abs/2506.19095)<br>
  在可通过移动文字改变规则的游戏里，要求模型同时追踪规则变化与环境状态。<br>
  逻辑谜题与约束满足 · `B` · [GitHub](https://github.com/fien99/LLM_babaisyou)

- 2025-06-05 · **LogicPuzzleRL** · [LogicPuzzleRL: Cultivating Robust Mathematical Reasoning in LLMs via Reinforcement Learning](https://arxiv.org/abs/2506.04821)<br>
  用七类逻辑谜题强化学习，训练约束传播、空间一致性与符号演绎，并检查迁移。<br>
  逻辑谜题与约束满足 · `M`

### 2025-05

- 2025-05-20 · **KORGym** · [KORGym: A Dynamic Game Platform for LLM Reasoning Evaluation](https://arxiv.org/abs/2505.14552)<br>
  将低领域知识依赖的推理任务扩展为动态游戏环境，按交互结果评价模型。<br>
  逻辑谜题与约束满足 · `B` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ebfa4297cd6419f64efe86f657ba49d0-Abstract-Conference.html) · [GitHub](https://github.com/multimodal-art-projection/KORGym)

- 2025-05-20 · **SATBench** · [SATBench: Benchmarking LLMs' Logical Reasoning via Automated Puzzle Generation from SAT Formulas](https://arxiv.org/abs/2505.14615)<br>
  把布尔可满足性公式变成自然语言谜题，借助求解器控制逻辑结构与真值。<br>
  逻辑谜题与约束满足 · `B` · [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1716/) · [GitHub](https://github.com/Anjiang-Wei/SATBench)

- 2025-05-19 · [A Reality Check of Language Models as Formalizers on Constraint Satisfaction Problems](https://arxiv.org/abs/2505.13252)<br>
  在四个约束基准上比较直接求解与翻译成两种形式语言再求解的差异。<br>
  逻辑谜题与约束满足 · `D`

### 2025-03

- 2025-03-28 · **QuestBench** · [QuestBench: Can LLMs ask the right question to acquire information in reasoning tasks?](https://arxiv.org/abs/2503.22674)<br>
  在约束问题中隐去必要变量，测试模型能否通过最少的澄清问题补齐前提。<br>
  逻辑谜题与约束满足 · `B` · [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c42c8d51556fabb4b57fc86d3d3d0d09-Abstract-Datasets_and_Benchmarks_Track.html)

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

- 2025-02-20 · **Logic-RL** · [Logic-RL: Unleashing LLM Reasoning with Rule-Based Reinforcement Learning](https://arxiv.org/abs/2502.14768)<br>
  在骑士与无赖逻辑题上用可验证奖励训练，约束输出并检查结论。<br>
  逻辑谜题与约束满足 · `M` · [GitHub](https://github.com/Unakar/Logic-RL)

- 2025-02-17 · **Logic.py** · [Logic.py: Bridging the Gap between LLMs and Constraint Solvers](https://arxiv.org/abs/2502.15776)<br>
  把斑马谜题转换成可执行约束表示，用外部求解器搜索满足全部线索的赋值。<br>
  逻辑谜题与约束满足 · `M`

- 2025-02-03 · **ZebraLogic** · [ZebraLogic: On the Scaling Limits of LLMs for Logical Reasoning](https://arxiv.org/abs/2502.01100)<br>
  由约束满足问题生成逻辑网格题，按搜索空间与复杂度检查推理扩展性。<br>
  逻辑谜题与约束满足 · `B` `D` · [ICML 2025](https://proceedings.mlr.press/v267/lin25i.html) · [Dataset](https://huggingface.co/datasets/allenai/ZebraLogicBench)

## 2024

### 2024-07

- 2024-07-04 · **ZPS** · [Solving Zebra Puzzles Using Constraint-Guided Multi-Agent Systems](https://arxiv.org/abs/2407.03956)<br>
  多智能体把斑马谜题的线索交给证明器，再由自动评分器核对网格。<br>
  逻辑谜题与约束满足 · `M`
