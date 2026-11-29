class Araba:
    def __init__(self,marka,model,yil):
        self.marka=marka
        self.model=model
        self.yil=yil

    def bilgi_ver(self):
        print(f"arabanın markası:{self.marka} \narabanın modeli:{self.model} \narabanın yılı:{self.yil}")


araba1=Araba("marka1","model1",1990)
araba2=Araba("marka2","model2",1970)
