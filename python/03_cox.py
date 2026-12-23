"""Cox proportional hazards model + PH assumption check."""
import matplotlib.pyplot as plt
import pandas as pd
from lifelines import CoxPHFitter
from lifelines.datasets import load_lung
from lifelines.statistics import proportional_hazard_test

df = load_lung()

# Recode sex to a binary female indicator so HR = "female vs male".
# (NCCTG coding: 1 = male, 2 = female)
df["female"] = (df["sex"] == 2).astype(int)

# Columns used in the model
cols = ["time", "status", "age", "female", "ph.ecog", "ph.karno"]
model_df = df[cols].dropna().copy()
print(f"Rows after dropping missing covariates: {len(model_df)} of {len(df)}")

cph = CoxPHFitter()
cph.fit(model_df, duration_col="time", event_col="status")
cph.print_summary(decimals=3)

cph.summary.to_csv("outputs/cox_summary.csv")
print("\nSaved outputs/cox_summary.csv")

# Proportional hazards assumption check
ph_test = proportional_hazard_test(cph, model_df, time_transform="rank")
print("\nProportional hazards test (Schoenfeld residuals):")
print(ph_test.summary.to_string())

# Forest-style plot of log hazard ratios
fig, ax = plt.subplots(figsize=(7, 4))
summary = cph.summary
ypos = range(len(summary))
ax.errorbar(
    summary["coef"],
    ypos,
    xerr=1.96 * summary["se(coef)"],
    fmt="o", color="#2166ac", capsize=4,
)
ax.axvline(0, color="grey", linestyle="--", alpha=0.6)
ax.set_yticks(list(ypos))
ax.set_yticklabels(summary.index)
ax.set_xlabel("log hazard ratio (95% CI)")
ax.set_title("Cox PH — log hazard ratios (95% CI)")
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("outputs/figures/cox_forest.png", dpi=150)
print("Saved outputs/figures/cox_forest.png")