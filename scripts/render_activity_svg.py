"""Plot weekly and weekday totals using wide or stacked layouts."""

from collections import Counter
from datetime import date, timedelta
import json
from pathlib import Path

from svg_utils import GRID, MINT, activity_panel, text

ROOT = Path(__file__).resolve().parents[1]


def render(data, compact=False):
    weekly, weekdays = Counter(), Counter()
    for entry in data["days"]:
        day = date.fromisoformat(entry["date"])
        weekly[day - timedelta(days=day.weekday())] += entry["count"]
        weekdays[day.weekday()] += entry["count"]

    width, height = (380, 355) if compact else (800, 193)
    svg = activity_panel(width, height, "Contribution trends", "Weekly totals and totals by weekday over the calendar above.")
    svg.append(text(22, 32, "Weekly contributions", "number", 18))
    left, right, base = 52, (width-24 if compact else 458), 143
    peak = max(weekly.values())
    for value, y in [(peak, 66), (0, base)]:
        svg.append(text(left-8, y+4, value, "muted", 11, 'text-anchor="end"'))
        svg.append(f'<path d="M{left} {y}H{right}" stroke="{GRID}"/>')
    weeks = sorted(weekly)
    points = []
    for i, week in enumerate(weeks):
        x = left + i * (right-left) / max(1, len(weeks)-1)
        y = base - weekly[week] * 77 / max(1, peak)
        points.append(f"{x:.2f},{y:.2f}")
    coords = " ".join(points)
    svg.append(f'<polygon points="{left},{base} {coords} {right},{base}" fill="#19342c"/>')
    svg.append(f'<polyline points="{coords}" fill="none" stroke="{MINT}" stroke-width="2.5" stroke-linejoin="round"/>')
    for point, week in zip(points, weeks):
        x, y = point.split(",")
        svg.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="transparent"><title>Week of {week}: {weekly[week]} contributions</title></circle>')
    for x, entry, anchor in [(left, data["days"][0], "start"), (right, data["days"][-1], "end")]:
        label = date.fromisoformat(entry["date"]).strftime("%d %b %Y")
        svg.append(text(x, base+24, label, "muted", 11, f'text-anchor="{anchor}"'))

    if compact:
        svg.append(f'<path d="M22 189H358" stroke="{GRID}"/>')
        x0, end, top = 22, width-22, 220
    else:
        svg.append(f'<path d="M484 22V170" stroke="{GRID}"/>')
        x0, end, top = 506, width-22, 32
    svg.append(text(x0, top, "Totals by weekday", "number", 18))
    base = top+111
    step = (end-x0)/7
    peak = max(weekdays.values())
    for i, label in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
        count = weekdays[i]
        x = x0 + (i+.5)*step
        h = 70*count/max(1, peak)
        color = MINT if count == peak else "#488c71"
        svg.append(f'<rect x="{x-8:.2f}" y="{base-h:.2f}" width="16" height="{h:.2f}" rx="3" fill="{color}"/>')
        svg.append(text(round(x, 2), round(base-h-8, 2), count, "bright", 12, 'text-anchor="middle"'))
        svg.append(text(round(x, 2), base+16, label, "muted", 11, 'text-anchor="middle"'))
    return "\n".join(svg + ["</svg>"]) + "\n"


if __name__ == "__main__":
    data = json.loads((ROOT / "data/contributions.json").read_text())
    for compact, name in [(False, "activity-trends.svg"), (True, "activity-trends-mobile.svg")]:
        (ROOT / name).write_text(render(data, compact))
