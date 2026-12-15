# =============================================================================
#  DERS 01 - PYTHON TEMELLERİ (Yapay Zekaya Giden İlk Adım)
# =============================================================================
#  Bu dosyada yapay zeka için gereken temel Python bilgilerini işliyoruz:
#    1) Ekrana yazı yazdırmak
#    2) Değişkenler ve veri tipleri
#    3) Listeler (veri setlerimizi listelerde tutacağız)
#    4) Döngüler (veriyi tek tek gezmek)
#    5) Fonksiyonlar (tekrar kullanılabilir kod blokları)
#    6) Koşullar ve "kural tabanlı" tahmin
#    7) İlk "öğrenme": Bilgisayarın veriden kuralı kendisinin bulması
#
#  Çalıştırmak için terminalde:  python lesson01.py
#
#  İpucu: "#" ile başlayan satırlar AÇIKLAMA satırlarıdır.
#  Python bu satırları çalıştırmaz, sadece insanlar okusun diye yazılır.
# =============================================================================


# -----------------------------------------------------------------------------
# 1) EKRANA YAZI YAZDIRMAK
# -----------------------------------------------------------------------------
# print() fonksiyonu, parantez içine verilen bilgiyi ekrana yazar.
# Metinler (yazılar) tırnak işaretleri içinde yazılır: "..." veya '...'
print("=== DERS 01: Python Temelleri ===")
print()  # Boş bir print() ekrana boş bir satır bırakır.


# -----------------------------------------------------------------------------
# 2) DEĞİŞKENLER VE VERİ TİPLERİ
# -----------------------------------------------------------------------------
# Değişken, bir bilgiyi saklamak için verdiğimiz isimdir.
# "=" işareti matematikteki eşittir değildir; "sağdaki değeri soldaki
# isme ata" anlamına gelir.

ders_adi = "Yapay Zeka"   # str   (string): metin
ogrenci_sayisi = 30       # int   (integer): tam sayı
ortalama_not = 72.5       # float : ondalıklı sayı
ders_acik_mi = True       # bool  (boolean): True (doğru) ya da False (yanlış)

# type() fonksiyonu bir değişkenin hangi tipte olduğunu söyler.
print("ders_adi       ->", ders_adi, "| tipi:", type(ders_adi))
print("ogrenci_sayisi ->", ogrenci_sayisi, "| tipi:", type(ogrenci_sayisi))
print("ortalama_not   ->", ortalama_not, "| tipi:", type(ortalama_not))
print("ders_acik_mi   ->", ders_acik_mi, "| tipi:", type(ders_acik_mi))

# f-string: Metnin başına f koyup değişkenleri {} içine yazarak
# düzenli çıktılar üretebiliriz. İleride en çok bunu kullanacağız.
print(f"{ders_adi} dersinde {ogrenci_sayisi} öğrenci var.")
print()


# -----------------------------------------------------------------------------
# 3) LİSTELER: İLK VERİ SETİMİZ
# -----------------------------------------------------------------------------
# Yapay zeka VERİ ile çalışır. Verileri tutmanın en basit yolu listelerdir.
# Liste köşeli parantez [ ] ile yazılır, elemanlar virgülle ayrılır.
#
# Senaryo: 8 öğrencinin sınavdan önce kaç saat çalıştığını ve
# sınavdan kaç aldığını biliyoruz. Aynı sıradaki elemanlar aynı öğrenciye
# aittir. (1. öğrenci 1 saat çalışmış, 28 almış gibi.)

calisma_saatleri = [1, 2, 3, 4, 5, 6, 7, 8]
notlar = [28, 35, 45, 52, 58, 69, 75, 84]

# len() fonksiyonu listedeki eleman sayısını verir.
print("Öğrenci sayısı:", len(notlar))

# Listede sıra numarası (indeks) 0'dan başlar!
print("İlk öğrencinin notu  :", notlar[0])
print("Son öğrencinin notu  :", notlar[-1])   # -1 her zaman son elemandır.
print("İlk 3 öğrencinin notu:", notlar[0:3])  # 0, 1 ve 2. elemanlar.

# Python'un hazır fonksiyonları ile hızlı bilgiler:
print("En yüksek not:", max(notlar))
print("En düşük not :", min(notlar))
print("Notlar toplamı:", sum(notlar))
print()


# -----------------------------------------------------------------------------
# 4) DÖNGÜLER: VERİYİ TEK TEK GEZMEK
# -----------------------------------------------------------------------------
# for döngüsü, bir listedeki her elemanı sırayla alır.
# Döngünün içindeki satırlar 4 boşluk İÇERİDEN (girintili) yazılır.
# Python girintiye çok dikkat eder; girinti bloğu belirler.

toplam = 0
for not_degeri in notlar:
    toplam = toplam + not_degeri   # Her turda notu toplama ekliyoruz.

ortalama = toplam / len(notlar)
print(f"Döngü ile hesaplanan not ortalaması: {ortalama:.2f}")  # .2f: virgülden sonra 2 basamak

# zip() iki listeyi yan yana gezmemizi sağlar.
print("Saat -> Not")
for saat, puan in zip(calisma_saatleri, notlar):
    print(f"  {saat} saat -> {puan}")
print()


# -----------------------------------------------------------------------------
# 5) FONKSİYONLAR: TEKRAR KULLANILABİLİR KOD
# -----------------------------------------------------------------------------
# Aynı işi tekrar tekrar yapacaksak onu bir fonksiyona koyarız.
# def ile tanımlanır, return ile sonuç geri döndürülür.

def ortalama_hesapla(sayilar):
    """Verilen sayı listesinin ortalamasını döndürür."""
    return sum(sayilar) / len(sayilar)


