"""Draw the Poisson-interval figures of the Uncertainty Intervals chapter.

Writes ``poisson-intervals.svg`` (the three 68.27% intervals for n = 0 to 10) and
``poisson-coverage.svg`` (their coverage as a function of the true mean) into
``book/statistics/figures``. Standard library only; run with ``python make_intervals.py``.

The book inlines each local SVG into its page, so every colour is a theme token,
``var(--token, fallback)``, with the light-scheme value as fallback, no figure sets a
fixed width or height, and ``text-anchor`` is set through the ``start``, ``mid`` and
``end`` classes.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from pathlib import Path

FIGURES_DIR = Path(__file__).resolve().parent.parent

# ---- Statistics ---------------------------------------------------------------------
CL = math.erf(1.0 / math.sqrt(2.0))  # 0.682689..., the probability content of +-1 sigma
ALPHA = 1.0 - CL
N_MAX = 80  # counts summed in a coverage probability; P(n > 80) < 1e-30 for mu <= 12

# ---- Theme tokens -------------------------------------------------------------------
# Light-scheme values of bookspine 0.4.0, src/bookspine/static/book.css, :root block:
# https://github.com/AlkaidCheng/bookspine/blob/v0.4.0/src/bookspine/static/book.css
TOKENS: dict[str, str] = {
    "ink": "#1d1b17",
    "ink-2": "#4a463f",
    "ink-3": "#7a756b",
    "rule": "#ddd8cc",
    "accent-ink": "#6a2522",
    "box-definition": "#2f5d7c",
}

# ---- Figure geometry ----------------------------------------------------------------
DECIMALS = 2  # coordinates are rounded so that a rerun writes identical bytes
SIMPLIFY_PX = 0.15  # largest deviation, in px, allowed when thinning a polyline


def color(token: str) -> str:
    """Return the CSS value of a theme token with its light-scheme fallback."""
    return f"var(--{token}, {TOKENS[token]})"


STYLE = f"""
    .tk {{ fill: {color("ink-3")}; font-size: 10.5px; }}
    .lb {{ fill: {color("ink-2")}; font-size: 12px; }}
    .lg {{ fill: {color("ink")}; font-size: 11.5px; }}
    .start {{ text-anchor: start; }}
    .mid {{ text-anchor: middle; }}
    .end {{ text-anchor: end; }}
    .axis {{ stroke: {color("ink-2")}; stroke-width: 1; fill: none; }}
    .grid {{ stroke: {color("rule")}; stroke-width: 0.8; }}
    .nominal {{ stroke: {color("ink-2")}; stroke-width: 1; stroke-dasharray: 5 4; }}
    .wald {{ stroke: {color("ink-3")}; stroke-width: 1.3; fill: none; }}
    .lr {{ stroke: {color("box-definition")}; stroke-width: 1.3; fill: none; }}
    .central {{ stroke: {color("accent-ink")}; stroke-width: 1.5; fill: none; }}
    .dot {{ fill: {color("ink")}; }}
