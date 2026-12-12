# 06. Arsitektur Multi-Segmen Dinamis (1 Core Platform untuk Penggunaan Masif)

Dokumen ini merancang bagaimana **satu platform inti** mampu beradaptasi secara dinamis sesuai **profil pengguna, tujuan asesmen, konfigurasi institusi (*tenant*), modul instrumen, rumus SPK, dan aturan hukum** tanpa menduplikasi codebase.

---

## 1. Prinsip Desain: *Configurable Assessment Profile Engine*

Alih-alih membuat kode cabang per sekolah/kampus/perusahaan, seluruh perilaku dinamis dikendalikan oleh 3 entitas konfigurasi:
1. **`tenants` (Institusi / Segmen):** Jenis segmen (`school_smp`, `school_sma`, `school_smk`, `university`, `public`, `corporate_hr`, `government_asn`, `research`), branding (logo, warna, kop laporan PDF), daftar jurusan/konsentrasi/unit kerja lokal, serta kebijakan retensi & *consent*.
2. **`assessment_profiles` / `spk_configs` (Profil Konfigurasi Asesmen):** Menentukan modul yang aktif, mode tes yang diizinkan, vektor bobot kriteria ($\sum w_j = 1$), katalog target (jurusan / prodi / profesi umum / lowongan jabatan internal), serta gaya bahasa output.
3. **`competency_frameworks` (Kerangka Kompetensi Tambahan):** Memungkinkan perusahaan atau instansi ASN menyuntikkan kriteria kompetensi teknis/manajerial/SJT di luar 4 modul dasar (Big Five, RIASEC, Work Values, Environment).

---

## 2. Matriks Adaptasi Dinamis Lintas 6 Segmen Target

| Segmen Target | Tujuan Utama | Modul Instrumen Wajib | Katalog Target & Output SPK | Bahasa, Gaya & Aturan Khusus |
| :--- | :--- | :--- | :--- | :--- |
| **1. Sekolah (SMP / SMA / SMK Negeri & Swasta)** | Eksplorasi jati diri; pemilihan **Mata Pelajaran Pilihan** (SMA Kurikulum Merdeka) atau **Konsentrasi Keahlian** (SMK); rencana pasca-lulus (BMW: Bekerja, Melanjutkan, Wirausaha). | Big Five + RIASEC + Work Values + Environment *(opsional tambah minat akademik mapel)*. | **Target:** Konsentrasi Keahlian SMK / Klaster Mapel SMA / Prodi Vokasi & S1 / Klaster Profesi.<br>**Output:** Peta Minat, Rekomendasi Mapel/Jurusan Lokal Sekolah, Jalur Lanjut, Rapor BK. | Bahasa ramah remaja, non-label, **wajib consent orang tua/wali (<18 thn)**, dashboard Guru BK (rasio 1:150) & eskalasi konseling. |
| **2. Kampus (PTN / PTS)** | Evaluasi kecocokan prodi (*Reality Check*), perencanaan spesialisasi peminatan, pemetaan karier lulusan, dan sinergi aktivitas kampus (UKM/komunitas/magang). | Big Five + RIASEC + Work Values + Environment + Survei Aspirasi/Prodi saat ini. | **Target:** Bidang spesialisasi, profesi target lulusan, rekomendasi UKM/sertifikasi lokal kampus.<br>**Output:** *Skill Gap*, *Career Roadmap*, *Reality Check*. | Bahasa mahasiswa/dewasa muda, dukungan penulisan portofolio & bimbingan dosen wali/pusat karier (*Career Center*). |
| **3. Masyarakat Umum & *Career Switcher*** | Pemahaman potensi diri mandiri, eksplorasi jalur karier alternatif, *upskilling*, atau persiapan pindah bidang kerja. | Big Five + RIASEC + Work Values + Environment *(mode Trial/Cepat/Lengkap)*. | **Target:** 120+ Profesi lintas 12+ domain + opsi *Remote/Kreator Independen*.<br>**Output:** Skenario *what-if*, rencana aksi mandiri 3–6 bulan. | Boleh mode anonim (**0 PII wajib**), hasil portabel PDF/JSON, penafian jelas non-diagnostik. |
| **4. Perusahaan Swasta & BUMN (Rekrutmen & Penempatan)** | Penyaringan kesesuaian kandidat (*P-J/P-O Fit*), penempatan posisi tepat (*the right person in the right place*), dan identifikasi kebutuhan pembinaan tim. | **Wajib Diperluas:** 4 Modul Dasar (diutamakan Big Five + Work Values + Environment) **+ Modul Kompetensi Teknis / Situational Judgment Test (SJT) / Tes Kognitif**. | **Target:** Profil Jabatan Internal Perusahaan (*Job Profiles* hasil *job analysis* HR).<br>**Output:** Skor kecocokan multi-kriteria (TOPSIS/PM-SAW), *interview guide* bagi HR, *gap* adaptasi budaya kerja. | **Kritis (SIOP 2018 & UU 13/2003):** Minat & kepribadian saja **tidak sah** sebagai satu-satunya penentu rekrutmen. Wajib *Human-in-the-Loop*, *adverse impact audit* (4/5ths rule), & supervisi Psikolog STR/SILP jika berstatus psikotes formal. |
| **5. Instansi Pemerintah / ASN** | Pemetaan potensi & minat awal (*early talent profiling*), identifikasi kebutuhan pengembangan kompetensi (*learning path*), serta pendukung mobilitas/penempatan internal. | 4 Modul Dasar **+ Pemetaan Kompetensi Manajerial & Sosial Kultural (mengacu standar PermenPANRB 38/2017 & SJT ASN)**. | **Target:** Rumpun Jabatan Fungsional/Pelaksana/Struktural Instansi.<br>**Output:** Rekomendasi jalur pengembangan kompetensi & pemetaan awal kuadran potensi. | **Kritis (UU ASN 20/2023, PermenPANRB 19 & 20/2025, PerBKN 26/2019):** Diposisikan sebagai instrumen pemetaan/pendukung awal, **bukan pengganti Assessment Center BKN**. Kepatuhan SMKI PerBSSN wajib. |
| **6. Peneliti & Pengembang Instrumen** | Uji validitas konstruk (CFA), reliabilitas ($\alpha, \omega$), kalibrasi IRT/GRM ($N \ge 500$), dan audit DIF. | Data respons butir lengkap (Mode Normal) + waktu respons + *validity flags*. | **Output:** Dataset CSV/JSON ter-pseudonimisasi (`HMAC-SHA256`, **0 PII**). | Hanya data dengan `research_opt_in = true`; persetujuan etik riset bila dipublikasikan. |

