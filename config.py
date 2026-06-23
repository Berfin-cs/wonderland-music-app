import os

BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
MUZIK_DIR   = os.path.join(BASE_DIR, "muzikler")
DB_PATH     = os.path.join(BASE_DIR, "wonderland.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")

VARSAYILAN_SES_SEVIYESI = 0.7
ILERI_SAR_SANIYE        = 10
GERI_SAR_SANIYE         = 10

UYGULAMA_ADI      = "WONDERLAND 🐇"
VERSIYON          = "1.0.0"
MIN_SIFRE_UZUNLUK = 4

AYIRICI      = "=" * 50
INCE_AYIRICI = "-" * 50

DESTEKLENEN_FORMATLAR = (".mp3", ".wav", ".ogg")

os.makedirs(MUZIK_DIR, exist_ok=True)