"""


def num(value: float) -> str:
    """Format a coordinate with a fixed number of decimals and no trailing zeros."""
    text = f"{value:.{DECIMALS}f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def poisson_pmf(n: int, mu: float) -> float:
    """Probability of n events for a Poisson mean mu."""
    if mu == 0.0:
        return 1.0 if n == 0 else 0.0
    return math.exp(n * math.log(mu) - mu - math.lgamma(n + 1))


def poisson_cdf(n: int, mu: float) -> float:
    """Probability of at most n events for a Poisson mean mu."""
    return sum(poisson_pmf(k, mu) for k in range(n + 1)) if n >= 0 else 0.0


def solve(f: Callable[[float], float], lo: float, hi: float) -> float:
    """Return the root of a function that changes sign between lo and hi."""
    f_lo = f(lo)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        f_mid = f(mid)
        if (f_mid > 0) == (f_lo > 0):
            lo, f_lo = mid, f_mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def wald_interval(n: int) -> tuple[float, float]:
    """The n +- sqrt(n) interval."""
    return n - math.sqrt(n), n + math.sqrt(n)


def central_interval(n: int) -> tuple[float, float]:
    """The central (Garwood) interval: alpha/2 in each tail."""
    upper_end = n + 20.0 * math.sqrt(n + 1.0) + 20.0
    lo = 0.0 if n == 0 else solve(lambda mu: 1.0 - poisson_cdf(n - 1, mu) - ALPHA / 2, 0.0, n)
    hi = solve(lambda mu: poisson_cdf(n, mu) - ALPHA / 2, n, upper_end)
    return lo, hi


def likelihood_interval(n: int) -> tuple[float, float]:
    """The interval on which -2 ln(L(mu) / L(n)) stays below 1."""

    def excess(mu: float) -> float:
        return 2.0 * (mu - n) + (2.0 * n * math.log(n / mu) if n > 0 else 0.0) - 1.0

    upper_end = n + 20.0 * math.sqrt(n + 1.0) + 20.0
    lo = 0.0 if n == 0 else solve(excess, 1e-12, n)
    hi = solve(excess, max(n, 1e-12), upper_end)
    return lo, hi


METHODS: tuple[tuple[str, str, Callable[[int], tuple[float, float]]], ...] = (
    ("wald", "n ± √n", wald_interval),
    ("lr", "likelihood ratio", likelihood_interval),
    ("central", "central (Garwood)", central_interval),
)
INTERVALS = {key: [interval(n) for n in range(N_MAX + 1)] for key, _, interval in METHODS}


def coverage(key: str, mu: float) -> float:
    """Probability that the interval of the given method contains mu."""
    return sum(
        poisson_pmf(n, mu)
        for n, (lo, hi) in enumerate(INTERVALS[key])
        if lo <= mu <= hi
    )


def simplify(points: Sequence[tuple[float, float]], tolerance: float) -> list[tuple[float, float]]:
    """Thin a polyline (Ramer-Douglas-Peucker), keeping every point that matters."""
    if len(points) < 3:
        return list(points)
    (x0, y0), (x1, y1) = points[0], points[-1]
    length = math.hypot(x1 - x0, y1 - y0) or 1e-12
    distances = [abs((x1 - x0) * (y0 - y) - (x0 - x) * (y1 - y0)) / length for x, y in points[1:-1]]
    index, distance = max(enumerate(distances, start=1), key=lambda item: item[1])
    if distance <= tolerance:
        return [points[0], points[-1]]
    return simplify(points[: index + 1], tolerance)[:-1] + simplify(points[index:], tolerance)


def svg(width: int, height: int, body: list[str]) -> str:
    return "\n".join(
        [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">',
         f"  <style>{STYLE}  </style>", *body, "</svg>", ""]
    )


def legend(x: float, y: float, entries: Sequence[tuple[str, str]], row: float = 18.0) -> list[str]:
    lines = []
    for i, (key, label) in enumerate(entries):
        yy = y + i * row
        lines.append(f'  <line class="{key}" x1="{num(x)}" y1="{num(yy)}" x2="{num(x + 24)}" y2="{num(yy)}"/>')
        lines.append(f'  <text class="lg start" x="{num(x + 31)}" y="{num(yy + 4)}">{label}</text>')
    return lines


def draw_intervals() -> str:
    """The three intervals for each observed count, side by side."""
    left, right, top, bottom = 62.0, 742.0, 18.0, 292.0
    n_values = range(11)
    y_max = 16.0

    def x_of(n: int) -> float:
        return left + (n + 0.5) / len(n_values) * (right - left)

    def y_of(mu: float) -> float:
        return bottom - mu / y_max * (bottom - top)

    body = []
    for mu in range(0, 17, 2):
        y = y_of(mu)
        body.append(f'  <line class="grid" x1="{num(left)}" y1="{num(y)}" x2="{num(right)}" y2="{num(y)}"/>')
        body.append(f'  <text class="tk end" x="{num(left - 7)}" y="{num(y + 3.5)}">{mu}</text>')
    for n in n_values:
        body.append(f'  <text class="tk mid" x="{num(x_of(n))}" y="{num(bottom + 16)}">{n}</text>')
    body.append(f'  <polyline class="axis" points="{num(left)},{num(top)} {num(left)},{num(bottom)} {num(right)},{num(bottom)}"/>')
    body.append(f'  <text class="lb mid" x="{num((left + right) / 2)}" y="{num(bottom + 36)}">observed count n</text>')
    body.append(f'  <text class="lb mid" transform="translate(20 {num((top + bottom) / 2)}) rotate(-90)">Poisson mean μ</text>')
    offsets = {"wald": -11.0, "lr": 0.0, "central": 11.0}
    for n in n_values:
        for key, _, _ in METHODS:
            lo, hi = INTERVALS[key][n]
            x = x_of(n) + offsets[key]
            y_lo, y_hi = y_of(max(lo, 0.0)), y_of(hi)
            body.append(f'  <line class="{key}" x1="{num(x)}" y1="{num(y_lo)}" x2="{num(x)}" y2="{num(y_hi)}"/>')
            for y in (y_lo, y_hi):
                body.append(f'  <line class="{key}" x1="{num(x - 3)}" y1="{num(y)}" x2="{num(x + 3)}" y2="{num(y)}"/>')
        body.append(f'  <circle class="dot" cx="{num(x_of(n))}" cy="{num(y_of(n))}" r="2.4"/>')
    body += legend(left + 20, top + 14, [(key, label) for key, label, _ in METHODS])
    return svg(760, 340, body)


def draw_coverage() -> str:
    """Coverage of the three intervals against the true mean."""
    left, right, top, bottom = 62.0, 742.0, 18.0, 292.0
    mu_max = 12.0

    def x_of(mu: float) -> float:
        return left + mu / mu_max * (right - left)

    def y_of(p: float) -> float:
        return bottom - p * (bottom - top)

    body = []
    for i in range(6):
        p = i / 5
        y = y_of(p)
        body.append(f'  <line class="grid" x1="{num(left)}" y1="{num(y)}" x2="{num(right)}" y2="{num(y)}"/>')
        body.append(f'  <text class="tk end" x="{num(left - 7)}" y="{num(y + 3.5)}">{p:.1f}</text>')
    for mu in range(0, 13, 2):
        body.append(f'  <text class="tk mid" x="{num(x_of(mu))}" y="{num(bottom + 16)}">{mu}</text>')
    y_nominal = y_of(CL)
    body.append(f'  <line class="nominal" x1="{num(left)}" y1="{num(y_nominal)}" x2="{num(right)}" y2="{num(y_nominal)}"/>')
    steps = 2400
    for key, _, _ in METHODS:
        samples = [(x_of(mu), y_of(coverage(key, mu))) for mu in (mu_max * (i + 0.5) / steps for i in range(steps))]
        path = " ".join(f"{num(x)},{num(y)}" for x, y in simplify(samples, SIMPLIFY_PX))
        body.append(f'  <polyline class="{key}" points="{path}"/>')
    body.append(f'  <polyline class="axis" points="{num(left)},{num(top)} {num(left)},{num(bottom)} {num(right)},{num(bottom)}"/>')
    body.append(f'  <text class="lb mid" x="{num((left + right) / 2)}" y="{num(bottom + 36)}">true Poisson mean μ</text>')
    body.append(f'  <text class="lb mid" transform="translate(20 {num((top + bottom) / 2)}) rotate(-90)">coverage probability</text>')
    entries = [(key, label) for key, label, _ in METHODS] + [("nominal", "nominal 68.27%")]
    body += legend(right - 190, bottom - 84, entries)
    return svg(760, 340, body)


def main() -> None:
    (FIGURES_DIR / "poisson-intervals.svg").write_text(draw_intervals())
    (FIGURES_DIR / "poisson-coverage.svg").write_text(draw_coverage())


if __name__ == "__main__":
    main()
