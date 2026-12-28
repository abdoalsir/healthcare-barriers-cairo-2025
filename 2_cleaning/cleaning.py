"""
Project : Barriers to healthcare access, displaced Sudanese adults, Cairo
Script  : cleaning.py
Author  : Abdulrahman Sirelkhatim
Date    : December 2026
Input   : 1_data/raw/raw_data.xlsx
Output  : 1_data/cleaned/cleaned_data.xlsx
"""

from pathlib import Path

import pandas as pd

RAW_PATH = "1_data/raw/raw_data.xlsx"
OUTPUT_PATH = "1_data/cleaned/cleaned_data.xlsx"

# Header text after the question number; free-text follow-ups are not carried over
HEADERS = {
    "Age": "Age",
    "Gender": "Gender",
    "Education": "Educational level",
    "MaritalStatus": "Social status",
    "Occupation": "Occupation",
    "ResidenceDuration": "How long have you been",
    "DisplacementReason": "Reason for displacement",
    "HasDocumentation": "Do you have official",
    "IncomeSource": "What is your primary source of income",
    "IsCaregiver": "Are you the caregiver",
    "HasNearbyFacility": "Do you have access",
    "Visited6Months": "Have you visited",
    "Satisfaction": "How would you rate",
    "HasChronicIllness": "Do you have any chronic",
    "ConditionWorsened": "Have you experienced any worsening",
    "MentalHealthAffected": "Has the difficulty",
    "MedicationDifficulty": "Over the past six months",
    "MedicationReason": "What is the main reason",
    "ReceivedMedication": "Have you received medication",
    "KnowsFreeCare": "Do you know of any places",
    "HealthInfoSource": "What is your primary source of health",
    "ProvidersUnderstand": "Do you feel that your local",
}

# The two "type of healthcare services" questions share almost the same header;
# the first one actually records facility types
MULTI_SELECT = {
    "If yes, what type of healthcare services have you sought? (Check": {
        "Fac_Government": "Government clinic",
        "Fac_Private": "Private clinic",
        "Fac_NGO": "NGO/charity clinic",
    },
    "If yes, what type of healthcare services have you sought": {
        "Srv_PrimaryCare": "Primary care",
        "Srv_Emergency": "Emergency services",
        "Srv_Specialist": "Specialist care",
        "Srv_MentalHealth": "Mental health services",
        "Srv_Medication": "Medication procurement",
    },
    "Have you faced any of the following barriers": {
        "Bar_Cost": "High financial cost",
        "Bar_Documentation": "Lack of documentation",
        "Bar_Language": "Language difficulty",
        "Bar_Distance": "Distance from the health facility",
        "Bar_Waiting": "Long waiting times",
        "Bar_Discrimination": "Discrimination or mistreatment",
        "Bar_Knowledge": "Not knowing where to go",
    },
    "What improvements would you suggest": {
        "Imp_Financial": "Increased financial support",
        "Imp_Affordable": "Providing affordable medicines",
        "Imp_Bureaucracy": "Reducing bureaucratic procedures",
        "Imp_Awareness": "Health awareness programs",
        "Imp_Treatment": "Improving the treatment of service providers",
    },
}

