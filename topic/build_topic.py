# -*- coding: utf-8 -*-
"""Build the British Arts and Crafts topic subset: tables, metrics and graph."""
from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False
import networkx as nx
import yaml

BASE = Path(r"C:\Users\22416\Desktop\论文知识库")
UNITS = BASE / "知识元" / "知识元卡"
REL = BASE / "COPYS(1)" / "knowledge-distillation-workflow" / "04-knowledge" / "quality" / "relation-index.yml"
OUT = BASE / "知识元" / "专题" / "英国工艺美术运动"
OUT.mkdir(parents=True, exist_ok=True)

CORE = {
    "persons": [
        "william-morris", "john-ruskin", "walter-crane", "charles-robert-ashbee",
        "william-lethaby", "philip-webb", "edward-burne-jones", "dante-gabriel-rossetti",
        "may-morris", "william-de-morgan", "cfa-voysey", "augustus-pugin",
        "arthur-mackmurdo", "cobden-sanderson", "emery-walker", "henry-cole",
        "harry-peach", "baillie-scott", "christopher-dresser", "charles-rennie-mackintosh",
    ],
    "institutions": [
        "morris-marshall-faulkner", "morris-and-co", "kelmscott-press", "doves-press",
        "essex-house-press", "art-workers-guild", "arts-and-crafts-exhibition-society",
        "guild-and-school-of-handicraft", "central-school-of-arts-and-crafts",
        "royal-college-of-art", "south-kensington-museum", "liberty-and-co",
        "home-arts-and-industries-association", "century-guild", "industrial-art-league",
        "dryad-handicrafts", "john-hardman",
    ],
    "concepts": [
        "arts-and-crafts-movement", "craft-revival", "medievalism", "honesty-of-materials",
        "art-and-life-integration", "critique-of-division-of-labor", "guild-system",
        "simplicity-of-design", "democratic-art", "socialism-and-utopia", "design-reform",
        "design-education-reform", "craft-romanticism", "commerce-and-craftsmanship",
        "pugin-decoration-structure",
    ],
    "buildings": ["red-house", "perrycroft-house", "white-house", "hill-house", "hull-house-building"],
    "works": [
        "kelmscott-chaucer-1896", "ashbee-silver-bowl-1901", "story-of-glittering-plain-1894",
        "sussex-chair-catalogue", "hobby-horse-cover-1884", "greenaway-birthday-book",
    ],
    "terms": [
        "morris-chair", "sussex-chair", "wallpaper", "tapestry", "stained-glass",
        "embroidery", "tile", "golden-type", "troy-type", "chaucer-type",
        "albion-press", "lesser-arts", "mission-style",
    ],
    "publications": [
        "news-from-nowhere", "stones-of-venice", "seven-lamps-of-architecture",
        "unto-this-last", "arts-and-crafts-journal", "craftsmanship-in-competitive-industry",
        "the-studio", "das-englische-haus", "the-craftsman", "contrasts",
        "true-principles-pointed-christian-architecture",
    ],
    "events": [
        "morris-firm-founded-1861", "arts-and-crafts-exhibition-society-founded-1887",
        "guild-and-school-of-handicraft-founded-1888", "great-exhibition-1851",
    ],
    "procedures": [
        "hand-weaving", "textile-printing", "wallpaper-printing", "stained-glass-making",
        "private-printing", "woodblock-printing-process",
    ],
    "places": ["london", "chipping-campden", "cotswolds", "merton-abbey", "south-kensington"],
    "cultures": ["pre-raphaelite-brotherhood", "british-middle-class"],
    "political-entities": ["british-empire"],
}

TYPE_ZH = {
    "person": "人物", "institution": "机构", "concept": "观念", "building": "建筑",
    "work": "作品", "term": "术语", "publication": "出版物", "event": "事件",
    "procedure": "工序", "place": "地点", "culture": "文化", "political-entity": "政治主体",
}
COLORS = {
    "person": "#3B82F6", "institution": "#8B5CF6", "concept": "#EC4899",
    "building": "#78716C", "work": "#F59E0B", "term": "#10B981",
    "publication": "#6366F1", "event": "#EF4444", "procedure": "#84CC16",
    "place": "#06B6D4", "culture": "#14B8A6", "political-entity": "#F97316",
}

