"""Figure 11.16.1. Python 3.10+, NumPy, Matplotlib. Keep assertions enabled."""
from math import prod
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import numpy as np
from matplotlib import font_manager, pyplot as plt
from matplotlib.patches import FancyBboxPatch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_origin import CENTRES, amplitudes, constant_bounds
from henon_origin_windows import (Q, calibrated, candidates, ceildiv, certify,
                                  grid, speed_table)


def windows():
    """Recheck all ten windows, and label free offsets to three decimals."""
    pl, pu, cl, cu = constant_bounds(2**22)
    params = (grid(1/pu**2, 1/pl**2), calibrated())
    rows = {(p, i): candidates(p, a)
            for p in CENTRES for i, a in enumerate(params)}
    ds = set().union(*rows.values())
    speeds = speed_table(ds, (cl, cu))
    points = {}
    for (p, i), subset in rows.items():
        hits = certify(p, params[i], subset, speeds, grid(pl, pu))
        if hits:
            [(d, branch, k, lo, hi)] = hits
            assert branch == 2 and p*max(-lo, hi) <= Q
            # Undo precisely the allowance added by certify for 0 <= B <= 1.
            upper = p*(hi-ceildiv(Q, p**3))/Q
            lower = p*lo/Q
            assert lower <= upper and f"{lower:.3f}" == f"{upper:.3f}"
            points[p, i] = (d, k, (lower+upper)/2)
    assert {key: value[:2] for key, value in points.items()} == {
        (45, 0): (1, 42313), (45, 1): (1, 42313), (75, 1): (759, 555)}
    return points