YES_NO = ["No", "Yes"]
# new column: (source column, ordered levels, first code)
CODES = {
    "Gender_num": ("Gender", ["Male", "Female"], 1),
    "Education_num": (
        "Education",
        [
            "No formal education",
            "Primary education",
            "Secondary education",
            "University degree",
            "Post-graduate",
        ],
        1,
    ),
    "MaritalStatus_num": (
        "MaritalStatus",
        ["Single", "Married", "Divorced/Widowed"],
        1,
    ),
    "Occupation_num": ("Occupation", ["Unemployed", "Employed", "Freelance"], 1),
    "ResidenceDuration_num": (
        "ResidenceDuration",
        ["3-6 months", "7-12 months", "1-2 years", "More than 2 years"],
        1,
    ),
    "DisplacementReason_num": (
        "DisplacementReason",
        ["Economic challenges", "Political instability", "Conflict"],
        1,
    ),
    "HasDocumentation_num": (
        "HasDocumentation",
        ["No documentation", "Partial documentation", "Yes, complete documentation"],
        1,
    ),
    "IncomeSource_num": (
        "IncomeSource",
        ["Assistance from NGOs/UNHCR", "Family support", "Employment"],
        1,
    ),
    "Satisfaction_num": (
        "Satisfaction",
        [
            "Very dissatisfied",
            "Dissatisfied",
            "Neutral",
            "Satisfied",
            "Very satisfied",
        ],
        1,
    ),
    "MedicationDifficulty_num": (
        "MedicationDifficulty",
        ["Never", "Rarely", "Often", "Always"],
        1,
    ),
    "HealthInfoSource_num": (
        "HealthInfoSource",
        [
            "Friends/Family",
            "Organizations like UNHCR",
            "Internet / Social Media",
            "Healthcare workers",
        ],
        1,
    ),
} | {
    f"{name}_num": (name, YES_NO, 0)
    for name in [
        "IsCaregiver",
        "HasNearbyFacility",
        "Visited6Months",
        "HasChronicIllness",
        "ConditionWorsened",
        "MentalHealthAffected",
        "ReceivedMedication",
        "KnowsFreeCare",
        "ProvidersUnderstand",
    ]
}


def find_column(frame, prefix):
    stems = {col: col.strip().split("-", 1)[-1].strip() for col in frame.columns}
    hits = [col for col, stem in stems.items() if stem.startswith(prefix)]
    if len(hits) > 1:
        hits = [col for col in hits if stems[col] == prefix]
    assert len(hits) == 1, f"{prefix!r} matched {len(hits)} columns"
    return frame[hits[0]].map(lambda v: v.strip() if isinstance(v, str) else v)


raw = pd.read_excel(RAW_PATH, sheet_name=0)
df = pd.DataFrame({"ID": range(1, len(raw) + 1)})

for name, prefix in HEADERS.items():
    df[name] = find_column(raw, prefix)
df["Visited6Months"] = df["Visited6Months"].replace("No (go to question 18)", "No")
df["HasChronicIllness"] = df["HasChronicIllness"].replace("yes", "Yes")
df["HealthInfoSource"] = df["HealthInfoSource"].replace(
    "healthcare workers", "Healthcare workers"
)

visited = df["Visited6Months"] == "Yes"
for prefix, options in MULTI_SELECT.items():
    answers = find_column(raw, prefix).fillna("")
    for name, label in options.items():
        df[name] = answers.str.contains(label, regex=False).astype(int)

# Skip logic: many non-visitors answered the visit questions anyway
skipped = ["Satisfaction", "HasChronicIllness"]
skipped += [name for name in df.columns if name.startswith(("Fac_", "Srv_"))]
df[skipped] = df[skipped].where(visited)

for name, (source, levels, start) in CODES.items():
    df[name] = df[source].map({level: i for i, level in enumerate(levels, start)})
    assert (df[name].isna() == df[source].isna()).all(), f"{source}: unmapped value"

barriers = [name for name in df.columns if name.startswith("Bar_")]
df["TotalBarriers"] = df[barriers].sum(axis=1)
df["BarrierLevel"] = pd.cut(df["TotalBarriers"], [-1, 2, 5, 8], labels=[1, 2, 3])
df["BarrierLevel"] = df["BarrierLevel"].astype(int)
df["Education_3cat"] = df["Education_num"].map({1: 1, 2: 1, 3: 2, 4: 3, 5: 3})
df["HasCompleteDoc"] = (df["HasDocumentation_num"] == 3).astype(int)

Path(OUTPUT_PATH).parent.mkdir(parents=True, exist_ok=True)
df.to_excel(OUTPUT_PATH, sheet_name="Sheet1", index=False)
print(f"Saved {OUTPUT_PATH}: {df.shape[0]} rows, {df.shape[1]} columns")