print(f"Çalışma saatleri ortalaması: {ortalama_hesapla(calisma_saatleri):.2f}")
print(f"Notlar ortalaması           : {ortalama_hesapla(notlar):.2f}")
print()


# -----------------------------------------------------------------------------
# 6) KOŞULLAR: KURAL TABANLI "TAHMİN"
# -----------------------------------------------------------------------------
# if / elif / else ile karar veren programlar yazarız.
# Klasik programlamada KURALLARI İNSAN YAZAR. Aşağıdaki kuralları biz uydurduk.

def kural_ile_tahmin(saat):
    """Çalışma saatine göre notu, bizim yazdığımız kurallarla tahmin eder."""
    if saat < 3:
        return 30
    elif saat < 6:
        return 50
    else:
        return 80


print("Kural tabanlı tahminler (kuralları biz yazdık):")
for saat, gercek in zip(calisma_saatleri, notlar):
    tahmin = kural_ile_tahmin(saat)
    print(f"  {saat} saat -> tahmin: {tahmin}, gerçek: {gercek}")
print("Kurallar kaba kaldı; bazı tahminler gerçeğe uzak.")
print()


# -----------------------------------------------------------------------------
# 7) İLK "ÖĞRENME": KURALI BİLGİSAYAR BULSUN
# -----------------------------------------------------------------------------
# Yapay zekanın temel fikri şudur:
#   Kuralları biz yazmayalım; bilgisayar VERİYE bakarak kuralı KENDİSİ bulsun.
#
# Varsayım: Not, çalışma saatiyle düz bir çizgi gibi artıyor:
#     tahmini_not = egim * saat + baslangic
#   egim      : Her ekstra saat notu kaç puan artırıyor?
#   baslangic : Hiç çalışmayan biri kaç alır?
#
# Bilgisayar, birçok egim ve baslangic değerini DENEYECEK ve
# HATASI EN KÜÇÜK olan ikiliyi seçecek. İşte buna "öğrenme" diyoruz.
# (İleriki derslerde bunun çok daha akıllı ve hızlı yollarını göreceğiz.)

def tahmin_et(saat, egim, baslangic):
    """Doğru denklemi ile not tahmini yapar."""
    return egim * saat + baslangic


def hata_hesapla(egim, baslangic):
    """Ortalama Kare Hata (Mean Squared Error - MSE).

    Her öğrenci için (tahmin - gerçek) farkını alır, karesini alır
    (böylece eksi farklar da hataya eklenir ve büyük hatalar daha çok cezalanır),
    sonra hepsinin ortalamasını döndürür. Hata ne kadar küçükse model o kadar iyidir.
    """
    toplam_hata = 0
    for saat, gercek in zip(calisma_saatleri, notlar):
        fark = tahmin_et(saat, egim, baslangic) - gercek
        toplam_hata = toplam_hata + fark ** 2   # ** üs alma işlemidir.
    return toplam_hata / len(notlar)


# En iyi değerleri saklayacağımız değişkenler.
# Başlangıçta hatayı "sonsuz" kabul ediyoruz ki ilk denemede mutlaka güncellensin.
en_iyi_egim = 0
en_iyi_baslangic = 0
en_kucuk_hata = float("inf")

# egim'i 0.0'dan 15.0'a kadar 0.1 adımla, baslangic'ı 0'dan 50'ye kadar deniyoruz.
# range() sadece tam sayı üretir; bu yüzden 0..150 sayıp 10'a bölüyoruz.
for i in range(0, 151):
    egim = i / 10
    for baslangic in range(0, 51):
        hata = hata_hesapla(egim, baslangic)
        if hata < en_kucuk_hata:          # Daha iyi bir ikili bulduysak sakla.
            en_kucuk_hata = hata
            en_iyi_egim = egim
            en_iyi_baslangic = baslangic

print("Bilgisayarın veriden öğrendiği kural:")
print(f"  tahmini_not = {en_iyi_egim} * saat + {en_iyi_baslangic}")
print(f"  Ortalama kare hata: {en_kucuk_hata:.2f}")
print()

# Öğrenilen kuralı, kural tabanlı tahminle karşılaştıralım.
kural_hatasi = 0
for saat, gercek in zip(calisma_saatleri, notlar):
    kural_hatasi = kural_hatasi + (kural_ile_tahmin(saat) - gercek) ** 2
kural_hatasi = kural_hatasi / len(notlar)
print(f"Bizim yazdığımız kuralların hatası : {kural_hatasi:.2f}")
print(f"Veriden öğrenilen kuralın hatası   : {en_kucuk_hata:.2f}")
print()

# Son olarak, veride OLMAYAN bir öğrenci için tahmin yapalım.
# Modelin asıl işi budur: Daha önce görmediği durumlar için tahmin üretmek.
yeni_saat = 10
yeni_tahmin = tahmin_et(yeni_saat, en_iyi_egim, en_iyi_baslangic)
print(f"{yeni_saat} saat çalışan bir öğrencinin tahmini notu: {yeni_tahmin:.1f}")

# -----------------------------------------------------------------------------
# ÖZET
# -----------------------------------------------------------------------------
#  - Veriyi listelerde tuttuk.
#  - Döngü ve fonksiyonlarla veriyi işledik.
#  - Klasik programlamada kuralları insan yazar (6. bölüm).
#  - Makine öğrenmesinde kuralı bilgisayar, hatayı en aza indirerek
#    veriden bulur (7. bölüm).
#
#  Sonraki ders (02 - NumPy): Bu hesapları döngüsüz, çok daha hızlı
#  yapmayı öğreneceğiz.
# -----------------------------------------------------------------------------
