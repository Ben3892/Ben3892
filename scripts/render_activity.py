"""Render README activity SVGs from a GitHub GraphQL contribution calendar."""

import argparse
import json
import math
from html import escape
from pathlib import Path


def _format_contributions(count):
    unit = "contribution" if count == 1 else "contributions"
    return f"{count:,} {unit}"


def render(days, username, dark):
    if dark:
        palette = {
            "background": "#0d1117",
            "border": "#30363d",
            "text": "#e6edf3",
            "muted": "#8b949e",
            "grid": "#21262d",
            "line": "#58a6ff",
            "area_top_opacity": "0.26",
            "area_bottom_opacity": "0.02",
            "grad_id": "activity-area-dark",
        }
    else:
        palette = {
            "background": "#ffffff",
            "border": "#d0d7de",
            "text": "#1f2328",
            "muted": "#59636e",
            "grid": "#eaeef2",
            "line": "#0969da",
            "area_top_opacity": "0.18",
            "area_bottom_opacity": "0.01",
            "grad_id": "activity-area-light",
        }

    counts = [day["contributionCount"] for day in days]
    total = sum(counts)
    max_count = max(counts)
    active_days = sum(1 for count in counts if count > 0)
    ceiling = max(4, math.ceil(max_count / 4) * 4)

    left_x, right_x = 56, 926
    baseline_y, plot_height = 200, 124
    last_index = len(days) - 1
    points = [
        (
            left_x + index * (right_x - left_x) / max(1, last_index),
            baseline_y - count * plot_height / ceiling,
        )
        for index, count in enumerate(counts)
    ]

    peak_index = counts.index(max_count) if max_count > 0 else -1
    title = f"{username}'s GitHub Activity"
    subtitle = (
        f"{_format_contributions(total)} · {days[0]['date']} — {days[-1]['date']}"
    )
    summary = f"Peak {max_count}/day · Active {active_days}/{len(days)}d"

    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="260" '
        'viewBox="0 0 960 260" role="img" aria-labelledby="title description">',
        f'<title id="title">{escape(title)}</title>',
        f'<desc id="description">{escape(subtitle)} ({escape(summary)})</desc>',
        "<defs>",
        f'<linearGradient id="{palette["grad_id"]}" x1="0" y1="0" x2="0" y2="1">',
        f'<stop offset="0%" stop-color="{palette["line"]}" '
        f'stop-opacity="{palette["area_top_opacity"]}"/>',
        f'<stop offset="100%" stop-color="{palette["line"]}" '
        f'stop-opacity="{palette["area_bottom_opacity"]}"/>',
        "</linearGradient>",
        "</defs>",
        f'<rect x="0.5" y="0.5" width="959" height="259" rx="12" '
        f'fill="{palette["background"]}" stroke="{palette["border"]}"/>',
        '<g font-family="-apple-system,BlinkMacSystemFont,Segoe UI,sans-serif">',
        f'<text x="28" y="32" font-size="17" font-weight="600" '
        f'fill="{palette["text"]}">{escape(title)}</text>',
        f'<text x="{right_x}" y="32" text-anchor="end" font-size="12" '
        f'font-weight="500" fill="{palette["muted"]}">{escape(summary)}</text>',
        f'<text x="28" y="51" font-size="12" fill="{palette["muted"]}">'
        f'{escape(subtitle)}</text>',
    ]

    for index in range(5):
        y = baseline_y - index * (plot_height // 4)
        dash = "" if index == 0 else ' stroke-dasharray="3 4"'
        svg.extend([
            f'<path d="M{left_x} {y}H{right_x}" stroke="{palette["grid"]}" '
            f'fill="none"{dash}/>',
            f'<text x="{left_x - 11}" y="{y + 4}" text-anchor="end" '
            f'font-size="11" fill="{palette["muted"]}">{ceiling * index // 4}</text>',
        ])

    coordinates = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    if len(points) > 1:
        svg.extend([
            f'<polygon points="{left_x},{baseline_y} {coordinates} '
            f'{points[-1][0]:.1f},{baseline_y}" '
            f'fill="url(#{palette["grad_id"]})"/>',
            f'<polyline points="{coordinates}" fill="none" '
            f'stroke="{palette["line"]}" stroke-width="2.25" '
            'stroke-linejoin="round" stroke-linecap="round"/>',
        ])

    for index, ((x, y), day) in enumerate(zip(points, days)):
        count = day["contributionCount"]
        tooltip = f'{day["date"]}: {_format_contributions(count)}'
        if index == peak_index:
            svg.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" '
                f'fill="{palette["line"]}" stroke="{palette["background"]}" '
                f'stroke-width="2"><title>{escape(tooltip)}</title></circle>'
            )
            svg.append(
                f'<text x="{x:.1f}" y="{y - 10:.1f}" text-anchor="middle" '
                f'font-size="11" font-weight="600" fill="{palette["line"]}">'
                f'{count}</text>'
            )
        elif count > 0:
            svg.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" '
                f'fill="{palette["background"]}" stroke="{palette["line"]}" '
                f'stroke-width="1.8"><title>{escape(tooltip)}</title></circle>'
            )
        else:
            svg.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" '
                f'fill="{palette["line"]}" fill-opacity="0.3">'
                f'<title>{escape(tooltip)}</title></circle>'
            )

        show_label = (
            index == 0
            or index == last_index
            or (index % 7 == 0 and last_index - index >= 5)
        )
        if show_label:
            svg.append(
                f'<text x="{x:.1f}" y="222" text-anchor="middle" '
                f'font-size="11" fill="{palette["muted"]}">{day["date"][5:]}</text>'
            )

    svg.extend([
        f'<text x="28" y="246" font-size="11" fill="{palette["muted"]}">'
        'Source: GitHub contribution calendar · Updated daily</text>',
        "</g></svg>\n",
    ])
    return "\n".join(svg)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--username", required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("assets"))
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = sorted(
        (day for week in calendar["weeks"] for day in week["contributionDays"]),
        key=lambda day: day["date"],
    )[-31:]
    if not days:
        raise ValueError("GitHub returned an empty contribution calendar")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for dark, filename in [(False, "github-activity.svg"), (True, "github-activity-dark.svg")]:
        (args.output_dir / filename).write_text(
            render(days, args.username, dark), encoding="utf-8"
        )


if __name__ == "__main__":
    main()
