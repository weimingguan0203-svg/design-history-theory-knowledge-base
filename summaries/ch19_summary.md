# 第19章《第一次世界大战》知识蒸馏总结

> 日期：2026-12-09
> 来源：`02-sources/margolin-world-design-history-ch19/full.md`（25,662 bytes，125 行，SHA-256 `3064decca23f2723dea986ef4b8d11e1c7fe1608abec6f92e91e529ed7897a4b`）
> 来源状态：`registered_not_ingested`（已登记，未完成 compact-v4 摄入）

## 一、产出

- **新建知识元卡：125 张**
- **更新既有卡：25 张**（只追加第19章 source block、证据 bullet 与参考文献）
- 章节相关卡合计：150 张
- 全库知识元：2,747 张

### 类型分布（新卡）

| 类型 | 数量 |
|---|---:|
| 术语 term | 12 |
| 观念 concept | 4 |
| 工序 procedure | 4 |
| 事件 event | 10 |
| 文化 culture | 3 |
| 政治主体 political-entity | 3 |
| 机构 institution | 12 |
| 地点 place | 4 |
| 建筑 building | 0 |
| 作品 work | 32 |
| 出版物 publication | 2 |
| 人物 person | 39 |
| **合计** | **125** |

## 二、对账结果

- 分类账准入 **124** 项，实际新卡 **125** 张。
- 差额来源：施耐德公司已有同对象机构卡，转为 `same`；为解析事件链接新增同盟国、协约国 2 张政治主体卡。
- 武器、坦克、飞机、飞艇与海报按 `work`；武器类别与战争形态按 `term`；宣传机构与军火企业按 `institution`；战役、击沉、参战、停战按 `event`。

## 三、既有卡补证（25 张）

- 施耐德公司、设计、克虏伯公司、马克沁机枪、卢西塔尼亚号
- 卢西恩·伯恩哈德、汉斯·鲁迪·尔特、路德维希·霍尔维恩、马尔切洛·达多维奇、雨果·容克斯
- 海报之友协会、适当海报派、海报、平版印刷
- 德意志帝国、奥匈帝国、奥斯曼帝国、法兰西第三共和国、俄罗斯帝国、意大利王国、大英帝国、美国
- 巴黎、伦敦、纽约

更新脚本对每张卡校验：目标存在、未含第19章 doc_id、`source_count` 与既有 source 条数一致；更新后再次校验。全部通过。

## 四、暂缓与不建卡

- 本章分类账无 `deferred` 项。
- 书目作者、次要插画师/官员、型号变体、次要机构、方位地名约 40 项归入 mention，不建卡。
- 图片资产 `images/*.jpg` 未提供，未据图注臆测画面细节；卡片只使用正文与图注文字。

## 五、验证结果

| 检查 | 结果 |
|---|---|
| `_check_drafts.py` | 0 issues（125 units） |
| `render_cards.py` 二次运行 | 拒绝覆盖既有卡（预期） |
| `_verify_ch19.py` | 断链 0；重复标题 0；非双语标题 0；source_count 不一致 0 |
| `audit_content_quality.py` | 2,747 单元，0 findings |
| `audit_repo.py --summary` | 类型覆盖 15/15；结构挂接 0/4；层级挂接缺失 2,747；结构健康 85/130 |
| `portable/run_tests.py` | 250 passed，16 subtests passed |
| `audit_relation_consistency.py` | broken 0；invalid 0；missing inverse 0；weak evidence 2,150；isolated 7；over-connected 1 |
| `build_relation_index.py` | 6,268 条关系；类型覆盖 9/67；explicit 0，inferred 6,268 |
| `build_knowledge_graph_data.py` | 2,747 nodes，6,268 links |
| 图谱 headless Edge 渲染 | 2,967 circles，6,449 lines，0 console errors |

## 六、遗留债务

1. 来源仍为 `registered_not_ingested`，未完成 compact-v4 逐行覆盖证明与正式语义验收。
2. 原文图片缺失，未做图片视觉核验。
3. 未做外部事实核实；卡片均为 L1 `source_backed`，`confidence: medium`、`consensus: tentative`。
4. 全部新卡层级挂接为 0，待《世界设计史》领域配置完成后回填。
5. 关系索引以规则推断为主（explicit 0），弱证据关系随章节增加而增长（本章后 2,150 条）。
