"""
Project : Barriers to healthcare access, displaced Sudanese adults, Cairo
Script  : figures.py
Author  : Abdulrahman Sirelkhatim
Date    : December 2026
Input   : 1_data/cleaned/cleaned_data.xlsx
Output  : 5_figures/
    fig01_age_distribution.png
    fig02_demographics.png
    fig03_displacement_context.png
    fig04_facility_types.png
    fig05_services_sought.png
    fig06_satisfaction.png
    fig07_barriers.png
    fig08_number_of_barriers.png
    fig09_medication_difficulty.png
    fig10_medication_reasons.png
    fig11_health_information_source.png
    fig12_suggested_improvements.png
    fig13_visits_by_documentation.png
    fig14_mental_health_by_barrier_level.png
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATA_PATH = "1_data/cleaned/cleaned_data.xlsx"
FIGURES_DIR = Path("5_figures")
NAVY = "#1B3A6B"

sns.set_theme(style="ticks")
plt.rcParams.update(
    {
        "font.family": "Times New Roman",
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / name, dpi=300, bbox_inches="tight")
    plt.close(fig)


def bar(ax, counts, title, total):
    bars = ax.barh(counts.index.astype(str), counts.values, color=NAVY)
    ax.bar_label(bars, [f"{v:.0f} ({v / total:.1%})" for v in counts], padding=3)
    ax.invert_yaxis()
    ax.set_xlim(0, counts.max() * 1.3)
    ax.set(title=title, xlabel="Participants")


def single_bar(counts, title, name, total):
    fig, ax = plt.subplots(figsize=(9, 5))
    bar(ax, counts, title, total)
    save(fig, name)


def multi_counts(data, columns):
    counts = pd.Series({label: data[col].sum() for label, col in columns.items()})
    return counts.sort_values(ascending=False)


def grid(data, panels, name, size):
    rows = (len(panels) + 1) // 2
    fig, axes = plt.subplots(rows, 2, figsize=size)
    for ax, (column, title) in zip(axes.flat, panels.items()):
        bar(ax, data[column].value_counts(), title, len(data))
    save(fig, name)


FIGURES_DIR.mkdir(exist_ok=True)
df = pd.read_excel(DATA_PATH)
n = len(df)
visitors = df[df["Visited6Months"] == "Yes"]

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Age"], bins=20, color=NAVY, edgecolor="white")
ax.set(title=f"Age distribution (n = {n})", xlabel="Years", ylabel="Participants")
save(fig, "fig01_age_distribution.png")

grid(
    df,
    {
        "Gender": "Gender",
        "Education": "Education",
        "MaritalStatus": "Marital status",
        "Occupation": "Occupation",
    },
    "fig02_demographics.png",
    (14, 8),
)
grid(
    df,
    {
        "ResidenceDuration": "Time in Cairo",
        "DisplacementReason": "Reason for displacement",
        "HasDocumentation": "Documentation",
        "IncomeSource": "Income source",
    },
    "fig03_displacement_context.png",
    (15, 8),
)

facilities = {
    "Private clinic": "Fac_Private",
    "Government clinic": "Fac_Government",
    "NGO or charity clinic": "Fac_NGO",
}
single_bar(
    multi_counts(visitors, facilities),
    f"Facilities used by recent visitors (n = {len(visitors)})",
    "fig04_facility_types.png",
    len(visitors),
)
services = {
    "Medication": "Srv_Medication",
    "Specialist care": "Srv_Specialist",
    "Emergency": "Srv_Emergency",
    "Primary care": "Srv_PrimaryCare",
    "Mental health": "Srv_MentalHealth",
}
single_bar(
    multi_counts(visitors, services),
    f"Services sought by recent visitors (n = {len(visitors)})",
    "fig05_services_sought.png",
    len(visitors),
)
levels = ["Very dissatisfied", "Dissatisfied", "Neutral", "Satisfied"]
levels.append("Very satisfied")
single_bar(
    visitors["Satisfaction"].value_counts().reindex(levels, fill_value=0),
    f"Satisfaction with services (n = {len(visitors)})",
    "fig06_satisfaction.png",
    len(visitors),
)

barriers = {
    "Long waiting times": "Bar_Waiting",
    "Discrimination or mistreatment": "Bar_Discrimination",
    "High cost": "Bar_Cost",
    "Language difficulty": "Bar_Language",
    "Distance": "Bar_Distance",
    "Not knowing where to go": "Bar_Knowledge",
    "Lack of documentation": "Bar_Documentation",
}
single_bar(
    multi_counts(df, barriers),
    f"Barriers to healthcare access (n = {n})",
    "fig07_barriers.png",
    n,
)
single_bar(
    df["TotalBarriers"].value_counts().sort_index(),
    "Number of barriers per participant",
    "fig08_number_of_barriers.png",
    n,
)

difficulty = df["MedicationDifficulty"].value_counts()
fig, ax = plt.subplots(figsize=(7, 6))
ax.pie(
    difficulty.values,
    labels=difficulty.index,
    autopct="%1.1f%%",
    pctdistance=0.8,
    startangle=90,
    wedgeprops={"width": 0.4, "edgecolor": "white"},
)
ax.set_title("Difficulty obtaining medications in the past six months")
save(fig, "fig09_medication_difficulty.png")

single_bar(
    df["MedicationReason"].value_counts(),
    "Main reason for difficulty obtaining medications",
    "fig10_medication_reasons.png",
    n,
)
single_bar(
    df["HealthInfoSource"].value_counts(),
    "Primary source of health information",
    "fig11_health_information_source.png",
    n,
)
improvements = {
    "Health awareness programs": "Imp_Awareness",
    "Affordable medicines": "Imp_Affordable",
    "Less bureaucracy": "Imp_Bureaucracy",
    "Better treatment by providers": "Imp_Treatment",
    "Financial support": "Imp_Financial",
}
single_bar(
    multi_counts(df, improvements),
    f"Suggested improvements (n = {n})",
    "fig12_suggested_improvements.png",
    n,
)


def crosstab_bar(row, column, order, title, name):
    table = pd.crosstab(df[row], df[column], normalize="index") * 100
    table = table.reindex(order).dropna(how="all")
    fig, ax = plt.subplots(figsize=(9, 5))
    table.plot.bar(ax=ax, color=["#BDBDBD", NAVY], rot=0)
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f%%", padding=2)
    ax.set(title=title, xlabel="", ylabel="Participants (%)", ylim=(0, 100))
    ax.legend(title="", frameon=False)
    save(fig, name)


crosstab_bar(
    "HasDocumentation",
    "Visited6Months",
    ["No documentation", "Partial documentation", "Yes, complete documentation"],
    "Facility visit in the past six months by documentation",
    "fig13_visits_by_documentation.png",
)
crosstab_bar(
    "BarrierLevel",
    "MentalHealthAffected",
    [1, 2],
    "Mental health affected by barrier level (1 = 0–2, 2 = 3–5 barriers)",
    "fig14_mental_health_by_barrier_level.png",
)

print(f"Saved 14 figures to {FIGURES_DIR} (N = {n})")
