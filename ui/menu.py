"""
WONDERLAND Music Player - Giriş & Kayıt Ekranı
Pembe Pixel Art teması (ekran.py ile aynı palet)
"""

import tkinter as tk
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ── Renk Paleti — ekran.py ile BİREBİR AYNI ──────────────────────────────────
C = {
    "bg":       "#180d1f",
    "bg2":      "#120818",
    "bg3":      "#1e0d26",
    "bg4":      "#2a0a2e",
    "bg5":      "#1e0522",
    "border":   "#4d0a30",
    "border2":  "#7a2a5e",
    "border3":  "#9d1f6e",
    "pink":     "#ff6ec7",
    "pink2":    "#ff4da0",
    "pink3":    "#e879b8",
    "pink_lt":  "#ffb3e6",
    "pink_xlt": "#ffe0f5",
    "purple":   "#c42878",
    "text":     "#f0c0e0",
    "text2":    "#7a2a5e",
    "text3":    "#4d1a40",
    "white":    "#ffffff",
    "red":      "#cc2244",
}

FONT_P  = ("Courier", 7,  "bold")
FONT_PM = ("Courier", 9,  "bold")
FONT_PL = ("Courier", 12, "bold")
FONT_PX = ("Courier", 16, "bold")
FONT_S  = ("Courier", 8)


