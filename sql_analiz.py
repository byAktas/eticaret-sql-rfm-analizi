import sqlite3
import pandas as pd

# Veritabanına bağlan
conn = sqlite3.connect('eticaret.db')

# --- SQL SORGUSU ---
sorgu = """
WITH MusteriMetrikleri AS (
    -- 1. ADIM: Her müşterinin temel metriklerini hesapla
    SELECT 
        M.MusteriID,
        M.Ad || ' ' || M.Soyad as AdSoyad,
        MAX(S.SiparisTarihi) as SonSiparisTarihi,
        COUNT(S.SiparisID) as SiparisSayisi,
        SUM(S.ToplamTutar) as ToplamHarcama
    FROM Musteriler M
    JOIN Siparisler S ON M.MusteriID = S.MusteriID
    GROUP BY M.MusteriID
),
RFM_Skorlari AS (
    -- 2. ADIM: Müşterileri 1-5 arası puanla (NTILE Fonksiyonu)
    SELECT 
        MusteriID,
        AdSoyad,
        SonSiparisTarihi,
        SiparisSayisi,
        ToplamHarcama,
        -- Tarih ne kadar büyükse (yeni), puan o kadar yüksek olsun (5 = En yeni)
        NTILE(5) OVER (ORDER BY SonSiparisTarihi ASC) as Recency_Score,
        -- Sipariş sayısı ne kadar çoksa, puan o kadar yüksek (5 = En sık)
        NTILE(5) OVER (ORDER BY SiparisSayisi ASC) as Frequency_Score,
        -- Harcama ne kadar çoksa, puan o kadar yüksek (5 = En zengin)
        NTILE(5) OVER (ORDER BY ToplamHarcama ASC) as Monetary_Score
    FROM MusteriMetrikleri
)
-- 3. ADIM: Sonuçları Segmentlere Ayır
SELECT 
    AdSoyad,
    Recency_Score || '-' || Frequency_Score || '-' || Monetary_Score as RFM_Skoru,
    CASE 
        WHEN Recency_Score = 5 AND Frequency_Score = 5 AND Monetary_Score = 5 THEN '🏆 ŞAMPİYONLAR'
        WHEN Recency_Score >= 4 AND Frequency_Score >= 4 THEN 'Sadık Müşteriler'
        WHEN Recency_Score <= 2 AND Frequency_Score <= 2 THEN '⚠️ Kayıp Riski (Uykuda)'
        WHEN Recency_Score = 5 AND Frequency_Score = 1 THEN 'Yeni Müşteriler'
        ELSE 'Potansiyel Müşteriler'
    END as Segment,
    ToplamHarcama
FROM RFM_Skorlari
ORDER BY RFM_Skoru DESC
LIMIT 20;
"""
# -------------------------------------

# Sorguyu çalıştır ve sonucu göster
try:
    df = pd.read_sql_query(sorgu, conn)
    print("--- SORGU SONUCU ---")
    print(df)
except Exception as e:
    print("SQL Hatası:", e)

conn.close()