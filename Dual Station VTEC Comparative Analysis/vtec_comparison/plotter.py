import os
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def plot_comparison(egsa_series, caro_series, config, output_dir):
    plt.figure(figsize=(14, 8))

    # Plot EGSA VTEC
    plt.plot(
        egsa_series.index,
        egsa_series.values,
        color='blue',
        linewidth=config["line_width"],
        label='EGSA (High-end)',
        alpha=0.9
    )

    # Plot CARO VTEC
    plt.plot(
        caro_series.index,
        caro_series.values,
        color='red',
        linewidth=config["line_width"],
        label='CARO (Low-cost)',
        alpha=0.8
    )

    plt.xlabel("Date and Time (UTC)", fontsize=14, fontweight='bold')
    plt.ylabel("VTEC (TECU)", fontsize=14, fontweight='bold')
    plt.title("VTEC Comparison: EGSA vs CARO", fontsize=16, fontweight='bold')
    plt.legend(fontsize=12)
    plt.grid(alpha=0.3, linestyle='--')

    ax = plt.gca()
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d %H:%M"))
    plt.gcf().autofmt_xdate()

    # Optionally set xlim if you want to restrict the time window
    # plt.xlim(egsa_series.index.min(), egsa_series.index.max())

    output_path = os.path.join(output_dir, "VTEC_Comparison_EGSA_vs_CARO.png")
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Comparison plot saved to: {output_path}")

    plt.show()


def plot_delta_vtec(combined_df, config, output_dir):
    """
    Plot the difference (delta) between EGSA and CARO VTEC values over time.
    """
    plt.figure(figsize=(14, 6))
    plt.plot(
        combined_df.index,
        combined_df['Delta'],
        color='purple',
        linewidth=config["line_width"],
        label='ΔVTEC (EGSA - CARO)'
    )
    plt.axhline(y=0, color='black', linestyle='--', alpha=0.5)

    plt.xlabel("Time (UTC)", fontsize=14, fontweight='bold')
    plt.ylabel("ΔVTEC (TECU)", fontsize=14, fontweight='bold')
    plt.title("VTEC Difference: EGSA vs CARO", fontsize=16, fontweight='bold')
    plt.legend(fontsize=12)
    plt.grid(alpha=0.3, linestyle='--')

    output_path = os.path.join(output_dir, "Delta_VTEC_Comparison.png")
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Delta VTEC plot saved to: {output_path}")

    plt.show()


def plot_correlation_scatter(combined_df, config, output_dir):
    """
    Plot scatter of CARO vs EGSA VTEC values with correlation coefficient and 1:1 reference line.
    """
    plt.figure(figsize=(10, 8))
    plt.scatter(
        combined_df['CARO'],
        combined_df['EGSA'],
        c='purple',
        alpha=0.6,
        s=25,
        edgecolors='none'
    )

    max_val = max(combined_df[['EGSA', 'CARO']].max().max(), 50)
    plt.plot([0, max_val], [0, max_val], 'r--', linewidth=1.5, label='1:1 Reference')

    corr_coef = combined_df.corr().loc['CARO', 'EGSA']
    plt.text(
        0.05, 0.95, f'Correlation: {corr_coef:.4f}',
        transform=plt.gca().transAxes,
        fontsize=12,
        bbox=dict(facecolor='white', alpha=0.8)
    )

    plt.xlabel("CARO VTEC (TECU)", fontsize=14, fontweight='bold')
    plt.ylabel("EGSA VTEC (TECU)", fontsize=14, fontweight='bold')
    plt.title("VTEC Correlation: CARO vs EGSA", fontsize=16, fontweight='bold')
    plt.grid(alpha=0.2, linestyle='--')
    plt.legend()
    plt.xlim(0, max_val)
    plt.ylim(0, max_val)

    output_path = os.path.join(output_dir, "VTEC_Correlation_Scatter.png")
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Correlation scatter plot saved to: {output_path}")

    plt.show()
