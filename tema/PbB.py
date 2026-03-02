import seaborn as sns
import pandas as pd

tips = sns.load_dataset("tips")

print(tips.shape)
print(tips.dtypes)
print(tips.describe())

print(tips.groupby('day')['tip'].mean())
print(tips.groupby('sex')['tip'].mean())

tips['procent_bacsis'] = tips['tip'] / tips['total_bill'] * 100

print(tips.nlargest(5, 'procent_bacsis')[['total_bill', 'tip', 'procent_bacsis']])

print(tips.groupby(['day', 'smoker']).size())