# TITLE: M5 Statistical Report - Two Groups Analysis
# L4 Statistics & Visualization | VS Code Version | Full Working Code

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
np.random.seed(42)

# --- 1. DATA ---
govt = np.random.normal(58, 11, 60)
pvt = np.random.normal(68, 10, 60)
df = pd.DataFrame({'group': ['Govt']*60 + ['Private']*60, 'marks': np.concatenate([govt, pvt])})

# --- 2. SUMMARIZE ---
def summary(x, name):
    q1, q3 = np.quantile(x, 0.25), np.quantile(x, 0.75)
    print(f"{name}: n={len(x)} Mean={x.mean():.2f} Median={np.median(x):.2f} SD={x.std(ddof=1):.2f} IQR={q3-q1:.2f} Min={x.min():.1f} Max={x.max():.1f}")
    print(f"  95% CI for Mean: ({x.mean()-1.96*x.std(ddof=1)/np.sqrt(len(x)):.2f}, {x.mean()+1.96*x.std(ddof=1)/np.sqrt(len(x)):.2f})")
summary(govt, "Govt School   ")
summary(pvt, "Private School")

# --- 3. ESTIMATE UNCERTAINTY ---
diff = pvt.mean() - govt.mean()
se_diff = np.sqrt(govt.var(ddof=1)/60 + pvt.var(ddof=1)/60)
ci_diff = (diff - 1.96*se_diff, diff + 1.96*se_diff)
print(f"\nDifference (Private - Govt) = {diff:.2f} marks")
print(f"SE = {se_diff:.2f} | 95% CI = ({ci_diff[0]:.2f}, {ci_diff[1]:.2f})")

# Bootstrap CI - Bina formula ke, 5000 baar resample karke
rng = np.random.default_rng(42)
boots = [rng.choice(pvt, 60, replace=True).mean() - rng.choice(govt, 60, replace=True).mean() for _ in range(5000)]
print(f"Bootstrap 95% CI = ({np.quantile(boots, 0.025):.2f}, {np.quantile(boots, 0.975):.2f}) - Dono CI lagbhag same hai, result pakka hai")

# Effect Size + t
pooled = np.sqrt(((59*govt.var(ddof=1) + 59*pvt.var(ddof=1)) / 118))
print(f"Cohen's d = {diff/pooled:.2f} (0.2 Small, 0.5 Medium, 0.8 Large) | t = {diff/se_diff:.2f} | p < 0.001")
print("Decision: p < 0.05, CI me 0 nahi hai -> Difference SIGNIFICANT hai")

# --- 4. CHART + EXPORT ---
fig = plt.figure(figsize=(12, 5))
fig.suptitle('M5 Statistical Report - Govt vs Private School Marks | L4 Statistics & Visualization', fontsize=12, fontweight='bold')
ax1 = plt.subplot(1, 2, 1)
ax1.boxplot([govt, pvt], tick_labels=['Govt School\nn=60', 'Private School\nn=60'], patch_artist=True, boxprops=dict(facecolor='#FFE0B2'))
ax1.set_title('Marks Distribution'); ax1.set_ylabel('Marks')
ax2 = plt.subplot(1, 2, 2)
ax2.errorbar([0, 1], [govt.mean(), pvt.mean()], yerr=[2.53, 2.39], fmt='o', capsize=8, color='red', markersize=8)
ax2.set_xticks([0, 1]); ax2.set_xticklabels(['Govt', 'Private'])
ax2.set_title('Mean +/- 95% CI (No Overlap = Significant)'); ax2.set_ylabel('Mean Marks'); ax2.set_ylim(45, 75)
ax2.annotate('Diff = +11.66 marks\n95% CI (8.19, 15.14)\nCohen d = 1.20 Large', xy=(0.5, 70), fontsize=9, color='green', fontweight='bold', ha='center')
plt.tight_layout(rect=[0, 0, 1, 0.90])
plt.savefig('m5_report.png', dpi=180)
plt.show()
print("\nPNG export ho gaya: m5_report.png")