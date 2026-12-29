"""Draw the charts from the results tables."""

import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # Draw to files, so no screen is needed.

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.axes import Axes
from matplotlib.figure import Figure

SURFACE = "#ffffff"
TEXT = "#191919"
MUTED = "#666666"
GRID = "#e4e4e4"
TODAY = "#257de0"
NEXT = "#f47230"

TOP = 10
AGE_ORDER = [
    "Under 18 years old",
    "18-24 years old",
    "25-34 years old",
    "35-44 years old",
    "45-54 years old",
    "55-64 years old",
    "65 years or older",
    "Prefer not to say",
]
SHORT_NAMES = {
    "ASP.NET CORE": "ASP.NET Core",
    "Digital Ocean": "DigitalOcean",
    "Dynamodb": "DynamoDB",
    "United Kingdom of Great Britain and Northern Ireland": "United Kingdom",
    "Professional degree (JD, MD, Ph.D, Ed.D, etc.)": "Professional degree or PhD",
    "Some college/university study without earning a degree": "Some college, no degree",
}


def short_name(name: str) -> str:
    """Shorten a survey label, for example by dropping "(B.A., B.S., etc.)"."""
    return SHORT_NAMES.get(name) or re.sub(r"\s*\([^)]*\)$", "", name)


def top_technologies(table: pd.DataFrame) -> pd.DataFrame:
    """Keep anything in the top 10 today or the top 10 next."""
    return table[(table["today_rank"] <= TOP) | (table["next_rank"] <= TOP)]


def _style(ax: Axes, labels: list[str], title: str, title_gap: int) -> None:
    ax.set_yticks(range(len(labels)), labels, color=TEXT, fontsize=10)
    ax.set_ylim(len(labels) - 0.4, -0.9)
    ax.set_xlim(left=0)
    ax.xaxis.set_major_formatter(lambda value, _: f"{value:.0f}%")
    ax.tick_params(length=0)
    ax.tick_params(axis="x", colors=MUTED, labelsize=9)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    ax.set_title(title, loc="left", color=TEXT, fontsize=12, fontweight="bold", pad=title_gap)


def _draw_comparison(ax: Axes, table: pd.DataFrame, title: str) -> None:
    rows = top_technologies(table)
    positions = range(len(rows))
    today, wanted = rows["today_percent"], rows["next_percent"]
    ax.hlines(positions, today, wanted, color="#c4c4c4", linewidth=2, zorder=2)
    # The "used" dot is larger, so it stays visible when both values are almost equal.
    dots = {"edgecolor": SURFACE, "linewidth": 1, "zorder": 3}
    ax.scatter(today, positions, s=150, color=TODAY, label="Used in the past year", **dots)
    ax.scatter(wanted, positions, s=55, color=NEXT, label="Want to use next year", **dots)
    _style(ax, [short_name(name) for name in rows.index], title, title_gap=26)
    ax.set_xlim(0, max(today.max(), wanted.max()) * 1.08)
    for x, heading, values in ((1.06, "Used", today), (1.17, "Want", wanted)):
        columns = {"transform": ax.get_yaxis_transform(), "ha": "right", "va": "center"}
        ax.text(x, -0.75, heading, color=MUTED, fontsize=9, **columns)
        for position, value in zip(positions, values, strict=True):
            ax.text(x, position, f"{value:.1f}%", color=TEXT, fontsize=9, **columns)
    ax.legend(
        loc="lower left",
        bbox_to_anchor=(-0.01, 1.0),
        ncols=2,
        frameon=False,
        fontsize=9,
        labelcolor=MUTED,
        handletextpad=0.2,
        borderpad=0,
    )


def _draw_bars(ax: Axes, table: pd.DataFrame, title: str) -> None:
    ax.barh(range(len(table)), table["percent"], height=0.55, color=TODAY)
    _style(ax, [short_name(name) for name in table.index], title, title_gap=0)
    ax.set_xlim(0, table["percent"].max() * 1.15)
    ax.xaxis.set_visible(False)
    for position, value in enumerate(table["percent"]):
        ax.text(
            value + table["percent"].max() * 0.015,
            position,
            f"{value:.1f}%",
            color=TEXT,
            fontsize=9,
            va="center",
        )


def comparison_chart(panels: dict[str, pd.DataFrame]) -> Figure:
    """One panel per technology table, today against next year."""
    rows = max(len(top_technologies(table)) for table in panels.values())
    figure, axes = plt.subplots(
        1,
        len(panels),
        figsize=(9 if len(panels) == 1 else 15, 1.4 + 0.38 * rows),
        squeeze=False,
        layout="constrained",
    )
    for ax, (title, table) in zip(axes[0], panels.items(), strict=True):
        _draw_comparison(ax, table, title)
    return figure


def respondents_chart(tables: dict[str, pd.DataFrame]) -> Figure:
    """Age, education and country of the people who answered."""
    age = tables["age"]
    panels = {
        "Age": age.loc[[group for group in AGE_ORDER if group in age.index]],
        "Education": tables["education"],
        "Top 10 countries": tables["country"].head(TOP),
    }
    figure, axes = plt.subplots(1, 3, figsize=(15, 4.6), layout="constrained")
    for ax, (title, table) in zip(axes, panels.items(), strict=True):
        _draw_bars(ax, table, title)
    return figure


def save_charts(tables: dict[str, pd.DataFrame], folder: Path) -> list[Path]:
    figures = {
        "languages": comparison_chart({"Languages": tables["languages"]}),
        "databases": comparison_chart({"Databases": tables["databases"]}),
        "platforms-and-frameworks": comparison_chart(
            {
                "Cloud platforms": tables["platforms"],
                "Web frameworks and technologies": tables["web_frameworks"],
            }
        ),
        "respondents": respondents_chart(tables),
    }
    folder.mkdir(parents=True, exist_ok=True)
    paths = []
    for name, figure in figures.items():
        path = folder / f"{name}.png"
        figure.savefig(path, dpi=160, facecolor=SURFACE, bbox_inches="tight", pad_inches=0.2)
        plt.close(figure)
        paths.append(path)
    return paths
