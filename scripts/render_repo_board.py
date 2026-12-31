"""Render Chinese and English repository status boards in both color schemes."""

import argparse
import json
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

FONT_FAMILY = (
    "-apple-system,BlinkMacSystemFont,Segoe UI,"
    "PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif"
)
MONO_FAMILY = (
    "ui-monospace,SFMono-Regular,SF Mono,Menlo,Consolas,Liberation Mono,monospace"
)

LANGUAGE_COLORS = {
    "Python": "#3572A5",
    "HTML": "#e34c26",
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "C++": "#f34b7d",
    "CUDA": "#3A4E3A",
    "Shell": "#89e051",
}

REPOS = [
    {
        "name": "AgentProbe",
        "focus": "编程代理 12 组成对任务",
        "focus_en": "12 pairs of agent tasks",
        "pills": [("演示 10 组", "green"), ("40 条轨迹", "blue")],
        "default_lang": ("HTML", "#e34c26"),
    },
    {
        "name": "data_evaluation_loop",
        "focus": "题级评测切片与 AIME 诊断",
        "focus_en": "Question-level AIME analysis",
        "pills": [("AIME Replay", "green"), ("标注外置", "amber")],
        "default_lang": ("Python", "#3572A5"),
    },
    {
        "name": "nano_model_experiment_framework",
        "focus": "最小训练 · 实验记忆 · GRPO",
        "focus_en": "Training, memory and GRPO",
        "pills": [("CPU & Contract", "blue"), ("GPU 待验证", "amber")],
        "default_lang": ("Python", "#3572A5"),
    },
    {
        "name": "domain_routing_distillation",
        "focus": "领域条件蒸馏路由与对照配置",
        "focus_en": "Domain routing and controls",
        "pills": [("CPU Smoke", "blue"), ("GPU 待复现", "amber")],
        "default_lang": ("Python", "#3572A5"),
    },
    {
        "name": "search_agent_environment",
        "focus": "BM25 / FAISS / 重排离线检索",
        "focus_en": "BM25, FAISS and reranking",
        "pills": [("API Ready", "green"), ("GPU 待验证", "amber")],
        "default_lang": ("Python", "#3572A5"),
    },
]

ENGLISH_LABELS = {
    "演示 10 组": "10 demo pairs",
    "40 条轨迹": "40 traces",
    "标注外置": "External labels",
    "GPU 待复现": "GPU rerun pending",
    "GPU 待验证": "GPU tests pending",
}


def _palette(dark):
    if dark:
        return {
            "bg": "#0d1117",
            "header_bg": "#161b22",
            "row_alt": "#131922",
            "border": "#30363d",
            "border_soft": "#21262d",
            "text": "#e6edf3",
            "muted": "#8b949e",
            "link": "#58a6ff",
            "pills": {
                "green": ("#12261e", "#3fb950", "#238636"),
                "blue": ("#122c49", "#58a6ff", "#1f6feb"),
                "amber": ("#272115", "#d29922", "#9e6a03"),
            },
        }
    return {
        "bg": "#ffffff",
        "header_bg": "#f6f8fa",
        "row_alt": "#fafbfc",
        "border": "#d0d7de",
        "border_soft": "#eaeef2",
        "text": "#1f2328",
        "muted": "#59636e",
        "link": "#0969da",
        "pills": {
            "green": ("#dafbe1", "#1a7f37", "#a7e4b5"),
            "blue": ("#ddf4ff", "#0969da", "#9cd0fc"),
            "amber": ("#fff8c5", "#9a6700", "#e9cc78"),
        },
    }


def _estimate_text_width(text, font_size):
    total = 0.0
    for ch in text:
        if ord(ch) > 127:
            total += font_size * 1.02
        elif ch in "ilI1.,|: /":
            total += font_size * 0.38
        elif ch.isupper():
            total += font_size * 0.68
        else:
            total += font_size * 0.56
    return total


def _to_shanghai_date(iso_timestamp):
    if not iso_timestamp:
        return ""
    try:
        dt = datetime.fromisoformat(iso_timestamp.replace("Z", "+00:00"))
        return dt.astimezone(timezone(timedelta(hours=8))).strftime("%Y-%m-%d")
    except ValueError:
        return iso_timestamp[:10]


