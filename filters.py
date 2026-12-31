from pathlib import Path
import numpy as np
import pandas as pd


def load_data(data_dir: Path) -> pd.DataFrame:
    csv_files = sorted(data_dir.glob("*.csv"))
    if not csv_files:
        return pd.DataFrame()
    df = pd.read_csv(csv_files[0]).drop_duplicates().copy()
    for col in df.columns:
        if df[col].dtype == "object" and any(k in col.lower() for k in ("date", "time", "year")):
            parsed = pd.to_datetime(df[col], errors="coerce")
            if parsed.notna().sum() > len(df) * 0.3:
                df[col] = parsed
    return df


def get_column_types(df: pd.DataFrame):
    num_cols = df.select_dtypes(include=np.number).columns.tolist()
    date_cols = [c for c in df.columns if pd.api.types.is_datetime64_any_dtype(df[c])]
    cat_cols = [c for c in df.columns if c not in num_cols and c not in date_cols]
    return num_cols, cat_cols, date_cols


def apply_filters(
    df: pd.DataFrame,
    search: str = "",
    dcol=None,
    d_range=None,
    cat_col=None,
    drop_val="All",
    multi_vals=None,
    num_col=None,
    num_range=None,
) -> pd.DataFrame:
    out = df.copy()
    if search:
        s = search.strip().lower()
        out = out[out.apply(lambda r: r.astype(str).str.lower().str.contains(s, na=False).any(), axis=1)]
    if dcol and d_range and len(d_range) == 2:
        out = out[(out[dcol].dt.date >= d_range[0]) & (out[dcol].dt.date <= d_range[1])]
    if cat_col:
        if drop_val and drop_val != "All":
            out = out[out[cat_col].astype(str) == drop_val]
        if multi_vals:
            out = out[out[cat_col].astype(str).isin(multi_vals)]
    if num_col and num_range:
        out = out[out[num_col].between(num_range[0], num_range[1])]
    return out