import numpy as np
import pandas as pd
myarray=np.array([8000, 12000, 6500, 10000, 15000, 4000, 9000])
print(f"ortalama: {myarray.mean}")
print(f"toplam adım sayısı: {myarray.sum}")

mydf=pd.DataFrame(myarray,index=['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar'])
print(mydf)
filtered=mydf[mydf[0]>10000]
print(filtered)