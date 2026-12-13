import pandas as pd
import numpy as np
d={'Musteri': ['Ahmet', 'Ayşe', 'Mehmet', 'Fatma', 'Ali'],
'Yas': [25, np.nan, 30, 22, np.nan],
'Harcama': [1200, 850, np.nan, 3000, 1500]}
df=pd.DataFrame(d)

for col in df:
    print(f"number of missing values in column {col}: {df[col].isna().sum()}")


means=df['Yas'].mean()
df['Yas'].fillna(value=means,inplace=True)

medians=df['Harcama'].median()
df['Harcama'].fillna(value=medians,inplace=True)
print(df)