def draw():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    zh = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                           "Microsoft YaHei", "SimHei") if f in fonts), None)
    if zh:
        plt.rcParams["font.family"] = [zh, "DejaVu Sans"]

    def label(cn, en):
        return cn if zh else en

    ink, grey, gridline = "#122E43", "#516477", "#DFE8ED"
    teal, blue, red = "#086B67", "#3458A5", "#AD4217"
    plt.rcParams.update({"font.size": 11, "text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": grey, "ytick.color": grey, "axes.titlecolor": ink})
    fig, (a, b) = plt.subplots(1, 2, figsize=(13.8, 6.8),
                               gridspec_kw={"width_ratios": [1.02, 1]})
    fig.subplots_adjust(left=.053, right=.95, bottom=.22, top=.706, wspace=.165)
    fig.text(.5, .917, label("固定原点的筛孔记录与窄窗补位",
                             "Sieve hits and replacement frequencies at the origin"),
             ha="center", fontsize=20, weight="bold")
    fig.text(.5, .848, r"$t=0\qquad \varepsilon=1\qquad T_P=2\pi P^3$"
             + label("　　　窄窗半宽", "       Half-width") + r"  $1/P\qquad c_*\approx125.23162$",
             ha="center", color=grey, fontsize=12)

    # The row code sees the union of endpoint hits. The colors show ownership.
    a.set_title(label("同一组命中素数，两种三点权重",
                      "Same primes, different triple weights"), loc="left", fontsize=14, pad=23)
    a.axis("off")
    a.set(xlim=(0, 1), ylim=(0, 1))
    ds = (45, 759)
    primes = (3, 7, 13, 31)
    u, beta, _ = amplitudes(ds)
    assert abs(u[0]-143850281/203408205) < 1e-14 and u[0] == u[1] and beta[0] < beta[1]
    xs = (.22, .355, .49, .625)
    for x, s in zip((.065, *xs, .862), (r"$d$", *map(str, primes), r"$\beta_n$")):
        a.text(x, .935, s, color=grey, ha="center", va="center", fontsize=12)
    for i, (d, y) in enumerate(zip(ds, (.772, .586))):
        a.text(.065, y, str(d), ha="center", va="center", fontsize=13, weight="bold")
        a.text(.862, y, f"{beta[i]:.6f}", ha="center", va="center", fontsize=13)
        for x, q in zip(xs, primes):
            first = (2*d+1) % q == 0
            assert first != ((2*d+3) % q == 0)
            box = FancyBboxPatch((x-.058, y-.076), .116, .152, lw=0,
                                 boxstyle="round,pad=0,rounding_size=.015",
                                 facecolor=teal if first else blue)
            a.add_patch(box)
            a.text(x, y, r"$A_d$" if first else r"$B_d$", color="white",
                   ha="center", va="center", fontsize=14)
    a.axhline(.866, lw=1, color=gridline)
    for x, s, c in ((.065, r"$d$", grey), (.362, r"$A_d=2d+1$", teal),
                    (.792, r"$B_d=2d+3$", blue)):
        a.text(x, .368, s, color=c, ha="center", va="center", fontsize=12)
    a.axhline(.302, lw=1, color=gridline)
    for d, y, left, right in ((45, .219, (7, 13), (3, 31)),
                              (759, .078, (7, 7, 31), (3, 3, 13, 13))):
        assert prod(left) == 2*d+1 and prod(right) == 2*d+3
        a.text(.065, y, str(d), ha="center", va="center", fontsize=12)
        for x, fs, c in ((.362, left, teal), (.792, right, blue)):
            factors = [str(q) if fs.count(q) == 1 else f"{q}^2"
                       for q in sorted(set(fs))]
            a.text(x, y, f"$ {prod(fs)}=" + r"\cdot ".join(factors) + "$", color=c,
                   ha="center", va="center", fontsize=12)
    a.text(.5, -.153, rf"$U_{{23}}=U_{{380}}\approx {u[0]:.6f}$",
           fontsize=12, ha="center", va="center")

    b.set_title(label("哪些标签进入旧窄窗？", "Which labels enter the window?"),
                loc="left", fontsize=14, pad=23)
    points = windows()
    b.set(xlim=(-1, 1), ylim=(4.5, -.5), yticks=range(len(CENTRES)),
          yticklabels=CENTRES, xticks=(-1, -.5, 0, .5, 1))
    b.spines[:].set_visible(False)
    b.tick_params(length=0, pad=8)
    b.set_xticklabels(["−1", "−0.5", "0", "0.5", "1"])
    b.set_xlabel(label("归一化偏移", "Normalized offset")+r"   $P(\omega-T_P)$", labelpad=8)
    b.text(-.054, 1.05, r"$P$", transform=b.transAxes, ha="center", fontsize=12, color=grey)
    b.axvline(0, lw=1, color="#98ACBA")
    markers = (("o", red, r"$c=1$"), ("D", teal, r"$c=c_*$"))
    for marker, c, text in markers:
        b.plot([], [], marker, color=c, ms=8, label=text)
    b.legend(loc="lower right", bbox_to_anchor=(1.03, 1.025), ncol=2, frameon=False,
             handletextpad=.1, columnspacing=1, borderpad=0)
    for j, p in enumerate(CENTRES):
        b.axhline(j-.5, lw=1, color=gridline)
        active = [i for i in range(2) if (p, i) in points]
        if not active:
            b.axhspan(j-.5, j+.5, color="#F3F7F9", zorder=-2)
            b.text(-.91, j, label("两组均空", "Both empty"), color=grey, va="center")
            continue
        d, k, _ = points[p, active[0]]
        b.text(-.91, j, rf"$d={d},\ k={k}$", va="center", fontsize=12)
        if active == [1]:
            b.text(-.07, j, r"$c=1$"+label(" 空", " empty"), va="center", ha="right",
                   color=grey, fontsize=10)
        for i in active:
            _, _, delta = points[p, i]
            marker, c, _ = markers[i]
            y = j+(i-.5)*.44 if len(active) == 2 else j
            b.hlines(y, 0, delta, color=c, lw=1.5)
            b.plot(delta, y, marker=marker, color=c, ms=8, zorder=3)
            b.text(delta+.048, y, f"{delta:.3f}", color=c, ha="left", va="center", fontsize=11)
    b.axhline(4.5, lw=1, color=gridline, clip_on=False)
    fig.text(.5, .058, label("右图每个标记对应第二支的一个标签，按重数计两条频率。点位取",
                             "Each marker is a second-branch label with multiplicity two. Positions use")
             + r"  $B=0$" + label("，对所有", ". For all") + r"  $0\leq B\leq 1$"
             + label("，进窗标签相同。", ", the labels inside are unchanged."),
             fontsize=11, color=grey, ha="center")
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=145)
    plt.close(fig)


if __name__ == "__main__":
    draw()
