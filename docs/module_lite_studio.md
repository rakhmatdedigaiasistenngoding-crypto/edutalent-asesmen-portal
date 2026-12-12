# Dokumentasi Modul: EduTalent Lite Single-File Builder & Frontend Studio (`docs/module_lite_studio.md`)

**Lokasi Modul:** `platform_core/lite/` & `platform_core/dist/`  
**Tautan Studio Lokal:** [Buka di Browser](http://localhost/edutalent-asesmen/platform_core/dist/edutalent_lite_studio.html) | [Kode Sumber Template](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/studio_template.html)

---

## 1. Arsitektur Kompilasi
- `build_lite.py` mengompilasi 1 berkas SSoT `v12` (`platform_core/ssot/*_v12.json`) + `spk_engine_v11.js` + `lite_app_template.html` + `profiles/*.json` menjadi berkas HTML tunggal **Zero-CDN** (*offline-ready*, siap deploy ke GitHub Pages).
- Sekaligus menghasilkan **`edutalent_lite_studio.html`** yang menyematkan compiler `window.compileLiteHtml(cfg)` langsung di sisi browser (*client-side*), sehingga non-programmer dapat meracik versi sekolah baru secara visual tanpa menyentuh terminal.

## 2. Pengaturan yang Didukung Studio (`v2.2`)
1. **Jenis Jalur Target (`target_pathway_type`):** `smp_to_smasmk`, `sma_to_kuliah`, `semua_jenjang`, `umum_karir`.
2. **Gaya Bahasa Soal (`audience_wording`):** `smp`, `sma`, `mahasiswa`, `pekerja`, `umum`.
3. **Branding Polos vs Dual-Slot Berlogo:**
   - Pada mode **Polos**, seluruh `logo_data_uri` Base64 otomatis dikosongkan (`[ERR-AMK-017]`) agar ukuran file tetap ramping (`~478 KB` dengan QR SVG + 5-audience wordings + engine v11.1 + SSoT v12) dan bebas kebocoran merek mitra.
   - Pada mode **Berlogo**, mendukung upload logo PNG/JPG untuk **Slot 1 (Kampus Pengembang/Mitra)** & **Slot 2 (Sekolah Tujuan)** plus daftar prodi mitra.
4. **Checklist Konsentrasi SMK:** 34 konsentrasi lintas seluruh 10 Bidang Keahlian (Kepmendikbudristek 244/M/2024).
5. **Sakelar Dark Mode & Bilingual `ID / EN` Paket 1:** Seluruh edisi EduTalent Lite dilengkapi tombol `ID | EN` dan `Gelap / Terang` persisten di `localStorage` (`edutalent_pref_lang`, `edutalent_pref_theme`), 196 soal bahasa Inggris terkalibrasi polaritas di SSoT `v12`, cetak PDF otomatis mode terang (`@media print`), serta kredit pengembang seragam bahasa (**`Rakhmat Dedi Gunawan & Tim`** pada `ID` dan **`Rakhmat Dedi Gunawan & Team`** pada `EN`). Bandingkan dengan *Paket 2* nanti bila ingin menerjemahkan isi 132 profesi.
6. **Saluran Laporan & Ekspor Lengkap (`export_options` A, B, C + Riset JSON Opsional):**
   - **Opsi C (`enable_pdf_qr_card: true`):** Kartu Tindak Lanjut Peserta & Panduan Konseling Guru BK lengkap dengan QR Code SVG *Zero-CDN* siap cetak PDF A4.
   - **Opsi A (`enable_excel_csv: true` & `enable_class_offline_recap: true`):** Ekspor `.csv` Excel-ready UTF-8 BOM (`;`, anti-formula injection) + Rekap Kelas Offline multi-siswa di perangkat (khusus data asesmen sekolah; penilaian user tidak ditampilkan di sisi sekolah).
   - **Opsi B (`enable_gsheet_auto_sync: true`):** Pengiriman otomatis online ke Google Sheets sekolah (tab `Hasil_Asesmen` terlindungi `SCHOOL_ACCESS_KEY` untuk `school_dashboard.html`) + antrean offline + tombol **`Lihat & Salin Skrip Sekolah (Code.gs)`** bersumber dari [`gsheet_apps_script_template.gs`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/gsheet_apps_script_template.gs).
   - **Telemetri & Audit Khusus Owner (`owner_telemetry_url`):** Saluran terpisah *write-only* yang mengirim `evidence_bundle` (`01_Ringkasan_Hasil`, `02_Vektor_29_Dimensi`, `03_Eviden_Jawaban_Mentah`) dan `review` (`04_Penilaian_User_UX`) secara eksklusif ke Master Spreadsheet Owner via [`owner_evidence_apps_script.gs`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/owner_evidence_apps_script.gs), dilihat & diekspor ke **Excel 4-Sheet** melalui [`owner_dashboard_template.html`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/template/owner_dashboard_template.html) (`owner_dashboard.html`).
   - **Riset JSON (`show_research_json_export: false`):** Disembunyikan secara *default*, dapat diaktifkan bila diperlukan peneliti/admin.
7. **Portal Publik Lengkap (`index.html`):** `build_lite.py --all` membangun `index.html` berisi edisi **SMP (`edutalent_lite_smp.html`)**, **Kuliah SNBP (`edutalent_lite_kuliah.html`)**, **Semua Jenjang (`edutalent_lite_semua_jenjang.html`)**, **Umum & Karier — Tentukan/Ganti/Tambah Karier (`edutalent_lite_umum_karir.html`)**, **Khusus Kampus UTI — Kelas XII → Kuliah (`edutalent_lite_teknokrat.html`, vibe `uti_sang_juara`)**, **Kemitraan UTI+SMK (`edutalent_lite_smk_budikarya.html`)**, **Studio FE v2.2**, **`school_dashboard.html`** (*Dashboard Hasil Sekolah & Guru BK*), serta tautan footer ke `owner_dashboard.html`.
