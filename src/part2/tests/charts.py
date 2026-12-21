"""
results/benchmark_sorting.csv faylından qrafik çəkir.

İşə salmaq (layihənin ana qovluğundan):
    python -m src.part2.tests.charts
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")  # Ekransız mühitdə də şəkil yaratmaq üçün
import matplotlib.pyplot as plt

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "..", "results")
CSV_PATH = os.path.join(RESULTS_DIR, "benchmark_sorting.csv")
PNG_PATH = os.path.join(RESULTS_DIR, "chart_runtime_inputs.png")

INPUT_TYPES = ["random", "ascending", "descending"]
TITLES = {"random": "Təsadüfi giriş", "ascending": "Artan giriş", "descending": "Azalan giriş"}
ALGORITHMS = ["Insertion Sort", "Merge Sort", "Quick Sort"]

# Rəng palitrası (validasiya olunmuş ilk 3 kateqoriya rəngi) + fərqli markerlər
STYLE = {
    "Insertion Sort": {"color": "#257de0", "marker": "o"},
    "Merge Sort": {"color": "#f47230", "marker": "s"},
    "Quick Sort": {"color": "#00b894", "marker": "^"},
}


def load_rows(path):
    with open(path, encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    for row in rows:
        row["n"] = int(row["n"])
        row["time_ms"] = float(row["time_ms"])
    return rows


def draw_chart(rows, path):
    """Hər giriş tipi üçün ayrı qrafik (log-log miqyas): N-ə görə icra müddəti."""
    ink = "#191919"
    muted = "#666666"

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), sharey=True)
    for ax, input_type in zip(axes, INPUT_TYPES):
        for name in ALGORITHMS:
            points = [(r["n"], r["time_ms"]) for r in rows
                      if r["algorithm"] == name and r["input_type"] == input_type]
            ax.plot([p[0] for p in points], [p[1] for p in points], label=name,
                    color=STYLE[name]["color"], marker=STYLE[name]["marker"],
                    markersize=6, linewidth=2, markeredgecolor="white", markeredgewidth=1)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(TITLES[input_type], color=ink, fontsize=12, loc="left")
        ax.set_xlabel("Məhsulların sayı N", color=muted)
        ax.grid(True, color="#e6e6e6", linewidth=0.8)
        ax.tick_params(colors=muted)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color("#cccccc")
    axes[0].set_ylabel("İcra müddəti (ms)", color=muted)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=3, frameon=False, labelcolor=ink)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(path, dpi=150, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_chart(load_rows(CSV_PATH), PNG_PATH)
    print("Qrafik yazıldı:", os.path.normpath(PNG_PATH))
