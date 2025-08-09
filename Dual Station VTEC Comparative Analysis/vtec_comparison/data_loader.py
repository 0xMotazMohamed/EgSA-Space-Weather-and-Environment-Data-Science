import os
import pandas as pd
from vtec_comparison.processor import calculate_daily_vtec

def load_and_filter_cmn(file_path):
    """
    Load .Cmn file, filter data by fixed quality criteria,
    and return filtered DataFrame or None if not enough data.
    """

    try:
        # Detect header row by looking for column titles
        with open(file_path, 'r') as f:
            lines = f.readlines()

        header_idx = next((i for i, line in enumerate(lines)
                           if "MJdatet" in line and "Time" in line and "PRN" in line), None)

        if header_idx is None:
            print(f"No header found in {file_path}")
            return None

        # Load data with whitespace delimiter
        df = pd.read_csv(file_path, sep=r"\s+", skiprows=header_idx, header=0)

        # Safely convert important columns to numeric, coercing errors to NaN
        for col in ['Time', 'Ele', 'Lat', 'Lon', 'Vtec']:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')

        # Apply fixed filters to data
        filtered = df[
            (df["Time"] > 0) & (df["Time"] < 24) &
            (df["Ele"] > 5) & (df["Ele"] < 90) &
            (df["Lat"] > 20) & (df["Lat"] < 45) &
            (df["Lon"] > 20) & (df["Lon"] < 50) &
            (df["Vtec"] > 1) & (df["Vtec"] < 150)
        ].copy()

        # Require minimum 10 records after filtering
        if len(filtered) < 10:
            print(f"Insufficient data after filtering in {file_path} ({len(filtered)} records)")
            return None

        # Convert Modified Julian Date (MJD) to datetime
        if "MJdatet" in filtered.columns:
            jd = filtered["MJdatet"] + 2400000.5
            filtered["datetime"] = pd.to_datetime(jd, origin='julian', unit='D')

        return filtered

    except Exception as e:
        print(f"Error loading {file_path}: {e}")
        return None


def load_station_data(folder, station_prefix):
    all_series = []

    for fname in os.listdir(folder):
        if fname.startswith(station_prefix) and fname.endswith(".Cmn"):
            fpath = os.path.join(folder, fname)
            df = load_and_filter_cmn(fpath)
            if df is not None and not df.empty:
                date = df["datetime"].iloc[0].date()
                daily_avg = calculate_daily_vtec(df, date)
                if not daily_avg.empty:
                    all_series.append(daily_avg)

    if all_series:
        combined = pd.concat(all_series).sort_index()
        return combined
    else:
        print(f"No valid daily average data for station {station_prefix}")
        return pd.Series(dtype=float)
