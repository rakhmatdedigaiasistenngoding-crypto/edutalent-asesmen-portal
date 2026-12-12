# Tata Kelola Laporan Pengujian Mutu (`docs/testing/`)

Mengadopsi standar pelaporan mutu dari proyek **SIMRS**:

1. **Isolasi Folder Laporan:** Seluruh berkas laporan pengujian visual HTML wajib disimpan di [`docs/testing/reports/`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/docs/testing/reports/README.md).
2. **Stempel Waktu & Versioning:** Format penamaan `laporan_pengujian_[modul]_YYYYMMDD_HHMM_v[N].html`.
3. **Strict Anti-Overwrite:** Dilarang menimpa laporan pengujian yang sudah ada; naikkan versi (`_v2`, `_v3`) agar riwayat perbaikan mutu tetap terlacak.
4. **Floating Switcher & Bebas PII:** Setiap laporan HTML wajib memiliki toolbar switcher (`Diskusi`, `Formal`, `Ringkas`, `Cetak/PDF`) dan menggunakan data sintetis/ter-pseudonimisasi (0 PII nyata).