class GirisEkrani(tk.Tk):
    """
    Giriş / kayıt ekranı.
    Başarılı girişte self.result = ('giris' | 'kayit', kullanici_obj)
    """

    def __init__(self, veritabani):
        super().__init__()
        self.db     = veritabani
        self.result = None

        self._pencere_ayarla()
        self._widget_olustur()
        self._animasyon_baslat()

    def _pencere_ayarla(self):
        self.title("✿ WONDERLAND — Enter the Rabbit Hole ✿")
        self.geometry("520x580")
        self.resizable(False, False)
        self.configure(bg=C["bg"])
        try:
            self.config(cursor="tcross")
        except Exception:
            pass

    def _widget_olustur(self):
        deco = tk.Frame(self, bg=C["bg"])
        deco.place(relx=0, rely=0, relwidth=1, relheight=1)

        for pos, sym in [
            ((10, 10),   "♠"), ((480, 10),  "♥"),
            ((10, 540),  "♦"), ((480, 540), "♣"),
            ((240, 10),  "✿"),
        ]:
            tk.Label(deco, text=sym, bg=C["bg"], fg=C["border"],
                     font=("Courier", 11, "bold")).place(x=pos[0], y=pos[1])

        card = tk.Frame(self, bg=C["bg4"],
                        highlightthickness=2,
                        highlightbackground=C["pink3"])
        card.place(relx=0.5, rely=0.5, anchor="center",
                   width=400, height=500)

        for pos in [(4,4), (370,4), (4,470), (370,470)]:
            tk.Label(card, text="♦", bg=C["bg4"], fg=C["border"],
                     font=FONT_P).place(x=pos[0], y=pos[1])

        self.rabbit_lbl = tk.Label(card, text="🐇",
                                   bg=C["bg4"], font=("", 40))
        self.rabbit_lbl.place(relx=0.5, y=26, anchor="n")

        tk.Label(card, text="WONDERLAND",
                 bg=C["bg4"], fg=C["pink"],
                 font=FONT_PX).place(relx=0.5, y=86, anchor="n")
        tk.Label(card, text="MUSIC PLAYER",
                 bg=C["bg4"], fg=C["pink3"],
                 font=FONT_P).place(relx=0.5, y=114, anchor="n")

        tk.Label(card, text="✿ ✿ ✿ ✿ ✿ ✿ ✿ ✿ ✿ ✿",
                 bg=C["bg4"], fg=C["border"],
                 font=FONT_P).place(relx=0.5, y=134, anchor="n")

        tab_frame = tk.Frame(card, bg=C["bg4"])
        tab_frame.place(relx=0.5, y=158, anchor="n", width=320)

        self.tab_giris = tk.Label(tab_frame, text="[ GİRİŞ ]",
                                  bg=C["border3"], fg=C["white"],
                                  font=FONT_PM,
                                  cursor="hand2", width=12, pady=6)
        self.tab_giris.pack(side=tk.LEFT, expand=True)
        self.tab_giris.bind("<Button-1>", lambda e: self._tab_sec("giris"))

        self.tab_kayit = tk.Label(tab_frame, text="[ KAYIT ]",
                                  bg=C["bg5"], fg=C["text2"],
                                  font=FONT_PM,
                                  cursor="hand2", width=12, pady=6)
        self.tab_kayit.pack(side=tk.LEFT, expand=True)
        self.tab_kayit.bind("<Button-1>", lambda e: self._tab_sec("kayit"))

        self.form_frame = tk.Frame(card, bg=C["bg4"])
        self.form_frame.place(relx=0.5, y=206, anchor="n", width=320)

        self.aktif_tab = "giris"
        self._form_olustur()

        tk.Label(card,
                 text="♠  CURIOUSER & CURIOUSER  ♥",
                 bg=C["bg4"], fg=C["border"],
                 font=FONT_P).place(relx=0.5, y=478, anchor="s")

    def _form_olustur(self):
        for w in self.form_frame.winfo_children():
            w.destroy()

        is_kayit = (self.aktif_tab == "kayit")

        fields = [("KULLANICI ADI", False)]
        if is_kayit:
            fields.append(("E-POSTA", False))
        fields.append(("ŞİFRE", True))
        if is_kayit:
            fields.append(("ŞİFRE (TEKRAR)", True))

        self.entries = {}
        for label, gizli in fields:
            lbl = tk.Label(self.form_frame, text=label,
                           bg=C["bg4"], fg=C["pink3"],
                           font=FONT_P, anchor="w")
            lbl.pack(fill=tk.X, pady=(8, 2))

            border = tk.Frame(self.form_frame, bg=C["border2"], padx=1, pady=1)
            border.pack(fill=tk.X)

            show_char = "●" if gizli else ""
            ent = tk.Entry(border,
                           bg=C["bg5"], fg=C["pink_lt"],
                           insertbackground=C["pink"],
                           font=FONT_S, relief=tk.FLAT,
                           bd=6, show=show_char)
            ent.pack(fill=tk.X)
            ent.bind("<FocusIn>",
                     lambda e, b=border: b.config(bg=C["pink"]))
            ent.bind("<FocusOut>",
                     lambda e, b=border: b.config(bg=C["border2"]))
            ent.bind("<Return>", lambda e: self._on_submit())
            self.entries[label] = ent

        btn_text = "ENTER THE WONDERLAND  ▶" if not is_kayit else "CREATE ACCOUNT  ▶"
        self.submit_btn = tk.Label(
            self.form_frame, text=btn_text,
            bg=C["border3"], fg=C["white"],
            font=FONT_P, cursor="hand2",
            pady=10
        )
        self.submit_btn.pack(fill=tk.X, pady=(14, 0))
        self.submit_btn.bind("<Button-1>", lambda e: self._on_submit())
        self.submit_btn.bind("<Enter>", lambda e: self.submit_btn.config(bg=C["pink2"]))
        self.submit_btn.bind("<Leave>", lambda e: self.submit_btn.config(bg=C["border3"]))

        self.error_lbl = tk.Label(
            self.form_frame, text="",
            bg=C["bg4"], fg=C["red"],
            font=FONT_P, wraplength=300
        )
        self.error_lbl.pack(pady=(6, 0))

    def _tab_sec(self, tab):
        self.aktif_tab = tab
        if tab == "giris":
            self.tab_giris.config(bg=C["border3"], fg=C["white"])
            self.tab_kayit.config(bg=C["bg5"],  fg=C["text2"])
        else:
            self.tab_kayit.config(bg=C["border3"], fg=C["white"])
            self.tab_giris.config(bg=C["bg5"],  fg=C["text2"])
        self._form_olustur()

    def _on_submit(self):
        self.error_lbl.config(text="")

        kullanici_adi = self.entries.get("KULLANICI ADI")
        sifre_ent     = self.entries.get("ŞİFRE")

        if not kullanici_adi or not sifre_ent:
            return

        adi   = kullanici_adi.get().strip()
        sifre = sifre_ent.get().strip()

        if not adi or not sifre:
            self._hata("♦  Tüm alanları doldurun!")
            return

        if self.aktif_tab == "giris":
            self._giris_yap(adi, sifre)
        else:
            self._kayit_ol(adi, sifre)

    def _giris_yap(self, adi, sifre):
        try:
            kullanici = self.db.kullanici_bul(adi)
            if kullanici is None:
                self._hata("♥  Kullanıcı bulunamadı!")
                return
            if not kullanici.giris_yap(adi, sifre):
                self._hata("♠  Yanlış şifre!")
                return
            self.result = ("giris", kullanici)
            self.destroy()
        except Exception as e:
            self._hata(f"♦  Hata: {e}")

    def _kayit_ol(self, adi, sifre):
        email_ent  = self.entries.get("E-POSTA")
        email      = email_ent.get().strip() if email_ent else ""
        sifre2_ent = self.entries.get("ŞİFRE (TEKRAR)")
        sifre2     = sifre2_ent.get().strip() if sifre2_ent else ""

        if sifre != sifre2:
            self._hata("♣  Şifreler eşleşmiyor!")
            return
        if len(sifre) < 4:
            self._hata("♦  Şifre en az 4 karakter olmalı!")
            return

        try:
            from models.kullanici import Kullanici
            yeni = Kullanici.kayit_ol(adi, sifre)
            self.db.kullanici_kaydet(yeni, email=email)
            self.result = ("kayit", yeni)
            self.destroy()
        except ValueError as e:
            self._hata(f"♥  {e}")
        except Exception as e:
            self._hata(f"♦  Hata: {e}")

    def _hata(self, mesaj: str):
        self.error_lbl.config(text=mesaj)
        self._sarsma(0)

    def _sarsma(self, n):
        if n >= 6:
            return
        offset = 4 if n % 2 == 0 else -4
        self.submit_btn.config(padx=offset)
        self.after(50, lambda: self._sarsma(n + 1))

    def _animasyon_baslat(self):
        self._hop = 0
        self._hop_dongu()

    def _hop_dongu(self):
        try:
            self._hop = (self._hop + 1) % 12
            if self._hop < 6:
                self.rabbit_lbl.config(text="🐇")
            else:
                self.rabbit_lbl.config(text=" 🐇")
            self.after(180, self._hop_dongu)
        except tk.TclError:
            pass


def giris_ekrani_ac(veritabani):
    ekran = GirisEkrani(veritabani)
    ekran.mainloop()
    if ekran.result:
        return ekran.result
    return (None, None)