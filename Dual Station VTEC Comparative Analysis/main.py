"""
VTEC ANALYSIS SCRIPT

This script loads GNSS VTEC data from multiple .Cmn files for EGSA and CARO stations,
processes and filters the data, calculates daily averages, and generates comparison,
delta, and correlation plots. Results are saved in the configured output folder.
"""

from vtec_comparison.config import DATA_FOLDER, OUTPUT_FOLDER, PLOT_CONFIG
from vtec_comparison.data_loader import load_station_data
from vtec_comparison.plotter import plot_comparison, plot_delta_vtec, plot_correlation_scatter

import os
import pandas as pd


def main():
    # Load daily average series for EGSA and CARO stations
    egsa_avg = load_station_data(DATA_FOLDER, "EgSA")
    caro_avg = load_station_data(DATA_FOLDER, "CARO")

    if egsa_avg.empty or caro_avg.empty:
        print("Insufficient data to perform analysis. Exiting.")
        return

    # Align the series by timestamps (intersection)
    combined = pd.DataFrame({'EGSA': egsa_avg, 'CARO': caro_avg}).dropna()

    if combined.empty:
        print("No overlapping timestamps between stations after processing.")
        return

    # Calculate delta VTEC (EGSA - CARO)
    combined['Delta'] = combined['EGSA'] - combined['CARO']

    # Plot and save comparison, delta, and correlation scatter plots
    plot_comparison(egsa_avg, caro_avg, PLOT_CONFIG, OUTPUT_FOLDER)
    plot_delta_vtec(combined, PLOT_CONFIG, OUTPUT_FOLDER)
    plot_correlation_scatter(combined, PLOT_CONFIG, OUTPUT_FOLDER)

    print("\nAll processing complete!")


if __name__ == "__main__":
    main()
