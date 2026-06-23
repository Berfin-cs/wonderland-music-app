"""
WONDERLAND - OynatmaListesi Sinifi
"""

import random


class OynatmaListesi:

    def __init__(self, liste_id: int = 0,
                 liste_adi: str = "",
                 kullanici_id: int = 0,
                 sarkilar: list = None):
        self.liste_id    = liste_id
        self.liste_adi   = liste_adi
        self.kullanici_id = kullanici_id
        self.sarkilar    = sarkilar or []   # list[Sarki]

    def sarki_ekle(self, sarki_obj):
        if not any(s.sarki_id == sarki_obj.sarki_id for s in self.sarkilar):
            self.sarkilar.append(sarki_obj)

    def sarki_cikar(self, sarki_id: int):
        self.sarkilar = [s for s in self.sarkilar if s.sarki_id != sarki_id]

    def karistir(self):
        random.shuffle(self.sarkilar)

    def listele(self) -> str:
        if not self.sarkilar:
            return f"[{self.liste_adi}] — boş"
        satirlar = [f"♪ {self.liste_adi} ({len(self.sarkilar)} şarkı)"]
        for i, s in enumerate(self.sarkilar, 1):
            satirlar.append(f"  {i:02d}. {s.baslik} — {s.sanatci}")
        return "\n".join(satirlar)

    def __len__(self):
        return len(self.sarkilar)

    def __repr__(self):
        return (f"OynatmaListesi(id={self.liste_id}, "
                f"adi='{self.liste_adi}', "
                f"sarki_sayisi={len(self.sarkilar)})")