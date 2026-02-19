import numpy as np
import matplotlib.pyplot as plt

# =========================
# TEMEL PARAMETRELER
# =========================

# Öğrenci numaralarına göre hesaplanan temel frekans
f0 = 179  # Hz

# Sinyal frekansları
f1 = f0
f2 = f0 / 2
f3 = 10 * f0

# Örnekleme frekansı (Nyquist'e uygun)
fs = 10000  # Hz

# =========================
# PERİYOT HESAPLARI
# =========================

T1 = 1 / f1
T2 = 1 / f2
T3 = 1 / f3

# =========================
# ZAMAN VEKTÖRLERİ
# (Her sinyal için 3 periyot)
# =========================

t1 = np.arange(0, 3 * T1, 1 / fs)
t2 = np.arange(0, 3 * T2, 1 / fs)
t3 = np.arange(0, 3 * T3, 1 / fs)

# =========================
# SİNYALLERİN OLUŞTURULMASI
# =========================

x1 = np.sin(2 * np.pi * f1 * t1)
x2 = np.sin(2 * np.pi * f2 * t2)
x3 = np.sin(2 * np.pi * f3 * t3)

# =========================
# SUBPLOT GRAFİKLERİ
# =========================

plt.figure(figsize=(10, 6))

plt.subplot(3, 1, 1)
plt.plot(t1, x1)
plt.title("f1 = 179 Hz")
plt.xlabel("Zaman (s)")
plt.ylabel("Genlik")
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t2, x2)
plt.title("f2 = 89.5 Hz")
plt.xlabel("Zaman (s)")
plt.ylabel("Genlik")
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t3, x3)
plt.title("f3 = 1790 Hz")
plt.xlabel("Zaman (s)")
plt.ylabel("Genlik")
plt.grid(True)

plt.tight_layout()
plt.show()

# =========================
# TOPLAM SİNYAL
# =========================

# Ortak zaman ekseni (en uzun süre: f2'nin 3 periyodu)
t = np.arange(0, 3 * T2, 1 / fs)

x1_t = np.sin(2 * np.pi * f1 * t)
x2_t = np.sin(2 * np.pi * f2 * t)
x3_t = np.sin(2 * np.pi * f3 * t)

x_sum = x1_t + x2_t + x3_t

plt.figure(figsize=(10, 4))
plt.plot(t, x_sum)
plt.title("Toplam Sinyal (x1 + x2 + x3)")
plt.xlabel("Zaman (s)")
plt.ylabel("Genlik")
plt.grid(True)
plt.show()
