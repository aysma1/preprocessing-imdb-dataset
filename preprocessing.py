import pandas as pd
from sklearn.preprocessing import LabelEncoder

veri = pd.read_excel("data/Veri.xlsx")

print("Dönüşüm Öncesi Veri Seti")
print(f"Satır Sayısı: {veri.shape[0]}, Sütun Sayısı: {veri.shape[1]}")
print("\nSütunlar ve Tipleri:")
print(veri.info())

sayisal = veri.select_dtypes(include=['int64', 'float64']).columns
veri_aykiri = veri.copy()


#aykiri deger problemi

print("\n Aykırı Değer Problemi ")
for s in sayisal:
    Q1 = veri_aykiri[s].quantile(0.25)
    Q3 = veri_aykiri[s].quantile(0.75)
    IQR = Q3 - Q1
    alt_sinir = Q1 - 1.5 * IQR
    ust_sinir = Q3 + 1.5 * IQR

    veri_aykiri[s] = veri_aykiri[s].clip(alt_sinir, ust_sinir)
    print(f"{s}: Alt sınır = {alt_sinir:.2f}, Üst sınır = {ust_sinir:.2f}")

print("Aykırı değer problemi tamamlandı.")
veri_aykiri.to_excel("data/Veri_AykiriDuzeltilmis.xlsx", index=False)
print("\nKaydedildi: Veri_AykiriDuzeltilmis.xlsx")

print("\nDüzeltme Sonrası Özet Bilgiler (Her Sayısal Sütun İçin):")
ozet_bilgi = veri_aykiri[sayisal].describe().T[['min', '25%', '50%', '75%', 'max', 'mean', 'std']]
print(ozet_bilgi.round(2))

print(f"\nToplam Satır Sayısı: {veri_aykiri.shape[0]}")
print(f"Toplam Sütun Sayısı: {veri_aykiri.shape[1]}")
print("Aykırı değer baskılama sonrası veri setinin genel yapısı yukarıda gösterilmiştir.")


#eksik veri problemi

print("\n\n Eksik Veri Problemi ")
eksik_veri = veri_aykiri.isnull().sum().to_frame("Eksik Sayi")
eksik_veri["Eksik Yuzde"] = (eksik_veri["Eksik Sayi"] / len(veri_aykiri)) * 100
print(eksik_veri)

veri_doldurulmus = veri_aykiri.copy()

for s in sayisal:
    veri_doldurulmus[s] = veri_doldurulmus[s].fillna(veri_doldurulmus[s].median())

kategorik = veri_doldurulmus.select_dtypes(include=['object']).columns
for s in kategorik:
    veri_doldurulmus[s] = veri_doldurulmus[s].fillna(veri_doldurulmus[s].mode()[0])

eksik_son = veri_doldurulmus.isnull().sum().sum()
print(f"\nDoldurma sonrası toplam eksik veri sayısı: {eksik_son}")

veri_doldurulmus.to_excel("data/Veri_EksikDuzeltilmis.xlsx", index=False)
print("Eksik veri problemi çözülmüş veri kaydedildi: Veri_EksikDuzeltilmis.xlsx")

#one-hot enoding degisken donusumleri
TARGET_COLUMN = "IMDB Rating"

print("\n Değişken Dönüşümleri ")

kategorik = veri_doldurulmus.select_dtypes(include=['object', 'category']).columns.tolist()

print(f"One-Hot Encoding uygulanacak kategorik sütunlar: {kategorik}")

veri_final = pd.get_dummies(veri_doldurulmus, columns=kategorik, drop_first=True, dtype=int)

print("Değişken dönüşümleri tamamlandı.")
print(f"Dönüşüm öncesi sütun sayısı: {veri_doldurulmus.shape[1]}, sonrası: {veri_final.shape[1]}")
print(f"Dönüşüm sonrası Satır Sayısı: {veri_final.shape[0]}, Sütun Sayısı: {veri_final.shape[1]}")

