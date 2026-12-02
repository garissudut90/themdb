# Katalog Indonesia (addon catalog statis untuk Nuvio/Stremio)

Addon ini hanya menampilkan catalog. Stream diambil dari addon/plugin lain
yang sudah terpasang di Nuvio.

## Cara pakai
1. Daftar di themoviedb.org, ambil API key (v3).
2. Buat repo GitHub baru, upload semua file ini.
3. Repo > Settings > Secrets and variables > Actions > New secret:
   nama `TMDB_API_KEY`, isi API key.
4. Tab Actions > "Update catalog" > Run workflow (isi catalog pertama kali).
5. Repo > Settings > Pages > Source: branch `main`, folder `/ (root)`.
6. URL addon: `https://USERNAME.github.io/NAMA-REPO/manifest.json`
7. Di Nuvio: Settings > Addons > tempel URL di atas.

## Menambah catalog
Tambahkan entri di `manifest.json` (`catalogs`) dan di `CATALOGS` pada
`generate.py` dengan `id` yang sama.

Data film/serial: TMDB. Produk ini memakai API TMDB tetapi tidak didukung
atau disertifikasi oleh TMDB.
