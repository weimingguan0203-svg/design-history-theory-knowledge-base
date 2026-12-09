# 第18章《先锋派的艺术与文学》知识蒸馏总结

> 日期：2026-12-09
> 来源：`02-sources/margolin-world-design-history-ch18/full.md`（93,957 bytes，631 行，SHA-256 `6023bc1893d8d0c144a361779441474f0223d520838c2e2f6e3eb1281aee4d44`）
> 来源状态：`registered_not_ingested`（已登记，未完成 compact-v4 摄入）

## 一、产出

- **新建知识元卡：173 张**
- **更新既有卡：30 张**（只追加第18章 source block、证据 bullet 与参考文献）
- 章节相关卡合计：203 张
- 全库知识元：2,622 张

### 类型分布（新卡）

| 类型 | 数量 |
|---|---:|
| 术语 term | 21 |
| 观念 concept | 5 |
| 工序 procedure | 7 |
| 事件 event | 12 |
| 文化 culture | 6 |
| 政治主体 political-entity | 1 |
| 机构 institution | 11 |
| 地点 place | 2 |
| 建筑 building | 0 |
| 作品 work | 37 |
| 出版物 publication | 28 |
| 人物 person | 43 |
| **合计** | **173** |

## 二、对账结果

- 分类账准入 **171** 项，实际新卡 **173** 张。
- 差额来源：
  - 苏黎世、佛罗伦萨已有地点卡，转为 `same` 补证（分类账 4 个地点中 2 个不新建）。
  - 为解析 related 链接与支撑叙述新增 4 张：德劳内盘型绘画、毕加索《三个音乐家》、《世界末日》、《仔猪》。
- 作品与出版物边界处理：书籍、诗集、宣言、杂志按 `publication`；单幅绘画、版画、封面、海报、舞台设计按 `work`。同名对象拆成“作品—出版物”两张时，用 title/name_en 区分（如《香味》木版画与 Noa Noa 书）。

## 三、既有卡补证（30 张）

- 地点：苏黎世、佛罗伦萨
- 设计、家具、新艺术、象征主义
- 维也纳工坊、维也纳分离派、艺术与手工艺运动、欧米茄工坊、罗杰·弗莱
- 适当海报派、木版画制作、平版印刷、海报
- 立体派宅院
- 巴黎、伦敦、纽约、慕尼黑、维也纳、德累斯顿、米兰、巴塞罗那、布拉格
- 法国、德意志帝国、俄罗斯帝国、意大利王国、奥匈帝国

更新脚本对每张卡校验：目标存在、未含第18章 doc_id、`source_count` 与既有 source 条数一致；更新后再次校验。全部通过。

## 四、暂缓与不建卡

- 本章分类账无 `deferred` 项。
- 书目作者、次要艺术家/作家、团体成员、次要刊物、方位地名约 80 项归入 mention，不建卡。
- 图片资产 `images/*.jpg` 未提供，未据图注臆测画面细节；卡片只使用正文与图注文字。

## 五、验证结果

| 检查 | 结果 |
|---|---|
| `_check_drafts.py` | 0 issues（173 units） |
| `render_cards.py` 二次运行 | 拒绝覆盖既有卡（预期） |
| `_verify_ch18.py` | 断链 0；重复标题 0；非双语标题 0；source_count 不一致 0 |
| `audit_content_quality.py` | 2,622 单元，0 findings |
| `audit_repo.py --summary` | 类型覆盖 15/15；结构挂接 0/4；层级挂接缺失 2,622；结构健康 85/130 |
| `portable/run_tests.py` | 250 passed，16 subtests passed |
| `audit_relation_consistency.py` | broken 0；invalid 0；missing inverse 0；weak evidence 2,082；isolated 7；over-connected 1 |
| `build_relation_index.py` | 6,013 条关系；类型覆盖 9/67；explicit 0，inferred 6,013 |
| `build_knowledge_graph_data.py` | 2,622 nodes，6,013 links |
| 图谱 headless Edge 渲染 | 2,842 circles，6,188 lines，0 console errors |

## 六、遗留债务

1. 来源仍为 `registered_not_ingested`，未完成 compact-v4 逐行覆盖证明与正式语义验收。
2. 原文图片缺失，未做图片视觉核验。
3. 未做外部事实核实；卡片均为 L1 `source_backed`，`confidence: medium`、`consensus: tentative`。
4. 全部新卡层级挂接为 0，待《世界设计史》领域配置完成后回填。
5. 关系索引以规则推断为主（explicit 0），弱证据关系随章节增加而增长（本章后 2,082 条）。
