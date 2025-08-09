import os

# Base data folder path — update to your actual data directory

DATA_FOLDER = "<PRIVATE DATA: Path to VTEC .Cmn files (confidential, credit: Egyptian Space Agency - EgSA)>"

# Output directory — relative to this config file
OUTPUT_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "outputs"))
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Plotting parameters (fixed values)
PLOT_CONFIG = {
    "vtec_ylim": (-5, 65),
    "hour_interval": 2,
    "line_width": 2.5,
    "scatter_size":18,
    "colormap": "jet"
}
