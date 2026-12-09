# 设计史论知识库 / Design History Theory Knowledge Base

仓库地址：https://github.com/weimingguan0203-svg/design-history-theory-knowledge-base

以马格林（Victor Margolin）《世界设计史》第1—19章为语料的设计史论知识库，包含 2,747 条知识元、6,268 条关系，以及一个以“英国工艺美术运动中的手工艺理想与设计实践”为主题的专题子库。

## 规模

- 知识元卡：**2,747** 张，15 个类型
- 关系记录：**6,268** 条
- 来源章节：**19** 章
- 专题子库：**105** 张核心卡、**204** 条关系记录（168 条系统推断 + 36 条专题校订）、去重 **146** 对节点边

## 目录

| 目录/文件 | 内容 |
|---|---|
| `knowledge-units/` | 2,747 张知识元卡，按 15 个类型分目录 |
| `知识元总目录.csv` | 全部卡片的类型、标题、路径清单 |
| `ledgers/` | 第1—19章分类账；`序言与总论/` 为导论、总论、序言等 5 份 |
| `summaries/` | 第6—19章蒸馏总结 |
| `topic/` | 英国工艺美术运动专题：卡表、关系表、指标、图谱、Word/PDF 报告、生成脚本 |
| `graph/` | 全库知识图谱 HTML、图谱数据、关系索引 |
| `sources/` | 来源总目录与各章 manifest（**不包含**原书全文，见下） |

## 查看图谱

直接用浏览器打开 `graph/knowledge-graph.html`。该页面依赖同目录的 `knowledge-graph-data.js` 与 `knowledge-graph-data.json`，请保持相对位置。

## 专题报告

`topic/英国工艺美术运动专题知识库建设报告.docx`（PDF 同目录）。

专题数据：

- `topic/专题卡表.csv`：105 张卡的类型、路径、来源章、度数、分层
- `topic/专题关系.csv`：204 条关系，区分“系统推断/专题校订”，附证据注记
- `topic/topic_metrics.json`：节点、关系、连通分量、度数等指标
- `topic/专题图谱.png`、`专题核心子图.png`、`专题类型分布.png`

## 复现

```bash
python topic/build_topic.py      # 生成专题卡表、关系表、指标与总图
python topic/build_figures.py    # 生成类型分布与核心子图
python topic/build_topic_report.py
```

脚本默认路径为作者本地目录，复现时需按仓库位置调整 `BASE` / `UNITS`。

## 证据与限制

- 卡片均为 L1 `source_backed`，`confidence: medium`，`consensus: tentative`。
- 关系索引中的系统关系为规则推断（`weak_inference`）；专题校订关系为人工阅读后补入，逐条附证据注记。
- 未做外部文献交叉验证、图片视觉核验与 compact-v4 覆盖证明；层级挂接尚未回填。
- 专题库主连通分量为 99 张，另有 4 张边界参考卡（白屋、霍尔馆建筑、格林纳威生日书、英国中产阶级）未强行连边。

## 版权说明

本仓库**不包含**《世界设计史》原书全文或图片。`sources/manifests/` 仅保留各章文本的 SHA-256、字节数与登记状态，供溯源与校验；卡片中的引文与行号指向作者本地登记的工作文本。如需复核原文，请使用合法获得的版本。
