#  E-Ticaret Müşteri Segmentasyonu (RFM Analizi) ve SQL Projesi

Bu proje, bir e-ticaret firmasının veritabanı simülasyonunu oluşturarak, müşterilerin satın alma alışkanlıklarına göre segmentlere ayrılmasını (RFM Analizi) hedefleyen bir veri mühendisliği ve analitiği çalışmasıdır.

#  Projenin Amacı
* İlişkisel veritabanı (Relational Database) tasarımı ve yönetimi yetkinliğini göstermek.
* Karmaşık SQL sorguları (JOIN, GROUP BY, CASE WHEN, CTE) ile veri analizi yapmak.
* **RFM (Recency, Frequency, Monetary)** tekniği ile müşteri değer analizi gerçekleştirerek pazarlama stratejilerine yön vermek.

#  Kullanılan Teknolojiler
* **Python:** Veri simülasyonu (`Faker` kütüphanesi) ve otomasyon için.
* **SQLite / SQL:** Veritabanı yönetimi ve sorgulama için.
* **Pandas:** SQL sorgu sonuçlarını raporlamak için.

#  Yapılan Analizler

### 1. Veritabanı Tasarımı (Schema Design)
Proje kapsamında `Musteriler`, `Urunler`, `Siparisler` ve `SiparisDetay` tabloları arasında **One-to-Many** ilişkiler kurularak normalize edilmiş bir veritabanı şeması oluşturulmuştur.

# 2. RFM Analizi (Müşteri Segmentasyonu)
Müşteriler 3 temel metriğe göre puanlanmıştır:
1.  **Recency (Yenilik):** Müşterinin son alışverişinden bu yana geçen süre.
2.  **Frequency (Sıklık):** Müşterinin toplam alışveriş sayısı.
3.  **Monetary (Parasal Değer):** Müşterinin şirkete bıraktığı toplam ciro.

**SQL Çıktısı Örneği:**

| Müşteri Adı | RFM Skoru | Segment | Toplam Harcama |
|---|---|---|---|
| Ahmet Yılmaz | 5-5-5 | 🏆 ŞAMPİYONLAR | 85.000 TL |
| Ayşe Demir | 1-1-2 | ⚠️ Kayıp Riski | 2.000 TL |

##  Nasıl Çalıştırılır?

1.  Gerekli kütüphaneyi yükleyin:
    ```bash
    pip install faker pandas
    ```
2.  Veritabanını oluşturun (Simülasyon):
    ```bash
    python db_generator.py
    ```
3.  Analiz sorgularını çalıştırın:
    ```bash
    python sql_analiz.py
    ```