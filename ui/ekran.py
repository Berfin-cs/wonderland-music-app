"""
WONDERLAND Music Player - Ana Ekran
Pembe Pixel Art teması — Alice in Wonderland
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import shutil
import sys, os, time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

# ── Renk Paleti (Pembe Pixel) ─────────────────────────────────────────────────
C = {
    "bg":         "#180d1f",
    "bg2":        "#120818",
    "bg3":        "#1e0d26",
    "bg4":        "#2a0a2e",
    "bg5":        "#1e0522",
    "border":     "#4d0a30",
    "border2":    "#7a2a5e",
    "border3":    "#9d1f6e",
    "pink":       "#ff6ec7",
    "pink2":      "#ff4da0",
    "pink3":      "#e879b8",
    "pink_lt":    "#ffb3e6",
    "pink_xlt":   "#ffe0f5",
    "purple":     "#c42878",
    "text":       "#f0c0e0",
    "text2":      "#7a2a5e",
    "text3":      "#4d1a40",
    "white":      "#ffffff",
    "red":        "#cc2244",
}

FONT_P  = ("Courier", 6,  "bold")
FONT_PM = ("Courier", 8,  "bold")
FONT_PL = ("Courier", 10, "bold")
FONT_PX = ("Courier", 13, "bold")
FONT_S  = ("Courier", 7)

# Pixel sanat renkleri — her şarkı için farklı
ART_PALETTES = [
    ["#4d0a30","#ff6ec7","#ff6ec7","#ff6ec7","#4d0a30",
     "#ff6ec7","#ffb3e6","#ff4da0","#ffb3e6","#ff6ec7",
     "#ff6ec7","#ff4da0","#ffe0f5","#ff4da0","#ff6ec7",
     "#ff6ec7","#ffb3e6","#ff4da0","#ffb3e6","#ff6ec7",
     "#4d0a30","#ff6ec7","#ff6ec7","#ff6ec7","#4d0a30"],
    ["#1a0533","#9d1f6e","#9d1f6e","#1a0533","#1a0533",
     "#9d1f6e","#e879b8","#7a2a5e","#e879b8","#9d1f6e",
     "#c42878","#e879b8","#fbb6e8","#e879b8","#c42878",
     "#9d1f6e","#e879b8","#7a2a5e","#e879b8","#9d1f6e",
     "#1a0533","#9d1f6e","#c42878","#9d1f6e","#1a0533"],
    ["#3d0000","#cc2244","#cc2244","#cc2244","#3d0000",
     "#cc2244","#ff4466","#882233","#ff4466","#cc2244",
     "#ff4466","#ffaabb","#ff6688","#ffaabb","#ff4466",
     "#cc2244","#ff4466","#882233","#ff4466","#cc2244",
     "#3d0000","#cc2244","#cc2244","#cc2244","#3d0000"],
    ["#1a0a00","#884400","#884400","#cc6600","#1a0a00",
     "#cc6600","#ffaa00","#884400","#ffcc44","#cc6600",
     "#ff8800","#ffcc44","#ffe088","#ffcc44","#ff8800",
     "#cc6600","#ffaa00","#884400","#ffcc44","#cc6600",
     "#1a0a00","#884400","#cc6600","#884400","#1a0a00"],
    ["#001a0a","#004d22","#004d22","#006633","#001a0a",
     "#008844","#00bb66","#004d22","#00dd88","#008844",
     "#00bb66","#88ffcc","#aaffdd","#88ffcc","#00bb66",
     "#008844","#00aa55","#004d22","#00dd88","#008844",
     "#001a0a","#004d22","#006633","#004d22","#001a0a"],
]


class WonderlandApp(tk.Tk):

    def __init__(self, veritabani, kullanici, muzik_calar):
        super().__init__()
        self.db         = veritabani
        self.kullanici  = kullanici
        self.calar      = muzik_calar
        self.secili     = None
        self.sarki_listesi = []
        self.aktif_nav  = "all"
        self._prog_pct  = 0
        self._hop_state = 0

        self._pencere_ayarla()
        self._olustur()
        self._yukle()
        self._ani()

    # ── Pencere ───────────────────────────────────────────────────────────────
    def _pencere_ayarla(self):
        self.title("✿ WONDERLAND MUSIC PLAYER v1.0 ✿")
        self.geometry("980x640")
        self.minsize(860, 580)
        self.configure(bg=C["bg"])
        try: self.config(cursor="tcross")
        except: pass

    # ── Layout ───────────────────────────────────────────────────────────────
    def _olustur(self):
        self._titlebar()
        main = tk.Frame(self, bg=C["bg"])
        main.pack(fill=tk.BOTH, expand=True)
        self._sidebar(main)
        tk.Frame(main, bg=C["border"], width=2).pack(side=tk.LEFT, fill=tk.Y)
        self._content(main)
        self._playerbar()

    # ── Title bar ─────────────────────────────────────────────────────────────
    def _titlebar(self):
        bar = tk.Frame(self, bg="#2a0a2e", height=28)
        bar.pack(fill=tk.X)
        bar.pack_propagate(False)
        # Dots
        df = tk.Frame(bar, bg="#2a0a2e")
        df.pack(side=tk.LEFT, padx=8)
        for bg, hover in [("#e879b8","#ff4da0"),("#4d0a30","#9d1f6e"),("#4d0a30","#9d1f6e")]:
            d = tk.Label(df, bg=bg, width=1, cursor="hand2")
            d.pack(side=tk.LEFT, padx=2, ipady=4)
            d.bind("<Enter>", lambda e,w=d,h=hover: w.config(bg=h))
            d.bind("<Leave>", lambda e,w=d,ob=bg: w.config(bg=ob))
        tk.Label(df).pack(side=tk.LEFT, padx=2)
        # Title
        tk.Label(bar, text="✿  WONDERLAND MUSIC PLAYER  ✿",
                 bg="#2a0a2e", fg=C["pink3"], font=FONT_P).pack(expand=True)
        tk.Label(bar, text="♠ ♥ ♦ ♣", bg="#2a0a2e",
                 fg=C["text3"], font=FONT_P).pack(side=tk.RIGHT, padx=10)

    # ── Sidebar ───────────────────────────────────────────────────────────────
    def _sidebar(self, parent):
        sb = tk.Frame(parent, bg=C["bg2"], width=175)
        sb.pack(side=tk.LEFT, fill=tk.Y)
        sb.pack_propagate(False)

        # Logo
        logo = tk.Frame(sb, bg=C["bg2"])
        logo.pack(fill=tk.X, pady=(10,6), padx=8)
        self._rb_lbl = tk.Label(logo, text="🐇", bg=C["bg2"], font=("",28))
        self._rb_lbl.pack()
        tk.Label(logo, text="WONDER", bg=C["bg2"], fg=C["pink"],
                 font=FONT_P).pack()
        tk.Label(logo, text="LAND", bg=C["bg2"], fg=C["pink3"],
                 font=FONT_P).pack()
        # Pixel çiçek canvas
        c = tk.Canvas(logo, width=56, height=24, bg=C["bg2"],
                      highlightthickness=0)
        c.pack(pady=(4,0))
        flower = ["#4d0a30","#ff6ec7","#ff6ec7","#ff6ec7","#4d0a30","#4d0a30","#4d0a30",
                  "#ff6ec7","#ffb3e6","#ff4da0","#ffb3e6","#ff6ec7","#4d0a30","#4d0a30",
                  "#ff6ec7","#ffe0f5","#ff6ec7","#ffe0f5","#ff6ec7","#4d0a30","#ff6ec7",
                  "#ff6ec7","#ffb3e6","#ff4da0","#ffb3e6","#ff6ec7","#4d0a30","#4d0a30",
                  "#4d0a30","#ff6ec7","#ff6ec7","#ff6ec7","#4d0a30","#4d0a30","#4d0a30"]
        for i,col in enumerate(flower):
            x,y=(i%7)*8,(i//7)*8
            c.create_rectangle(x,y,x+7,y+7,fill=col,outline="")

        tk.Frame(sb, bg=C["border"], height=1).pack(fill=tk.X, padx=8, pady=6)

        # Nav
        nav_items = [
            ("♪","ALL SONGS","all"),("◈","SEARCH","search"),
            ("♥","FAVOURITES","favs"),("≡","PLAYLISTS","lists"),
            ("◷","HISTORY","hist"),
        ]
        self._nav_frames = {}
        for icon, label, key in nav_items:
            self._nav_item(sb, icon, label, key)

        tk.Frame(sb, bg=C["border"], height=1).pack(fill=tk.X, padx=8, pady=4)

        for icon, label, key in [("＋","ADD MUSIC","add"),("⚙","SETTINGS","set")]:
            self._nav_item(sb, icon, label, key)

        # User card
        tk.Frame(sb, bg=C["border"], height=1).pack(fill=tk.X, padx=8, pady=4,
                                                      side=tk.BOTTOM)
        uc = tk.Frame(sb, bg=C["bg4"])
        uc.pack(side=tk.BOTTOM, fill=tk.X, padx=8, pady=(0,8))

        urow = tk.Frame(uc, bg=C["bg4"])
        urow.pack(fill=tk.X, padx=6, pady=(6,2))
        av = tk.Label(urow, bg=C["border3"], fg=C["pink_lt"],
                      font=FONT_P, width=3, pady=4)
        av.config(text=(self.kullanici.kullanici_adi[:2].upper()
                        if self.kullanici else "?"))
        av.pack(side=tk.LEFT)
        info = tk.Frame(urow, bg=C["bg4"])
        info.pack(side=tk.LEFT, padx=6)
        tk.Label(info, text=(self.kullanici.kullanici_adi.upper()[:10]
                              if self.kullanici else "GUEST"),
                 bg=C["bg4"], fg=C["pink3"], font=FONT_P).pack(anchor="w")
        nfav = len(self.kullanici.favori_sarki_idleri) if self.kullanici else 0
        tk.Label(info, text=f"♥ {nfav} favs",
                 bg=C["bg4"], fg=C["text2"], font=FONT_S).pack(anchor="w")

        badges = tk.Frame(uc, bg=C["bg4"])
        badges.pack(fill=tk.X, padx=6, pady=(0,4))
        for txt in ["PRO", "◉ online"]:
            tk.Label(badges, text=txt, bg=C["border"], fg=C["pink"],
                     font=FONT_S, padx=4, pady=1).pack(side=tk.LEFT, padx=2)

        lo = tk.Label(uc, text="⟳ logout", bg=C["bg4"], fg=C["text3"],
                      font=FONT_S, cursor="hand2")
        lo.pack(pady=(0,5))
        lo.bind("<Button-1>", lambda e: self.on_logout())
        lo.bind("<Enter>",    lambda e: lo.config(fg=C["pink"]))
        lo.bind("<Leave>",    lambda e: lo.config(fg=C["text3"]))

    def _nav_item(self, parent, icon, label, key):
        row = tk.Frame(parent, bg=C["bg2"], cursor="hand2")
        row.pack(fill=tk.X)
        ind = tk.Frame(row, bg=C["bg2"], width=3)
        ind.pack(side=tk.LEFT, fill=tk.Y)
        inner = tk.Frame(row, bg=C["bg2"])
        inner.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        ico_l = tk.Label(inner, text=icon, bg=C["bg2"], fg=C["text2"],
                         font=FONT_P, width=2)
        ico_l.pack(side=tk.LEFT, padx=(8,4), pady=8)
        txt_l = tk.Label(inner, text=label, bg=C["bg2"], fg=C["text2"],
                         font=FONT_P, anchor="w")
        txt_l.pack(side=tk.LEFT, pady=8)
        self._nav_frames[key] = (row, ind, ico_l, txt_l)

        def click(e, k=key): self._nav_sec(k)
        def enter(e, k=key, r=row, ind_=ind, il=ico_l, tl=txt_l):
            if k != self.aktif_nav:
                for w in (r,inner,il,tl): w.config(bg=C["bg4"])
                ind_.config(bg=C["border"])
                il.config(fg=C["pink_lt"]); tl.config(fg=C["pink_lt"])
        def leave(e, k=key, r=row, ind_=ind, il=ico_l, tl=txt_l):
            if k != self.aktif_nav:
                for w in (r,inner,il,tl): w.config(bg=C["bg2"])
                ind_.config(bg=C["bg2"])
                il.config(fg=C["text2"]); tl.config(fg=C["text2"])
        for w in (row, inner, ico_l, txt_l):
            w.bind("<Button-1>", click)
            w.bind("<Enter>", enter)
            w.bind("<Leave>", leave)

    def _nav_sec(self, key):
        if self.aktif_nav in self._nav_frames:
            r,ind,il,tl = self._nav_frames[self.aktif_nav]
            for w in (r,il,tl): w.config(bg=C["bg2"])
            ind.config(bg=C["bg2"])
            il.config(fg=C["text2"]); tl.config(fg=C["text2"])
        self.aktif_nav = key
        r,ind,il,tl = self._nav_frames[key]
        r.config(bg=C["bg4"]); il.config(bg=C["bg4"]); tl.config(bg=C["bg4"])
        ind.config(bg=C["pink"])
        il.config(fg=C["pink"]); tl.config(fg=C["pink"])

        titles = {"all":"✿  ALL SONGS","search":"◈  SEARCH",
                  "favs":"♥  FAVOURITES","lists":"≡  PLAYLISTS",
                  "hist":"◷  HISTORY","add":"＋  ADD MUSIC","set":"⚙  SETTINGS"}
        self._sec_title.config(text=titles.get(key,"✿  ALL SONGS"))

        if key == "favs":
            favs = [s for s in self.sarki_listesi
                    if s["sarki_id"] in
                    (self.kullanici.favori_sarki_idleri if self.kullanici else [])]
            self._render(favs)
        elif key == "hist":
            self._goster_gecmis()
        elif key == "lists":
            self._goster_listeler()
        elif key == "add":
            self._goster_ekle_paneli()
        else:
            self._render(self.sarki_listesi)

    # ── Content ───────────────────────────────────────────────────────────────
    def _content(self, parent):
        ct = tk.Frame(parent, bg=C["bg"])
        ct.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Topbar: arama + hızlı filtreler
        top = tk.Frame(ct, bg=C["bg3"])
        top.pack(fill=tk.X, padx=0)
        tk.Frame(ct, bg=C["border"], height=1).pack(fill=tk.X)

        # Arama kutusu
        sw = tk.Frame(top, bg=C["bg4"], pady=0)
        sw.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=8)
        tk.Label(sw, text="◈", bg=C["bg4"], fg=C["text2"],
                 font=FONT_P).pack(side=tk.LEFT, padx=6)
        self._search_var = tk.StringVar()
        self._search_var.trace_add("write", self._on_arama)
        ent = tk.Entry(sw, textvariable=self._search_var,
                       bg=C["bg4"], fg=C["pink_lt"],
                       insertbackground=C["pink"],
                       font=FONT_P, relief=tk.FLAT, bd=4)
        ent.pack(side=tk.LEFT, fill=tk.X, expand=True)
        ent.insert(0, "search the rabbit hole...")
        ent.bind("<FocusIn>",  lambda e: ent.delete(0,tk.END) if ent.get()=="search the rabbit hole..." else None)
        ent.bind("<FocusOut>", lambda e: (ent.insert(0,"search the rabbit hole...") if not ent.get() else None))

        # Hızlı filtre butonları
        qf = tk.Frame(top, bg=C["bg3"])
        qf.pack(side=tk.LEFT, padx=(0,10), pady=8)
        self._filter_btns = {}
        for txt, key in [("ALL","all"),("♥ FAV","fav"),("NEW","new")]:
            b = tk.Label(qf, text=txt, bg=C["bg4"] if key!="all" else C["border3"],
                         fg=C["pink"] if key=="all" else C["text2"],
                         font=FONT_P, padx=8, pady=4, cursor="hand2")
            b.pack(side=tk.LEFT, padx=2)
            b.bind("<Button-1>", lambda e, k=key, w=b: self._quick_filter(k))
            self._filter_btns[key] = b

        # Section header
        hdr = tk.Frame(ct, bg=C["bg"])
        hdr.pack(fill=tk.X, padx=10, pady=(8,4))
        self._sec_title = tk.Label(hdr, text="✿  ALL SONGS",
                                   bg=C["bg"], fg=C["pink"], font=FONT_P)
        self._sec_title.pack(side=tk.LEFT)
        self._count_lbl = tk.Label(hdr, text="0 TRACKS",
                                   bg=C["bg4"], fg=C["text2"],
                                   font=FONT_P, padx=6, pady=2)
        self._count_lbl.pack(side=tk.RIGHT)

        # Şarkı listesi
        lf = tk.Frame(ct, bg=C["bg"])
        lf.pack(fill=tk.BOTH, expand=True, padx=6)
        self._canvas = tk.Canvas(lf, bg=C["bg"], highlightthickness=0)
        sb2 = tk.Scrollbar(lf, orient=tk.VERTICAL, command=self._canvas.yview,
                           bg=C["border"], troughcolor=C["bg"], width=8)
        self._canvas.configure(yscrollcommand=sb2.set)
        sb2.pack(side=tk.RIGHT, fill=tk.Y)
        self._canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self._inner = tk.Frame(self._canvas, bg=C["bg"])
        self._cwin  = self._canvas.create_window((0,0), window=self._inner, anchor="nw")
        self._inner.bind("<Configure>", lambda e: self._canvas.configure(
            scrollregion=self._canvas.bbox("all")))
        self._canvas.bind("<Configure>", lambda e:
            self._canvas.itemconfig(self._cwin, width=e.width))
        for ev in ("<MouseWheel>","<Button-4>","<Button-5>"):
            self._canvas.bind(ev, self._scroll)

    def _scroll(self, e):
        if e.num==4: self._canvas.yview_scroll(-1,"units")
        elif e.num==5: self._canvas.yview_scroll(1,"units")
        else: self._canvas.yview_scroll(int(-1*(e.delta/120)),"units")

    def _quick_filter(self, key):
        for k,b in self._filter_btns.items():
            b.config(bg=C["bg4"], fg=C["text2"])
        self._filter_btns[key].config(bg=C["border3"], fg=C["pink"])
        if key=="fav":
            self._render([s for s in self.sarki_listesi
                          if s["sarki_id"] in
                          (self.kullanici.favori_sarki_idleri if self.kullanici else [])])
        else:
            self._render(self.sarki_listesi)

    # ── Şarkı Satırı ─────────────────────────────────────────────────────────
    def _render(self, lst):
        for w in self._inner.winfo_children(): w.destroy()
        self._count_lbl.config(text=f"{len(lst)} TRACKS")
        if not lst:
            tk.Label(self._inner, text="✿  NO TRACKS FOUND  ✿",
                     bg=C["bg"], fg=C["border3"], font=FONT_P, pady=30).pack()
            return
        for i, s in enumerate(lst, 1):
            self._row(i, s)

    def _row(self, num, s):
        sid      = s.get("sarki_id", 0)
        baslik   = s.get("baslik", "?").upper()
        sanatci  = s.get("sanatci", "?").upper()
        album    = s.get("album", "?").upper()
        sure     = self._fmt(s.get("sure_saniye", 0))
        is_play  = self.secili and self.secili.get("sarki_id") == sid
        is_fav   = self.kullanici and sid in self.kullanici.favori_sarki_idleri
        rbg      = C["bg4"] if is_play else C["bg"]
        rfg      = C["pink"] if is_play else C["text"]

        row = tk.Frame(self._inner, bg=rbg, cursor="hand2")
        row.pack(fill=tk.X, padx=4, pady=1)

        # Sol gösterge
        ind = tk.Frame(row, bg=C["pink"] if is_play else rbg, width=3)
        ind.pack(side=tk.LEFT, fill=tk.Y)

        # Numara / bars
        num_f = tk.Frame(row, bg=rbg, width=22)
        num_f.pack(side=tk.LEFT, padx=(6,4), pady=7)
        num_f.pack_propagate(False)
        if is_play:
            bars = tk.Frame(num_f, bg=rbg)
            bars.place(relx=.5, rely=.5, anchor="center")
            for delay in [0, 100, 200]:
                b = tk.Label(bars, bg=C["pink"], width=1)
                b.pack(side=tk.LEFT, padx=1)
                self._bar_ani(b, delay)
        else:
            tk.Label(num_f, text=f"{num:02d}", bg=rbg,
                     fg=C["text3"], font=FONT_P).place(relx=.5, rely=.5, anchor="center")

        # Pixel art kapak
        pal = ART_PALETTES[(num-1) % len(ART_PALETTES)]
        art_c = tk.Canvas(row, width=36, height=36, bg=C["border"],
                          highlightthickness=1,
                          highlightbackground=C["pink"] if is_play else C["border2"])
        art_c.pack(side=tk.LEFT, padx=(0,8), pady=5)
        for idx, col in enumerate(pal):
            x, y = (idx%5)*7, (idx//5)*7
            art_c.create_rectangle(x, y, x+7, y+7, fill=col, outline="")

        # Şarkı bilgisi
        info = tk.Frame(row, bg=rbg)
        info.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=5)
        tk.Label(info, text=baslik, bg=rbg, fg=rfg,
                 font=FONT_P, anchor="w").pack(fill=tk.X)
        sub = tk.Frame(info, bg=rbg)
        sub.pack(fill=tk.X, pady=(2,0))
        tk.Label(sub, text=sanatci, bg=rbg, fg=C["text2"],
                 font=FONT_S).pack(side=tk.LEFT)
        tk.Label(sub, text=f" · {album}", bg=rbg, fg=C["text3"],
                 font=FONT_S).pack(side=tk.LEFT)

        # Süre
        tk.Label(row, text=sure, bg=rbg, fg=C["text3"],
                 font=FONT_P, width=4, anchor="e").pack(side=tk.LEFT, padx=8)

        # Favori
        fav_btn = tk.Label(row, text="♥" if is_fav else "♡",
                           bg=rbg, fg=C["pink2"] if is_fav else C["text3"],
                           font=("",14), cursor="hand2")
        fav_btn.pack(side=tk.LEFT, padx=(0,8))
        fav_btn.bind("<Button-1>", lambda e, ss=s, fb=fav_btn: self._fav_toggle(ss, fb))

        # Tıklama
        for w in (row, info, num_f):
            w.bind("<Button-1>",       lambda e, ss=s: self._sec(ss))
            w.bind("<Double-Button-1>",lambda e, ss=s: self._cal(ss))
            w.bind("<Enter>",  lambda e, r=row, ip=is_play:
                   r.config(bg=C["bg4"]) if not ip else None)
            w.bind("<Leave>",  lambda e, r=row, rb=rbg:
                   r.config(bg=rb))

    def _bar_ani(self, widget, delay):
        heights = [4, 8, 12, 8, 4]
        step = [0]
        def tick():
            try:
                h = heights[step[0] % len(heights)]
                widget.config(height=h)
                step[0] += 1
                widget.after(150 + delay, tick)
            except tk.TclError:
                pass
        widget.after(delay, tick)

    # ── Player Bar ────────────────────────────────────────────────────────────
    def _playerbar(self):
        tk.Frame(self, bg=C["border2"], height=2).pack(fill=tk.X, side=tk.BOTTOM)
        pf = tk.Frame(self, bg=C["bg5"], height=105)
        pf.pack(fill=tk.X, side=tk.BOTTOM)
        pf.pack_propagate(False)

        row1 = tk.Frame(pf, bg=C["bg5"])
        row1.pack(fill=tk.X, padx=12, pady=(8,4))

        # Pixel art albüm kapağı (büyük)
        self._alb_canvas = tk.Canvas(row1, width=54, height=54,
                                     bg=C["border2"], highlightthickness=2,
                                     highlightbackground=C["border3"])
        self._alb_canvas.pack(side=tk.LEFT)
        self._alb_ani_idx = 0
        self._alb_colors = ART_PALETTES[0]

        now = tk.Frame(row1, bg=C["bg5"])
        now.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=False)
        self._now_title  = tk.Label(now, text="SELECT A TRACK",
                                    bg=C["bg5"], fg=C["pink"], font=FONT_PM, anchor="w")
        self._now_title.pack(anchor="w")
        self._now_artist = tk.Label(now, text="♥ WONDERLAND",
                                    bg=C["bg5"], fg=C["text2"], font=FONT_S, anchor="w")
        self._now_artist.pack(anchor="w", pady=(2,0))
        # Tags
        self._tag_frame = tk.Frame(now, bg=C["bg5"])
        self._tag_frame.pack(anchor="w", pady=(3,0))
        self._now_tag1 = tk.Label(self._tag_frame, text="WONDERLAND OST",
                                   bg=C["bg4"], fg=C["pink3"], font=FONT_S, padx=4, pady=1)
        self._now_tag1.pack(side=tk.LEFT, padx=(0,3))
        self._now_tag2 = tk.Label(self._tag_frame, text="0:00",
                                   bg=C["bg4"], fg=C["text2"], font=FONT_S, padx=4, pady=1)
        self._now_tag2.pack(side=tk.LEFT)

        # Kontroller
        ctrl = tk.Frame(row1, bg=C["bg5"])
        ctrl.pack(side=tk.LEFT, expand=True, padx=30)

        shuf = tk.Label(ctrl, text="⇄", bg=C["bg4"], fg=C["pink3"],
                        font=FONT_P, padx=8, pady=6, cursor="hand2")
        shuf.pack(side=tk.LEFT, padx=3)

        for txt, cmd, big in [("◀◀",self._prev,False),
                               ("▶", self._toggle,True),
                               ("▶▶",self._next,False)]:
            bg = C["border3"] if big else C["bg4"]
            w  = 38 if big else 28
            b  = tk.Label(ctrl, text=txt, bg=bg, fg=C["white"] if big else C["pink3"],
                          font=FONT_PM if big else FONT_P,
                          width=2, pady=6 if big else 5, cursor="hand2")
            b.pack(side=tk.LEFT, padx=3)
            b.bind("<Button-1>", lambda e, c=cmd: c())
            b.bind("<Enter>", lambda e, w=b, ob=bg: w.config(bg=C["purple"]))
            b.bind("<Leave>", lambda e, w=b, ob=bg: w.config(bg=ob))
            if big: self._play_btn = b

        rep = tk.Label(ctrl, text="↺", bg=C["bg4"], fg=C["pink3"],
                       font=FONT_P, padx=8, pady=6, cursor="hand2")
        rep.pack(side=tk.LEFT, padx=3)

        # Ses
        vol = tk.Frame(row1, bg=C["bg5"])
        vol.pack(side=tk.RIGHT, padx=10)
        tk.Label(vol, text="VOL", bg=C["bg5"], fg=C["text2"],
                 font=FONT_P).pack(side=tk.LEFT, padx=(0,4))
        self._vol = tk.Scale(vol, from_=0, to=100, orient=tk.HORIZONTAL,
                             bg=C["bg5"], fg=C["pink"], troughcolor=C["bg4"],
                             activebackground=C["pink2"],
                             highlightthickness=0, sliderlength=8,
                             width=4, length=90, showvalue=False,
                             command=self._vol_change)
        self._vol.set(70)
        self._vol.pack(side=tk.LEFT)

        # Prog row
        row2 = tk.Frame(pf, bg=C["bg5"])
        row2.pack(fill=tk.X, padx=12, pady=(0,8))
        self._elap_lbl = tk.Label(row2, text="0:00", bg=C["bg5"],
                                   fg=C["text2"], font=FONT_P)
        self._elap_lbl.pack(side=tk.LEFT)
        pt = tk.Frame(row2, bg=C["bg4"], height=5)
        pt.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=6)
        pt.pack_propagate(False)
        self._prog_bar = tk.Frame(pt, bg=C["pink3"], width=0)
        self._prog_bar.pack(side=tk.LEFT, fill=tk.Y)
        self._dot = tk.Frame(pt, bg=C["pink_lt"], width=7, height=7)
        # progress tıklama
        pt.bind("<Button-1>", self._seek)
        self._prog_track = pt
        self._total_lbl = tk.Label(row2, text="0:00", bg=C["bg5"],
                                   fg=C["text2"], font=FONT_P)
        self._total_lbl.pack(side=tk.LEFT)
        # Extra butonlar
        for txt in ["♥ FAV", "+ LIST"]:
            b = tk.Label(row2, text=txt, bg=C["bg4"], fg=C["text2"],
                         font=FONT_S, padx=6, pady=2, cursor="hand2")
            b.pack(side=tk.LEFT, padx=(8,0))
            b.bind("<Enter>", lambda e, w=b: w.config(fg=C["pink"]))
            b.bind("<Leave>", lambda e, w=b: w.config(fg=C["text2"]))

    # ── Animasyon ─────────────────────────────────────────────────────────────
    def _ani(self):
        # Tavşan hop
        self._hop_state = (self._hop_state + 1) % 10
        self._rb_lbl.config(text="🐇" if self._hop_state < 5 else " 🐇")

        # Albüm kapağı
        if self.calar and self.calar.caliyor_mu:
            self._alb_ani_idx = (self._alb_ani_idx + 1) % 5
            self._draw_alb()
            self._prog_guncelle()

        self.after(200, self._ani)

    def _draw_alb(self):
        c = self._alb_canvas
        c.delete("all")
        cols = self._alb_colors
        shift = self._alb_ani_idx
        for i, col in enumerate(cols):
            x = ((i%5) + shift) % 5 * 10
            y = (i//5) * 10
            c.create_rectangle(x+2, y+2, x+10, y+10, fill=col, outline="")

    def _prog_guncelle(self):
        if not (self.calar and self.secili): return
        sure = self.secili.get("sure_saniye", 0)
        if sure <= 0: return
        try:
            gecen = self.calar.gecen_sure()
            pct   = min(1.0, gecen / sure)
            w     = self._prog_track.winfo_width()
            self._prog_bar.config(width=int(w * pct))
            self._elap_lbl.config(text=self._fmt(int(gecen)))
        except Exception:
            pass

    # ── Yardımcılar ───────────────────────────────────────────────────────────
    def _yukle(self):
        try:
            sarkilar = self.db.tum_sarkilari_getir()
            self.sarki_listesi = [
                {"sarki_id":s.sarki_id,"baslik":s.baslik,"sanatci":s.sanatci,
                 "album":s.album,"sure_saniye":s.sure_saniye,"dosya_yolu":s.dosya_yolu}
                for s in sarkilar
            ]
        except Exception as e:
            print(f"[HATA] Yükleme: {e}")
            self.sarki_listesi = []
        self._render(self.sarki_listesi)

    def _sec(self, s):
        self.secili = s
        self._now_title.config(text=s.get("baslik","").upper()[:32])
        self._now_artist.config(text=s.get("sanatci","").upper())
        self._now_tag1.config(text=s.get("album","?").upper()[:16])
        self._now_tag2.config(text=self._fmt(s.get("sure_saniye",0)))
        self._alb_colors = ART_PALETTES[s.get("sarki_id",1) % len(ART_PALETTES)]
        self._draw_alb()
        self._render(self.sarki_listesi if self.aktif_nav!="favs"
                     else [x for x in self.sarki_listesi
                           if x["sarki_id"] in
                           (self.kullanici.favori_sarki_idleri if self.kullanici else [])])

    def _cal(self, s):
        self._sec(s)
        try:
            from models.sarki import Sarki as SM
            obj = SM(sarki_id=s["sarki_id"], baslik=s["baslik"],
                     sanatci=s["sanatci"], album=s.get("album",""),
                     dosya_yolu=s["dosya_yolu"])
            self.calar.cal(obj)
            self._play_btn.config(text="⏸")
            self._total_lbl.config(text=self._fmt(s.get("sure_saniye",0)))
            try:
                self.db.calma_kaydet(
                    self.kullanici.kullanici_id if self.kullanici else None,
                    s["sarki_id"])
            except Exception: pass
        except Exception as e:
            print(f"[HATA] Çalma: {e}")

    def _toggle(self):
        if not self.calar: return
        if self.calar.caliyor_mu:
            self.calar.durdur()
            self._play_btn.config(text="▶")
        else:
            if self.secili: self._cal(self.secili)

    def _prev(self):
        if not self.sarki_listesi or not self.secili: return
        try:
            idx = next(i for i,s in enumerate(self.sarki_listesi)
                       if s["sarki_id"]==self.secili["sarki_id"])
            self._cal(self.sarki_listesi[(idx-1)%len(self.sarki_listesi)])
        except StopIteration: pass

    def _next(self):
        if not self.sarki_listesi or not self.secili: return
        try:
            idx = next(i for i,s in enumerate(self.sarki_listesi)
                       if s["sarki_id"]==self.secili["sarki_id"])
            self._cal(self.sarki_listesi[(idx+1)%len(self.sarki_listesi)])
        except StopIteration: pass

    def _fav_toggle(self, s, btn):
        if not self.kullanici: return
        sid = s["sarki_id"]
        try:
            if sid in self.kullanici.favori_sarki_idleri:
                self.kullanici.favori_cikar(sid)
                self.db.favori_cikar(self.kullanici.kullanici_id, sid)
                btn.config(text="♡", fg=C["text3"])
            else:
                self.kullanici.favori_ekle(sid)
                self.db.favori_ekle(self.kullanici.kullanici_id, sid)
                btn.config(text="♥", fg=C["pink2"])
        except Exception as e:
            print(f"[HATA] Favori: {e}")

    def _vol_change(self, val):
        if self.calar:
            try: self.calar.ses_ayarla(int(val)/100)
            except: pass

    def _seek(self, e):
        w = self._prog_track.winfo_width()
        if w > 0:
            pct = e.x / w
            self._prog_bar.config(width=int(w*pct))

    def _on_arama(self, *a):
        q = self._search_var.get().strip().upper()
        if q in ("","SEARCH THE RABBIT HOLE..."):
            self._render(self.sarki_listesi); return
        self._render([s for s in self.sarki_listesi
                      if q in s["baslik"].upper() or q in s["sanatci"].upper()])

    def _goster_gecmis(self):
        for w in self._inner.winfo_children(): w.destroy()
        try:
            gecmis = self.db.gecmis_getir(
                self.kullanici.kullanici_id if self.kullanici else None, 20)
            for i, k in enumerate(gecmis, 1):
                row = tk.Frame(self._inner, bg=C["bg"])
                row.pack(fill=tk.X, padx=4, pady=1)
                tk.Frame(row, bg=C["border"], width=3).pack(side=tk.LEFT, fill=tk.Y)
                tk.Label(row, text=f"{i:02d}", bg=C["bg"], fg=C["text3"],
                         font=FONT_P, width=3).pack(side=tk.LEFT, padx=8, pady=8)
                tk.Label(row, text=k.get("baslik","?").upper(),
                         bg=C["bg"], fg=C["text"], font=FONT_P,
                         anchor="w").pack(side=tk.LEFT, fill=tk.X, expand=True)
                tk.Label(row, text=k.get("zaman",""),
                         bg=C["bg"], fg=C["text2"], font=FONT_S).pack(side=tk.RIGHT, padx=8)
        except Exception as e:
            tk.Label(self._inner, text=f"[HATA] {e}",
                     bg=C["bg"], fg=C["red"], font=FONT_P).pack(pady=20)

    def _goster_listeler(self):
        for w in self._inner.winfo_children(): w.destroy()
        try:
            listeler = self.db.listeleri_getir(
                self.kullanici.kullanici_id if self.kullanici else None)
            for lst in listeler:
                row = tk.Frame(self._inner, bg=C["bg4"], cursor="hand2")
                row.pack(fill=tk.X, padx=4, pady=2)
                tk.Frame(row, bg=C["pink"], width=3).pack(side=tk.LEFT, fill=tk.Y)
                tk.Label(row, text="≡", bg=C["bg4"], fg=C["pink"],
                         font=FONT_PM).pack(side=tk.LEFT, padx=10, pady=8)
                tk.Label(row, text=lst.get("liste_adi","?").upper(),
                         bg=C["bg4"], fg=C["text"], font=FONT_P,
                         anchor="w").pack(side=tk.LEFT, fill=tk.X, expand=True)
        except Exception as e:
            tk.Label(self._inner, text="[HATA]",
                     bg=C["bg"], fg=C["red"], font=FONT_P).pack(pady=20)

    def _goster_ekle_paneli(self):
        """mp3/wav/ogg dosyası seçtirip veritabanına ekleyen panel."""
        for w in self._inner.winfo_children(): w.destroy()
        self._count_lbl.config(text="ADD MUSIC")

        wrap = tk.Frame(self._inner, bg=C["bg"])
        wrap.pack(fill=tk.X, padx=10, pady=16)

        tk.Label(wrap, text="🐇  ADD A SONG TO WONDERLAND",
                 bg=C["bg"], fg=C["pink"], font=FONT_PM).pack(anchor="w", pady=(0,4))
        tk.Label(wrap, text="select an mp3 / wav / ogg file from your computer",
                 bg=C["bg"], fg=C["text2"], font=FONT_S).pack(anchor="w", pady=(0,14))

        # Dosya seçim kutusu
        file_row = tk.Frame(wrap, bg=C["bg4"])
        file_row.pack(fill=tk.X, pady=(0,10))

        self._secili_dosya = tk.StringVar(value="")
        file_lbl = tk.Label(file_row, textvariable=self._secili_dosya,
                            bg=C["bg4"], fg=C["text2"], font=FONT_S,
                            anchor="w", padx=10, pady=10)
        file_lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self._secili_dosya.set("no file selected...")

        browse_btn = tk.Label(file_row, text="📁 BROWSE",
                              bg=C["border3"], fg=C["white"],
                              font=FONT_P, cursor="hand2", padx=12, pady=10)
        browse_btn.pack(side=tk.RIGHT)
        browse_btn.bind("<Button-1>", lambda e: self._dosya_sec(file_lbl))
        browse_btn.bind("<Enter>", lambda e: browse_btn.config(bg=C["pink2"]))
        browse_btn.bind("<Leave>", lambda e: browse_btn.config(bg=C["border3"]))

        # Başlık / Sanatçı / Albüm girişleri
        self._add_entries = {}
        for label_text, key in [("BAŞLIK *","baslik"),
                                 ("SANATÇI","sanatci"),
                                 ("ALBÜM","album")]:
            tk.Label(wrap, text=label_text, bg=C["bg"], fg=C["pink3"],
                     font=FONT_P).pack(anchor="w", pady=(8,2))
            border = tk.Frame(wrap, bg=C["border2"], padx=1, pady=1)
            border.pack(fill=tk.X)
            ent = tk.Entry(border, bg=C["bg4"], fg=C["pink_lt"],
                           insertbackground=C["pink"], font=FONT_S,
                           relief=tk.FLAT, bd=6)
            ent.pack(fill=tk.X)
            self._add_entries[key] = ent

        # Ekle butonu
        self._add_status = tk.Label(wrap, text="", bg=C["bg"],
                                    fg=C["red"], font=FONT_P, anchor="w")
        self._add_status.pack(anchor="w", pady=(10,4))

        add_btn = tk.Label(wrap, text="✦ ADD TO WONDERLAND ✦",
                           bg=C["border3"], fg=C["white"],
                           font=FONT_PM, cursor="hand2", pady=12)
        add_btn.pack(fill=tk.X, pady=(4,0))
        add_btn.bind("<Button-1>", lambda e: self._sarki_kaydet())
        add_btn.bind("<Enter>", lambda e: add_btn.config(bg=C["pink2"]))
        add_btn.bind("<Leave>", lambda e: add_btn.config(bg=C["border3"]))

        tk.Label(wrap, text="♦  files are copied into the muzikler/ folder  ♦",
                 bg=C["bg"], fg=C["text3"], font=FONT_S).pack(pady=(10,0))

    def _dosya_sec(self, file_lbl):
        yol = filedialog.askopenfilename(
            title="Bir müzik dosyası seç",
            filetypes=[
                ("Müzik dosyaları", "*.mp3 *.wav *.ogg"),
                ("MP3", "*.mp3"),
                ("Tüm dosyalar", "*.*"),
            ]
        )
        if yol:
            self._secili_dosya_yolu = yol
            self._secili_dosya.set(os.path.basename(yol))
            # Dosya adından otomatik başlık doldur (boşsa)
            if not self._add_entries["baslik"].get().strip():
                ad, _ = os.path.splitext(os.path.basename(yol))
                self._add_entries["baslik"].insert(0, ad.replace("_", " ").title())
        else:
            self._secili_dosya_yolu = None

    def _sarki_kaydet(self):
        self._add_status.config(text="")

        dosya_yolu = getattr(self, "_secili_dosya_yolu", None)
        if not dosya_yolu or not os.path.exists(dosya_yolu):
            self._add_status.config(text="♦  Lütfen önce bir dosya seçin!")
            return

        baslik = self._add_entries["baslik"].get().strip()
        if not baslik:
            self._add_status.config(text="♥  Başlık alanı zorunlu!")
            return

        sanatci = self._add_entries["sanatci"].get().strip() or "Bilinmiyor"
        album   = self._add_entries["album"].get().strip() or ""

        try:
            ext = os.path.splitext(dosya_yolu)[1].lower()
            if ext not in config.DESTEKLENEN_FORMATLAR:
                self._add_status.config(text=f"♠  Desteklenmeyen format: {ext}")
                return

            # Dosyayı muzikler/ klasörüne kopyala
            os.makedirs(config.MUZIK_DIR, exist_ok=True)
            hedef_ad   = os.path.basename(dosya_yolu)
            hedef_yol  = os.path.join(config.MUZIK_DIR, hedef_ad)

            # Aynı isimde dosya varsa üzerine yazmadan benzersizleştir
            sayac = 1
            kok, uzanti = os.path.splitext(hedef_ad)
            while os.path.exists(hedef_yol):
                hedef_yol = os.path.join(config.MUZIK_DIR, f"{kok}_{sayac}{uzanti}")
                sayac += 1

            shutil.copy2(dosya_yolu, hedef_yol)

            # Süreyi bulmaya çalış (pygame ile)
            sure = self._sure_bul(hedef_yol)

            # Veritabanına ekle
            self.db.sarki_ekle_dict(
                baslik=baslik, sanatci=sanatci, album=album,
                sure_saniye=sure,
                dosya_yolu=os.path.basename(hedef_yol)
            )

            self._add_status.config(fg=C["pink"], text="✿  Şarkı eklendi! Listeye gidiliyor...")

            # Formu temizle
            for e in self._add_entries.values():
                e.delete(0, tk.END)
            self._secili_dosya.set("no file selected...")
            self._secili_dosya_yolu = None

            # Listeyi yenile ve "all songs"a dön
            self.after(900, self._ekle_basarili)

        except Exception as e:
            self._add_status.config(fg=C["red"], text=f"♦  Hata: {e}")

    def _ekle_basarili(self):
        self._yukle()
        self._nav_sec("all")

    def _sure_bul(self, dosya_yolu: str) -> int:
        """mp3/wav/ogg dosyasının süresini saniye olarak bulmaya çalışır."""
        try:
            import pygame
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            snd = pygame.mixer.Sound(dosya_yolu)
            return int(snd.get_length())
        except Exception:
            return 0

    @staticmethod
    def _fmt(s):
        try:
            m, sec = divmod(int(s), 60)
            return f"{m}:{sec:02d}"
        except Exception:
            return "0:00"

    def on_logout(self):
        if self.calar:
            try: self.calar.durdur()
            except: pass
        self.destroy()

    def on_kapat(self):
        self.on_logout()