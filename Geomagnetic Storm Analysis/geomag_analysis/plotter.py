"""
plotter.py
----------
Handles the visualization of geomagnetic indices.
"""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Patch
import pandas as pd
from geomag_analysis.config import *

def plot_geomagnetic_indices(params, dt):
    """
    Creates and saves the geomagnetic storm analysis plots.

    Args:
        params (dict): Geomagnetic parameters (Bz, SWS, Kp, Dst, AE, AL).
        dt (list): List of datetime objects.
    """
    fig, axes = plt.subplots(5, 1, figsize=(20, 25), sharex=True)

    for ax in axes:
        ax.tick_params(axis='x', which='both', labelsize=16)
        ax.axvspan(STORM_START, STORM_END, alpha=0.2, color='gray', zorder=0)
        ax.grid(True, which='both', linestyle='--', alpha=0.7)
        for day in pd.date_range(start=min(dt), end=max(dt), freq='D'):
            ax.axvline(day, color='gray', linestyle='--', alpha=0.3)

    # Bz
    axes[0].plot(dt, params["Bz"], color='blue', linewidth=2)
    axes[0].set_title("Bz – IMF North-South Component", fontsize=20, color='blue')
    axes[0].set_ylabel("Bz (nT)", fontsize=18)

    # SWS
    axes[1].plot(dt, params["SWS"], color='green', linewidth=2)
    axes[1].set_title("Solar Wind Plasma Speed", fontsize=20, color='green')
    axes[1].set_ylabel("SWS (km/s)", fontsize=18)

    # Dst
    axes[2].plot(dt, params["Dst"], color='red', linewidth=2)
    axes[2].axhline(0, color='black', linestyle='--', alpha=0.5)
    axes[2].set_title("Dst – Disturbance Storm Time Index", fontsize=20, color='red')
    axes[2].set_title("Dst – Disturbance Storm Time Index", fontsize=20)
    axes[2].set_ylabel("Dst (nT)", fontsize=18)

    # AE / AL
    axes[3].plot(dt, params["AE"], color='orange', linewidth=2, label="AE")
    axes[3].plot(dt, params["AL"], color='purple', linewidth=2,linestyle='--', label="AL")
    axes[3].set_title("Auroral Electrojet Indices , AE / AL", fontsize=20, color='orange')
    axes[3].set_ylabel("AE / AL (nT)", fontsize=18)
    axes[3].legend(loc="upper right")

    # Kp
    for t, kp_val in zip(dt, params["Kp"]):
        color = 'g' if kp_val <= 4 else ('y' if kp_val <= 5 else 'r')
        axes[4].bar(t, kp_val, width=0.03, color=color)

    axes[4].set_title("Kp Planetary Index", fontsize=20, color='black')
    axes[4].set_ylabel("Kp",fontsize=18)
    legend_patches = [
        Patch(facecolor='g', label='Kp < 4 (Quiet)'),
        Patch(facecolor='y', label='4 ≤ Kp ≤ 5 (Active)'),
        Patch(facecolor='r', label='Kp > 5 (Storm)')
    ]

    axes[4].legend(handles=legend_patches, loc='upper right')
    axes[4].xaxis.set_major_locator(mdates.DayLocator())
    axes[4].xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
    axes[4].xaxis.set_minor_locator(mdates.HourLocator(byhour=range(0, 24, 6)))
    plt.setp(axes[4].xaxis.get_majorticklabels(), rotation=45)

    plt.suptitle("Geomagnetic Indices with Storm Period Highlighted", fontsize=28)
    plt.tight_layout(rect=[0, 0, 1, 0.96])

    fig.text(0.5, 0.95,  #
             f"Storm Period: {STORM_START} to {STORM_END}",
             ha='center', fontsize=18,
             bbox=dict(facecolor='lightgray', alpha=0.5, boxstyle='round'))

    plt.savefig(f"{output_files}/geomagnetic_storm_analysis.png", dpi=300)
    plt.savefig(f"{output_files}/geomagnetic_storm_analysis.pdf")
    plt.show()
