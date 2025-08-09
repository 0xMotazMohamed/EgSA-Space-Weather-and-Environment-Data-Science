"""
Configuration file for VTEC Analysis
Defines constants, file paths, and plotting parameters
"""

import os
from datetime import datetime

# File path (update to your actual VTEC .Cmn file)
file_path = "<PRIVATE DATA: Path to VTEC .Cmn file (confidential, credit: Egyptian Space Agency - EgSA)>"

# Output directory (absolute path)
output_files = os.path.join(os.path.dirname(__file__), "..", "outputs")
output_files = os.path.abspath(output_files)

# Ensure output folder exists
os.makedirs(output_files, exist_ok=True)

# Plot parameters
plot_config = {
    "figsize": (14, 8),
    "vtec_ylim": (-5, 65),
    "hour_interval": 2,
    "line_width": 4,
    "scatter_size": 18,
    "colormap": "jet"
}
