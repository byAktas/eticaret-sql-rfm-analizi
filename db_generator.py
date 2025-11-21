import sqlite3
from faker import Faker
import random
from datetime import datetime, timedelta

# Ayarlar
MUSTERI_SAYISI = 500
URUN_SAYISI = 50
SIPARIS_SAYISI = 2000

fake = Faker('tr_TR')  # Türkçe isimler üretmesi için

# Veritabanı Bağlantısı
conn = sqlite3.connect('eticaret.db')
cursor = conn.cursor()

print("⏳ Veritabanı tabloları oluşturuluyor...")

# 1. Tabloları Oluştur
cursor.execute('''
               CREATE TABLE IF NOT EXISTS Musteriler
               (
                   MusteriID
                   INTEGER
                   PRIMARY
                   KEY
                   AUTOINCREMENT,
                   Ad
                   TEXT,
                   Soyad
                   TEXT,
                   Sehir
                   TEXT,
                   KayitTarihi
                   DATE
               )
               ''')

cursor.execute('''
               CREATE TABLE IF NOT EXISTS Urunler
               (
                   UrunID
                   INTEGER
                   PRIMARY
                   KEY
                   AUTOINCREMENT,
                   UrunAdi
                   TEXT,
                   Kategori
                   TEXT,
                   Fiyat
                   REAL
               )
               ''')

cursor.execute('''
               CREATE TABLE IF NOT EXISTS Siparisler
               (
                   SiparisID
                   INTEGER
                   PRIMARY
                   KEY
                   AUTOINCREMENT,
                   MusteriID
                   INTEGER,
                   SiparisTarihi
                   DATE,
                   ToplamTutar
                   REAL,
                   FOREIGN
                   KEY
               (
                   MusteriID
               ) REFERENCES Musteriler
               (
                   MusteriID
               )
                   )
               ''')

cursor.execute('''
               CREATE TABLE IF NOT EXISTS SiparisDetay
               (
                   DetayID
                   INTEGER
                   PRIMARY
                   KEY
                   AUTOINCREMENT,
                   SiparisID
                   INTEGER,
                   UrunID
                   INTEGER,
                   Adet
                   INTEGER,
                   BirimFiyat
                   REAL,
                   FOREIGN
                   KEY
               (
                   SiparisID
               ) REFERENCES Siparisler
               (
                   SiparisID
               ),
                   FOREIGN KEY
               (
                   UrunID
               ) REFERENCES Urunler
               (
                   UrunID
               )
                   )
               ''')

# 2. Rastgele Veri Doldurma
print("📦 Müşteriler ve Ürünler ekleniyor...")

# Müşteriler
musteriler = []
for _ in range(MUSTERI_SAYISI):
    kayit_tarihi = fake.date_between(start_date='-2y', end_date='today')
    cursor.execute("INSERT INTO Musteriler (Ad, Soyad, Sehir, KayitTarihi) VALUES (?, ?, ?, ?)",
                   (fake.first_name(), fake.last_name(), fake.city(), kayit_tarihi))
    musteriler.append(cursor.lastrowid)

# Ürünler
kategoriler = ['Laptop', 'Telefon', 'Kulaklık', 'Monitor', 'Klavye']
urunler = []
for _ in range(URUN_SAYISI):
    kat = random.choice(kategoriler)
    fiyat = random.uniform(1000, 50000) if kat == 'Laptop' else random.uniform(500, 5000)
    cursor.execute("INSERT INTO Urunler (UrunAdi, Kategori, Fiyat) VALUES (?, ?, ?)",
                   (f"{fake.word().capitalize()} {kat}", kat, round(fiyat, 2)))
    urunler.append(cursor.lastrowid)

# Siparişler ve Detayları
print("🛒 Siparişler oluşturuluyor (Bu biraz sürebilir)...")
for _ in range(SIPARIS_SAYISI):
    musteri_id = random.choice(musteriler)
    siparis_tarihi = fake.date_between(start_date='-1y', end_date='today')

    # Önce boş sipariş oluştur
    cursor.execute("INSERT INTO Siparisler (MusteriID, SiparisTarihi, ToplamTutar) VALUES (?, ?, 0)",
                   (musteri_id, siparis_tarihi))
    siparis_id = cursor.lastrowid

    # Sepete ürün ekle (1-5 arası ürün)
    toplam_tutar = 0
    for _ in range(random.randint(1, 5)):
        urun_id = random.choice(urunler)
        adet = random.randint(1, 3)

        # Ürün fiyatını al
        cursor.execute("SELECT Fiyat FROM Urunler WHERE UrunID = ?", (urun_id,))
        birim_fiyat = cursor.fetchone()[0]

        tutar = birim_fiyat * adet
        toplam_tutar += tutar

        cursor.execute("INSERT INTO SiparisDetay (SiparisID, UrunID, Adet, BirimFiyat) VALUES (?, ?, ?, ?)",
                       (siparis_id, urun_id, adet, birim_fiyat))

    # Siparişin toplam tutarını güncelle
    cursor.execute("UPDATE Siparisler SET ToplamTutar = ? WHERE SiparisID = ?", (round(toplam_tutar, 2), siparis_id))

conn.commit()
conn.close()
print("✅ VERİTABANI HAZIR: 'eticaret.db' dosyası oluşturuldu!")