import numpy as np
import pandas as pd
from datetime import datetime, time

def calculate_daily_vtec(df, date=None):
    """Calculate daily average VTEC in 15-min bins, indexed by datetime."""
    if df.empty:
        return pd.Series(dtype=float)

    # Create time of day in decimal hours
    df["time_of_day"] = df["datetime"].dt.hour + df["datetime"].dt.minute / 60

    # Create 15-minute bins
    bins = np.arange(0, 24.25, 0.25)
    df["time_bin"] = pd.cut(df["time_of_day"], bins=bins, include_lowest=True)

    # Calculate mean VTEC per bin
    binned_vtec = df.groupby("time_bin", observed=True)["Vtec"].mean()

    # Convert bin intervals to midpoint values
    binned_vtec.index = binned_vtec.index.map(lambda x: x.mid)

    # If date provided, convert float hours to datetime index with that date
    if date is not None:
        dt_index = [datetime.combine(date, time(int(h), int((h % 1) * 60))) for h in binned_vtec.index]
        binned_vtec.index = pd.to_datetime(dt_index)

    return binned_vtec