---

## 2A. Arsitektur 3 Tingkatan Produk dari 1 Core SSoT (`Lite` / `Standard` / `Enterprise`)

Untuk mendukung penyebaran masif dari demo cepat hingga sistem institusi berfitur AI penuh tanpa duplikasi kode:

| Tingkatan Produk | Target Pengguna | Bentuk Luaran & Mesin | Fitur Kunci & Batasan |
| :--- | :--- | :--- | :--- |
| **1. Edisi Lite** | Demo cepat, siswa perorangan (SMP/SMA/SMK), acara PPDB/SPMB, masyarakat umum | **1 File HTML Statis** yang dikompilasi secara deterministik dari Master SSoT (`platform_core/ssot/`) + file `profile.json`. | *Zero-CDN*, *offline-ready*, rebrand *dual-slot* (Slot Kampus Mitra + Slot Sekolah Mitra, atau Mode Polosan Umum dengan kredit pengembang), *SPK Engine v11* JS berparitas 100% dengan Core, opsional *Google Sheet sync* (`null` default). |
| **2. Edisi Standard** | Sekolah (SMP/SMA/SMK), kampus, perusahaan/BUMN, instansi ASN | Aplikasi **1 Core Multi-Tenant (Laravel 13 + MySQL/PostgreSQL)** | RBAC penuh (Super Admin, Admin Tenant, Guru BK/HR/Assessor, Peserta), *parental consent* UU PDP, riwayat longitudinal, laporan PDF/Excel massal, XAI deterministik terstruktur, tanpa ketergantungan LLM. |
| **3. Edisi Enterprise** | Institusi/pengguna premium dengan pendampingan personal & konsultasi interaktif | Edisi Standard **+** Layanan AI Terintegrasi (*Grounded Intimate AI* + *RAG Chatbot*) | **(a) Narasi AI Personal & Intimate** yang menyesuaikan gaya komunikasi terhadap persona/usia peserta (*Zero PII* via AI Privacy Firewall); **(b) Chatbot Konsultasi Hasil** berbasis **RAG** yang merujuk hasil asesmen deterministik + data valid terkurasi (penelitian, survei pasar kerja, regulasi Kurikulum Merdeka/SNBP/SMK, tren karier). Tetap non-diagnostik (UU PLP 23/2022). |

---

## 3. Alur Eksekusi Dinamis (*Runtime Request Pipeline*)

```text
[1. Resolusi Tenant & Segmen]
    └─ Muat Tenant (Sekolah / Kampus / Perusahaan / Instansi / Publik) + AssessmentProfile
[2. Gerbang Consent & Privasi (UU PDP)]
    └─ Cek persetujuan kebijakan privasi (+ persetujuan wali bila usia < 18 thn)
[3. Pemilihan Mode & Instrumen Dinamis]
    └─ Muat modul sesuai segmen (+ SJT/Kompetensi untuk HR/ASN) & sampling terstratifikasi
[4. Pengumpulan Jawaban + Telemetri Kualitas]
    └─ Simpan skor butir, waktu per item, & metadata validitas
[5. Quality & Consistency Gate]
    └─ Hitung Speeding, Longstring, IRV, & Reflective Consistency Flags
[6. Scoring & Renormalisasi Bobot]
    └─ Normalisasi [0,1] (handle missing dimension pada mode singkat dengan null + renormalisasi)
[7. SPK Engine Dinamis]
    └─ Cocokkan terhadap Target Pool Tenant (Jurusan/Jabatan/120 Profesi) memakai bobot & penalti I1-I15
[8. Human-in-the-Loop & AI Privacy Firewall]
    └─ Kirim payload 0-PII ke LLM untuk narasi adaptif sesuai bahasa segmen; tandai review konselor/HR bila perlu
[9. Penyimpanan Terisolasi Tenant + Immutable Audit Log]
```
