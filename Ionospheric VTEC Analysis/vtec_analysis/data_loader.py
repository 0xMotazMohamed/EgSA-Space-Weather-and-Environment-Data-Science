"""
Data Loader for VTEC Analysis
Reads and processes raw .Cmn data files
"""

import pandas as pd

def load_data(file_path):
    """
    Load and filter VTEC data from a .Cmn file.

    Parameters:
        file_path (str): Path to the .Cmn file.

    Returns:
        DataFrame or None: Filtered dataset with datetime column.
    """
    try:
        # Detect header row
        with open(file_path, 'r') as f:
            lines = f.readlines()

        header_idx = None
        for i, line in enumerate(lines):
            if "MJdatet" in line and "Time" in line and "PRN" in line:
                header_idx = i
                break

        if header_idx is None:
            print(f"No header found in {file_path}, skipping")
            return None

        # Load data
        df = pd.read_csv(file_path, sep=r"\s+", skiprows=header_idx, header=0)

        # Apply filters
        filtered = df[
            (df["Time"] > 0) & (df["Time"] < 24) &
            (df["Ele"] > 5) & (df["Ele"] < 90) &
            (df["Lat"] > 20) & (df["Lat"] < 45) &
            (df["Lon"] > 20) & (df["Lon"] < 50) &
            (df["Vtec"] > 1) & (df["Vtec"] < 150)
        ].copy()

        # Convert MJD to datetime
        if "MJdatet" in filtered.columns:
            jd = filtered["MJdatet"] + 2400000.5
            filtered["datetime"] = pd.to_datetime(jd, origin='julian', unit='D')

        return filtered

    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return None
