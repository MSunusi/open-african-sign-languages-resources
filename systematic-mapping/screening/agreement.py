"""Inter-rater agreement for title and abstract screening.

Reads decisions_R1.csv and decisions_R2.csv (one row per record, columns
screen_id, decision) and prints percent agreement, Cohen's kappa and the
confusion matrix. Needs only pandas.

    python agreement.py
"""
from pathlib import Path
import pandas as pd

here = Path(__file__).parent
r1 = pd.read_csv(here / "decisions_R1.csv")
r2 = pd.read_csv(here / "decisions_R2.csv")
df = r1.merge(r2, on="screen_id", suffixes=("_r1", "_r2"))

labels = ["include", "exclude", "unsure"]
cm = pd.crosstab(df["decision_r1"], df["decision_r2"]).reindex(index=labels, columns=labels, fill_value=0)
n = len(df)
po = (df["decision_r1"] == df["decision_r2"]).mean()
pe = sum(cm.loc[l].sum() * cm[l].sum() for l in labels) / n**2
kappa = (po - pe) / (1 - pe)

print(f"Paired records: {n}")
print(f"Percent agreement: {po*100:.2f}% ({int(po*n)}/{n})")
print(f"Cohen's kappa: {kappa:.4f}")
print("\nConfusion matrix (rows = R1, columns = R2):")
print(cm)
print("\nDisagreements:")
print(df.loc[df["decision_r1"] != df["decision_r2"], ["screen_id", "decision_r1", "decision_r2"]].to_string(index=False))
