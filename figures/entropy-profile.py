"""Figure 6.16.1. One period of the rescaled entropy deficit.

Numerical illustration only. The two truncation depths and working
precisions below check numerical stability at the indicated sample points.
"""

from decimal import Decimal, localcontext
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from critical_entropy import C, LAMBDA


INK = "#1e3848"
TEAL = "#047b70"
RUST = "#ab4b26"


def positive_inverse(x):
    return ((1 - ((1-x)/C).sqrt()) / C).sqrt()


def psi(x, depth):
    for _ in range(depth):
        x = positive_inverse(x)
    return LAMBDA**depth * (C-1-x)


def kneading_sum(x, depth):
    """H through r = depth, with exact termination on a zero."""
    weight = total = Decimal(1)
    for _ in range(depth):
        if not x:
            break
        weight /= 2 if x > 0 else -2
        total += weight
        x = 1 - C*(1 - C*x*x)**2
    return total


def sample(precision, inverse_steps, forward_steps, intervals=1200):
    with localcontext() as ctx:
        ctx.prec = precision
        log_lam = LAMBDA.ln()
        gamma = Decimal(2).ln()/log_lam
        end = positive_inverse(0)
        d = psi(0, inverse_steps)
        # H(0) = 1, H(P(0)) = 3/2 and psi(P(0)) = D/Lambda.
        # Supply both endpoint values analytically to avoid deciding
        # the sign of a rounded zero after an exact critical hit.
        endpoint = (-gamma*d.ln()).exp()
        points = [(0., float(endpoint))]
        for j in range(1, intervals):
            x = end*j/intervals
            log_psi = psi(x, inverse_steps).ln()
            phase = (d.ln() - log_psi) / log_lam
            height = (2 - kneading_sum(x, forward_steps)) * (-gamma*log_psi).exp()
            points.append((float(phase), float(height)))
        points.append((1., float(endpoint)))
        return float(d), np.array(points).T


def draw():
    d, profile = sample(72, 40, 48)
    check_d, check = sample(52, 32, 40)
    assert abs(d-check_d) < 1e-13
    np.testing.assert_allclose(profile, check, rtol=0, atol=5e-12)
    phase, height = profile
    assert np.all(np.diff(phase) > 0)
    low, high = np.argmin(height), np.argmax(height)
    print(f"D = {d:.15f}, endpoints = {height[0]:.12f}")
    print(f"Maximum change under truncation check = {np.max(np.abs(profile-check)):.3g}")
    for j in (low, high):
        print(f"Sample {j}: phase = {phase[j]:.10f}, height = {height[j]:.10f}")

    available = {font.name for font in font_manager.fontManager.ttflist}
    preferred = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    chinese = next((name for name in preferred if name in available), None)
    if chinese:
        plt.rcParams["font.family"] = [chinese, "DejaVu Sans"]

    def label(zh, en):
        return zh if chinese else en

    fig, ax = plt.subplots(figsize=(9.6, 5.15))
    fig.subplots_adjust(left=.112, right=.958, bottom=.16, top=.844)
    fig.suptitle(label("熵缺口除去幂律后的一个周期",
                       "One period of the rescaled entropy deficit"),
                 y=.962, color=INK, fontsize=17)
    ax.set_xlim(-.012, 1.012)
    ax.set_xticks(np.linspace(0, 1, 6))
    ax.set_ylim(1.527, 1.65)
    ax.set_yticks(np.arange(1.54, 1.65, .02))
    ax.set_xlabel(label("对数相位", "Logarithmic phase") +
                  r" $\xi=\log_\Lambda(D/\psi(x))$", color=INK, labelpad=9)
    ax.set_ylabel(r"$Q(\psi(x))/\psi(x)^\gamma$", color=INK, labelpad=10, fontsize=12)
    ax.tick_params(colors=INK, length=3, labelsize=10)
    ax.set_axisbelow(True)
    ax.grid(color="#dde4e7", linewidth=.7)
    for name, spine in ax.spines.items():
        spine.set_visible(name in ("bottom", "left"))
        spine.set_color("#8fa2ab")

    ax.axhline(height[0], color=INK, lw=1, ls=(0, (4, 4)), alpha=.85)
    ax.plot(phase, height, color=TEAL, lw=1.65)
    ax.plot([0, 1], [height[0], height[-1]], "o", color=INK, ms=5)
    ax.annotate(label("两端同值", "Both endpoints") + f"  {height[0]:.5f}",
                (.025, height[0]), xytext=(0, -8), textcoords="offset points",
                va="top", color=INK, fontsize=10)
    for j, text, shift in ((high, label("采样最高值", "Sample maximum"), (9, 8)),
                           (low, label("采样最低值", "Sample minimum"), (-9, -9))):
        ax.plot(phase[j], height[j], "o", color=RUST, ms=5.2)
        ax.annotate(f"{text}  {height[j]:.5f}", (phase[j], height[j]),
                    xytext=shift, textcoords="offset points", va="center",
                    ha="left" if shift[0] > 0 else "right", color=RUST, fontsize=10)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=170, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
