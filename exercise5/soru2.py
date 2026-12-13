import matplotlib.pyplot as plt

gunler=["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
sicakliklar=[18, 20, 17, 22, 24, 21, 19]

plt.plot(gunler, sicakliklar, color="red", marker='o')
plt.title("Haftalık Sıcaklık Değişimi")
plt.xlabel("Günler")
plt.ylabel("Sıcaklık (°C)")
plt.show()
