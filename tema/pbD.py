import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Încarcă dataset-ul Iris
iris = sns.load_dataset('iris')

# 1. Generează un pairplot complet cu hue='species' și diag_kind='kde'
pairplot = sns.pairplot(iris, hue='species', diag_kind='kde')
plt.suptitle('Pairplot Dataset Iris', y=1.02)  # Adaugă titlu deasupra
pairplot.savefig('iris_pairplot.png')  # Salvează ca PNG

# 2. Creează o figură cu 4 subploturi (1x4) pentru violinplot-uri
variables = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
fig, axes = plt.subplots(1, 4, figsize=(20, 5))

for i, var in enumerate(variables):
    sns.violinplot(x='species', y=var, data=iris, split=False, ax=axes[i])
    axes[i].set_title(f'Violinplot pentru {var}')

# Adaugă titlu general
plt.suptitle('Violinplots pentru variabilele Iris', y=1.02)

# Salvează figura ca PNG
plt.tight_layout()
plt.savefig('iris_violinplots.png')