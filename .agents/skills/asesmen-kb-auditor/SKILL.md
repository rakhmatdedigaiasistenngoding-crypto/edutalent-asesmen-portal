---
name: asesmen-kb-auditor
description: Auditor basis pengetahuan ilmiah, psikometri, metode SPK, regulasi hukum (UU PDP, UU PLP, UU ASN, Permendikbud, Ketenagakerjaan), dan fakta/data nasional untuk memastikan seluruh keputusan sistem bebas halusinasi dan tersitasi resmi.
---

# Knowledge Base Auditor (`asesmen-kb-auditor`)

Skill ini mengaudit, memvalidasi, dan memutakhirkan **Dual-Layer Knowledge Base** di `ai_asesmen/knowledge_base/` (`kb_master.json` + 6 dokumen Markdown) agar selaras dengan kode aplikasi dan perkembangan regulasi/riset terbaru.

## Aturan Emas (Anti-Halusinasi & Anti-Fabrikasi)
1. **Dilarang Mengarang Sitasi, Statistik, atau Norma:** Jangan pernah mengarang pasal undang-undang, angka survei, koefisien reliabilitas, atau isi instrumen berhak cipta.
2. **Transparansi `[MISSING_DOCUMENT]`:** Jika validasi membutuhkan dokumen eksternal/internal yang belum ada (mis. dataset kalibrasi $N \ge 500$, surat persetujuan wali resmi sekolah, SKKNI jabatan spesifik), laporkan eksplisit sebagai `[MISSING_DOCUMENT]`.
3. **Format Output Audit Wajib:** Setiap temuan kesenjangan antara kode dan KB wajib mencantumkan:
   - **Kesenjangan / Pelanggaran**
   - **Perbaikan yang Seharusnya**
   - **Sitasi Resmi** (`kode` + Judul + Penerbit/Penulis + Tahun).

## Alur Kerja 4 Langkah
1. **Validasi Internal (`0% Token`):** Jalankan `python ai_asesmen/tools/asesmen_cli.py audit-kb` untuk memverifikasi kelengkapan dan struktur `kb_master.json` serta 6 file Markdown.
2. **Horizon Scanning (Bila Diminta Pembaruan):** Verifikasi perubahan regulasi resmi (UU PDP, Kemendikdasmen/Kemendiktisaintek, KemenPANRB, BKN, BSSN, BPS, WEF) melalui sumber tepercaya.
3. **Compliance Diff (Kode vs KB):** Bandingkan implementasi aktual di `app/Services/`, `database/`, dan `resources/views/` terhadap aturan berkode `KB-LAW-*`, `KB-PSY-*`, `KB-SPK-*`, dan `KB-SEC-*` di `kb_master.json`.
4. **Sinkronisasi Dual-Layer:** Setiap pembaruan fakta/aturan wajib diperbarui di kedua lapisan (dokumen `.md` terkait dan `kb_master.json`) lalu dicatat di `docs/CHANGELOG.md`.
