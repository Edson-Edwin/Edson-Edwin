"""Plot weekly totals and weekday totals from the same calendar as the heatmap."""

from collections import Counter
from datetime import date, timedelta
import json
from pathlib import Path

from svg_utils import start, text

ROOT = Path(__file__).resolve().parents[1]


def render(data):
    weekly = Counter()
    weekdays = Counter()
    for entry in data["days"]:
        day = date.fromisoformat(entry["date"])
        weekly[day - timedelta(days=day.weekday())] += entry["count"]
        weekdays[day.weekday()] += entry["count"]

    svg = start(860, 233, "Weekly and weekday contribution totals", "activity.sh")
    svg.append(text(26, 70, "Weekly contributions", "bright", 16))
    svg.append(text(598, 70, "Totals by weekday", "bright", 16))
    first, last = data["days"][0]["date"], data["days"][-1]["date"]
    svg.append(text(26, 91, f"{first} to {last}", "muted", 11))

    peak = max(weekly.values())
    step = 508 / len(weekly)
    for value, y in [(peak, 114), (0, 194)]:
        svg.append(text(47, y + 3, value, "muted", 10, 'text-anchor="end"'))
        svg.append(f'<path d="M54 {y}h508" stroke="#30363d"/>')
    for i, (week, count) in enumerate(sorted(weekly.items())):
        height = 80 * count / max(peak, 1)
        x = 54 + i * step
        svg.append(f'<rect x="{x:.2f}" y="{194-height:.2f}" width="{step-2:.2f}" '
                   f'height="{height:.2f}" rx="1" fill="#39d353">'
                   f'<title>Week of {week}: {count} contributions</title></rect>')
    svg.append(text(54, 215, "First week", "muted", 10))
    svg.append(text(562, 215, "Latest week", "muted", 10, 'text-anchor="end"'))

    scale = max(max(weekdays.values()), 1)
    for i, label in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
        count = weekdays[i]
        y = 94 + i * 19
        svg.append(text(598, y + 3, label, "muted", 11))
        svg.append(f'<rect x="631" y="{y-6}" width="{155*count/scale:.2f}" '
                   f'height="8" rx="2" fill="#58a6ff"/>')
        svg.append(text(832, y + 3, count, "bright", 11, 'text-anchor="end"'))
    svg.append("</svg>")
    return "\n".join(svg) + "\n"


if __name__ == "__main__":
    data = json.loads((ROOT / "data/contributions.json").read_text())
    (ROOT / "activity-trends.svg").write_text(render(data))
