"""
Data processing functions for VTEC Analysis
"""

import numpy as np
import pandas as pd

def calculate_daily_vtec(df):
    """
    Calculate average VTEC values in 15-minute time bins throughout a day.
    """
    df["time_of_day"] = df["datetime"].dt.hour + df["datetime"].dt.minute / 60
    bins = np.arange(0, 24.25, 0.25)
    df["time_bin"] = pd.cut(df["time_of_day"], bins=bins, include_lowest=True)
    binned_vtec = df.groupby("time_bin", observed=True)["Vtec"].mean()
    binned_vtec.index = binned_vtec.index.map(lambda x: x.mid)
    return binned_vtec
