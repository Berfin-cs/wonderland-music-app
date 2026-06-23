# 🐇 WONDERLAND Music Player

Alice in Wonderland temalı, pembe pixel-art arayüzlü masaüstü müzik çalar.
Python + Tkinter + SQLite + pygame ile geliştirildi.

## ✨ Özellikler

- 👤 Kullanıcı kaydı & girişi (şifreler hashlenir)
- 🎵 mp3/wav/ogg yükleme
- 🔍 Şarkı arama
- ♥ Favoriler
- 📋 Oynatma listeleri
- ⏱ Çalma geçmişi
- ▶️ Oynat / durdur /ses ayarı

## 🖼 Akış Şeması

Tüm proje diyagramları [docs/](docs/) klasöründe:

- 📎 [Akış şeması](docs/anadiyagram.drawio.pdf)
- 📎 [Sınıf diyagramı](docs/classdiagram.drawio.pdf)
- 📎 [Sequence diyagramı](docs/sequence.drawio.pdf)
- 📎 [Veritabanı şeması](docs/veritabanı.drawio.pdf)

## ⚙️ Kurulum

\`\`\`bash
git clone https://github.com/Berfin-cs/wonderland-music-app.git
cd wonderland-music-app
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
\`\`\`

## ▶️ Kullanım

1. KAYIT sekmesinden hesap oluştur
2. ＋ ADD MUSIC ile bilgisayarındaki mp3'ü ekle
3. Şarkıya çift tıkla, çalmaya başla
4. ♥ ile favorilere ekle

## 🛠 Teknolojiler

- Tkinter (arayüz)
- SQLite3 (veritabanı)
- pygame.mixer (ses çalma)
- hashlib (şifre güvenliği)
