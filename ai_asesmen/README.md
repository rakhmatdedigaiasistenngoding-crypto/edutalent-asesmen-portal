# Pusat Kendali AI (`ai_asesmen/`)

Direktori ini merupakan pusat kendali operasional AI, eksperimen sandbox terisolasi, basis pengetahuan multidisiplin, alat audit deterministik *zero-token*, dan arsip cadangan proyek **Platform SPK Asesmen Karakter, Minat & Talenta Multi-Sektor**.

## Peta Subfolder

| Folder | Fungsi Utama |
| :--- | :--- |
| [`knowledge_base/`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/knowledge_base/README.md) | **Dual-Layer Knowledge Base** (6 dokumen Markdown + `kb_master.json`) mencakup psikometri, SPK, regulasi hukum, keamanan/privasi, data nasional, dan arsitektur multi-segmen. |
| [`tools/`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/tools/asesmen_cli.py) | Skrip CLI deterministik lokal (`asesmen_cli.py`) yang berjalan 100% offline/read-only (0% token AI). |
| `sandbox/active/` | Area pengembangan fitur baru / refaktorisasi terisolasi sebelum integrasi ke sistem inti. |
| `sandbox/standby/` | Fitur eksperimental yang ditunda sementara. |
| `sandbox/finish/` | Paket fitur sandbox yang telah lulus QA dan siap/telah digabung. |
| `sandbox/logs/` | Log eksekusi skrip atau pengujian sandbox. |
| `sandbox/outputs/` | Output ekstraksi, laporan JSON, dan artefak hasil kerja skrip yang bernilai arsip. |
| `audit/` | Penyimpanan laporan audit arsitektur dari `asesmen-auditor`. |
| `temp/` | Lokasi wajib untuk skrip uji coba/parsing sementara (wajib dibersihkan di akhir sesi). |
| `template/` | Boilerplate/kerangka modul, komponen Blade, dan tes. |
| `_archive/micro_backups/` | Cadangan file sebelum modifikasi kode inti (`[nama]_[YYYYMMDD]_[HHMM].bak`). |
| `_archive/releases/` | Arsip `.zip` pra-rilis atau backup database lokal. |
