"""
VTEC ANALYSIS SCRIPT
This script loads GNSS VTEC data from a .Cmn file, processes it to compute
daily averaged values, and generates a plot showing both individual
measurements and a smoothed average curve.
"""

from vtec_analysis.config import file_path, output_files, plot_config
from vtec_analysis.data_loader import load_data
from vtec_analysis.processor import calculate_daily_vtec
from vtec_analysis.plotter import plot_vtec


def main():
    # Step 1: Load filtered VTEC data from file
    data = load_data(file_path)

    # Step 2: Proceed only if dataset is valid and sufficiently large
    if data is not None and len(data) >= 10:

        # Step 3: Calculate daily average VTEC values in 15-minute bins
        avg_vtec = calculate_daily_vtec(data)

        # Step 4: Plot the VTEC scatter points and smoothed average curve
        plot_vtec(data, avg_vtec, plot_config, output_files)


if __name__ == "__main__":
    main()
