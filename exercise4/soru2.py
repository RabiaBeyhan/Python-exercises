import pandas as pd
mydict={"fiyat":[10,50,30,90,110,34,78],
        "stok sayısı":[100,250,120,80,20,490,60]}
mydf=pd.DataFrame(mydict,index=["elma","armut","üzüm","ananas","muz","mandalina","portakal"])
print(mydf)
filtered=mydf[mydf["fiyat"]<40]
print(filtered)