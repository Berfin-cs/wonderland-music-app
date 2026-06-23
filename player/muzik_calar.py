"""
WONDERLAND - MuzikCalar
pygame.mixer üzerinden mp3/wav/ogg çalma motoru.
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

try:
    import pygame
    _PYGAME_VAR = True
except ImportError:
    _PYGAME_VAR = False
    print("[UYARI] pygame gerçekten bulunamadı veya içe aktarılamadı.")


class MuzikCalar:

    def __init__(self):
        self.anlik_sarki  = None
        self.caliyor_mu   = False
        self._baslangic_t = 0.0
        self._duraklatma_t = 0.0
        self._ses_seviyesi = config.VARSAYILAN_SES_SEVIYESI
        self._init_pygame()

    # ── Başlatma ──────────────────────────────────────────────────────────────

    def _init_pygame(self):
        if not _PYGAME_VAR:
            return
        try:
            if not pygame.get_init():
                pygame.init()
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=44100, size=-16,
                                  channels=2, buffer=2048)
            pygame.mixer.music.set_volume(self._ses_seviyesi)
        except Exception as e:
            print(f"[HATA] pygame başlatılamadı: {e}")

    # ── Çalma ────────────────────────────────────────────────────────────────

    def cal(self, sarki_obj):
        if not _PYGAME_VAR:
            print(f"[SES YOK] {sarki_obj.bilgi_goster()}")
            self.anlik_sarki = sarki_obj
            self.caliyor_mu  = True
            self._baslangic_t = time.time()
            return

        dosya = sarki_obj.dosya_yolu
        if not os.path.isabs(dosya):
            dosya = os.path.join(config.MUZIK_DIR, dosya)

        try:
            if not os.path.exists(dosya):
                raise FileNotFoundError(f"Dosya bulunamadı: {dosya}")

            ext = os.path.splitext(dosya)[1].lower()
            if ext not in config.DESTEKLENEN_FORMATLAR:
                raise ValueError(f"Desteklenmeyen format: {ext}")

            pygame.mixer.music.stop()
            pygame.mixer.music.load(dosya)
            pygame.mixer.music.play()
            pygame.mixer.music.set_volume(self._ses_seviyesi)

            self.anlik_sarki  = sarki_obj
            self.caliyor_mu   = True
            self._baslangic_t  = time.time()
            self._duraklatma_t = 0.0

        except FileNotFoundError as e:
            print(f"[HATA] {e}")
            self.caliyor_mu = False
        except ValueError as e:
            print(f"[HATA] {e}")
            self.caliyor_mu = False
        except Exception as e:
            print(f"[HATA] Şarkı çalınamadı: {e}")
            self.caliyor_mu = False

    def durdur(self):
        try:
            if _PYGAME_VAR and pygame.mixer.get_init():
                pygame.mixer.music.pause()
                self._duraklatma_t = time.time()
            self.caliyor_mu = False
        except Exception as e:
            print(f"[HATA] Durdurma: {e}")

    def devam_et(self):
        try:
            if _PYGAME_VAR and pygame.mixer.get_init():
                pygame.mixer.music.unpause()
                if self._duraklatma_t:
                    self._baslangic_t += time.time() - self._duraklatma_t
                    self._duraklatma_t = 0.0
            self.caliyor_mu = True
        except Exception as e:
            print(f"[HATA] Devam: {e}")

    def ileri_sar(self, saniye: int = config.ILERI_SAR_SANIYE):
        try:
            if _PYGAME_VAR and self.caliyor_mu and pygame.mixer.get_init():
                mevcut = self.gecen_sure()
                yeni   = mevcut + saniye
                pygame.mixer.music.set_pos(yeni)
                self._baslangic_t -= saniye
        except Exception as e:
            print(f"[HATA] İleri sar: {e}")

    def geri_sar(self, saniye: int = config.GERI_SAR_SANIYE):
        try:
            if _PYGAME_VAR and self.caliyor_mu and pygame.mixer.get_init():
                mevcut = max(0, self.gecen_sure() - saniye)
                pygame.mixer.music.set_pos(mevcut)
                self._baslangic_t += saniye
        except Exception as e:
            print(f"[HATA] Geri sar: {e}")

    def ses_ayarla(self, seviye: float):
        """seviye: 0.0 – 1.0 arası"""
        try:
            self._ses_seviyesi = max(0.0, min(1.0, seviye))
            if _PYGAME_VAR and pygame.mixer.get_init():
                pygame.mixer.music.set_volume(self._ses_seviyesi)
        except Exception as e:
            print(f"[HATA] Ses ayarı: {e}")

    # ── Durum sorgulama ───────────────────────────────────────────────────────

    def gecen_sure(self) -> float:
        """Şu ana kadar çalınan süreyi saniye cinsinden döner."""
        if not self.caliyor_mu or self._baslangic_t == 0:
            return 0.0
        return time.time() - self._baslangic_t

    def bitti_mi(self) -> bool:
        """Şarkı bitti mi? (pygame event kontrolü)"""
        if not _PYGAME_VAR or not pygame.mixer.get_init():
            return False
        try:
            return not pygame.mixer.music.get_busy()
        except Exception:
            return False

    def temizle(self):
        try:
            if _PYGAME_VAR and pygame.mixer.get_init():
                pygame.mixer.music.stop()
                pygame.mixer.quit()
        except Exception:
            pass
        self.anlik_sarki = None
        self.caliyor_mu  = False

    def __repr__(self):
        sarki = self.anlik_sarki.baslik if self.anlik_sarki else "—"
        return f"MuzikCalar(caliyor={self.caliyor_mu}, sarki='{sarki}')"