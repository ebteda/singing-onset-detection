"""
Makes the two data figures of the paper (vector PDF, put next to this script):
  f1_vs_window.pdf    - onset F1 against the tolerance window, 4 models x 4 test sets (no training)
  learning_curve.pdf  - onset F1 (±50 ms) against the number of songs of the new style, ours vs Yong et al.

All numbers are copied from the result files of the experiments:
  zero-shot:                     onset_V8_final_checks (V8_results.csv)
  learning curve:                onset_V5_sota_comparison, cell 12 (learning_curve.csv); N = 0 and the
                                 "all training songs" line from onset_V8_final_checks
Run:  python make_figures.py
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent

# ---------- style: thin marks, recessive grid, text in neutral ink ----------
INK, INK2, MUTED, GRID, AXIS = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"   # validated categorical order
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7.5,
    "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.titlecolor": INK, "text.color": INK, "axes.linewidth": 0.8,
    "xtick.major.width": 0.8, "ytick.major.width": 0.8, "xtick.major.size": 3, "ytick.major.size": 3,
    "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

def clean_axes(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)

# =====================================================================
# Figure: F1 against the tolerance window (models as released / trained, no adaptation)
# =====================================================================
WIN = [20, 50, 100, 150]
SETS = ["VocalSet", "TONAS", "SVNote1", "CSD"]
TITLES = {"VocalSet": "VocalSet\nvocal exercises", "TONAS": "TONAS\na cappella flamenco",
          "SVNote1": "SVNote1\nshort sung melodies", "CSD": "CSD\nchildren's songs"}
F1 = {  # model -> dataset -> F1 at ±20, ±50, ±100, ±150 ms
    "Our model": {"VocalSet": [.758, .919, .948, .954], "TONAS": [.143, .416, .642, .677],
                              "SVNote1": [.308, .645, .813, .834], "CSD": [.502, .758, .874, .890]},
    "Yong et al. (2023)":    {"VocalSet": [.309, .550, .619, .631], "TONAS": [.212, .491, .680, .709],
                              "SVNote1": [.502, .916, .979, .981], "CSD": [.550, .816, .917, .931]},
    "ROSVOT (2024)":         {"VocalSet": [.160, .515, .769, .820], "TONAS": [.220, .466, .621, .674],
                              "SVNote1": [.019, .104, .501, .788], "CSD": [.091, .357, .674, .847]},
    "YourMT3+ (2024)":       {"VocalSet": [.217, .502, .725, .766], "TONAS": [.270, .500, .643, .668],
                              "SVNote1": [.255, .771, .942, .953], "CSD": [.636, .841, .940, .956]},
}
STYLE = {"Our model": (BLUE, "o"), "Yong et al. (2023)": (ORANGE, "s"),
         "ROSVOT (2024)": (AQUA, "^"), "YourMT3+ (2024)": (YELLOW, "D")}

fig, axes = plt.subplots(1, 4, figsize=(6.6, 2.15), sharey=True)
for ax, d in zip(axes, SETS):
    clean_axes(ax)
    ax.axvline(50, color=MUTED, linewidth=0.7, linestyle=(0, (2, 2)), zorder=0)
    for m, (c, mk) in STYLE.items():
        ax.plot(WIN, F1[m][d], color=c, linewidth=1.5, marker=mk, markersize=4.2,
                markeredgecolor="white", markeredgewidth=0.6, label=m, zorder=3)
    ax.set_title(TITLES[d], loc="left", pad=4)
    ax.set_xticks(WIN); ax.set_xticklabels(["20", "50", "100", "150"])
    ax.set_xlim(10, 160); ax.set_ylim(0, 1.02)
    ax.set_xlabel("window (± ms)")
axes[0].set_ylabel("onset F1")
axes[0].set_yticks([0, .2, .4, .6, .8, 1.0])
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=4, frameon=False,
           bbox_to_anchor=(0.5, 1.0), handlelength=2.2, columnspacing=1.3)
fig.subplots_adjust(wspace=0.12)
fig.savefig(OUT / "f1_vs_window.pdf")
plt.close(fig)

# =====================================================================
# Figure: learning curve, N songs of the new style (3 random song choices per N; mean and std)
# =====================================================================
N = [0, 1, 2, 3, 5, 10]
LC = {  # dataset -> model -> (means, stds); N = 0 = the released / VocalSet model before adaptation (V8, Table 3)
    "TONAS":   {"ours": ([.416, .609, .645, .701, .737, .756], [0, .037, .019, .044, .014, .016]),
                "yong": ([.491, .613, .651, .668, .716, .753], [0, .068, .032, .036, .032, .007])},
    "SVNote1": {"ours": ([.645, .925, .949, .955, .952, .956], [0, .031, .015, .006, .004, .016]),
                "yong": ([.916, .961, .963, .967, .966, .968], [0, .003, .002, .002, .001, .003])},
    "CSD":     {"ours": ([.758, .792, .826, .801, .847, .855], [0, .048, .027, .007, .020, .002]),
                "yong": ([.816, .836, .859, .864, .870, .882], [0, .011, .016, .025, .014, .003])},
}
ALL_SONGS = {"TONAS": (.760, 48), "SVNote1": (.964, 18), "CSD": (.895, 75)}   # ours + all training songs (V8, Table 6)
YLIM = {"TONAS": (0.35, 0.85), "SVNote1": (0.60, 1.00), "CSD": (0.70, 0.95)}
LC_TITLES = {"TONAS": "TONAS (flamenco)", "SVNote1": "SVNote1 (short melodies)", "CSD": "CSD (children's songs)"}

fig, axes = plt.subplots(1, 3, figsize=(6.6, 2.2))
for ax, d in zip(axes, ["TONAS", "SVNote1", "CSD"]):
    clean_axes(ax)
    v, n_all = ALL_SONGS[d]
    ax.axhline(v, color=MUTED, linewidth=1.0, linestyle=(0, (4, 2)), zorder=1,
               label="Our model + all training songs")
    for key, label, c, mk, dx in [("ours", "Our model", BLUE, "o", -0.1), ("yong", "Yong et al. (2023)", ORANGE, "s", 0.1)]:
        mu, sd = LC[d][key]
        xs = [n + dx for n in N]
        ax.errorbar(xs, mu, yerr=sd, color=c, linewidth=1.5, marker=mk, markersize=4.2,
                    markeredgecolor="white", markeredgewidth=0.6, elinewidth=0.9, capsize=1.8,
                    label=label, zorder=3)
    ax.set_title(LC_TITLES[d], loc="left", pad=4)
    ax.set_xticks(N); ax.set_xlim(-0.5, 10.5); ax.set_ylim(*YLIM[d])
    ax.set_xlabel("songs of the new style")
axes[0].set_ylabel("onset F1 (±50 ms)")
h, l = axes[0].get_legend_handles_labels()            # order: ours, Yong, all songs
order = [1, 2, 0]
fig.legend([h[i] for i in order], [l[i] for i in order], loc="lower center", ncol=3, frameon=False,
           bbox_to_anchor=(0.5, 1.0), handlelength=2.2, columnspacing=1.8)
fig.subplots_adjust(wspace=0.28)
fig.savefig(OUT / "learning_curve.pdf")
plt.close(fig)
print("saved:", sorted(p.name for p in OUT.glob("*.pdf")))
