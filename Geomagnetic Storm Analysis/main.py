"""
GEOMAGNETIC STORM ANALYSIS SCRIPT
This script loads space weather data, processes it, and creates visualizations
of key geomagnetic indices with a highlighted storm period.
"""
from geomag_analysis.data_loader import load_data
from geomag_analysis.processor import clean_data, extract_parameters
from geomag_analysis.plotter import plot_geomagnetic_indices

def main():
    # Step 1: Load Data
    data = load_data()

    # Step 2: Clean Data
    data = clean_data(data)

    # Step 3: Extract Parameters
    params, dt = extract_parameters(data)

    # Step 4: Plot Results
    plot_geomagnetic_indices(params, dt)


if __name__ == "__main__":
    main()