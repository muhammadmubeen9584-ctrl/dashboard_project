import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
PALETTE = sns.color_palette("Set2")


def make_pie(df, cat_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    if cat_col and not df.empty:
        top = df[cat_col].astype(str).value_counts().head(6)
        ax.pie(top.values, labels=top.index, autopct="%1.1f%%", colors=PALETTE[: len(top)])
        ax.set_title(f"Pie Chart: {cat_col}")
    fig.tight_layout()
    return fig


def make_histogram(df, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    if num_col and not df.empty:
        sns.histplot(df[num_col].dropna(), bins=25, color=PALETTE[0], ax=ax)
        ax.set_title(f"Histogram: {num_col}")
    fig.tight_layout()
    return fig


def make_line(df, dcol, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    if num_col and not df.empty:
        if dcol:
            s = df.dropna(subset=[dcol, num_col]).groupby(df[dcol].dt.to_period("M").astype(str))[num_col].mean().sort_index()
            ax.plot(s.index, s.values, marker="o", color=PALETTE[1])
            ax.tick_params(axis="x", rotation=45)
        else:
            ax.plot(df[num_col].dropna().reset_index(drop=True).head(200), color=PALETTE[1])
        ax.set_title(f"Line Chart: {num_col}")
    fig.tight_layout()
    return fig


def make_bar(df, cat_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    if cat_col and num_col and not df.empty:
        s = df.groupby(df[cat_col].astype(str))[num_col].mean().sort_values(ascending=False).head(8)
        sns.barplot(x=s.values, y=s.index, palette="Set2", ax=ax)
        ax.set_title(f"Bar Chart: Avg {num_col} by {cat_col}")
    fig.tight_layout()
    return fig


def make_scatter(df, num_col, num_col_2):
    fig, ax = plt.subplots(figsize=(6, 4))
    if num_col and num_col_2 and not df.empty:
        sub = df.sample(min(len(df), 2000), random_state=42)
        sns.scatterplot(data=sub, x=num_col, y=num_col_2, color=PALETTE[2], ax=ax)
        ax.set_title(f"Scatter: {num_col} vs {num_col_2}")
    fig.tight_layout()
    return fig


def make_box(df, cat_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    if cat_col and num_col and not df.empty:
        top = df[cat_col].astype(str).value_counts().head(6).index
        sub = df[df[cat_col].astype(str).isin(top)].assign(**{cat_col: lambda d: d[cat_col].astype(str)})
        sns.boxplot(data=sub, x=cat_col, y=num_col, palette="Set2", ax=ax)
        ax.tick_params(axis="x", rotation=30)
        ax.set_title(f"Box Plot: {num_col} by {cat_col}")
    fig.tight_layout()
    return fig


def make_heatmap(df, num_cols):
    fig, ax = plt.subplots(figsize=(6, 4))
    if len(num_cols) >= 2 and not df.empty:
        sns.heatmap(df[num_cols[:8]].corr(), annot=True, fmt=".2f", cmap="coolwarm", ax=ax)
        ax.set_title("Correlation Heatmap")
    fig.tight_layout()
    return fig


def make_area(df, dcol, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    if num_col and not df.empty:
        if dcol:
            s = df.dropna(subset=[dcol, num_col]).groupby(df[dcol].dt.to_period("M").astype(str))[num_col].sum().sort_index().cumsum()
        else:
            s = df[num_col].dropna().cumsum().reset_index(drop=True)
        ax.fill_between(range(len(s)), s.values, color=PALETTE[3], alpha=0.6)
        ax.set_title(f"Area Chart: Cumulative {num_col}")
    fig.tight_layout()
    return fig


def make_count(df, cat_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    if cat_col and not df.empty:
        order = df[cat_col].astype(str).value_counts().head(8).index
        sub = df[df[cat_col].astype(str).isin(order)].assign(**{cat_col: lambda d: d[cat_col].astype(str)})
        sns.countplot(data=sub, y=cat_col, order=order, palette="Set2", ax=ax)
        ax.set_title(f"Count Plot: {cat_col}")
    fig.tight_layout()
    return fig


def make_violin(df, cat_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    if cat_col and num_col and not df.empty:
        top = df[cat_col].astype(str).value_counts().head(5).index
        sub = df[df[cat_col].astype(str).isin(top)].assign(**{cat_col: lambda d: d[cat_col].astype(str)})
        sns.violinplot(data=sub, x=cat_col, y=num_col, palette="Set2", ax=ax)
        ax.tick_params(axis="x", rotation=30)
        ax.set_title(f"Violin Plot: {num_col} by {cat_col}")
    fig.tight_layout()
    return fig