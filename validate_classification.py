from pathlib import Path
import pandas as pd

root = Path(__file__).parent
cases = pd.read_csv(root / "source_classification_cases.csv")
reference = pd.read_csv(root / "source_synthetic_product_reference.csv")
matrix = pd.read_csv(root / "case_classification_matrix.csv")

assert len(cases) == 25, f"Expected 25 cases, found {len(cases)}"
assert cases["CaseID"].is_unique
assert set(matrix["CaseID"]) == set(cases["CaseID"])
assert set(matrix["Seriousness classification"]).issubset({"Serious", "Non-serious", "Unclear"})
assert set(matrix["Final expectedness classification"]).issubset({"Known", "Unexpected", "Not found in supplied product reference"})
# Confirm reference lookup matches for every product/reaction pair.
lookup = {(str(r.Product).lower(), str(r.ListedReaction).lower()): str(r.ReferenceStatus)
          for _, r in reference.iterrows()}
for _, row in matrix.iterrows():
    key = (str(row["Suspect drug"]).lower(), str(row["Reaction"]).lower())
    expected = lookup.get(key, "Not found in supplied product reference")
    assert row["Product reference status"] == expected
print("PASS: 25 cases, unique IDs, seriousness classes, and product-reference mappings validated.")
print("Structural validation only; clinical/regulatory validity requires source record review.")
