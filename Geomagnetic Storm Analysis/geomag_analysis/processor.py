"""
processor.py
------------
Handles cleaning, type conversion, and parameter extraction from OMNI data.

COLUMN MAPPING (based on OMNI data format):
0: YEAR        - Year (e.g., 2024)
1: DOY         - Day of Year (1-366)
2: HR          - Hour (0-23)
3: BZ          - Z-component of IMF (nT, GSM coordinates)
4: SWS         - Solar Wind Speed (km/s)
5: Kp_raw      - Kp index (stored as integer*10)
6: Dst         - Disturbance storm time index (nT)
7: AE          - Auroral Electrojet index (nT)
8: AL          - Auroral Lower index (nT)
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def clean_data(data):
    """
    Converts all columns to numeric, handling invalid values.

    Args:
        data (pd.DataFrame): Raw OMNI data.
    Returns:
        pd.DataFrame: Numeric data.
    """
    for col in range(data.shape[1]):
        data[col] = pd.to_numeric(data[col], errors='coerce')
    return data

def extract_parameters(data):
    """
    Extracts geomagnetic parameters from OMNI data.

    Args:
        data (pd.DataFrame): Cleaned OMNI data.
    Returns:
        dict: Extracted parameters and datetime list.
    """
    year, doy, hr = data[0].astype(int), data[1].astype(int), data[2].astype(int)
    params = {
        "Bz": data[3],
        "SWS": data[4],
        "Kp": data[5] / 10.0,# OMNI stores Kp in tenths (e.g., 17 = 1.7), so divide by 10 to get the actual value
        "Dst": data[6],
        "AE": data[7],
        "AL": data[8]
    }

    dt = []
    for y, d, h in zip(year, doy, hr):
        base_date = datetime(int(y), 1, 1) + timedelta(days=d - 1, hours=h)
        dt.append(base_date)

    return params, dt
