from pathlib import Path
import matplotlib.pyplot as plt
import streamlit as st

import charts
from filters import apply_filters, get_column_types, load_data

st.set_page_config(page_title="EDA Dashboard", layout="wide")
st.title("Interactive EDA Dashboard")

DATA_DIR = Path(__file__).parent / "data"
df_raw = load_data(DATA_DIR)
if df_raw.empty:
    st.error("data/ folder mein CSV file rakho.")
    st.stop()

num_cols, cat_cols, date_cols = get_column_types(df_raw)
st.session_state.setdefault("reset", 0)

with st.sidebar:
    st.header("Filters")
    if st.button("Reset / Clear Filters", use_container_width=True):
        st.session_state.reset += 1
        st.rerun()
    r = st.session_state.reset

    search = st.text_input("Search keyword", key=f"s_{r}")
    dcol = st.selectbox("Date Column", date_cols, key=f"dc_{r}") if date_cols else None
    d_range = None
    if dcol:
        valid = df_raw[dcol].dropna()
        if not valid.empty:
            d_range = st.date_input("Date Range", (valid.min().date(), valid.max().date()), key=f"dr_{r}")

    cat_col = st.selectbox("Category Column", cat_cols, key=f"cc_{r}") if cat_cols else None
    drop_val, multi_vals = "All", []
    if cat_col:
        vals = sorted(df_raw[cat_col].dropna().astype(str).unique().tolist())[:100]
        drop_val = st.selectbox("Category Dropdown", ["All"] + vals, key=f"cd_{r}")
        multi_vals = st.multiselect("Multi-Select", vals, key=f"cm_{r}")

    num_col = st.selectbox("Primary Numeric", num_cols, key=f"nc1_{r}") if num_cols else None
    num_col_2 = st.selectbox("Secondary Numeric", num_cols, index=min(1, max(len(num_cols) - 1, 0)), key=f"nc2_{r}") if len(num_cols) > 1 else num_col
    num_range = None
    if num_col and df_raw[num_col].notna().any():
        lo, hi = float(df_raw[num_col].min()), float(df_raw[num_col].max())
        if lo < hi:
            num_range = st.slider("Numeric Range", lo, hi, (lo, hi), key=f"nr_{r}")

df = apply_filters(df_raw, search, dcol, d_range, cat_col, drop_val, multi_vals, num_col, num_range)

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Records", f"{len(df):,}")
if num_col and not df.empty and df[num_col].notna().any():
    k2.metric(f"Avg {num_col}", f"{df[num_col].mean():,.2f}")
    k3.metric(f"Max {num_col}", f"{df[num_col].max():,.2f}")
    k4.metric(f"Min {num_col}", f"{df[num_col].min():,.2f}")

def show(fig):
    st.pyplot(fig)
    plt.close(fig)

grid = [
    [charts.make_pie(df, cat_col), charts.make_histogram(df, num_col)],
    [charts.make_line(df, dcol, num_col), charts.make_bar(df, cat_col, num_col)],
    [charts.make_scatter(df, num_col, num_col_2), charts.make_box(df, cat_col, num_col)],
    [charts.make_heatmap(df, num_cols), charts.make_area(df, dcol, num_col)],
    [charts.make_count(df, cat_col), charts.make_violin(df, cat_col, num_col)],
]
for row in grid:
    c1, c2 = st.columns(2)
    with c1:
        show(row[0])
    with c2:
        show(row[1])
        