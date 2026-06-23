"""
WONDERLAND - Kullanici Sinifi
"""

import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


class Kullanici:

    def __init__(self, kullanici_id: int = 0,
                 kullanici_adi: str = "",
                 sifre_hash: str = "",
                 favori_sarki_idleri: list = None):
        self.kullanici_id        = kullanici_id
        self.kullanici_adi       = kullanici_adi
        self.sifre_hash          = sifre_hash
        self.favori_sarki_idleri = favori_sarki_idleri or []

    # ── Fabrika metotları ─────────────────────────────────────────────────────

    @classmethod
    def kayit_ol(cls, kullanici_adi: str, sifre: str) -> "Kullanici":
        """Yeni kullanıcı nesnesi oluşturur (veritabanına kaydetmez)."""
        adi = kullanici_adi.strip()
        if not adi:
            raise ValueError("Kullanıcı adı boş olamaz!")
        if len(sifre) < config.MIN_SIFRE_UZUNLUK:
            raise ValueError(
                f"Şifre en az {config.MIN_SIFRE_UZUNLUK} karakter olmalı!")
        return cls(
            kullanici_adi = adi,
            sifre_hash    = cls._hashle(sifre),
        )

    # ── Kimlik doğrulama ──────────────────────────────────────────────────────

    def giris_yap(self, kullanici_adi: str, sifre: str) -> bool:
        """Şifre doğrulaması yapar. Doğruysa True döner."""
        try:
            return (self.kullanici_adi == kullanici_adi and
                    self.sifre_hash    == self._hashle(sifre))
        except Exception:
            return False

    # ── Favori işlemleri ──────────────────────────────────────────────────────

    def favori_ekle(self, sarki_id: int):
        if sarki_id not in self.favori_sarki_idleri:
            self.favori_sarki_idleri.append(sarki_id)

    def favori_cikar(self, sarki_id: int):
        try:
            self.favori_sarki_idleri.remove(sarki_id)
        except ValueError:
            pass

    def favori_mi(self, sarki_id: int) -> bool:
        return sarki_id in self.favori_sarki_idleri

    # ── Yardımcı ─────────────────────────────────────────────────────────────

    @staticmethod
    def _hashle(sifre: str) -> str:
        return hashlib.sha256(sifre.encode("utf-8")).hexdigest()

    def __repr__(self):
        return (f"Kullanici(id={self.kullanici_id}, "
                f"adi='{self.kullanici_adi}', "
                f"favori={len(self.favori_sarki_idleri)})")