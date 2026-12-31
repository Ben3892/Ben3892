"""Render Chinese and English profile boards in both color schemes."""

import argparse
from html import escape
from pathlib import Path

FONT_FAMILY = (
    "-apple-system,BlinkMacSystemFont,Segoe UI,"
    "PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif"
)
MONO_FAMILY = (
    "ui-monospace,SFMono-Regular,SF Mono,Menlo,Consolas,Liberation Mono,monospace"
)


def _palette(dark):
    if dark:
        return {
            "bg": "#0d1117",
            "card": "#161b22",
            "border": "#30363d",
            "border_soft": "#21262d",
            "text": "#e6edf3",
            "muted": "#8b949e",
            "arrow": "#6e7681",
            "blue": "#58a6ff",
            "blue_bg": "#122c49",
            "purple": "#a371f7",
            "purple_bg": "#221933",
            "green": "#3fb950",
            "green_bg": "#12261e",
            "amber": "#d29922",
            "amber_bg": "#272115",
            "pill_bg": "#21262d",
            "pill_text": "#c9d1d9",
        }
    return {
        "bg": "#ffffff",
        "card": "#f6f8fa",
        "border": "#d0d7de",
        "border_soft": "#eaeef2",
        "text": "#1f2328",
        "muted": "#59636e",
        "arrow": "#8c959f",
        "blue": "#0969da",
        "blue_bg": "#ddf4ff",
        "purple": "#8250df",
        "purple_bg": "#fbefff",
        "green": "#1a7f37",
        "green_bg": "#dafbe1",
        "amber": "#9a6700",
        "amber_bg": "#fff8c5",
        "pill_bg": "#eaeef2",
        "pill_text": "#24292f",
    }


def render_overview(dark, english=False):
    p = _palette(dark)
    cards = [
        {
            "kicker": "MODEL & TRAINING",
            "metric": "100B MoE",
            "title": "Pretraining to post-training" if english else "预训练 · 中训练 · 后训练",
            "sub": "Baidu AMU · Previously Search" if english else "百度 AMU · 原搜索策略部",
            "accent": p["blue"],
            "accent_bg": p["blue_bg"],
        },
        {
            "kicker": "DISTILLATION",
            "metric": "90+%",
            "title": "Teacher performance retained" if english else "裁剪模型恢复 Teacher 能力",
            "sub": "Distillation after pruning" if english else "Forward KL / NTP 领域路由",
            "accent": p["purple"],
            "accent_bg": p["purple_bg"],
        },
        {
            "kicker": "DATA PIPELINE",
            "metric": "~100B",
            "title": "Math and code tokens" if english else "有效 Token 数学与代码数据",
            "sub": "Synthesis · Filtering · Testing" if english else "合成 · 过滤 · 沙箱校验",
            "accent": p["green"],
            "accent_bg": p["green_bg"],
        },
        {
            "kicker": "EVAL & OPEN SOURCE",
            "metric": "5 Repos",
            "title": "12 AgentProbe task pairs" if english else "AgentProbe 12 组成对任务",
            "sub": "Evaluation · Training · Retrieval" if english else "题级归因 · 最小训练 · 检索",
            "accent": p["amber"],
            "accent_bg": p["amber_bg"],
        },
    ]

    width, height = 960, 148
    card_w, card_h, gap = 228, 136, 16
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Ben (Jiangan) Yuan · Research &amp; Engineering Snapshot</title>',
        '<desc id="desc">100B MoE pre-training and post-training, 90+% offline distillation recovery, ~100B math/code token pipeline, and 5 public open-source repositories.</desc>',
        f'<g font-family="{FONT_FAMILY}">',
    ]

    for idx, card in enumerate(cards):
        x = idx * (card_w + gap)
        y = 6
        svg.extend([
            f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{card_w - 1}" height="{card_h - 1}" '
            f'rx="11" fill="{p["bg"]}" stroke="{p["border"]}"/>',
            f'<rect x="{x + 16}" y="{y + 14}" width="26" height="4" rx="2" fill="{card["accent"]}"/>',
            f'<text x="{x + 50}" y="{y + 20}" font-size="10" font-weight="600" '
            f'letter-spacing="0.6" fill="{p["muted"]}">{escape(card["kicker"])}</text>',
            f'<text x="{x + 16}" y="{y + 64}" font-size="28" font-weight="700" '
            f'fill="{p["text"]}">{escape(card["metric"])}</text>',
            f'<text x="{x + 16}" y="{y + 94}" font-size="12.5" font-weight="600" '
            f'fill="{p["text"]}">{escape(card["title"])}</text>',
            f'<text x="{x + 16}" y="{y + 116}" font-size="11" '
            f'fill="{p["muted"]}">{escape(card["sub"])}</text>',
        ])

    svg.append("</g></svg>\n")
    return "\n".join(svg)


