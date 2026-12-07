"""Render the contribution calendar at desktop and narrow profile widths."""

from datetime import date, timedelta
import json
from pathlib import Path

from svg_utils import CALENDAR_COLORS, GRID, activity_panel, text

ROOT = Path(__file__).resolve().parents[1]


def render(data, compact=False):
    days, stats = data["days"], data["stats"]
    first = date.fromisoformat(days[0]["date"])
    last = date.fromisoformat(days[-1]["date"])
    sunday = first - timedelta(days=(first.weekday() + 1) % 7)
    weeks = (last - sunday).days // 7 + 1
    width = 380 if compact else 800
    columns = (weeks + 1) // 2 if compact else weeks
    left = 49 if compact else 62
    step = (width - left - 23) / columns
    grid_y = 239 if compact else 157
    row_step = 12 if compact else 14
    strip_height = 118
    height = grid_y + 7 * row_step + (strip_height if compact else 0) + 43
    period = f"{first:%d %b %Y} – {last:%d %b %Y}"
    svg = activity_panel(width, height, "Contribution calendar", period)
    svg.append(text(22, 31, "Contribution calendar", "number", 19))
    if compact:
        svg.append(text(22, 53, period, "muted", 12))
    else:
        svg.append(text(width-22, 31, period, "muted", 13, 'text-anchor="end"'))

    metrics = [("Contributions", f"{stats['total']:,}"), ("Active days", stats["active_days"]),
               ("Current streak", stats["current_streak"]), ("Longest streak", stats["longest_streak"])]
    columns_of_metrics = 2 if compact else 4
    for i, (label, value) in enumerate(metrics):
        row, col = divmod(i, columns_of_metrics)
        x = 22 + col * (width-40) / columns_of_metrics
        y = 92 + row*53 if compact else 79
        if label.endswith("streak"):
            value = f"{value} day" if value == 1 else f"{value} days"
        svg.append(text(x, y, value, "number", 24 if compact else 28))
        svg.append(text(x, y+20, label, "muted", 11 if compact else 13))
    svg.append(f'<path d="M22 {grid_y-42}H{width-22}" stroke="{GRID}"/>')

    previous_strip = None
    for day in days:
        current = date.fromisoformat(day["date"])
        week, weekday = divmod((current-sunday).days, 7)
        strip, column = divmod(week, columns)
        top = grid_y + strip*strip_height
        x = left + column*step
        if strip != previous_strip:
            for row, label in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
                svg.append(text(left-8, top+row*row_step+9, label, "muted", 11, 'text-anchor="end"'))
            last_label = -100
            previous_strip = strip
        label_start = current == first and current.day <= 21
        if (label_start or current.day == 1) and x-last_label >= 30 and x <= width-31:
            svg.append(text(round(x, 2), top-9, current.strftime("%b"), "muted", 11))
            last_label = x
        svg.append(f'<rect x="{x:.2f}" y="{top+weekday*row_step}" width="{step-2.5:.2f}" '
                   f'height="{row_step-2.5}" rx="2" fill="{CALENDAR_COLORS[day["level"]]}">'
                   f'<title>{current}: {day["count"]} contributions</title></rect>')

    y = height-20
    svg.append(text(width-151, y, "Less", "muted", 11))
    for i, color in enumerate(CALENDAR_COLORS):
        svg.append(f'<rect x="{width-121+13*i}" y="{y-9}" width="10" height="10" rx="2" fill="{color}"/>')
    svg.append(text(width-22, y, "More", "muted", 11, 'text-anchor="end"'))
    return "\n".join(svg + ["</svg>"]) + "\n"


if __name__ == "__main__":
    data = json.loads((ROOT / "data/contributions.json").read_text())
    for compact, name in [(False, "contrib-heatmap.svg"), (True, "contrib-heatmap-mobile.svg")]:
        (ROOT / name).write_text(render(data, compact))
