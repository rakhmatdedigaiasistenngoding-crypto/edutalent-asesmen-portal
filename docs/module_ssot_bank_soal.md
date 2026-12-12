# Dokumentasi Modul: SSoT v12, Bank Soal Multi-Segmen & Cakupan Nasional (`docs/module_ssot_bank_soal.md`)

**Lokasi Modul:** `platform_core/ssot/`  
**Berkas Kanonik:** `dimensions_v12.json`, `questions_v12.json`, `pathways_national_v12.json`, `professions_v12.json`

---

## 1. Struktur Dimensi SSoT v12 (`dimensions_v12.json`)
- **23 Dimensi Inti (4 Modul Klasik):**
  - `riasec` (6 dimensi, bobot default `0.42`): Realistic, Investigative, Artistic, Social, Enterprising, Conventional.
  - `trait` (5 dimensi, bobot default `0.28`): Openness, Conscientiousness, Extraversion, Agreeableness, Emotional Stability.
  - `work_values` (6 dimensi, bobot default `0.15`): Stabilitas, Pencapaian, Kontribusi Sosial, Otonomi, Kreativitas, Keseimbangan Hidup.
  - `environment` (6 dimensi, bobot default `0.15`, seluruh kutub `0.0 <-> 1.0` selaras 100% dengan vektor profesi): Komunikasi vs Teknis (`env_teknis`), Mandiri vs Kolaboratif (`env_kolaboratif`), Dinamis vs Terstruktur (`env_terstruktur`), Tenang vs Target Ketat (`env_tekanan`), Santai vs Formal (`env_formal`), Indoor vs Outdoor (`env_outdoor`).
- **6 Dimensi Modul 5 Khusus Pelajar (`academic_pref`):**
  - Aktif untuk jalur `smp_to_smasmk`, `sma_to_kuliah`, dan `semua_jenjang` guna mengkalibrasi rekomendasi **SMA/MA vs SMK** dan klaster studi lanjut: `acad_vokasi_praktik`, `acad_stem_komputasi`, `acad_sains_hayati`, `acad_ekonomi_bisnis`, `acad_sosial_hukum`, `acad_seni_bahasa`.

---

## 2. Bank Soal Terkalibrasi Struktur & Multi-Segmen (`questions_v12.json`)
- **Total Butir:** **196 butir** (`184` butir inti + `12` butir Modul 5 Akademik/Vokasi).
- **Keseimbangan Psikometrik:** Setiap dimensi inti tepat memiliki **8 butir = 5 Positif + 3 Reflektif (37,5% Reflektif)** untuk mengendalikan *acquiescence bias*; setiap dimensi Modul 5 memiliki **1 Positif + 1 Reflektif**.
- **Anti-*Double-Barreled*:** Seluruh item disusun dalam klausa tunggal yang jelas sesuai kaidah DeVellis (2017).
- **5 Varian Bahasa Adaptif Segmen (`wording`):** `smp`, `sma`, `mahasiswa`, `pekerja`, `umum` — seluruh `196` butir disesuaikan konteksnya (pembedaan $\ge 169/196$ pada seluruh pasangan segmen).
- **Standardisasi Mode Ukur:**
  - `cepat`: `46` inti (`1P+1R` × 23) [+ `6` Modul 5 = **52 butir**] — ambang minimum sah secara psikometrik.
  - `standar`: `92` inti (`2P+2R` × 23) [+ `12` Modul 5 = **104 butir**] — rekomendasi utama siswa/umum.
  - `lengkap`: `184` inti (`5P+3R` × 23) [+ `12` Modul 5 = **196 butir**] — riset & pemetaan mendalam.
  - `simulasi`: `23` inti (`1` butir/dimensi) — dinonaktifkan secara *default*; hanya untuk demo kilat pameran dengan label non-keputusan.

---

## 3. Cakupan Jalur Pendidikan & Profesi Nasional Indonesia
- **`pathways_national_v12.json`:**
  - **34 Konsentrasi Keahlian SMK** mencakup **seluruh 10 Bidang Keahlian** resmi **Kepmendikbudristek No. 244/M/2024**.
  - **6 Klaster Mapel Pilihan SMA Fase F** (**Permendikbudristek No. 12/2024**) + **3 Jalur Madrasah (MA Akademik, MA Keagamaan, MAK)**.
  - **38 Program Studi Perguruan Tinggi (S1/D4/Politeknik/Sekolah Kedinasan)** yang terhubung ke **Kepmendikbudristek No. 345/M/2022 (Mapel Pendukung SNBP)**.
- **`professions_v12.json`:** **132 profesi** lintas **13 domain** termasuk sektor *Konstruksi, Energi, Tambang, Kemaritiman, & Kedinasan*, 100% bebas *hardcoding* institusi tertentu.
