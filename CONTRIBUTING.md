# 补充论文

请附论文原文链接，用一句话说明模型使用或归纳了什么规则。例如，RuleArena 要求模型对照航空公司的行李政策计算费用。

收录时间为 2024 年 6 月 26 日至 2026 年 12 月 26 日，按首次可查的公开记录倒排。预印本与会议版合并。只用规则做奖励、判分或筛选数据的文章不收录。

编辑 [papers.json](data/papers.json)，参照同类条目填写。基准、方法、分析和综述分别用 B、M、D、S 标记。涉及多种贡献的论文可以同时标记。首页选读在 [readme.md.in](scripts/readme.md.in)。

用 Python 3.9 或更高版本更新并检查书目。

```sh
python3 scripts/build.py
python3 scripts/build.py --check
```
