"""Kaplan-Meier survival curves by sex, with log-rank test."""
import matplotlib.pyplot as plt
from lifelines import KaplanMeierFitter
from lifelines.statistics import logrank_test
from lifelines.datasets import load_lung

df = load_lung()

# NCCTG coding: sex 1 = male, 2 = female
male = df[df["sex"] == 1]
female = df[df["sex"] == 2]

print(f"N male = {len(male)} (events = {int(male['status'].sum())})")
print(f"N female = {len(female)} (events = {int(female['status'].sum())})")

kmf_m = KaplanMeierFitter()
kmf_f = KaplanMeierFitter()
kmf_m.fit(male["time"], male["status"], label="Male")
kmf_f.fit(female["time"], female["status"], label="Female")

print(f"\nMedian survival — male: {kmf_m.median_survival_time_:.1f} days")
print(f"Median survival — female: {kmf_f.median_survival_time_:.1f} days")

lr = logrank_test(
    male["time"], female["time"],
    male["status"], female["status"]
)
print(f"\nLog-rank test statistic: {lr.test_statistic:.4f}")
print(f"Log-rank test p-value:   {lr.p_value:.4f}")

fig, ax = plt.subplots(figsize=(8, 5))
kmf_m.plot_survival_function(ax=ax)
kmf_f.plot_survival_function(ax=ax)
ax.set_title("Kaplan-Meier Survival by Sex — NCCTG Lung Cancer")
ax.set_xlabel("Days since diagnosis")
ax.set_ylabel("Survival probability")
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("outputs/figures/km_by_sex.png", dpi=150)
print("\nSaved outputs/figures/km_by_sex.png")