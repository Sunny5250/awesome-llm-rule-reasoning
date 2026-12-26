# 如何补充或更正

感谢提供漏收的论文、正式版本、作者代码、日期校正和归类建议。请先查看[收录标准](METHODOLOGY.md)，并用题名片段或 arXiv 编号搜索[全表](docs/all.md)。

日常添加条目时编辑 [data/papers.json](data/papers.json) 的记录，再由 Python 3.9 及以上版本生成各个入口。无需安装额外依赖。

```sh
python3 scripts/build.py
python3 scripts/build.py --check
```

| 字段 | 含义 |
| --- | --- |
| date / date_source | 可核实的排序日期与来源。已知月份时保留 YYYY-MM。 |
| venue | 已核实的会议、期刊或研讨会及年份。仅核实到预印本时留空，另有正式出版记录时用 other_version 链接到来源。 |
| title / authors | 原题及按论文顺序列出的作者数组。 |
| paper / other_version | 主论文 HTTPS 链接及可选的另一版本或日期证据链接。 |
| roles | 数组，使用 B、M、D、S 表示基准、方法、诊断和综述。 |
| topic | 选择 scripts/build.py 中 TOPICS 的一个键。 |
| name | 简称或资源名，没有通行名称时使用空字符串。 |
| summary | 用中文写明输入、规则操作和可验证的贡献。 |
| resources | 作者提供的代码、模型、数据或主页链接数组。无可靠入口时留空数组。 |

首页精选表格维护在 scripts/front.py，分类图和时间线维护在 scripts/figures.py，页面模板位于 scripts/。需要更新这些内容时请改源文件后重新生成。

更正时请给出题录、原文或作者项目的依据。相同工作的新版本优先更新已有记录。不要上传无分发许可的 PDF、数据集、访问凭据或内部材料。提交前确认所有生成视图与主表一致。
