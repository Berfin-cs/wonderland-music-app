"""
WONDERLAND - Sarki Sinifi
"""


class Sarki:

    def __init__(self, sarki_id: int = 0,
                 baslik: str = "",
                 sanatci: str = "Bilinmiyor",
                 album: str = "",
                 sure_saniye: int = 0,
                 dosya_yolu: str = "",
                 dinlenme_sayisi: int = 0):
        self.sarki_id        = sarki_id
        self.baslik          = baslik
        self.sanatci         = sanatci
        self.album           = album
        self.sure_saniye     = sure_saniye
        self.dosya_yolu      = dosya_yolu
        self.dinlenme_sayisi = dinlenme_sayisi

    def sure_formatli(self) -> str:
        """Saniyeyi mm:ss formatına çevirir."""
        try:
            d, s = divmod(int(self.sure_saniye), 60)
            return f"{d}:{s:02d}"
        except Exception:
            return "0:00"

    def bilgi_goster(self) -> str:
        return (f"♪ {self.baslik}  —  {self.sanatci}"
                f"  [{self.sure_formatli()}]")

    def __repr__(self):
        return (f"Sarki(id={self.sarki_id}, "
                f"baslik='{self.baslik}', "
                f"sanatci='{self.sanatci}')")