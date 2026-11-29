class BankaHesabi:


    def __init__(self,hesap_sahibi):
        self.hesap_sahibi=hesap_sahibi
        self.bakiye=bakiye=0

    def para_yatir(self,miktar):
        self.bakiye+=miktar
        print(f"güncel bakiyeniz {self.bakiye}")

    def para_cek(self,miktar):
        if(self.bakiye<miktar):
            print("yetersiz bakiye")
        else:
            self.bakiye-=miktar
            print(f"güncel bakiyeniz {self.bakiye}")

hesap1=BankaHesabi("Rabia")
hesap1.para_yatir(30)
hesap1.para_cek(40)

