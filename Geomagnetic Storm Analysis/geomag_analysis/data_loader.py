"""
data_loader.py
--------------
Responsible for reading OMNI space weather data from text files.
"""

import pandas as pd
from geomag_analysis.config import *

def load_data():
    """
    Loads OMNI data from the configured file path.

    Returns:
        pd.DataFrame: Raw data loaded from the text file.
    Raises:
        FileNotFoundError: If the data file does not exist.
    """
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Data file not found: {filename}")

    data = pd.read_csv(
        filename,  # Path to the OMNI data file (from config.py)
        skiprows=START_ROW - 1,  # Skip all rows before START_ROW (pandas is 0-indexed, so subtract 1)
        nrows=END_ROW - START_ROW + 1,  # Number of rows to read = end minus start + 1
        header=None,  # File has no header row, so columns will be numbered 0,1,2,...
        delimiter=r'\s+',  # Split columns by one or more whitespace characters
        dtype=str,  # Read everything as strings first (avoids parsing errors)
        na_values=['999','999.9','999.99','999.999','9999', '****', '*****', '-'],
        # Any of these placeholders will be treated as NaN (missing values)
        engine='python'  # Use Python parser (handles complex whitespace splitting better than C engine)
    )

    return data
