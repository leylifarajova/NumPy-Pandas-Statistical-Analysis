"""
NumPy ilə statistik hesablamalar və Pandas ilə təsviri statistika
Layihə: Tələbələrin imtahan nəticələrinin təhlili
"""

import numpy as np
import pandas as pd
from pathlib import Path

# CSV faylını oxuyuruq
DATA_PATH = Path(__file__).parent / "data" / "imtahan_neticeleri.csv"
df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("TƏLƏBƏLƏRİN İMTAHAN NƏTİCƏLƏRİNİN STATİSTİK TƏHLİLİ")
print("=" * 60)

# 1. Pandas: verilənlərə ilkin baxış
print("\n1. Məlumat cədvəlinin ilk sətirləri:")
print(df.head())

print("\n2. Cədvəl haqqında ümumi məlumat:")
print(f"Sətirlərin sayı: {df.shape[0]}")
print(f"Sütunların sayı: {df.shape[1]}")
print(f"Boş xanaların sayı: {df.isnull().sum().sum()}")

# 2. NumPy: əsas statistik göstəricilər
scores = df["Bal"].to_numpy()

print("\n3. NumPy ilə statistik hesablamalar:")
print(f"Orta qiymət: {np.mean(scores):.2f}")
print(f"Median: {np.median(scores):.2f}")
print(f"Standart kənarlaşma: {np.std(scores):.2f}")
print(f"Dispersiya: {np.var(scores):.2f}")
print(f"Minimum bal: {np.min(scores)}")
print(f"Maksimum bal: {np.max(scores)}")

# 3. Pandas: təsviri statistika
print("\n4. Pandas describe() nəticəsi:")
print(df[["Bal", "Hazirliq_saati", "Davamiyyet_faizi"]].describe().round(2))

# 4. Fənlər üzrə qruplaşdırma
print("\n5. Fənlər üzrə orta imtahan balı:")
subject_average = df.groupby("Fenn")["Bal"].mean().sort_values(ascending=False)
print(subject_average.round(2))

# 5. Ən yüksək və ən aşağı nəticələr
best_student = df.loc[df["Bal"].idxmax()]
lowest_student = df.loc[df["Bal"].idxmin()]

print("\n6. Ən yüksək nəticə:")
print(f"{best_student['Telebe']} – {best_student['Fenn']}: {best_student['Bal']} bal")

print("\n7. Ən aşağı nəticə:")
print(f"{lowest_student['Telebe']} – {lowest_student['Fenn']}: {lowest_student['Bal']} bal")

# 6. Sadə nəticə
print("\n8. Qısa yekun:")
print(f"Ümumi orta bal {np.mean(scores):.2f}-dir.")
print(f"90 və daha yüksək bal toplayanların sayı: {(scores >= 90).sum()}")
print("Təhlil NumPy və Pandas kitabxanaları vasitəsilə aparıldı.")