def render_research_loop(dark, english=False):
    p = _palette(dark)
    width, height = 960, 304
    heading = "Research workflow" if english else "Research & Engineering Loop · 可复盘实验闭环"
    feedback = (
        "Match token budgets · Filter traces · Retest past predictions"
        if english else "闭环反哺：等 Token 对照 · 筛除电报体轨迹 · 跨实验记忆排序"
    )

    stages = [
        {
            "num": "01",
            "title": "Data synthesis and filtering" if english else "数据合成与过滤",
            "accent": p["green"],
            "accent_bg": p["green_bg"],
            "bullets": [
                "Math and code data (~100B tokens)",
                "Multi-hop search with entity graphs",
                "Skill curricula and sandbox checks",
            ] if english else [
                "数学 / 代码闭环（~100B 级 Token）",
                "Wikipedia + 实体图多跳搜索轨迹",
                "原子能力课程数据与沙箱校验",
            ],
            "repos": ["search_agent_environment"],
        },
        {
            "num": "02",
            "title": "Training objectives" if english else "蒸馏与训练目标",
            "accent": p["blue"],
            "accent_bg": p["blue_bg"],
            "bullets": [
                "Forward KL and domain routing",
                "1B proxy tuning and cross-vocabulary KD",
                "Recursive SFT · Megatron Bridge · verl",
            ] if english else [
                "Forward KL 恢复（90+%）与领域路由",
                "1B Proxy 超参搜索 & 跨词表 MOPD",
                "递归 SFT · Megatron Bridge · verl",
            ],
            "repos": ["domain_routing_distillation", "nano_model_experiment_framework"],
        },
        {
            "num": "03",
            "title": "Evaluation and diagnosis" if english else "评测归因与行为诊断",
            "accent": p["purple"],
            "accent_bg": p["purple_bg"],
            "bullets": [
                "First errors and pass@k by skill",
                "Kimi K2.6 and K3 reasoning traces",
                "AgentProbe · 12 task pairs",
            ] if english else [
                "题级切片、首错定位与 pass@k 迁移",
                "多 Teacher 判分 & K2.6 / K3 轨迹",
                "AgentProbe 12 组成对任务",
            ],
            "repos": ["data_evaluation_loop", "AgentProbe"],
        },
    ]

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Research &amp; Engineering Closed Loop</title>',
        '<desc id="desc">Closed-loop workflow connecting data synthesis, distillation and training objectives, and problem-level evaluation and agent diagnosis.</desc>',
        "<defs>",
        f'<marker id="arrow-fwd-{"dark" if dark else "light"}" viewBox="0 0 10 10" '
        'refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">',
        f'<path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="{p["arrow"]}"/>',
        "</marker>",
        "</defs>",
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" '
        f'rx="12" fill="{p["bg"]}" stroke="{p["border"]}"/>',
        f'<g font-family="{FONT_FAMILY}">',
        f'<text x="24" y="31" font-size="15.5" font-weight="600" fill="{p["text"]}">'
        f'{escape(heading)}</text>',
        f'<text x="936" y="31" text-anchor="end" font-size="11.5" fill="{p["muted"]}">'
        'Data Synthesis → Objective &amp; Training → Diagnosis → Iteration</text>',
        f'<path d="M24 44H936" stroke="{p["border_soft"]}" fill="none"/>',
    ]

    card_w, card_h, gap = 280, 178, 36
    start_x, start_y = 24, 58
    marker_id = f'arrow-fwd-{"dark" if dark else "light"}'

    for idx, stage in enumerate(stages):
        x = start_x + idx * (card_w + gap)
        y = start_y
        svg.extend([
            f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{card_w - 1}" height="{card_h - 1}" '
            f'rx="10" fill="{p["card"]}" stroke="{p["border"]}"/>',
            f'<rect x="{x + 14}" y="{y + 13}" width="26" height="20" rx="6" '
            f'fill="{stage["accent_bg"]}"/>',
            f'<text x="{x + 27}" y="{y + 27}" text-anchor="middle" font-size="11" '
            f'font-weight="700" fill="{stage["accent"]}">{stage["num"]}</text>',
            f'<text x="{x + 49}" y="{y + 27.5}" font-size="13.5" font-weight="600" '
            f'fill="{p["text"]}">{stage["title"]}</text>',
            f'<path d="M{x + 14} {y + 43}H{x + card_w - 14}" stroke="{p["border_soft"]}" fill="none"/>',
        ])

        for b_idx, bullet in enumerate(stage["bullets"]):
            by = y + 63 + b_idx * 22
            svg.extend([
                f'<circle cx="{x + 19}" cy="{by - 4}" r="2.2" fill="{stage["accent"]}"/>',
                f'<text x="{x + 28}" y="{by}" font-size="11.5" fill="{p["text"]}">'
                f'{escape(bullet)}</text>',
            ])

        # Repo pills at bottom of stage card
        repo_y = y + 126
        for r_idx, repo in enumerate(stage["repos"]):
            ry = repo_y + r_idx * 22
            pill_w = min(card_w - 28, max(92, len(repo) * 6.4 + 18))
            svg.extend([
                f'<rect x="{x + 14}" y="{ry}" width="{pill_w:.0f}" height="18" rx="5" '
                f'fill="{p["pill_bg"]}"/>',
                f'<text x="{x + 22}" y="{ry + 12.5}" font-family="{MONO_FAMILY}" '
                f'font-size="10" fill="{p["pill_text"]}">{escape(repo)}</text>',
            ])

        if idx < 2:
            ax1 = x + card_w + 5
            ax2 = x + card_w + gap - 5
            ay = y + card_h // 2
            svg.append(
                f'<path d="M{ax1} {ay}H{ax2}" stroke="{p["arrow"]}" '
                f'stroke-width="1.6" fill="none" marker-end="url(#{marker_id})"/>'
            )

    # Bottom feedback loop from stage 03 back to stage 01 and stage 02
    c1 = start_x + card_w // 2
    c2 = start_x + (card_w + gap) + card_w // 2
    c3 = start_x + 2 * (card_w + gap) + card_w // 2
    bottom_edge = start_y + card_h
    loop_y = 274
    svg.extend([
        f'<path d="M{c3} {bottom_edge + 2} V{loop_y} H{c1} V{bottom_edge + 6}" '
        f'stroke="{p["arrow"]}" stroke-width="1.4" stroke-dasharray="4 4" '
        f'fill="none" marker-end="url(#{marker_id})"/>',
        f'<path d="M{c2} {loop_y} V{bottom_edge + 6}" stroke="{p["arrow"]}" '
        f'stroke-width="1.4" stroke-dasharray="4 4" fill="none" '
        f'marker-end="url(#{marker_id})"/>',
        f'<rect x="268" y="{loop_y - 12}" width="424" height="24" rx="12" '
        f'fill="{p["bg"]}" stroke="{p["border"]}"/>',
        f'<text x="480" y="{loop_y + 4}" text-anchor="middle" font-size="11" '
        f'font-weight="500" fill="{p["muted"]}">'
        f'{escape(feedback)}</text>',
        "</g></svg>\n",
    ])
    return "\n".join(svg)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("assets"))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for english, lang in [(False, ""), (True, "-en")]:
        for dark, theme in [(False, ""), (True, "-dark")]:
            suffix = f"{lang}{theme}.svg"
            (args.output_dir / f"profile-overview{suffix}").write_text(
                render_overview(dark, english), encoding="utf-8"
            )
            (args.output_dir / f"research-loop{suffix}").write_text(
                render_research_loop(dark, english), encoding="utf-8"
            )


if __name__ == "__main__":
    main()
