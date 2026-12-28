# Barriers to Healthcare and Essential Medicines Among Displaced Sudanese Adults

## Cairo, Egypt – data collected November 2025 to January 2026

**Study type:** Cross-sectional study

**Degree level:** MD (Clinical Medical Doctorate — Family Medicine, Sudan Medical Specializations Board)

**Institution:** Community-based study of displaced Sudanese adults in Cairo, Egypt

**Sample size:** N = 384

**Data analyst:** Abdulrahman Sirelkhatim

---

## Background

War and instability in Sudan have displaced large numbers of people, many of them to Cairo. Displaced adults
often face financial, legal and service-related obstacles to health care in the host country, which can leave
medical conditions untreated.

Adults are usually the caregivers and providers for their families, so their access to care affects the whole
household. This study examined the barriers that displaced Sudanese adults in Cairo face in reaching health
services and essential medicines.

## Objectives

- Assess the barriers to accessing healthcare services, including financial problems and lack of awareness
- Identify access to medicines for self-reported and medically diagnosed health conditions

## Study Design & Methods

| Component | Detail |
|-----------|--------|
| Design | Cross-sectional |
| Setting | Cairo, Egypt |
| Population | Sudanese adults displaced by the war, living in Cairo for at least 3 months |
| Sample size | N = 384 |
| Sampling | Convenience sampling |
| Data collection | Semi-structured questionnaire, November 2025 to January 2026 |

**Technical suite:**

| Tool | Purpose |
|------|---------|
| IBM SPSS Statistics | Reported statistical analysis |
| Python (pandas) | Data cleaning and skip logic |
| Python (matplotlib, seaborn) | Figure generation |
| Jupyter Notebook | Data quality review and exploratory analysis |

**Statistical methods:**

- Frequencies, percentages, means and standard deviations
- Chi-square and Fisher's exact tests
- Independent-samples t-tests
- Point-biserial and phi correlations
- Binary logistic regression (four models)

## Dataset

| File | Description |
|------|-------------|
| `1_data/raw/raw_data.xlsx` | Google Form export (not published) |
| `1_data/cleaned/cleaned_data.xlsx` | One row per participant with labels, numeric codes and derived variables |

> **Privacy note:** Raw data, timestamps and free-text answers are not published. Participants are identified by
> sequential ID only.

## Repository Structure

```text
healthcare-barriers-cairo-2025/
├── README.md
├── .gitignore
├── .ls-lint.yml
├── .markdownlint.yml
├── .markdownlintignore
├── .github/
│   └── workflows/
│       └── ci-checks.yml
├── 1_data/
│   ├── raw/                  (excluded from version control)
│   └── cleaned/
│       └── cleaned_data.xlsx
├── 2_cleaning/
│   └── cleaning.py
├── 3_notebooks/
│   └── exploratory_analysis.ipynb
├── 4_analysis/
│   ├── full_analysis.sps
│   └── figures.py
├── 5_figures/
└── 6_docs/
    └── results_chapter.docx
```

## Key Results

### Access and barriers

| Measure | Result |
|---------|--------|
| Visited a health facility in the past six months | 228 (59.4%) |
| Long waiting times | 207 (53.9%) |
| Discrimination or mistreatment | 183 (47.7%) |
| High financial cost | 179 (46.6%) |
| Had not received medication for a diagnosed condition | 253 (65.9%) |
| Did not know of free or low-cost services | 313 (81.5%) |
| Mean number of barriers (SD) | 2.72 (0.87) |

### Suggested improvements (multiple response)

| Improvement | n (%) |
|-------------|-------|
| Health awareness programs | 263 (68.5%) |
| Affordable medicines | 208 (54.2%) |
| Less bureaucracy | 207 (53.9%) |
| Better treatment by service providers | 122 (31.8%) |
| Increased financial support | 110 (28.6%) |

### Associations

| Association | Test statistic | p-value |
|-------------|----------------|---------|
| Facility visit and a nearby facility | χ² = 13.258 | < 0.001 |
| Facility visit and documentation status | χ² = 11.857 | 0.003 |
| Medication receipt and documentation status | χ² = 7.105 | 0.029 |
| Mental health impact and barrier level | χ² = 3.465 | 0.063 |

### Logistic regression

| Outcome | n | Model p-value | Significant predictor |
|---------|---|---------------|-----------------------|
| Facility visit | 384 | 0.008 | Nearby facility (OR 2.15, 95% CI 1.39–3.33) |
| Mental health impact | 228 | 0.203 | None |
| Medication receipt | 228 | 0.630 | None |
| Knowledge of free care | 384 | 0.153 | None |

## Selected Figures

**Barriers to healthcare access**
![Barriers](5_figures/fig07_barriers.png)

**Suggested improvements**
![Improvements](5_figures/fig12_suggested_improvements.png)

**Visits by documentation status**
![Visits by documentation](5_figures/fig13_visits_by_documentation.png)

## Limitations

- **Sampling:** Convenience sampling, so the results may not represent all displaced Sudanese in Cairo.
- **Design and measurement:** Cross-sectional, self-reported data cannot establish causes.
- **Skip logic:** Many of the 156 non-visitors answered visit questions they were told to skip. Those answers
  are excluded.
- **Differences from the results chapter:** The chapter's improvement table omits health awareness programs and
  provider treatment. Its counts for emergency, specialist and mental health services are each one higher than
  in the raw data (133, 159 and 50). Its p = 0.715 for income source belongs to medication difficulty; for
  medication receipt p = 0.392.

## Files

| Script | Purpose |
|--------|---------|
| `2_cleaning/cleaning.py` | Cleans the raw export, applies skip logic and codes variables |
| `3_notebooks/exploratory_analysis.ipynb` | Data quality checks and exploratory analysis |
| `4_analysis/figures.py` | Generates the 14 figures |
| `4_analysis/full_analysis.sps` | SPSS syntax for the reported analyses |

---

**Data analyst:** *Abdulrahman Sirelkhatim | Analysis conducted 2026*
