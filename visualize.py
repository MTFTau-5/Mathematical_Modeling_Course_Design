from pathlib import Path
from typing import Iterable
import matplotlib.pyplot as plt
import pandas as pd


def set_chinese_font() -> None:
    plt.rcParams["font.sans-serif"] = [
        "Noto Sans CJK SC",
        "Noto Serif CJK SC",
        "AR PL UMing CN",
        "SimHei",
        "Microsoft YaHei",
        "DejaVu Sans",
    ]
    plt.rcParams["axes.unicode_minus"] = False


def save_line_chart(
    df1: pd.DataFrame,
    df2: pd.DataFrame,
    y_column: str,
    title: str,
    y_label: str,
    out_path: Path,
    annotate_years: Iterable[int] = ()
) -> None:
    set_chinese_font()
    plt.figure(figsize=(9, 5.5))
    plt.plot(df1["年份"], df1[y_column], linewidth=2, label=df1["场景"].iloc[0])
    plt.plot(df2["年份"], df2[y_column], linewidth=2, label=df2["场景"].iloc[0])
    plt.xlabel("年份")
    plt.ylabel(y_label)
    plt.title(title)
    plt.legend()
    plt.grid(True, alpha=0.3)

    for year in annotate_years:
        row1 = df1.loc[df1["年份"] == year]
        row2 = df2.loc[df2["年份"] == year]
        if not row1.empty:
            x = int(row1["年份"].iloc[0])
            y = float(row1[y_column].iloc[0])
            plt.annotate(f"{year}年", (x, y), textcoords="offset points", xytext=(0, 8), ha="center")
        if not row2.empty:
            x = int(row2["年份"].iloc[0])
            y = float(row2[y_column].iloc[0])
            plt.annotate(f"{year}年", (x, y), textcoords="offset points", xytext=(0, -14), ha="center")

    plt.tight_layout()
    plt.savefig(out_path, dpi=180)
    plt.close()


def save_single_scenario_line_chart(
    df: pd.DataFrame,
    y_column: str,
    title: str,
    y_label: str,
    out_path: Path
) -> None:
    set_chinese_font()
    plt.figure(figsize=(9, 5.5))
    plt.plot(df["年份"], df[y_column], linewidth=2)
    plt.xlabel("年份")
    plt.ylabel(y_label)
    plt.title(title)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(out_path, dpi=180)
    plt.close()
