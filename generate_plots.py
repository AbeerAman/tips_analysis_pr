#!/usr/bin/env python3
"""
Script to regenerate all plots from the Tips analysis and embed them in markdown report.
This creates a PDF-ready markdown with embedded plots.
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import statsmodels.formula.api as smf

# Setup
sns.set(style="whitegrid", palette="muted")
plt.rcParams.update({
    'figure.figsize': (10, 6),
    'axes.titlesize': 14,
    'axes.labelsize': 12,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight'
})

# Create plots directory
plots_dir = 'plots'
os.makedirs(plots_dir, exist_ok=True)

# Load data
df = pd.read_csv('data/tips.csv')

print("=" * 70)
print("REGENERATING ALL PLOTS FOR PDF REPORT")
print("=" * 70)

# ============================================================================
# DISTRIBUTION PLOTS
# ============================================================================
print("\n📊 Generating Distribution Plots...")

num_cols = df.select_dtypes(include=[np.number]).columns.tolist()

# 1. Histograms for each numeric column
for col in num_cols:
    plt.figure(figsize=(9, 5))
    sns.histplot(df[col], kde=True, bins=30, color='steelblue')
    plt.title(f'Distribution: {col.replace("_", " ").title()}', fontweight='bold', fontsize=14)
    plt.xlabel(col.replace('_', ' ').title())
    plt.ylabel('Frequency')
    plt.tight_layout()
    filename = f'{plots_dir}/01_distribution_{col}.png'
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"   ✓ Saved: {filename}")

# 2. Boxplot for outlier detection
plt.figure(figsize=(11, 5))
sns.boxplot(data=df[num_cols], palette='Set2')
plt.title('Boxplots: Outlier Detection for Numeric Variables', fontweight='bold', fontsize=14)
plt.xticks(rotation=0)
plt.tight_layout()
filename = f'{plots_dir}/02_boxplots.png'
plt.savefig(filename, dpi=300, bbox_inches='tight')
plt.close()
print(f"   ✓ Saved: {filename}")

# 3. Violin plot: Total bill by day
plt.figure(figsize=(9, 5))
sns.violinplot(x='day', y='total_bill', data=df, palette='muted')
plt.title('Total Bill Distribution by Day of Week', fontweight='bold', fontsize=14)
plt.xlabel('Day of Week')
plt.ylabel('Total Bill ($)')
plt.tight_layout()
filename = f'{plots_dir}/03_violin_bill_by_day.png'
plt.savefig(filename, dpi=300, bbox_inches='tight')
plt.close()
print(f"   ✓ Saved: {filename}")

# ============================================================================
# COMPARISON PLOTS
# ============================================================================
print("\n📈 Generating Comparison Plots...")

group_cols = ['sex', 'smoker', 'day', 'time']
for i, g in enumerate(group_cols, 1):
    grouped = df.groupby(g).agg(
        total_bill_mean=('total_bill', 'mean'),
        tip_mean=('tip', 'mean'),
        count=('tip', 'size')
    ).reset_index()
    
    plt.figure(figsize=(9, 5))
    sns.barplot(x=g, y='tip_mean', data=grouped, hue=g, palette='husl', legend=False)
    plt.title(f'Average Tip by {g.title()}', fontweight='bold', fontsize=14)
    plt.ylabel('Average Tip ($)')
    plt.xlabel(g.title())
    plt.tight_layout()
    filename = f'{plots_dir}/04_comparison_tip_by_{g}.png'
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"   ✓ Saved: {filename}")

# ============================================================================
# RELATIONSHIP PLOTS
# ============================================================================
print("\n🔗 Generating Relationship Plots...")

# 1. Correlation heatmap
corr = df[num_cols].corr()
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt='.3f', cmap='coolwarm', vmin=-1, vmax=1,
            square=True, linewidths=1, cbar_kws={'label': 'Correlation'},
            annot_kws={'fontsize': 12})
plt.title('Correlation Heatmap: Numeric Variables', fontweight='bold', fontsize=14)
plt.tight_layout()
filename = f'{plots_dir}/05_correlation_heatmap.png'
plt.savefig(filename, dpi=300, bbox_inches='tight')
plt.close()
print(f"   ✓ Saved: {filename}")

# 2. Scatter with regression: total_bill vs tip
plt.figure(figsize=(9, 5))
sns.regplot(x='total_bill', y='tip', data=df, scatter_kws={'alpha': 0.5, 's': 50},
            line_kws={'color': 'red', 'linewidth': 2})
plt.title('Tip vs Total Bill (Linear Regression)', fontweight='bold', fontsize=14)
plt.xlabel('Total Bill ($)')
plt.ylabel('Tip ($)')
plt.tight_layout()
filename = f'{plots_dir}/06_scatter_bill_vs_tip.png'
plt.savefig(filename, dpi=300, bbox_inches='tight')
plt.close()
print(f"   ✓ Saved: {filename}")

# 3. Pairplot
from pandas.plotting import scatter_matrix
pairvars = ['total_bill', 'tip', 'size']
pairplot_data = df[pairvars]

fig, axes = plt.subplots(3, 3, figsize=(12, 10))
for i, var1 in enumerate(pairvars):
    for j, var2 in enumerate(pairvars):
        ax = axes[i, j]
        if i == j:
            ax.hist(df[var1], bins=20, color='steelblue', alpha=0.7)
            ax.set_ylabel('Frequency')
        else:
            ax.scatter(df[var2], df[var1], alpha=0.5, s=30)
            ax.set_ylabel(var1)
        if i == 2:
            ax.set_xlabel(var2)
        else:
            ax.set_xlabel('')
plt.suptitle('Pairwise Relationships: Numeric Variables', fontweight='bold', fontsize=14, y=1.00)
plt.tight_layout()
filename = f'{plots_dir}/07_pairplot.png'
plt.savefig(filename, dpi=300, bbox_inches='tight')
plt.close()
print(f"   ✓ Saved: {filename}")

print("\n" + "=" * 70)
print("✅ ALL PLOTS GENERATED SUCCESSFULLY")
print("=" * 70)
print(f"\n📁 All plots saved to: {plots_dir}/")
print("\nFiles created:")
for f in sorted(os.listdir(plots_dir)):
    print(f"   • {f}")

print("\n✨ Next Step: Convert markdown to PDF using Pandoc or VS Code extension")
print("   Command: pandoc TIPS_DATA_ANALYSIS_REPORT.md -o report.pdf")
