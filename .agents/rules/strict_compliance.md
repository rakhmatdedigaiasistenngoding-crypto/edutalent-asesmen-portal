---
name: Strict Compliance Protocol
description: Protokol anti-ceroboh untuk memaksakan verifikasi batas ruang lingkup, radar kode terkunci, kewarasan SPK/psikometri, kepatuhan privasi UU PDP, pencadangan mikro, dan audit deterministik pasca-perubahan.
---

# STRICT COMPLIANCE PROTOCOL (ANTI-CEROBOH)

Aturan ini berlaku mutlak bagi seluruh agen AI yang bekerja pada proyek **SPK Asesmen Karakter, Minat & Talenta Multi-Sektor**.

## Pre-Flight Checklist Wajib (6 Titik Pemeriksaan Sebelum Mengubah Kode)

1. **Scope Boundary Check (Batas Ruang Lingkup & Multi-Tenant):**
   - Pastikan perubahan berada pada jalur yang diizinkan (Sandbox `ai_asesmen/sandbox/active/` atau Core Platform target).
   - **Dilarang keras** meng-copy folder aplikasi untuk membuat varian sekolah/instansi baru; gunakan arsitektur parameterisasi *tenant*.
   - **Dilarang** mengubah file aplikasi di `EdtuTalent SMK Budi Karya Natar/` atau `ShiroPathEdu/` tanpa persetujuan eksplisit pengguna.

2. **Locked Code Radar (`docs/locks/LOCKED_GLOBAL.md`):**
   - Periksa apakah file target tercantum di `docs/locks/LOCKED_GLOBAL.md`.
   - Jika terkunci, **BERHENTI**, baca detail kunci, dan minta persetujuan eksplisit pengguna.

3. **Psychometric & SPK Sanity Check:**
   - Pastikan perubahan pada soal, vektor profesi, atau rumus `EngineService` / `ScoringService` menjaga keselarasan polaritas, rentang skala (`0.0–1.0` vs `0–100%`), serta bebas klaim pseudo-ilmiah.
   - Rujuk `ai_asesmen/knowledge_base/kb_master.json` (`KB-PSY-*` dan `KB-SPK-*`).

4. **Privacy, UU PDP & PII Gate (`KB-LAW-*` & `KB-SEC-*`):**
   - Pastikan **nol PII** (nama, NIS/NISN, NIK, NIP, email, WA, alamat) dikirim ke LLM API eksternal.
   - Pastikan pemrosesan data siswa/anak menyertakan persetujuan orang tua/wali dan hak keberatan atas pemrofilan otomatis.
   - Pastikan tidak ada rahasia (`.env`, `client_secret`, token) tersimpan di folder kode, Git, atau sinkronisasi cloud publik.

5. **Micro-Backup (Pencadangan Wajib):**
   - Sebelum mengedit file kode inti yang sudah ada, salin file asli ke `ai_asesmen/_archive/micro_backups/[nama_file]_[YYYYMMDD]_[HHMM].bak`.
   - Dilarang meletakkan file `.bak` di dalam folder aplikasi (`app/`, `resources/`, `routes/`).

6. **Post-Change Deterministic Audit:**
   - Setelah mengedit, wajib menjalankan `php -l` (untuk PHP), tes unit/fitur terkait, serta `python ai_asesmen/tools/asesmen_cli.py audit-all` sebelum melaporkan hasil.

## Pelaporan Wajib
Setiap kali melaporkan selesai memodifikasi kode, cantumkan secara ringkas bukti bahwa **6 poin Pre-Flight Checklist** telah dijalankan beserta hasil perintah verifikasinya.
