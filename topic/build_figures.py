# -*- coding: utf-8 -*-
"""Topic figures for the report: type distribution and core subgraph."""
from __future__ import annotations

import csv
import json
import re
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
OUT = BASE / "知识元" / "专题" / "英国工艺美术运动"
REL = BASE / "COPYS(1)" / "knowledge-distillation-workflow" / "04-knowledge" / "quality" / "relation-index.yml"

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

rows = list(csv.DictReader((OUT / "专题卡表.csv").open(encoding="utf-8-sig")))
ids = [r["文件"] for r in rows]
metrics = json.loads((OUT / "topic_metrics.json").read_text(encoding="utf-8"))

# type distribution
types = metrics["by_type"]
labels = [TYPE_ZH[k] for k, _ in sorted(types.items(), key=lambda kv: -kv[1])]
vals = [v for _, v in sorted(types.items(), key=lambda kv: -kv[1])]
fig, ax = plt.subplots(figsize=(9, 4.8), dpi=300)
bars = ax.barh(labels, vals, color="#4F7FEA")
ax.invert_yaxis()
for b, v in zip(bars, vals):
    ax.text(v + 0.4, b.get_y() + b.get_height() / 2, str(v), va="center", fontsize=9)
ax.set_xlabel("知识元数量", fontsize=10)
ax.set_title("专题知识元类型分布（N=105）", fontsize=14, pad=10)
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig(OUT / "专题类型分布.png", bbox_inches="tight", facecolor="white")
plt.close()

# core subgraph
core = [
    "persons/william-morris.md", "persons/john-ruskin.md", "persons/augustus-pugin.md",
    "concepts/arts-and-crafts-movement.md", "concepts/honesty-of-materials.md",
    "concepts/simplicity-of-design.md", "concepts/medievalism.md",
    "institutions/morris-marshall-faulkner.md", "institutions/morris-and-co.md",
    "institutions/kelmscott-press.md", "institutions/essex-house-press.md",
    "institutions/guild-and-school-of-handicraft.md", "buildings/red-house.md",
    "persons/philip-webb.md", "persons/edward-burne-jones.md", "persons/dante-gabriel-rossetti.md",
    "works/kelmscott-chaucer-1896.md", "publications/news-from-nowhere.md",
    "terms/wallpaper.md", "terms/tapestry.md", "terms/stained-glass.md",
    "terms/morris-chair.md", "procedures/private-printing.md", "procedures/woodblock-printing-process.md",
    "persons/charles-robert-ashbee.md", "places/chipping-campden.md",
]
meta = {}
for rel in ids:
    t = (UNITS / rel).read_text(encoding="utf-8")
    meta[rel] = {
        "title": re.search(r'^title: "(.*)"$', t, re.M).group(1),
        "type": re.search(r"^type: (.*)$", t, re.M).group(1),
    }
topic_rels = list(csv.DictReader((OUT / "专题关系.csv").open(encoding="utf-8-sig")))
G = nx.Graph()
G.add_nodes_from(core)
for r in topic_rels:
    if r["来源"] in core and r["目标"] in core:
        G.add_edge(r["来源"], r["目标"])

pos = nx.kamada_kawai_layout(G)
fig, ax = plt.subplots(figsize=(11, 8), dpi=300)
for u, v in G.edges():
    ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], color="#D7DEE8", lw=0.9, zorder=1)
for n in G.nodes():
    t = meta[n]["type"]
    ax.scatter(pos[n][0], pos[n][1], s=220 + G.degree(n) * 45, color=COLORS.get(t, "#94A3B8"),
               edgecolor="white", linewidth=1.4, zorder=2)
for n in G.nodes():
    label = re.sub(r"（.*?）", "", meta[n]["title"])
    if len(label) > 12:
        label = label[:12] + "…"
    ax.annotate(label, xy=pos[n], xytext=(0, -11), textcoords="offset points",
                ha="center", va="top", fontsize=9.5, zorder=3,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))
ax.set_title("手工艺理想的实践链条：核心关联子图", fontsize=15, pad=12)
ax.axis("off")
plt.tight_layout()
plt.savefig(OUT / "专题核心子图.png", bbox_inches="tight", facecolor="white")
plt.close()
print("figures done", G.number_of_nodes(), G.number_of_edges())
