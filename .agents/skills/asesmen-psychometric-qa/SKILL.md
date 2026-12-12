---
name: asesmen-psychometric-qa
description: Prosedur pengujian SPK, validasi psikometri (reliabilitas, konsistensi, sensitivitas, mode singkat), audit fairness 4/5ths rule, dan pembuatan laporan QA visual HTML terisolasi ber-stempel waktu dengan anti-overwrite.
---

# Psychometric & SPK Quality Assurance (`asesmen-psychometric-qa`)

Skill ini mengatur verifikasi empiris dan deterministik atas mesin SPK, instrumen psikometrik, keadilan rekomendasi, serta tata kelola laporan pengujian.

## 1. Pilar Pengujian Wajib Sebelum Rilis Modul SPK/Asesmen
1. **Unit & Integration Math Verification:**
   - Verifikasi seluruh 4 modul (`trait`, `riasec`, `work_values`, `environment`) terhitung, tersimpan, dan ikut serta dalam simulasi skenario.
   - Uji polaritas setiap dimensi (skor tinggi pada item positif & skor terbalik pada item reflektif mengarah ke kutub yang sama dengan vektor profesi).
   - Uji **Mode Singkat (Trial/Cepat):** Dimensi tanpa item uji harus berstatus `null` dengan renormalisasi bobot, tidak boleh `0.0`.
   - Uji **Invariansi Skala & Kejelasan XAI:** Nilai `0.0–1.0` dan `0–100%` tidak tertukar; `ExplanationService` melaporkan bobot aktual.
2. **Validasi Psikometri Data Lapangan (Untuk Riset & Produksi):**
   - **Reliabilitas Internal:** Target *Cronbach's $\alpha \ge 0.70$* / *McDonald's $\omega \ge 0.70$* per sub-dimensi; *Corrected Item-Total Correlation* $\ge 0.30$.
   - **Deteksi Careless Responding:** Uji `checkValidity()` & `checkConsistency()` (Longstring, IRV, speeding, kontradiksi positif-reflektif).
   - **Kalibrasi IRT/CAT (Jika Diaktifkan):** Wajib $N \ge 500$ valid, memakai **GRM** per sub-dimensi, dan lulus uji *Differential Item Functioning (DIF)*.
3. **Fairness & Adverse Impact Audit (Mode Rekrutmen/Penempatan/ASN):**
   - Uji distribusi rekomendasi lintas segmen demografis untuk memastikan rasio pemilihan memenuhi **Aturan 4/5 ($\ge 0.80$)**.
4. **AI Privacy & Contract Test:**
   - Pastikan unit test memverifikasi payload ke `GeminiService` mengandung **0 PII** dan memiliki fallback deterministik saat API gagal.

## 2. Tata Kelola Laporan QA Visual HTML (`docs/testing/reports/`)
1. Simpan laporan hanya di `docs/testing/reports/` dengan nama `laporan_pengujian_[modul]_YYYYMMDD_HHMM_v[N].html`.
2. **Strict Anti-Overwrite:** Dilarang menimpa laporan lama.
3. Sertakan **Floating Mode Switcher** (`Diskusi`, `Formal`, `Ringkas`, `Cetak/PDF`) dan gunakan data sintetis/ter-pseudonimisasi (nol PII nyata).
