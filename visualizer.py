import matplotlib.pyplot as plt


def render_score_chart(records, average_score, output_path=None):
    names = [r["student"] for r in records]
    scores = [r["score"] for r in records]

    # Highlight bars above/below average in distinct shades
    colors = ["#2563eb" if s >= average_score else "#93c5fd" for s in scores]

    fig, ax = plt.subplots(figsize=(9, 5.2))
    bars = ax.bar(names, scores, color=colors, width=0.55, edgecolor="#1e3a8a", linewidth=0.7)

    ax.axhline(
        average_score,
        color="#dc2626",
        linestyle="--",
        linewidth=1.6,
        label=f"Class Average ({average_score:.2f})",
    )

    ax.set_title("Student Assessment Performance", fontsize=14, fontweight="bold", pad=14)
    ax.set_xlabel("Student", fontsize=11, labelpad=8)
    ax.set_ylabel("Test Score (out of 100)", fontsize=11)
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=True, facecolor="white")

    for bar in bars:
        height = bar.get_height()
        ax.annotate(
            f"{height}",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            fontsize=9.5,
            fontweight="bold",
        )

    plt.tight_layout()

    if output_path:
        plt.savefig(output_path, dpi=150)
        print(f"Chart saved to {output_path}")
    else:
        plt.show()
