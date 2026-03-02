import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Încarcă dataset-ul tips
tips = sns.load_dataset('tips')

# Setări generale pentru stil și paletă
sns.set_theme(style='whitegrid', palette='Set2')

# Crează figura și subplots
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Analiza dataset Tips', fontsize=16, fontweight='bold')

# 1. Scatter: total_bill vs. tip, colorat după sex
colors = {'Male': '#3498db', 'Female': '#e74c3c'}
for sex, color in colors.items():
    subset = tips[tips['sex'] == sex]
    axes[0, 0].scatter(subset['total_bill'], subset['tip'], label=sex, color=color, alpha=0.7, s=50)
axes[0, 0].set_title('Total Bill vs. Tip (colorat după sex)')
axes[0, 0].set_xlabel('Total Bill ($)')
axes[0, 0].set_ylabel('Tip ($)')
axes[0, 0].legend()

# 2. Boxplot: distribuția total_bill per zi, în ordinea Thur → Sun
order_days = ['Thur', 'Fri', 'Sat', 'Sun']
sns.boxplot(data=tips, x='day', y='total_bill', order=order_days, ax=axes[0, 1])
axes[0, 1].set_title('Distribuția total_bill per zi')
axes[0, 1].set_xlabel('Ziua săptămânii')
axes[0, 1].set_ylabel('Total Bill ($)')

# 3. Histogramă cu KDE: distribuția tipului, cu hue='time'
sns.histplot(data=tips, x='tip', hue='time', kde=True, bins=20, ax=axes[1, 0])
axes[1, 0].set_title('Distribuția tipului, suprapus cu KDE')
axes[1, 0].set_xlabel('Tip ($)')
axes[1, 0].set_ylabel('Frecvență')

# 4. Barplot: bacșișul mediu per zi cu interval de încredere
sns.barplot(data=tips, x='day', y='tip', order=order_days, ci='sd', ax=axes[1, 1])
axes[1, 1].set_title('Bacșișul mediu per zi')
axes[1, 1].set_xlabel('Ziua săptămânii')
axes[1, 1].set_ylabel('Bacșiș mediu ($)')

# Ajustări finale și afișare
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()