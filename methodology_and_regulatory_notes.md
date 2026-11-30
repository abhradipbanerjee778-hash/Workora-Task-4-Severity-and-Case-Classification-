# Task 4 – Methodology and regulatory classification

## Source files
- `source_classification_cases.csv`: 25 fictional case records.
- `source_synthetic_product_reference.csv`: synthetic reference table mapping product + listed reaction to `Known` or `Unexpected`.
- `source_README.txt`: training pack handling instructions.

## Seriousness mapping
- `Hospitalisation` → Serious (hospitalisation criterion recorded in source).
- `Medically important` → Serious (other medically important condition label recorded in source).
- `Not serious` → Non-serious.
- The supplied source labels are transcribed and mapped; the dataset does not include supporting clinical records to independently validate every seriousness criterion.

## Expectedness
Expectedness is cross-checked by matching the suspect product and reaction against the supplied synthetic product reference. The `ReferenceStatus` field is carried forward. The original case `ExpectednessReference` value is also preserved for audit. The product reference is synthetic and must not be mistaken for an approved SmPC/label or Investigator's Brochure.

## ICH E2A expedited reporting
For suspected serious unexpected adverse reactions:
- Fatal or life-threatening cases: initial report within 7 calendar days; follow-up information within 8 additional days.
- Other serious unexpected cases: report within 15 calendar days.

No fatal or life-threatening event is identified in the supplied case labels. Serious expected cases and non-serious cases do not trigger the ICH E2A serious-unexpected expedited timelines based on the provided data. Routine reporting may still be required by applicable local rules.

## Severity vs seriousness
Severity describes intensity (e.g. mild, moderate, severe). Seriousness is a regulatory classification based on outcomes/criteria such as death, life-threatening event, inpatient hospitalisation or prolongation, persistent/significant disability, congenital anomaly, or another medically important event. The case pack provides seriousness labels, not severity grades. Severity is therefore marked `Not provided – not inferred`.

## Limitations
The data are fictional and de-identified. Full admission evidence, clinical notes, event dates, medical history and supporting documentation are not supplied. Do not independently upgrade/downgrade seriousness without evidence. Do not use the synthetic product reference for real-world expectedness assessment or regulatory submissions.
