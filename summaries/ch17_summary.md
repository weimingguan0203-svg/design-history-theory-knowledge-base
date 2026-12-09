# 第17章《欧美现代设计》知识蒸馏总结

> 日期：2026-12-09
> 来源：`02-sources/margolin-world-design-history-ch17/full.md`（177,000 bytes，828 行，SHA-256 `7f67f48d465da42aee5421a5285c01cdcd0c42c8d33fa43f6f3b48eb5eea737e`）
> 来源状态：`registered_not_ingested`（已登记，未完成 compact-v4 摄入）

## 一、产出

- **新建知识元卡：242 张**
- **更新既有卡：30 张**（只追加第17章 source block、证据 bullet 与参考文献）
- 章节相关卡合计：272 张
- 全库知识元：2,449 张

### 类型分布（新卡）

| 类型 | 数量 |
|---|---:|
| 术语 term | 23 |
| 观念 concept | 5 |
| 工序 procedure | 4 |
| 事件 event | 14 |
| 文化 culture | 4 |
| 政治主体 political-entity | 0 |
| 机构 institution | 41 |
| 地点 place | 7 |
| 建筑 building | 6 |
| 作品 work | 37 |
| 出版物 publication | 17 |
| 人物 person | 84 |
| **合计** | **242** |

## 二、对账结果

- 分类账准入 **221** 项，实际新卡 **242** 张。
- 差额来源：
  - 10 项分类账准入在磁盘上已有同对象卡，转为 `same`：四国政治主体（德意志帝国、俄罗斯帝国、意大利王国、法兰西第三共和国）、Peter Behrens、Eugène Gaillard、William Lethaby、Hermann Muthesius、Ricordi、标准化。
  - 31 项分类账未列、但为解析 related 链接与支撑叙述所必需的新增卡：汽车、飞机 2 术语；奥斯莫比仪表盘、凯迪拉克、米其林人、罗德橡木餐具、打孔卡 5 作品；克利夫兰铸字公司、慕尼黑工作室联合会 2 机构；库诺、本顿、蒂曼、施奈德勒、梅内尔等 22 人物。
- 分类账中 4 个政治主体虽标 `admit`，因既有卡已覆盖，本轮不再新建，只补第17章证据。

## 三、既有卡补证（30 张）

核心补证对象：

- 设计、家具、陶器、造船
- Peter Behrens、Hermann Muthesius、Eugène Gaillard、William Lethaby
- 标准化
- Ricordi
- 德意志帝国、俄罗斯帝国、意大利王国、法兰西第三共和国
- 阿姆斯特丹
- Henry van de Velde

另有 14 张只追加一条本章证据：海报、平版印刷、打字机、铸字、卡斯隆体、商标、William Morris、John Ruskin、艺术与手工艺运动、维也纳工坊、Josef Hoffmann、Walter Crane、中央工艺美术学校、Charles Robert Ashbee。

更新脚本对每张卡校验：目标存在、未含第17章 doc_id、`source_count` 与既有 source 条数一致；更新后再次校验。全部通过。

## 四、暂缓与不建卡

- `terms/eckmann`、`terms/stile-liberty` 已有卡，本章相关内容改作补证，未新建。
- 书目作者、次要设计师/制造商、品牌型号、方位地名约 120 项归入 mention，不建卡。
- 图片资产 `images/*.jpg` 未提供，未据图注臆测画面细节；卡片只使用正文与图注文字。

## 五、验证结果

| 检查 | 结果 |
|---|---|
| `_check_drafts.py` | 0 issues（242 units） |
| `render_cards.py` 二次运行 | 拒绝覆盖既有卡（预期） |
| `_verify_ch17.py` | 断链 0；重复标题 0；非双语标题 0；source_count 不一致 0 |
| `audit_content_quality.py` | 2,449 单元，0 findings |
| `audit_repo.py --summary` | 类型覆盖 15/15；结构挂接 0/4；层级挂接缺失 2,449 |
| `portable/run_tests.py` | 250 passed，16 subtests passed |
| `audit_relation_consistency.py` | broken 0；invalid 0；missing inverse 0；weak evidence 1,969；isolated 7；over-connected 1 |
| `build_relation_index.py` | 5,646 条关系；类型覆盖 9/67；explicit 0，inferred 5,646 |
| `build_knowledge_graph_data.py` | 2,449 nodes，5,646 links |
| 图谱 headless Edge 渲染 | 2,669 circles，5,832 lines，0 console errors |

## 六、遗留债务

1. 来源仍为 `registered_not_ingested`，未完成 compact-v4 逐行覆盖证明与正式语义验收。
2. 原文图片缺失，未做图片视觉核验。
3. 未做外部事实核实；卡片均为 L1 `source_backed`，`confidence: medium`、`consensus: tentative`。
4. 全部新卡层级挂接为 0，待《世界设计史》领域配置完成后回填。
5. 关系索引以规则推断为主（explicit 0），弱证据关系随章节增加而增长（本章后 1,969 条）。