def _parse_repo_metrics(raw_data):
    metrics = {}
    if not raw_data:
        return metrics
    if isinstance(raw_data, dict) and "data" in raw_data:
        user_data = (raw_data.get("data") or {}).get("user") or {}
        for value in user_data.values():
            if isinstance(value, dict) and value.get("name"):
                lang = value.get("primaryLanguage") or {}
                metrics[value["name"]] = {
                    "stars": value.get("stargazerCount", 0),
                    "pushed_at": _to_shanghai_date(value.get("pushedAt") or ""),
                    "lang": lang.get("name"),
                    "lang_color": lang.get("color"),
                }
    elif isinstance(raw_data, list):
        for item in raw_data:
            if isinstance(item, dict) and item.get("name"):
                metrics[item["name"]] = {
                    "stars": item.get("stargazers_count", 0),
                    "pushed_at": _to_shanghai_date(item.get("pushed_at") or ""),
                    "lang": item.get("language"),
                    "lang_color": None,
                }
    return metrics


def render(repo_metrics, username, dark, updated_date=None, english=False):
    p = _palette(dark)
    width = 960
    row_h = 48
    header_h = 84
    footer_h = 34
    height = header_h + len(REPOS) * row_h + footer_h

    total_stars = sum(
        (repo_metrics.get(r["name"], {}).get("stars") or 0) for r in REPOS
    )
    date_label = updated_date or datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d")
    right_summary = f"{len(REPOS)} Public Repos"
    if total_stars >= 10:
        right_summary += f" · ★ {total_stars:,}"
    right_summary += f" · Synced {date_label}"
    heading = "Open-source projects" if english else "Open-Source & Verification Matrix · 开源状态看板"
    legend = (
        "Green marks replays or APIs · Blue marks scripted or CPU tests · Amber marks pending validation"
        if english else "图例：绿色 = 已有回放/接口验证 · 蓝色 = CPU 合成/契约测试 · 琥珀色 = 目标 GPU / 外部依赖边界"
    )

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(username)} Open-Source Verification Matrix</title>',
        '<desc id="desc">Public repositories with focus areas, verification boundaries, and synced GitHub metadata.</desc>',
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" '
        f'rx="12" fill="{p["bg"]}" stroke="{p["border"]}"/>',
        f'<g font-family="{FONT_FAMILY}">',
        f'<text x="24" y="31" font-size="15.5" font-weight="600" fill="{p["text"]}">'
        f'{escape(heading)}</text>',
        f'<text x="936" y="31" text-anchor="end" font-size="11.5" fill="{p["muted"]}">'
        f'{escape(right_summary)}</text>',
        f'<rect x="1" y="48" width="{width - 2}" height="34" fill="{p["header_bg"]}"/>',
        f'<path d="M1 48H{width - 1}" stroke="{p["border_soft"]}" fill="none"/>',
        f'<path d="M1 82H{width - 1}" stroke="{p["border"]}" fill="none"/>',
        f'<text x="24" y="69" font-size="10.5" font-weight="600" letter-spacing="0.5" '
        f'fill="{p["muted"]}">REPOSITORY</text>',
        f'<text x="292" y="69" font-size="10.5" font-weight="600" letter-spacing="0.5" '
        f'fill="{p["muted"]}">CORE FOCUS</text>',
        f'<text x="518" y="69" font-size="10.5" font-weight="600" letter-spacing="0.5" '
        f'fill="{p["muted"]}">VERIFICATION STATUS</text>',
        f'<text x="792" y="69" font-size="10.5" font-weight="600" letter-spacing="0.5" '
        f'fill="{p["muted"]}">SYNCED METRICS</text>',
    ]

    for idx, repo in enumerate(REPOS):
        ry = header_h + idx * row_h
        if idx % 2 == 1:
            svg.append(
                f'<rect x="1" y="{ry}" width="{width - 2}" height="{row_h}" '
                f'fill="{p["row_alt"]}"/>'
            )
        if idx > 0:
            svg.append(
                f'<path d="M24 {ry}H936" stroke="{p["border_soft"]}" fill="none"/>'
            )

        mid_y = ry + row_h / 2 + 4
        svg.append(
            f'<text x="24" y="{mid_y:.1f}" font-family="{MONO_FAMILY}" '
            f'font-size="12" font-weight="600" fill="{p["link"]}">'
            f'{escape(repo["name"])}</text>'
        )
        svg.append(
            f'<text x="292" y="{mid_y:.1f}" font-size="12" fill="{p["text"]}">'
            f'{escape(repo["focus_en" if english else "focus"])}</text>'
        )

        # Status pills
        px = 518.0
        pill_h = 22
        pill_y = ry + (row_h - pill_h) / 2
        for label, tone in repo["pills"]:
            if english:
                label = ENGLISH_LABELS.get(label, label)
            bg_c, text_c, stroke_c = p["pills"][tone]
            pw = round(_estimate_text_width(label, 10.5) + 18)
            svg.extend([
                f'<rect x="{px:.0f}" y="{pill_y:.1f}" width="{pw}" height="{pill_h}" '
                f'rx="11" fill="{bg_c}" stroke="{stroke_c}"/>',
                f'<text x="{px + pw / 2:.1f}" y="{pill_y + 14.5:.1f}" '
                f'text-anchor="middle" font-size="10.5" font-weight="600" '
                f'fill="{text_c}">{escape(label)}</text>',
            ])
            px += pw + 8

        # Synced metrics column
        live = repo_metrics.get(repo["name"], {})
        lang_name = live.get("lang") or repo["default_lang"][0]
        lang_color = (
            live.get("lang_color")
            or LANGUAGE_COLORS.get(lang_name)
            or repo["default_lang"][1]
        )
        stars = live.get("stars")
        pushed_at = live.get("pushed_at")

        top_y = ry + 19
        bot_y = ry + 36
        svg.extend([
            f'<circle cx="797" cy="{top_y - 3.5}" r="4" fill="{escape(lang_color)}"/>',
            f'<text x="807" y="{top_y}" font-size="11.5" font-weight="500" '
            f'fill="{p["text"]}">{escape(lang_name)}</text>',
        ])
        if stars is not None and stars >= 5:
            star_text = f"★ {stars:,}"
            svg.append(
                f'<text x="936" y="{top_y}" text-anchor="end" font-size="11.5" '
                f'font-weight="600" fill="{p["muted"]}">{escape(star_text)}</text>'
            )
        pushed_label = f"Updated {pushed_at}" if pushed_at else "Public repo"
        svg.append(
            f'<text x="792" y="{bot_y}" font-size="10.5" fill="{p["muted"]}">'
            f'{escape(pushed_label)}</text>'
        )

    footer_y = header_h + len(REPOS) * row_h
    svg.extend([
        f'<path d="M1 {footer_y}H{width - 1}" stroke="{p["border_soft"]}" fill="none"/>',
        f'<text x="24" y="{footer_y + 21}" font-size="10.5" fill="{p["muted"]}">'
        f'{escape(legend)}</text>',
        f'<text x="936" y="{footer_y + 21}" text-anchor="end" font-size="10.5" '
        f'fill="{p["muted"]}">github.com/{escape(username)}</text>',
        "</g></svg>\n",
    ])
    return "\n".join(svg)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=None)
    parser.add_argument("--username", default="Ben3892")
    parser.add_argument("--output-dir", type=Path, default=Path("assets"))
    parser.add_argument("--date", default=None)
    args = parser.parse_args()

    raw_data = None
    if args.input and args.input.exists():
        try:
            raw_data = json.loads(args.input.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            raw_data = None
    repo_metrics = _parse_repo_metrics(raw_data)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for english, lang in [(False, ""), (True, "-en")]:
        for dark, theme in [(False, ""), (True, "-dark")]:
            (args.output_dir / f"repo-board{lang}{theme}.svg").write_text(
                render(repo_metrics, args.username, dark, updated_date=args.date, english=english),
                encoding="utf-8",
            )


if __name__ == "__main__":
    main()
