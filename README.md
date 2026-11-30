# Workora Pharmacovigilance Internship – Task 4
## Severity & Case Classification

### Objective
Classify supplied synthetic adverse drug reaction cases by regulatory seriousness and expectedness, distinguish severity from seriousness, and identify ICH E2A expedited reporting timelines where the serious-unexpected trigger is met.

### Dataset
The supplied classification file contains 25 fictional cases. The supplied synthetic product reference contains eight product/reaction reference entries.

### Deliverables
- `Serious_vs_NonSerious_Case_Assessment_Report.pdf` – classification matrix and individual case rationale.
- `Severity_Seriousness_Classification_Workbook.xlsx` – matrix, summary, original case data and product reference.
- `case_classification_matrix.csv` – machine-readable case-level output.
- `methodology_and_regulatory_notes.md` – rules, ICH E2A timeline explanation and limitations.
- `validate_classification.py` – structural and consistency checks.
- Original source datasets and source README are retained unchanged.

### Key distinction
Severity is intensity (mild/moderate/severe); seriousness is a regulatory outcome-based classification. The dataset supplies seriousness labels, not severity grades. Severity is not inferred.

### Expectedness
The case's suspect product + reaction is matched against `source_synthetic_product_reference.csv`. The supplied case expectedness label is retained for comparison. This synthetic reference is a training source, not approved product information.

### ICH E2A expedited reporting summary
- Serious + unexpected + fatal/life-threatening: 7 calendar days initial report, with follow-up within 8 additional days.
- Other serious + unexpected: 15 calendar days.
- Serious expected and non-serious cases do not meet the ICH E2A serious-unexpected expedited trigger on the facts supplied; routine local reporting obligations may still apply.

### Important limitations
The seriousness labels are transcribed and mapped, not independently adjudicated against clinical records. The case pack does not provide full clinical evidence to verify all criteria. All cases and product reference entries are fictional and de-identified. This is educational work only, not clinical care or regulatory submission.

### Suggested repository description
`Classification of 25 synthetic ADR cases by seriousness and expectedness, with an ICH E2A expedited reporting matrix, case-level rationale, Excel register and PDF report.`

### Suggested GitHub topics
`pharmacovigilance` `ICH-E2A` `ADR` `seriousness` `expectedness` `drug-safety` `case-classification` `synthetic-data`
