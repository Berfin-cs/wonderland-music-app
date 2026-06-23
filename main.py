"""
WONDERLAND Music Player
Giriş noktası — uygulamayı başlatır.

Kullanım:
    python main.py
"""

import sys
import os

# Proje kökünü path'e ekle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.db_manager   import MuzikVeritabani
from database.seed_data    import seed
from player.muzik_calar    import MuzikCalar
from ui.menu               import giris_ekrani_ac
from ui.ekran              import WonderlandApp
import config


def main():
    print(f"\n{config.AYIRICI}")
    print(f"  {config.UYGULAMA_ADI}  —  v{config.VERSIYON}")
    print(config.AYIRICI)

    # 1. Veritabanını başlat
    try:
        db = MuzikVeritabani(config.DB_PATH)
        print("[OK] Veritabanı bağlantısı kuruldu.")
    except RuntimeError as e:
        print(f"[HATA] {e}")
        sys.exit(1)

    # 2. İlk çalıştırmada örnek şarkıları ekle
    try:
        seed(db, sessiz=False)
    except Exception as e:
        print(f"[UYARI] Seed atlandı: {e}")

    # 3. Müzik çaları oluştur
    calar = MuzikCalar()
    print("[OK] Müzik çalar hazır.")

    # 4. Giriş ekranını göster
    print("[OK] Giriş ekranı açılıyor...\n")
    tip, kullanici = giris_ekrani_ac(db)

    if kullanici is None:
        # Kullanıcı pencereyi kapattı
        print("Çıkış yapıldı.")
        db.kapat()
        calar.temizle()
        sys.exit(0)

    print(f"[OK] Hoş geldiniz, {kullanici.kullanici_adi}!")

    # 5. Ana uygulamayı aç
    try:
        uygulama = WonderlandApp(
            veritabani = db,
            kullanici  = kullanici,
            muzik_calar = calar,
        )
        uygulama.mainloop()
    except Exception as e:
        print(f"[HATA] Uygulama çöktü: {e}")
        import traceback
        traceback.print_exc()
    finally:
        calar.temizle()
        db.kapat()
        print("\nWonderland kapandı. Görüşürüz! 🐇")


if __name__ == "__main__":
    main()