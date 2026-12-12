#!/usr/bin/env python3
"""Ambil transkrip/subtitle video YouTube jadi teks bersih berpenanda waktu."""
import argparse, json, os, re, subprocess, sys, tempfile

def bersih(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()

def main():
    ap = argparse.ArgumentParser(description="Transkrip YouTube -> teks.")
    ap.add_argument("url"); ap.add_argument("--bahasa", default="id,en")
    ap.add_argument("--out", default="transkrip.txt")
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        meta = subprocess.run([sys.executable, "-m", "yt_dlp","--skip-download","--print",
            "%(title)s\t%(channel)s\t%(duration_string)s", a.url],
            capture_output=True, text=True)
        judul, kanal, dur = (meta.stdout.strip().split("\t") + ["","",""])[:3]
        berkas = []; kena_batas = False
        for lang in [x.strip() for x in a.bahasa.split(",") if x.strip()]:
            r = subprocess.run([sys.executable, "-m", "yt_dlp","--skip-download","--write-subs","--write-auto-subs",
                "--sub-langs", lang, "--sub-format","json3",
                "-o", os.path.join(tmp,"sub"), a.url], capture_output=True, text=True)
            if "429" in (r.stderr + r.stdout): kena_batas = True
            berkas = sorted(f for f in os.listdir(tmp) if f.endswith(".json3"))
            if berkas: break
        if not berkas:
            if kena_batas:
                sys.exit("YouTube sedang membatasi unduhan subtitle (429). Coba lagi beberapa menit, atau gunakan skill Auto Subtitle Indonesia untuk transkripsi audio.")
            sys.exit("Video ini tidak punya subtitle. Gunakan skill Auto Subtitle Indonesia untuk transkripsi audio.")
        data = json.load(open(os.path.join(tmp, berkas[0])))
        baris = []
        for ev in data.get("events", []):
            teks = bersih("".join(s.get("utf8","") for s in ev.get("segs",[])))
            if teks:
                t = ev.get("tStartMs",0)//1000
                baris.append(f"[{t//60:02d}:{t%60:02d}] {teks}")
        kepala = f"Judul: {judul}\nKanal: {kanal}\nDurasi: {dur}\nSumber: {a.url}\n\n"
        open(a.out,"w").write(kepala + "\n".join(baris) + "\n")
        print(f"Selesai: {a.out} ({len(baris)} baris) — {judul} ({kanal})")

if __name__ == "__main__":
    main()
