"""§12.84. Cancellation of the kernel and variance of a Gaussian window integral."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_interval_kernel import Rule


def variance(rule, times, k0):
    """Use (8) in its finite-window form, 2 int_0^T (T-c) K(c) dc / K(0)."""
    nodes, weights = Rule(10).mesh(np.r_[0., times])
    values = np.array([rule.kernel(x) for x in nodes.ravel()]).reshape(nodes.shape)
    mass = weights*values
    return 2*(times*np.cumsum(mass.sum(axis=1)) -
              np.cumsum((nodes*mass).sum(axis=1)))/k0


def draw():
    rule = Rule(24)
    k0, crossing = rule.kernel(0.), rule.root()
    pos, neg, moment = rule.moments(crossing)
    limit = -2*moment/k0
    c = np.sort(np.r_[np.linspace(0., 4., 301), crossing])
    kernel = np.array([rule.kernel(x) for x in c])
    t = np.geomspace(.1, 100., 241)
    v = variance(rule, t, k0)
    assert np.all(np.diff(v) > 0) and v[-1] < limit
    assert abs(v[-1] - (limit - 7/(192*k0*t[-1]))) < 1.e-6

    ink, grey, grid = "#102E45", "#50687A", "#D8E2E8"
    blue, coral, teal = "#3359A5", "#BE481F", "#00756B"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                         "text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": grey, "ytick.color": grey})
    fig = plt.figure(figsize=(13.6, 6.6), facecolor="white")
    fig.text(.5, .912, "Why the variance of a long integral stays bounded",
             ha="center", weight="bold", size=20.5)
    fig.lines.append(Line2D([.51, .51], [.075, .843], lw=1, color=grid,
                            transform=fig.transFigure))
    fig.text(.272, .808, "The kernel changes sign once",
             size=14.5, weight="bold", ha="center")
    fig.text(.752, .808, "Variance of the window integral",
             size=14.5, weight="bold", ha="center")

    left = fig.add_axes([.075, .262, .405, .47])
    right = fig.add_axes([.579, .262, .39, .47])
    for ax in (left, right):
        ax.grid(axis="y", color=grid, lw=.85)
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.tick_params(which="both", length=0, pad=6)

    left.set(xlim=(0, 4), ylim=(-.024, .084))
    left.set_xticks(np.arange(0, 4.1, .5))
    left.set_yticks(np.arange(-.02, .081, .02))
    left.set_xlabel(r"Separation $c$", labelpad=6)
    left.set_ylabel(r"$K(c)$", labelpad=5)
    left.axhline(0, color=grey, lw=1)
    for keep, color in ((c <= crossing, teal), (c >= crossing, coral)):
        left.fill_between(c[keep], kernel[keep], color=color, alpha=.18, lw=0)
        left.plot(c[keep], kernel[keep], lw=2.5, color=color)
    left.plot(crossing, 0, "o", color=ink, ms=6, zorder=5)
    left.annotate(r"$c_* \approx $" + f"{crossing:.6f}", xy=(crossing, 0),
                  xytext=(.92, .025), weight="bold", size=11.5,
                  arrowprops={"arrowstyle": "-", "color": ink, "lw": .9})
    left.annotate(r"$K(c)\sim -7/(192c^3)$", xy=(2.55, rule.kernel(2.55)),
                  xytext=(2.27, .012), color=coral, size=12.5,
                  arrowprops={"arrowstyle": "-", "color": coral, "lw": .9})
    left.text(1.64, .068, "Area over all positive lags", size=11.5, weight="bold")
    left.text(1.64, .054, f"Above zero    +{pos:.6f}", color=teal, weight="bold")
    left.text(1.64, .044, f"Below zero    −{abs(neg):.6f}", color=coral, weight="bold")

    right.set_xscale("log")
    right.set(xlim=(.1, 100), ylim=(0, 1.05))
    right.set_xticks([.1, .3, 1, 3, 10, 30, 100], ["0.1", "0.3", "1", "3", "10", "30", "100"])
    right.set_yticks(np.arange(0, 1.01, .2))
    right.set_xlabel(r"Window length $T$  (log scale)", labelpad=6)
    right.set_ylabel(r"$V(T)$", labelpad=4)
    right.plot(t, v, color=blue, lw=2.6)
    right.axhline(limit, ls=(0, (5, 3)), lw=1.45, color=teal)
    right.text(.132, limit-.085, f"Limit  {limit:.6f}", color=teal,
               size=11.5, weight="bold")
    right.text(5.5, .30, r"$V(T)=\mathrm{Var}\left(\int_0^T G(t)\,dt\right)$",
               size=13.5, color=blue, ha="center")
    fig.text(.272, .085, r"The negative area includes the tail beyond $c=4$.",
             size=10.7, color=grey, ha="center")
    fig.text(.752, .085, r"The stationary Gaussian process $G$ has correlation $K(c)/K(0)$.",
             size=10.7, color=grey, ha="center")
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=145)
    plt.close(fig)


if __name__ == "__main__":
    draw()
