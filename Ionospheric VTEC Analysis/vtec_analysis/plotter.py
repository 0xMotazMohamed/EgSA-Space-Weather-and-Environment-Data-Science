"""
Plotting utilities for VTEC Analysis
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from scipy.ndimage import gaussian_filter1d

def plot_vtec(data, avg_vtec, config, output_dir):
    """
    Plot VTEC scatter and smoothed average line.

    Parameters:
        data (DataFrame): Original filtered dataset.
        avg_vtec (Series): Binned average VTEC values.
        config (dict): Plotting configuration dictionary.
        output_dir (str): Directory to save the output plot.
    """
    plt.figure(figsize=config["figsize"])

    # Scatter plot
    sc = plt.scatter(
        x=data["datetime"],
        y=data["Vtec"],
        c=data["Lat"],
        cmap=config["colormap"],
        s=config["scatter_size"],
        alpha=0.8,
        edgecolors='none',
        label='Individual Measurements'
    )

    # Smoothed average line
    if not avg_vtec.empty:
        avg_datetimes = [
            data["datetime"].iloc[0].replace(
                hour=int(t),
                minute=int((t % 1) * 60)
            )
            for t in avg_vtec.index
        ]
        smoothed_vtec = gaussian_filter1d(avg_vtec.values, sigma=1)
        plt.plot(
            avg_datetimes,
            smoothed_vtec,
            color='black',
            linestyle='-',
            linewidth=config["line_width"],
            alpha=0.9,
            label='Smoothed Average VTEC',
            zorder=3
        )

    # Axis settings
    plt.ylim(config["vtec_ylim"])
    ax = plt.gca()
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.xaxis.set_major_locator(mdates.HourLocator(interval=config["hour_interval"]))
    plt.xlim(data["datetime"].iloc[0].normalize(), data["datetime"].iloc[0].normalize() + pd.Timedelta(days=1))

    # Labels
    plt.xlabel("Time (UTC Hours)", fontsize=14, fontweight='bold')
    plt.ylabel("VTEC (TECU)", fontsize=14, fontweight='bold')
    plt.title(f"Vertical TEC Variation with Smoothed Average ({data['datetime'].iloc[0].date()})",
              fontsize=16, fontweight='bold')

    # Colorbar
    cbar = plt.colorbar(sc)
    cbar.set_label("Latitude (°)", fontsize=14, fontweight='bold')

    # Legend & grid
    plt.legend(fontsize=12, loc='upper right', framealpha=1)
    plt.grid(alpha=0.3, linestyle='--')
    plt.tight_layout()

    # Save
    output_file = f"CARO_VTEC_Plot_Smoothed_Avg_{data['datetime'].iloc[0].date()}.png"
    output_path = os.path.join(output_dir, output_file)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Plot saved to: {output_path}")

    plt.show()
