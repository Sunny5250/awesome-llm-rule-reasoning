# 检索与收录说明

[返回目录](README.md) · [全部题录](docs/all.md) · [窗前基础论文](FOUNDATIONS.md)

本次快照的检索日为 2026-12-26。时间窗是 2024-06-26 至 2026-12-26，含首尾两日。最新命中是 [2026-12-24 的推理轨迹研究](https://arxiv.org/abs/2612.40886)。索引存在延迟，最后两天仍可能有未收录稿件。

## 什么是规则推理

纳入的论文要能回答下列至少一个问题。

- 给定条件及规则，哪些规则适用，能推出什么，能执行什么动作？
- 规则有例外、优先级、矛盾或版本变化时，哪些判断需要撤回，哪些应保留？
- 给定实例、局部观测或解释目标，怎样发现可检验的规则，或补齐能解释观测的前提？
- 怎样把自然语言规则转为可执行表示，并核对语义、证明、动作或评分器是否忠实？

**直接阅读路径**可从[显式规则](docs/application.md)、[规则变更](docs/change.md)和[例外](docs/defeasible.md)开始。更宽的范围包括一阶逻辑与三段论、知识图谱规则、约束谜题、特定行业裁决以及部分多模态或交互环境。综合基准只要有明确的规则任务或诊断即可列入，简介交代所涉部分。个别工作研究小模型、视觉语言模型或智能体，结果不能直接外推至通用文本大模型。

未因使用规则写的奖励函数、普通格式限制、笼统的推理标签或包含“rule”的题名自动收录。一般性数学解题、纯事实检索、无规则操作的专业问答、仅做图嵌入及无语言模型联系的逻辑算法均不在主要范围。

## 如何查找

1. 从 [arXiv](https://arxiv.org/)、[ACL Anthology](https://aclanthology.org/)、[OpenReview](https://openreview.net/)、出版方、会议论文集、研讨会及作者页面发现工作。也查阅规则学习、假设发现、逻辑推理等[综述](docs/surveys.md)及其书目。引用作者提供的代码、数据与项目链接。
2. 按下面的查询族联用 LLM、language model、agent 等词检索题名、摘要和部分全文。切分早期时间窗、单查最后四天，并回查同名论文与后续工作。批量检索实际取回约 3,700 条不同的 arXiv 题录，另用 ACL 的 [BibTeX 及摘要快照](https://aclanthology.org/anthology+abstracts.bib.gz) 在本地按题名和摘要筛选。该数量包含噪声、补查及用于判定边界的旧文献，不是逐篇精读量。
3. 将候选论文与原始元数据匹配，按主链接、规范化题名、作者与内容排重。对重点论文回看全文、实验对照、评测单位和不同版本。简介均为中文概述。作者列表来自公开书目，个别字段按论文首页校正。
4. 保留可在本次检查中访问的相关资源入口。空白可能表示项目暂未开放、链接失效或本次未找到。能访问页面不保证代码可运行、数据完整或允许再分发。

| 线索 | 代表性检索词 |
| --- | --- |
| 显式规则 | inferential rule following, rule-guided reasoning, reasoning over rules, procedural rule, rule application, rule retrieval, rule execution |
| 形式推理 | deductive reasoning, first-order logic, premise dependency, formalization, syllogism, proof verification, logical puzzles, constraint satisfaction |
| 例外与变化 | nonmonotonic, defeasible reasoning, deontic, default reasoning, rule conflict, policy drift, counterfactual, rule update |
| 归纳与溯因 | inductive logic programming, rule induction, hypothesis discovery, missing premises, abductive reasoning, rule mining, knowledge graph rules |
| 真实环境 | statutory reasoning, legal entailment, eligibility, policy compliance, standard operating procedures, guideline following, rule-governed decision |
| 基准追踪 | RuleBench, RuleArena, GuideBench, PricingLogic, DeonticBench, RuleTrek, SARA, ProofWriter, PrOntoQA, FOLIO, SemEval Task 11 |

## 日期与版本

以能核实的公开研究记录排序。arXiv 通常用提交历史 v1 的 UTC 日期，可早于编号月份和公开公告日。它是排序依据，不能保证等于互联网首次出现日。只知道会议或出版月份的题录保留 YYYY-MM，放于该月日级记录之后，同日按题名字母排序。日级记录和月级记录不推断彼此的先后。

主链接优先指向可读题录。[按发表场合浏览](docs/venues.md)收集有会议、期刊、共享任务、研讨会或正式论文集链接的论文。会议名和年份来自出版方或会务记录，表格的 Date 是排序日期，因而可能与 Venue 年份不同。[TMLR 综述](https://openreview.net/pdf?id=d7W38UzUg0) 采用卷首的 2025 年 4 月。题名和简介采用检索日可得的版本。另版字段可指向正式发表页、会期证据、早稿或扩充稿。未系统判定每篇预印本的录用状态。

- [RuleArena](https://arxiv.org/abs/2412.08972) 的预印本在 2024 年 12 月，后见于 [ACL 2025](https://aclanthology.org/2025.acl-long.27/)，只计一次。[DeonticBench](https://arxiv.org/abs/2604.04443v2) 的任务数按 v2 解读，排序仍用 v1。
- [SOPBench](https://arxiv.org/abs/2503.08669) 与其 [EMNLP 版](https://aclanthology.org/2026.emnlp-main.936/) 合并。[SOP-Bench](https://arxiv.org/abs/2506.08119) 是另一组作者的工业流程任务。
- [HAR 论文](https://link.springer.com/chapter/10.1007/978-3-031-84595-6_1) 按章节上线日，[ISWC 论文](https://ris.uni-paderborn.de/record/61041) 和 [NLL2FR 论文](https://jurisinformaticscenter.github.io/NLL2FR2025/) 按已查到的早期会议月份计入。[AutoSOP](https://www.amazon.science/publications/dont-prompt-graph-it-reliable-sop-compliance-via-workflow-graphs) 按 [AABA4ET 举办月份](https://marscod.github.io/AABA4ET.NeurIPS.2026/) 排序。
- [Rule2Text 早版](https://arxiv.org/abs/2507.23740) 和[扩充版](https://arxiv.org/abs/2508.10971) 合并并取早版日。[ProofGrid](https://aclanthology.org/2025.findings-emnlp.661/) 和 [2026 扩展报告](https://arxiv.org/abs/2605.12524) 同样合并。[XAgents 早稿](https://arxiv.org/abs/2411.13932) 已撤，采用[现行版本](https://arxiv.org/abs/2509.10054)。
- 共享任务介绍和不同团队的系统报告分开统计。[SemEval 2026 Task 11](docs/shared-task.md) 含 1 篇总述和 32 篇系统报告。比较方法时请先核对子任务、语言和前提是否含噪声。

## 局限

这是以提高召回率为目标的人工整理目录。部分 arXiv 查询到达结果数上限，部分查询失败后改用更短的检索式。部分 OpenReview 页面、出版方和合订本访问受限。英语元数据覆盖更好，可能漏掉中文或其他语言的本地会议、非索引技术报告、作者改题和近期预印本。未逐篇复现实验或校验每一版原始数据，无法证明穷尽性。

数据按论文计数。B 涵盖基准、数据、生成器和系统性评测套件，M 涵盖新方法、可执行管线及共享任务系统，D 表示有独立诊断贡献，S 表示综述。标签可重叠，主主题互斥。BibTeX 是便于导入的基础题录，提交正式参考文献时应核对出版版本和页码。
