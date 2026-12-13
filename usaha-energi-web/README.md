# Kode Python: Pemodelan Persamaan Usaha dan Energi

Website statis (HTML/CSS/JS murni, tanpa build tool). Satu slide berkode = satu halaman = satu URL.

| Slide | Judul slide | Folder / path URL |
|---|---|---|
| 5  | Usaha dihitung dengan integrasi numerik (Model 1: Gaya Non-Linear) | `/model-1-gaya-non-linear/` |
| 9  | Energi kinetik harus diserap rem (Model 2: Pengereman Mobil) | `/model-2-pengereman-mobil/` |
| 14 | Simulasi pegas dengan NumPy dan Matplotlib (Model 3: Osilator Pegas) | `/model-3-osilator-pegas/` |
| 17 | Kode peluruhan energi akibat gesekan (Model 4: Gesekan) | `/model-4-gesekan-non-konservatif/` |

Kode asli ada di `site/code/slide05.py`, `slide09.py`, `slide14.py`, `slide17.py` (disalin persis dari PPT).

## Deploy ke GitHub Pages (gratis)
1. Buat repo baru di GitHub (misal `usaha-energi-web`), lalu unggah seluruh isi folder ini.
   ```bash
   git init && git add . && git commit -m "Website kode Python"
   git branch -M main
   git remote add origin https://github.com/USERNAME/usaha-energi-web.git
   git push -u origin main
   ```
2. Di GitHub: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. Buka tab **Actions**, tunggu workflow "Deploy ke GitHub Pages" hijau (±1 menit).
4. URL jadi: `https://USERNAME.github.io/usaha-energi-web/` + path di tabel di atas.

Alternatif Vercel: import repo di vercel.com; `vercel.json` sudah mengatur folder `site`.

## Verifikasi
```bash
python verify.py      # membandingkan kode di website dengan kode di PPT (harus "SEMUA COCOK")
```
Jika kode diubah: edit `site/code/*.py` lalu `python build.py`.

## Memasang link di PowerPoint
Slide 5, 9, 14, 17: pilih teks/kotak (mis. tombol "Lihat kode Python") → **Ctrl+K** (Insert → Link) → tempel URL halaman → OK.
Saat Slide Show, klik link untuk membuka halaman. Anda juga boleh menghapus kotak kode dari slide.
