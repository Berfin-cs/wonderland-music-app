"""
WONDERLAND - MuzikVeritabani
Tüm SQLite işlemleri burada. Her metot try/except ile korunur.
"""

import sqlite3
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


class MuzikVeritabani:

    def __init__(self, db_yolu: str = config.DB_PATH):
        self.db_yolu = db_yolu
        self._baglanti_kur()

    # ── Bağlantı ─────────────────────────────────────────────────────────────

    def _baglanti_kur(self):
        try:
            self.conn = sqlite3.connect(self.db_yolu, check_same_thread=False)
            self.conn.row_factory = sqlite3.Row
            self.conn.execute("PRAGMA foreign_keys = ON")
            self._tablolari_olustur()
        except sqlite3.Error as e:
            raise RuntimeError(f"Veritabanı bağlantısı kurulamadı: {e}")

    def _tablolari_olustur(self):
        try:
            schema_yolu = config.SCHEMA_PATH
            if os.path.exists(schema_yolu):
                with open(schema_yolu, "r", encoding="utf-8") as f:
                    self.conn.executescript(f.read())
            else:
                self._inline_schema()
            self.conn.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Tablolar oluşturulamadı: {e}")

    def _inline_schema(self):
        """schema.sql bulunamazsa inline olarak tabloları oluşturur."""
        self.conn.executescript("""
            PRAGMA foreign_keys = ON;
            CREATE TABLE IF NOT EXISTS KULLANICILAR (
                kullanici_id  INTEGER PRIMARY KEY AUTOINCREMENT,
                kullanici_adi TEXT NOT NULL UNIQUE,
                sifre_hash    TEXT NOT NULL,
                email         TEXT DEFAULT '',
                kayit_tarihi  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS SARKILAR (
                sarki_id        INTEGER PRIMARY KEY AUTOINCREMENT,
                baslik          TEXT NOT NULL,
                sanatci         TEXT NOT NULL DEFAULT 'Bilinmiyor',
                album           TEXT DEFAULT '',
                sure_saniye     INTEGER DEFAULT 0,
                dosya_yolu      TEXT NOT NULL,
                dinlenme_sayisi INTEGER DEFAULT 0,
                eklenme_tarihi  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS FAVORILER (
                favori_id      INTEGER PRIMARY KEY AUTOINCREMENT,
                kullanici_id   INTEGER NOT NULL REFERENCES KULLANICILAR(kullanici_id) ON DELETE CASCADE,
                sarki_id       INTEGER NOT NULL REFERENCES SARKILAR(sarki_id) ON DELETE CASCADE,
                eklenme_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(kullanici_id, sarki_id)
            );
            CREATE TABLE IF NOT EXISTS OYNATMA_LISTELERI (
                liste_id         INTEGER PRIMARY KEY AUTOINCREMENT,
                kullanici_id     INTEGER NOT NULL REFERENCES KULLANICILAR(kullanici_id) ON DELETE CASCADE,
                liste_adi        TEXT NOT NULL,
                olusturma_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS LISTE_SARKILARI (
                liste_sarki_id INTEGER PRIMARY KEY AUTOINCREMENT,
                liste_id       INTEGER NOT NULL REFERENCES OYNATMA_LISTELERI(liste_id) ON DELETE CASCADE,
                sarki_id       INTEGER NOT NULL REFERENCES SARKILAR(sarki_id) ON DELETE CASCADE,
                sira_no        INTEGER DEFAULT 1,
                eklenme_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS CALMA_GECMISI (
                gecmis_id       INTEGER PRIMARY KEY AUTOINCREMENT,
                kullanici_id    INTEGER REFERENCES KULLANICILAR(kullanici_id) ON DELETE SET NULL,
                sarki_id        INTEGER REFERENCES SARKILAR(sarki_id) ON DELETE SET NULL,
                calinma_zamani  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                dinlenme_suresi INTEGER DEFAULT 0
            );
        """)

    def kapat(self):
        try:
            self.conn.close()
        except Exception:
            pass

    # ── Kullanıcı İşlemleri ───────────────────────────────────────────────────

    def kullanici_kaydet(self, kullanici_obj, email: str = ""):
        try:
            self.conn.execute(
                "INSERT INTO KULLANICILAR (kullanici_adi, sifre_hash, email) VALUES (?,?,?)",
                (kullanici_obj.kullanici_adi, kullanici_obj.sifre_hash, email)
            )
            self.conn.commit()
            # id'yi geri ata
            row = self.conn.execute(
                "SELECT kullanici_id FROM KULLANICILAR WHERE kullanici_adi=?",
                (kullanici_obj.kullanici_adi,)
            ).fetchone()
            if row:
                kullanici_obj.kullanici_id = row["kullanici_id"]
        except sqlite3.IntegrityError:
            raise ValueError(f"'{kullanici_obj.kullanici_adi}' kullanıcı adı zaten alınmış!")
        except sqlite3.Error as e:
            raise RuntimeError(f"Kullanıcı kaydedilemedi: {e}")

    def kullanici_bul(self, kullanici_adi: str):
        try:
            from models.kullanici import Kullanici
            row = self.conn.execute(
                "SELECT * FROM KULLANICILAR WHERE kullanici_adi=?",
                (kullanici_adi,)
            ).fetchone()
            if row is None:
                return None
            k = Kullanici.__new__(Kullanici)
            k.kullanici_id    = row["kullanici_id"]
            k.kullanici_adi   = row["kullanici_adi"]
            k.sifre_hash      = row["sifre_hash"]
            k.favori_sarki_idleri = self._favorileri_getir(row["kullanici_id"])
            return k
        except sqlite3.Error as e:
            raise RuntimeError(f"Kullanıcı bulunamadı: {e}")

    def _favorileri_getir(self, kullanici_id: int) -> list:
        try:
            rows = self.conn.execute(
                "SELECT sarki_id FROM FAVORILER WHERE kullanici_id=?",
                (kullanici_id,)
            ).fetchall()
            return [r["sarki_id"] for r in rows]
        except sqlite3.Error:
            return []

    # ── Şarkı İşlemleri ───────────────────────────────────────────────────────

    def sarki_ekle(self, sarki_obj) -> int:
        try:
            cur = self.conn.execute(
                """INSERT INTO SARKILAR
                   (baslik, sanatci, album, sure_saniye, dosya_yolu)
                   VALUES (?,?,?,?,?)""",
                (sarki_obj.baslik, sarki_obj.sanatci,
                 getattr(sarki_obj, "album", ""),
                 getattr(sarki_obj, "sure_saniye", 0),
                 sarki_obj.dosya_yolu)
            )
            self.conn.commit()
            sarki_obj.sarki_id = cur.lastrowid
            return cur.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Bu şarkı zaten veritabanında mevcut.")
        except sqlite3.Error as e:
            raise RuntimeError(f"Şarkı eklenemedi: {e}")

    def sarki_ekle_dict(self, baslik: str, sanatci: str, album: str,
                        sure_saniye: int, dosya_yolu: str) -> int:
        try:
            cur = self.conn.execute(
                """INSERT OR IGNORE INTO SARKILAR
                   (baslik, sanatci, album, sure_saniye, dosya_yolu)
                   VALUES (?,?,?,?,?)""",
                (baslik, sanatci, album, sure_saniye, dosya_yolu)
            )
            self.conn.commit()
            return cur.lastrowid
        except sqlite3.Error as e:
            raise RuntimeError(f"Şarkı eklenemedi: {e}")

    def tum_sarkilari_getir(self) -> list:
        try:
            from models.sarki import Sarki
            rows = self.conn.execute(
                "SELECT * FROM SARKILAR ORDER BY eklenme_tarihi DESC"
            ).fetchall()
            return [Sarki(
                sarki_id    = r["sarki_id"],
                baslik      = r["baslik"],
                sanatci     = r["sanatci"],
                album       = r["album"],
                sure_saniye = r["sure_saniye"],
                dosya_yolu  = r["dosya_yolu"],
                dinlenme_sayisi = r["dinlenme_sayisi"],
            ) for r in rows]
        except sqlite3.Error as e:
            raise RuntimeError(f"Şarkılar getirilemedi: {e}")

    def sarki_sorgula(self, anahtar_kelime: str) -> list:
        try:
            from models.sarki import Sarki
            like = f"%{anahtar_kelime}%"
            rows = self.conn.execute(
                """SELECT * FROM SARKILAR
                   WHERE baslik LIKE ? OR sanatci LIKE ? OR album LIKE ?
                   ORDER BY baslik""",
                (like, like, like)
            ).fetchall()
            return [Sarki(
                sarki_id    = r["sarki_id"],
                baslik      = r["baslik"],
                sanatci     = r["sanatci"],
                album       = r["album"],
                sure_saniye = r["sure_saniye"],
                dosya_yolu  = r["dosya_yolu"],
            ) for r in rows]
        except sqlite3.Error as e:
            raise RuntimeError(f"Arama başarısız: {e}")

    def sarki_id_bul(self, sarki_id: int):
        try:
            from models.sarki import Sarki
            row = self.conn.execute(
                "SELECT * FROM SARKILAR WHERE sarki_id=?", (sarki_id,)
            ).fetchone()
            if row is None:
                return None
            return Sarki(
                sarki_id    = row["sarki_id"],
                baslik      = row["baslik"],
                sanatci     = row["sanatci"],
                album       = row["album"],
                sure_saniye = row["sure_saniye"],
                dosya_yolu  = row["dosya_yolu"],
            )
        except sqlite3.Error as e:
            raise RuntimeError(f"Şarkı bulunamadı: {e}")

    def dinlenme_artir(self, sarki_id: int):
        try:
            self.conn.execute(
                "UPDATE SARKILAR SET dinlenme_sayisi = dinlenme_sayisi + 1 WHERE sarki_id=?",
                (sarki_id,)
            )
            self.conn.commit()
        except sqlite3.Error:
            pass

    # ── Favori İşlemleri ──────────────────────────────────────────────────────

    def favori_ekle(self, kullanici_id: int, sarki_id: int):
        try:
            self.conn.execute(
                "INSERT OR IGNORE INTO FAVORILER (kullanici_id, sarki_id) VALUES (?,?)",
                (kullanici_id, sarki_id)
            )
            self.conn.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Favori eklenemedi: {e}")

    def favori_cikar(self, kullanici_id: int, sarki_id: int):
        try:
            self.conn.execute(
                "DELETE FROM FAVORILER WHERE kullanici_id=? AND sarki_id=?",
                (kullanici_id, sarki_id)
            )
            self.conn.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Favori silinemedi: {e}")

    def favorileri_getir(self, kullanici_id: int) -> list:
        try:
            from models.sarki import Sarki
            rows = self.conn.execute(
                """SELECT s.* FROM SARKILAR s
                   JOIN FAVORILER f ON s.sarki_id = f.sarki_id
                   WHERE f.kullanici_id=?
                   ORDER BY f.eklenme_tarihi DESC""",
                (kullanici_id,)
            ).fetchall()
            return [Sarki(
                sarki_id    = r["sarki_id"],
                baslik      = r["baslik"],
                sanatci     = r["sanatci"],
                album       = r["album"],
                sure_saniye = r["sure_saniye"],
                dosya_yolu  = r["dosya_yolu"],
            ) for r in rows]
        except sqlite3.Error as e:
            raise RuntimeError(f"Favoriler getirilemedi: {e}")

    # ── Oynatma Listesi İşlemleri ─────────────────────────────────────────────

    def liste_olustur(self, kullanici_id: int, liste_adi: str) -> int:
        try:
            cur = self.conn.execute(
                "INSERT INTO OYNATMA_LISTELERI (kullanici_id, liste_adi) VALUES (?,?)",
                (kullanici_id, liste_adi)
            )
            self.conn.commit()
            return cur.lastrowid
        except sqlite3.Error as e:
            raise RuntimeError(f"Liste oluşturulamadı: {e}")

    def listeye_sarki_ekle(self, liste_id: int, sarki_id: int, sira_no: int = 1):
        try:
            self.conn.execute(
                "INSERT INTO LISTE_SARKILARI (liste_id, sarki_id, sira_no) VALUES (?,?,?)",
                (liste_id, sarki_id, sira_no)
            )
            self.conn.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Şarkı listeye eklenemedi: {e}")

    def listeleri_getir(self, kullanici_id: int) -> list:
        try:
            rows = self.conn.execute(
                "SELECT * FROM OYNATMA_LISTELERI WHERE kullanici_id=? ORDER BY olusturma_tarihi DESC",
                (kullanici_id,)
            ).fetchall()
            return [dict(r) for r in rows]
        except sqlite3.Error as e:
            raise RuntimeError(f"Listeler getirilemedi: {e}")

    def liste_sarkilari_getir(self, liste_id: int) -> list:
        try:
            from models.sarki import Sarki
            rows = self.conn.execute(
                """SELECT s.* FROM SARKILAR s
                   JOIN LISTE_SARKILARI ls ON s.sarki_id = ls.sarki_id
                   WHERE ls.liste_id=?
                   ORDER BY ls.sira_no""",
                (liste_id,)
            ).fetchall()
            return [Sarki(
                sarki_id    = r["sarki_id"],
                baslik      = r["baslik"],
                sanatci     = r["sanatci"],
                album       = r["album"],
                sure_saniye = r["sure_saniye"],
                dosya_yolu  = r["dosya_yolu"],
            ) for r in rows]
        except sqlite3.Error as e:
            raise RuntimeError(f"Liste şarkıları getirilemedi: {e}")

    # ── Çalma Geçmişi ─────────────────────────────────────────────────────────

    def calma_kaydet(self, kullanici_id, sarki_id: int, sure: int = 0):
        try:
            self.conn.execute(
                """INSERT INTO CALMA_GECMISI
                   (kullanici_id, sarki_id, dinlenme_suresi)
                   VALUES (?,?,?)""",
                (kullanici_id, sarki_id, sure)
            )
            self.conn.commit()
            self.dinlenme_artir(sarki_id)
        except sqlite3.Error as e:
            raise RuntimeError(f"Çalma kaydedilemedi: {e}")

    def gecmis_getir(self, kullanici_id, limit: int = 20) -> list:
        try:
            if kullanici_id is None:
                return []
            rows = self.conn.execute(
                """SELECT s.baslik, s.sanatci,
                          strftime('%d.%m %H:%M', g.calinma_zamani) as zaman
                   FROM CALMA_GECMISI g
                   JOIN SARKILAR s ON g.sarki_id = s.sarki_id
                   WHERE g.kullanici_id=?
                   ORDER BY g.calinma_zamani DESC
                   LIMIT ?""",
                (kullanici_id, limit)
            ).fetchall()
            return [dict(r) for r in rows]
        except sqlite3.Error as e:
            raise RuntimeError(f"Geçmiş getirilemedi: {e}")