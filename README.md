# 🎵 Line Without a Hook — CLI Romantis

> *"She's a, she's a lady — and I am just a line without a hook."*
>
> — Ricky Montgomery, *Line Without a Hook*

---

## Tentang Project

**Line Without a Hook** adalah sebuah CLI romantis yang menampilkan lirik dari bridge dan chorus lagu legendaris **"Line Without a Hook"** milik **Ricky Montgomery**, dengan efek typewriter yang dramatis, animasi hati melayang, dan iringan musik langsung dari terminal.

Project ini dibuat iseng tapi penuh rasa. ♥

---

## Fitur

- 🎹 **Musik otomatis** — memutar file `.mp3` di background saat lirik tampil (via `pygame`)
- ✍️ **Efek typewriter** — setiap karakter muncul satu per satu dengan timing yang disesuaikan per baris
- 💜 **Animasi hati** — hati melayang di intro dan outro
- 🎨 **Warna rich terminal** — palet warna magenta-merah romantis menggunakan library `rich`
- 📜 **Lirik terstruktur** — bridge & chorus dengan indentasi dan timing yang terasa natural

---

## Struktur File

```
Project-gabut/
├── lyric_display.py       # Entry point utama — semua logika ada di sini
├── 202605312108.mp3       # File musik yang diputar di background
└── README.md
```

---

## Requirements

```
python >= 3.8
rich
pygame
```

Install dependencies:

```bash
pip install rich pygame
```

---

## Cara Menjalankan

```bash
python lyric_display.py
```

Tekan `Ctrl+C` kapan saja untuk keluar.

---

## Preview Flow

```
[Floating hearts intro]
        ♥  Line Without a Hook  ♥
           Ricky Montgomery

[Bridge - typewriter]
  'Cause there is something and there is nothing
  There is nothing in-between
  ...

[Chorus - typewriter]
  Oh, baby, I am a wreck when I'm without you
  ...

[Outro]
  "I am just a line without a hook"
```

---

## Catatan Teknis

- Musik di-load dari `202605312108.mp3` yang berada satu folder dengan script.
- Jika `pygame` tidak tersedia atau file musik tidak ditemukan, program tetap berjalan tanpa audio.
- Encoding stdout diset ke UTF-8 agar simbol hati (♥ ♡) tampil benar di terminal Windows.

---

## Lisensi

Proyek iseng. Bebas dipakai, dimodifikasi, atau dijadikan bahan curhat. 💜