BRIDGES = [
    ("persons/augustus-pugin.md", "influenced", "persons/john-ruskin.md", "拉斯金卡 S1 L53：普金《真正原理》原则得到拉斯金支持"),
    ("persons/augustus-pugin.md", "influenced", "persons/william-morris.md", "拉斯金卡 S1 L53：普金原则得到莫里斯等维多利亚设计评论家支持"),
    ("persons/john-ruskin.md", "influenced", "persons/william-morris.md", "莫里斯卡 S1 L41：莫里斯受卡莱尔和拉斯金影响"),
    ("concepts/honesty-of-materials.md", "part_of", "concepts/arts-and-crafts-movement.md", "材料诚实卡 S1 L11：拉斯金准则后来成为艺术与手工艺实践标志"),
    ("concepts/simplicity-of-design.md", "part_of", "concepts/arts-and-crafts-movement.md", "设计简洁性卡 S1 L11：与手工艺道德、材料诚实并列为运动准则"),
    ("institutions/morris-and-co.md", "successor_of", "institutions/morris-marshall-faulkner.md", "莫里斯公司卡 S1 L74：1875年莫里斯成为唯一所有人后更名"),
    ("institutions/kelmscott-press.md", "influenced", "institutions/essex-house-press.md", "艾塞克斯府卡 S1 L303：阿什比购买莫里斯两台阿尔宾机并雇佣其团队"),
    ("institutions/kelmscott-press.md", "uses_procedure", "procedures/private-printing.md", "凯尔姆斯哥特卡 S1 L260：莫里斯决心成立私人印刷企业"),
    ("institutions/kelmscott-press.md", "uses_procedure", "procedures/woodblock-printing-process.md", "乔叟集卡 S1 L276：87套伯恩-琼斯木刻插图"),
    ("institutions/morris-and-co.md", "uses_procedure", "procedures/wallpaper-printing.md", "莫里斯人物卡：设计壁纸、织物、家具与书籍"),
    ("institutions/morris-and-co.md", "uses_procedure", "procedures/textile-printing.md", "莫里斯人物卡：设计壁纸、织物、家具与书籍"),
    ("institutions/morris-and-co.md", "uses_procedure", "procedures/hand-weaving.md", "莫里斯人物卡：设计壁纸、织物、家具与书籍"),
    ("institutions/morris-and-co.md", "uses_procedure", "procedures/stained-glass-making.md", "莫里斯公司卡 S1 L74：公司维持单次性彩绘玻璃和室内业务"),
    ("works/kelmscott-chaucer-1896.md", "published_by", "institutions/kelmscott-press.md", "乔叟集卡 S1 L276：莫里斯印刷厂印制"),
    ("works/story-of-glittering-plain-1894.md", "published_by", "institutions/kelmscott-press.md", "作品卡：凯尔姆斯哥特印刷厂出版物"),
    ("publications/news-from-nowhere.md", "authored_by", "persons/william-morris.md", "《乌有乡消息》卡 S1 L108：莫里斯1893年出版"),
    ("publications/stones-of-venice.md", "authored_by", "persons/john-ruskin.md", "《威尼斯之石》卡：拉斯金1853年出版"),
    ("publications/seven-lamps-of-architecture.md", "authored_by", "persons/john-ruskin.md", "《建筑的七盏灯》卡：拉斯金1849年出版"),
    ("publications/unto-this-last.md", "authored_by", "persons/john-ruskin.md", "《给未来者言》卡：拉斯金1862年出版"),
    ("publications/contrasts.md", "authored_by", "persons/augustus-pugin.md", "《对照》卡：普金1836年出版"),
    ("publications/true-principles-pointed-christian-architecture.md", "authored_by", "persons/augustus-pugin.md", "《真正原理》卡：普金1841年出版"),
    ("works/hobby-horse-cover-1884.md", "associated_institution", "institutions/century-guild.md", "《木马》封面卡 S1 L255：世纪行会杂志封面"),
    ("publications/the-studio.md", "related_to", "concepts/arts-and-crafts-movement.md", "《工作室》卡 S1 L327：传播莫里斯、马克穆多、阿什比等人作品"),
    ("events/great-exhibition-1851.md", "related_to", "concepts/arts-and-crafts-movement.md", "艺术与手工艺运动卡 S1 L7：与科尔路线相对，把设计置于工业文化讨论核心"),
    ("publications/arts-and-crafts-journal.md", "related_to", "concepts/arts-and-crafts-movement.md", "《工艺美术》卡：以英国《工艺美术论集》为蓝本传播拉斯金与莫里斯理想"),
    ("publications/craftsmanship-in-competitive-industry.md", "authored_by", "persons/charles-robert-ashbee.md", "《竞争性行业中的工艺》卡 S1 L222：阿什比1908年著作"),
    ("publications/craftsmanship-in-competitive-industry.md", "published_by", "institutions/essex-house-press.md", "《竞争性行业中的工艺》卡 S1 L222：艾塞克斯府印刷厂出版"),
    ("institutions/century-guild.md", "related_to", "concepts/arts-and-crafts-movement.md", "世纪行会卡：艺术与手工艺运动组织"),
    ("persons/cfa-voysey.md", "related_to", "concepts/arts-and-crafts-movement.md", "沃伊齐卡：艺术与手工艺运动建筑师"),
    ("institutions/dryad-handicrafts.md", "related_to", "concepts/arts-and-crafts-movement.md", "德律阿得斯卡：受拉斯金与莫里斯影响的手工艺企业"),
    ("concepts/guild-system.md", "related_to", "concepts/arts-and-crafts-movement.md", "行会制度卡：运动以中世纪行会理想批判工厂制度"),
    ("concepts/design-reform.md", "related_to", "concepts/arts-and-crafts-movement.md", "设计改革卡：运动处于19世纪设计改革谱系"),
    ("concepts/commerce-and-craftsmanship.md", "related_to", "concepts/arts-and-crafts-movement.md", "商业与手工艺卡：运动的核心张力之一"),
    ("institutions/liberty-and-co.md", "related_to", "concepts/arts-and-crafts-movement.md", "利伯提卡：以商业化方式传播手工艺风格"),
    ("persons/christopher-dresser.md", "related_to", "concepts/arts-and-crafts-movement.md", "德雷瑟卡 S1 L117：反对普金与拉斯金原教旨主义，构成对照"),
    ("political-entities/british-empire.md", "related_to", "events/great-exhibition-1851.md", "1851年博览会卡：帝国范围与殖民展示构成运动背景"),
]


