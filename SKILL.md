---
name: transkrip-youtube-jadi-naskah
description: Ambil transkrip lengkap video YouTube dari tautannya, lalu ringkas, ekstrak poin inti, atau daur ulang jadi draf naskah video pendek. Dipakai saat pengguna mengirim tautan YouTube dan meminta transkrip, ringkasan, atau naskah dari video itu.
---

# Transkrip YouTube Jadi Naskah

Satu video YouTube panjang bisa jadi bahan banyak konten pendek. Skill ini mengambil transkripnya, lalu agen mengolahnya sesuai permintaan.

## Cara pakai

```
python3 scripts/transkrip_youtube.py <tautan-youtube> [--bahasa id,en] [--out transkrip.txt]
```

Skrip mengambil subtitle resmi/otomatis YouTube (prioritas Bahasa Indonesia, lalu Inggris) dan menulis transkrip bersih dengan penanda waktu per baris.

## Alur kerja agen

1. Jalankan skrip pada tautan dari pengguna.
2. Bila tidak ada subtitle: tawarkan transkripsi audio dengan skill Auto Subtitle Indonesia (unduh audio lalu whisper).
3. Olah transkrip sesuai permintaan: ringkasan, poin inti, struktur hook-isi-penutup video itu, atau draf naskah pendek baru dengan kata-kata sendiri — jangan menyalin naskah orang lain mentah-mentah untuk diposting ulang.
4. Sebutkan sumber videonya (judul + kanal) pada hasil olahan.


## Kredit
skill github by: abdmurad
