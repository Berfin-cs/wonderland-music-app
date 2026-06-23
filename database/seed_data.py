"""
WONDERLAND - Örnek Veri
Veritabanını test şarkılarıyla doldurur.
Gerçek mp3 dosyaların yoksa dosya_yolu alanları placeholder olarak kalır.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db_manager import MuzikVeritabani
import config


ORNEK_SARKILAR = [
    ("Down the Rabbit Hole",     "The Cheshire Cat",   "Wonderland OST",      227),
    ("Curiouser & Curiouser",    "The White Rabbit",   "Late for Tea EP",     178),
    ("Off With Her Head",        "Queen of Hearts",    "Royal Decree",        252),
    ("Mad Hatter Waltz",         "Mad Hatter",         "Tea Party Sessions",  201),
    ("Painting the Roses Red",   "Card Soldiers",      "Wonderland OST",      164),
    ("Through the Looking Glass","The Caterpillar",    "Mushroom Dreams",     303),
    ("Jabberwocky Blues",        "Tweedledee & Dum",   "Nonsense EP",         213),
    ("Drink Me",                 "Alice",              "Adventures Vol.1",    189),
    ("Queen's Croquet Ground",   "Flamingo Orchestra", "Wonderland OST",      244),
    ("We're All Mad Here",       "The Cheshire Cat",   "Grin Collection",     198),
]


def seed(db: MuzikVeritabani = None, sessiz: bool = False):
    """Örnek şarkıları ekler. Zaten varsa atlar."""
    if db is None:
        db = MuzikVeritabani()

    eklenen = 0
    try:
        mevcut = {s.baslik for s in db.tum_sarkilari_getir()}

        for baslik, sanatci, album, sure in ORNEK_SARKILAR:
            if baslik in mevcut:
                continue
            # Gerçek dosya varsa kullan, yoksa placeholder
            dosya_adi = baslik.lower().replace(" ", "_").replace("&", "and") + ".mp3"
            dosya_yolu = os.path.join(config.MUZIK_DIR, dosya_adi)
            if not os.path.exists(dosya_yolu):
                dosya_yolu = dosya_adi   # sadece isim sakla

            db.sarki_ekle_dict(baslik, sanatci, album, sure, dosya_yolu)
            eklenen += 1

        if not sessiz:
            print(f"[SEED] {eklenen} şarkı eklendi.")

    except Exception as e:
        if not sessiz:
            print(f"[SEED HATA] {e}")

    return eklenen


if __name__ == "__main__":
    seed()