def read_card(rel: str):
    p = UNITS / rel
    text = p.read_text(encoding="utf-8")
    title = re.search(r'^title: "(.*)"$', text, re.M).group(1)
    typ = re.search(r"^type: (.*)$", text, re.M).group(1)
    doc = re.search(r"doc_id: (margolin-world-design-history-ch\d+)", text)
    return {
        "path": rel,
        "title": title,
        "type": typ,
        "doc_id": doc.group(1) if doc else "",
    }


def main():
    ids = [f"{d}/{s}.md" for d, ss in CORE.items() for s in ss]
    missing = [x for x in ids if not (UNITS / x).is_file()]
    if missing:
        raise SystemExit(f"missing: {missing}")
    meta = {x: read_card(x) for x in ids}
    rels = yaml.safe_load(REL.read_text(encoding="utf-8"))
    sub = [r for r in rels if r["source"] in meta and r["target"] in meta]

    G = nx.Graph()
    G.add_nodes_from(ids)
    for r in sub:
        G.add_edge(r["source"], r["target"])
    for a, _, b, _ in BRIDGES:
        G.add_edge(a, b)
    comps = sorted(nx.connected_components(G), key=len, reverse=True)
    main = comps[0]
    isolated = [x for x in ids if G.degree(x) == 0]
    deg = dict(G.degree())

    by_type = Counter(meta[x]["type"] for x in ids)
    by_doc = Counter(meta[x]["doc_id"] for x in ids)
    by_rel = Counter(r["relation_type"] for r in sub)
    by_rel.update(r[1] for r in BRIDGES)

    metrics = {
        "topic": "英国工艺美术运动中的手工艺理想与设计实践",
        "cards": len(ids),
        "system_relations": len(sub),
        "editorial_relations": len(BRIDGES),
        "relation_records": len(sub) + len(BRIDGES),
        "unique_edges": G.number_of_edges(),
        "by_type": dict(by_type),
        "by_primary_doc": dict(sorted(by_doc.items())),
        "by_relation_type": dict(by_rel.most_common()),
        "components": len(comps),
        "main_component": len(main),
        "isolated": isolated,
        "average_degree": round(2 * G.number_of_edges() / len(ids), 2),
        "density": round(G.number_of_edges() / (len(ids) * (len(ids) - 1) / 2), 4),
        "top_degree": sorted(((x, deg[x]) for x in ids), key=lambda z: -z[1])[:12],
    }
    (OUT / "topic_metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")

    with (OUT / "专题卡表.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["类型", "标题", "文件", "主要来源章", "度数", "分层"])
        for x in sorted(ids, key=lambda z: (meta[z]["type"], meta[z]["title"])):
            tier = "核心网络" if x in main else "参考卡"
            w.writerow([TYPE_ZH.get(meta[x]["type"], meta[x]["type"]), meta[x]["title"], x, meta[x]["doc_id"], deg[x], tier])

    with (OUT / "专题关系.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["来源", "关系", "目标", "来源标题", "目标标题", "关系层", "证据注记"])
        for r in sub:
            w.writerow([r["source"], r["relation_type"], r["target"],
                        meta[r["source"]]["title"], meta[r["target"]]["title"], "系统推断", r.get("note", "")])
        for a, rt, b, note in BRIDGES:
            w.writerow([a, rt, b, meta[a]["title"], meta[b]["title"], "专题校订", note])

    # graph: main component layout + reference-card shelf
    H = G.subgraph(main)
    pos = nx.spring_layout(H, seed=7, k=1.15, iterations=400)
    fig, ax = plt.subplots(figsize=(13, 9), dpi=300)
    for u, v in H.edges():
        ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], color="#D7DEE8", lw=0.6, zorder=1)
    for n in H.nodes():
        t = meta[n]["type"]
        ax.scatter(pos[n][0], pos[n][1], s=90 + deg[n] * 16, color=COLORS.get(t, "#94A3B8"),
                   edgecolor="white", linewidth=1.2, zorder=2)
    label_nodes = sorted(main, key=lambda z: -deg[z])[:6]
    for n in label_nodes:
        label = re.sub(r"（.*?）", "", meta[n]["title"])
        if len(label) > 12:
            label = label[:12] + "…"
        ax.annotate(label, xy=pos[n], xytext=(0, -11), textcoords="offset points",
                    ha="center", va="top", fontsize=13, zorder=3,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9))
    refs = []
    handles = [plt.Line2D([], [], marker="o", ls="", color=COLORS[t], label=TYPE_ZH[t], markersize=7)
               for t in sorted({meta[x]["type"] for x in ids}, key=lambda t: -by_type[t])]
    ax.legend(handles=handles, loc="upper left", fontsize=8.5, frameon=True, ncol=2)
    ax.set_title("英国工艺美术运动专题知识图谱：主连通分量（99 节点）", fontsize=16, pad=12)
    ax.set_ylim(min(y for _, y in pos.values()) - 0.08, max(y for _, y in pos.values()) + 0.08)
    ax.axis("off")
    plt.tight_layout()
    plt.savefig(OUT / "专题图谱.png", bbox_inches="tight", facecolor="white")
    plt.close()

    print(json.dumps(metrics, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
