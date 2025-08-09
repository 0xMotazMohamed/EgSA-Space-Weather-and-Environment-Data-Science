"""
config.py
---------
Stores all configuration variables for the geomagnetic storm analysis.
"""
import os
from datetime import datetime


current_dir = os.path.dirname(os.path.abspath(__file__)) # Get the directory where this script is located
filename = os.path.abspath(os.path.join(current_dir, "..", "data", "omni20250101.txt")) # Construct the path to the data file relative to current_dir


# Output directory (absolute path)
output_files = os.path.join(os.path.dirname(__file__), "..", "outputs")
output_files = os.path.abspath(output_files)

# Ensure output folder exists
os.makedirs(output_files, exist_ok=True)


# Data reading parameters
START_ROW = 14
END_ROW = 156

# Storm period definition
STORM_START = datetime(2024, 12, 31, 15, 0, 0)
STORM_END = datetime(2025, 1, 3, 8, 0, 0)
