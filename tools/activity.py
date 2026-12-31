"""Draws assets for the Activity section from the GitHub contribution calendar.

The calendar counts private contributions too (they show on the profile), so it
reflects real work, not just public repos. A daily workflow runs this and
publishes the result to the `output` branch.

    GITHUB_TOKEN=... uv run --python 3.12 --with fonttools --with uharfbuzz \
        python tools/activity.py --user phoenixshubham07 --out dist
"""

import argparse
import datetime as dt
import json
import math
import os
import pathlib
import urllib.request

from build import BODY, CARD, DIM, MONO, MONO_B, MUTED, REG, SEMI, BOLD, STROKE, TEXT, TILE, num, svg, text

ACCENT = "#F0601F"  # validated: OKLCH L in the dark band, chroma and 3:1 contrast on CARD
QUIET = "#5B6579"  # de-emphasis gray, 3:1 on CARD
GRID = "#1F2735"

# Dates worth marking on the trend line. Ones that fall out of the window are skipped.
MILESTONES = [("2026-07-06", "Started at Supermaya")]

QUERY = """query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
  }
}"""


def fetch(user, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": user}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = json.load(resp)
    if "errors" in body:
        raise SystemExit(f"GraphQL error: {body['errors']}")
    cal = body["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [
        (dt.date.fromisoformat(d["date"]), d["contributionCount"])
        for w in cal["weeks"]
        for d in w["contributionDays"]
    ]
    days.sort()
    return cal["totalContributions"], days


def fmt(n):
    return f"{n:,}"


def short(d):
    return f"{d:%b} {d.day}"


def streaks(days):
    """Longest run of active days, and the current run (today may still be empty)."""
    best, best_end, run = 0, None, 0
    for d, c in days:
        run = run + 1 if c else 0
        if run > best:
            best, best_end = run, d
    end = len(days) - 1
    if days[end][1] == 0:
        end -= 1
    cur = 0
    while end - cur >= 0 and days[end - cur][1]:
        cur += 1
    cur_start = days[end - cur + 1][0] if cur else None
    best_start = best_end - dt.timedelta(days=best - 1) if best else None
    return cur, cur_start, best, best_start, best_end


def nice_ticks(vmax, n=4):
    raw = max(vmax / n, 1)
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    step = max(step, 1)
    top = math.ceil(vmax / step) * step or step
    return [i * step for i in range(int(round(top / step)) + 1)], top


def column(x, base, w, h, r=4):
    """A column with a rounded data end and a square baseline."""
    r = min(r, h, w / 2)
    top = base - h
    return (
        f"M{num(x)} {num(base)}V{num(top + r)}A{num(r)} {num(r)} 0 0 1 {num(x + r)} {num(top)}"
        f"H{num(x + w - r)}A{num(r)} {num(r)} 0 0 1 {num(x + w)} {num(top + r)}V{num(base)}Z"
    )


def activity(total, days, updated):
    W, P = 1200, 44
    cur, cur_start, best, best_start, best_end = streaks(days)
    peak_day = max(days, key=lambda dc: dc[1])

    out = [
        "<style>"
        "@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
        "@keyframes fade{from{opacity:0}to{opacity:1}}"
        "@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}"
        "@keyframes halo{0%{transform:scale(1);opacity:.7}100%{transform:scale(3.2);opacity:0}}"
        ".line{animation:draw 2.4s cubic-bezier(.3,.7,.2,1) both}"
        ".wash{animation:fade 1s ease-out 1.2s both}"
        ".late{animation:fade .5s ease-out 2.2s both}"
        ".col{transform-box:fill-box;transform-origin:50% 100%;animation:grow .7s cubic-bezier(.3,.7,.2,1) both}"
        ".halo{transform-box:fill-box;transform-origin:center;opacity:0;animation:halo 2.2s ease-out 2.6s infinite}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        "</style>",
        f'<rect x=".5" y=".5" width="{W - 1}" height="{{H}}" rx="20" fill="{CARD}" stroke="{STROKE}"/>',
    ]

    # Title row.
    t, _ = text(BOLD, "Contributions, last 12 months", 28, P, 72, TEXT, tracking=-0.3)
    out.append(t)
    t, _ = text(REG, "Every GitHub contribution, private repositories included.", 18, P, 102, MUTED)
    out.append(t)
    t, _ = text(MONO, f"UPDATED {short(updated).upper()}, {updated.year}", 13, W - P, 72, DIM, anchor="end", tracking=1)
    out.append(t)

    # KPI row.
    tiles = [
        ("Total", fmt(total), "", "last 12 months"),
        ("Current streak", fmt(cur), "days" if cur != 1 else "day", f"since {short(cur_start)}" if cur else "starts with the next commit"),
        ("Longest streak", fmt(best), "days" if best != 1 else "day", f"{short(best_start)} to {short(best_end)}" if best else ""),
        ("Best day", fmt(peak_day[1]), "", f"{short(peak_day[0])}, {peak_day[0].year}"),
    ]
    y0, th, gap = 132, 128, 16
    tw = (W - 2 * P - gap * 3) / 4
    for i, (label, value, unit, sub) in enumerate(tiles):
        x = P + i * (tw + gap)
        out.append(f'<rect x="{num(x)}" y="{y0}" width="{num(tw)}" height="{th}" rx="14" fill="{TILE}" stroke="{STROKE}"/>')
        t, _ = text(REG, label, 17, x + 20, y0 + 34, MUTED)
        out.append(t)
        t, vw = text(SEMI, value, 44, x + 20, y0 + 86, TEXT, tracking=-0.5)
        out.append(t)
        if unit:
            t, _ = text(REG, unit, 19, x + 20 + vw + 8, y0 + 86, MUTED)
            out.append(t)
        t, sw = text(REG, sub, 15, x + 20, y0 + 112, MUTED)
        out.append(t)
        assert sw < tw - 40, f"tile text too wide: {sub}"

    # Trend: contributions in the 7 days ending on each day, for the last 365 days.
    y1 = y0 + th + 44
    counts = [c for _, c in days]
    roll = [sum(counts[max(0, i - 6): i + 1]) for i in range(len(counts))]
    series = list(zip([d for d, _ in days], roll))[-365:]
    lx0, lx1 = P + 46, P + 692  # the gutter to the right holds the end label
    top, base = y1 + 56, y1 + 236
    ticks, ymax = nice_ticks(max(v for _, v in series))
    t, _ = text(SEMI, "Contributions per 7 days", 19, P, y1 + 8, TEXT)
    out.append(t)
    for tv in ticks:
        y = base - tv / ymax * (base - top)
        out.append(f'<line x1="{lx0}" y1="{num(y)}" x2="{lx1}" y2="{num(y)}" stroke="{GRID}"/>')
        t, _ = text(MONO, fmt(int(tv)), 13, lx0 - 10, y + 4.5, DIM, anchor="end")
        out.append(t)

    def px(i):
        return lx0 + i * (lx1 - lx0) / (len(series) - 1)

    def py(v):
        return base - v / ymax * (base - top)

    for i, (d, _) in enumerate(series):
        if d.day == 1 and lx0 + 16 < px(i) < lx1 - 16:
            t, _ = text(MONO, f"{d:%b}", 13, px(i), base + 26, DIM, anchor="middle")
            out.append(t)
            out.append(f'<line x1="{num(px(i))}" y1="{base}" x2="{num(px(i))}" y2="{base + 5}" stroke="{GRID}"/>')

    pts = " ".join(f"{num(px(i))} {num(py(v))}" for i, (_, v) in enumerate(series))
    out.append(f'<path class="wash" d="M{pts}L{num(lx1)} {base}L{lx0} {base}Z" fill="{ACCENT}" fill-opacity=".10"/>')
    out.append(
        f'<path class="line" d="M{pts}" pathLength="1" stroke-dasharray="1" fill="none" stroke="{ACCENT}" '
        f'stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>'
    )

    # Milestones: a hairline and a short label.
    dates = [d for d, _ in series]
    labels = []
    for when, what in MILESTONES:
        when = dt.date.fromisoformat(when)
        if dates[0] < when <= dates[-1]:
            x = px(dates.index(when))
            out.append(f'<line class="late" x1="{num(x)}" y1="{top - 26}" x2="{num(x)}" y2="{base}" stroke="{MUTED}" stroke-opacity=".6"/>')
            lw = REG.width(what, 15)
            lx = x + 8 if x + 8 + lw < lx1 else x - 8 - lw
            t, _ = text(REG, what, 15, lx, top - 14, BODY, attrs=' class="late"')
            out.append(t)
            labels.append((lx, top - 28, lx + lw, top - 10))

    # Direct labels on the peak and the latest value only.
    def marker(i, v, label, halo=False):
        x, y = px(i), py(v)
        lw = REG.width(label, 15)
        lx = min(max(x - lw / 2, lx0), lx1 - lw)
        ly = y - 14 if y - 14 > top - 4 else y + 26
        box = (lx, ly - 14, lx + lw, ly + 4)
        if any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in labels):
            return
        labels.append(box)
        if halo:
            out.append(f'<circle class="halo" cx="{num(x)}" cy="{num(y)}" r="5" fill="none" stroke="{ACCENT}" stroke-width="2"/>')
        out.append(f'<circle class="late" cx="{num(x)}" cy="{num(y)}" r="5" fill="{ACCENT}" stroke="{CARD}" stroke-width="2"/>')
        t, _ = text(REG, label, 15, lx, ly, BODY, attrs=' class="late"')
        out.append(t)

    # The latest value sits in the gutter right of its dot, clear of the line.
    last = len(series) - 1
    ex, ey = px(last), py(series[last][1])
    out.append(f'<circle class="halo" cx="{num(ex)}" cy="{num(ey)}" r="5" fill="none" stroke="{ACCENT}" stroke-width="2"/>')
    out.append(f'<circle class="late" cx="{num(ex)}" cy="{num(ey)}" r="5" fill="{ACCENT}" stroke="{CARD}" stroke-width="2"/>')
    t, _ = text(SEMI, fmt(series[last][1]), 18, ex + 14, ey + 1, TEXT, attrs=' class="late"')
    out.append(t)
    t, gw = text(REG, "last 7 days", 13, ex + 14, ey + 19, MUTED, attrs=' class="late"')
    out.append(t)
    assert ex + 14 + gw < P + 790, "end label runs into the weekday chart"
    pi = max(range(len(series)), key=lambda i: series[i][1])
    if pi < last - 20:
        marker(pi, series[pi][1], f"{fmt(series[pi][1])}, week to {short(series[pi][0])}")

    # Rhythm: average per weekday, busiest day highlighted.
    rx0, rx1 = P + 800, W - P
    t, _ = text(SEMI, "Average per weekday", 19, rx0, y1 + 8, TEXT)
    out.append(t)
    sums, ns = [0] * 7, [0] * 7
    for d, c in days[-364:]:
        sums[d.weekday()] += c
        ns[d.weekday()] += 1
    avgs = [s / n if n else 0 for s, n in zip(sums, ns)]
    amax = max(avgs) or 1
    slot = (rx1 - rx0) / 7
    busiest = avgs.index(max(avgs))
    out.append(f'<line x1="{rx0}" y1="{base}" x2="{rx1}" y2="{base}" stroke="{GRID}"/>')
    for k, a in enumerate(avgs):
        cx = rx0 + slot * (k + 0.5)
        h = a / amax * (base - top)
        if h > 0.5:
            fill = ACCENT if k == busiest else QUIET
            out.append(
                f'<path class="col" style="animation-delay:{0.25 + k * 0.08:.2f}s" d="{column(cx - 12, base, 24, h)}" fill="{fill}"/>'
            )
        name = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][k]
        t, _ = text(MONO_B if k == busiest else MONO, name, 13, cx, base + 26, BODY if k == busiest else DIM, anchor="middle")
        out.append(t)
        if k == busiest:
            t, _ = text(REG, f"{a:.1f} a day", 15, cx, base - h - 12, BODY, anchor="middle", attrs=' class="late"')
            out.append(t)

    H = base + 64
    out[1] = out[1].replace("{H}", str(H - 1))
    title = (
        f"{fmt(total)} contributions in the last 12 months. Current streak {cur} days, longest {best} days, "
        f"best day {peak_day[1]} on {short(peak_day[0])}. Busiest weekday: "
        f"{['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'][busiest]}."
    )
    return svg(W, H, "".join(out), title)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default="phoenixshubham07")
    ap.add_argument("--out", default="dist")
    args = ap.parse_args()
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("set GITHUB_TOKEN")
    total, days = fetch(args.user, token)
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    body = activity(total, days, days[-1][0])
    (out / "activity.svg").write_text(body, encoding="utf-8")
    print(f"activity.svg {len(body) / 1024:.1f} KB, {total} contributions, {len(days)} days")


if __name__ == "__main__":
    main()
