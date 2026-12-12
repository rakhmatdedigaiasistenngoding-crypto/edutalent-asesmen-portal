# MASTER DOKUMEN EKOSISTEM SHIROASESMEN (ULTIMATE ARCHITECTURE)

** Metadata Dokumen **
- **Versi:** 10.0 (Comprehensive SSoT)
- **Status:** LOCKED / MANDATORY REFERENCE
- **Penyusun:** Rakhmat Dedi G, M.Kom.
- **Pukul:** 01:15 WIB, 3 Mei 2026
- **Instansi:** Universitas Teknokrat Indonesia

---

## BAB I: IDENTITAS & FILOSOFI SISTEM

### 1.1 Latar Belakang & Urgensi Nasional
ShiroAsesmen dikembangkan sebagai respons terhadap fakta bahwa **87% mahasiswa Indonesia merasa salah jurusan** dan **62,5% berisiko mengalami hopelessness**. Sistem ini mentransformasi identifikasi potensi individu menjadi strategi karier dan pendidikan yang presisi.

### 1.2 Visi Person-Environment Fit
Visi utama adalah menciptakan keselarasan (fit) antara profil kognitif-afektif individu dengan tuntutan karier modern. Sistem ini mencakup navigasi mulai dari SMP, pemilihan jurusan SMA/SMK, hingga progresi karier vertikal.

---

## BAB II: MODE ASESMEN & USER JOURNEY

### 2.1 Tiga Mode Pilihan Asesmen
Sistem wajib menyediakan opsi durasi sebagai berikut:
1. **Mode TRIAL (20 Pertanyaan):** Quick Insight. Mengambil 2 item per domain secara stratified random.
2. **Mode CEPAT (40 Pertanyaan):** Akurasi Menengah. Ideal untuk skrining awal penjurusan di SMA.
3. **Mode FULL (176 Pertanyaan):** Standar Emas. Mencakup seluruh item bank (Karakter, Minat, Nilai, Lingkungan). Hanya mode ini yang menghasilkan Rapor Asesmen komprehensif.

### 2.2 Alur Pra-Asesmen
Sebelum tes dimulai, user wajib mengisi **Survei Aspirasi Awal**:
- Input Manual: "Cita-cita saat ini".
- Pemilihan Bidang Intuitif: Bidang yang dirasa paling diminati saat ini.
- **Tujuan:** Menghitung skor **Baseline Awareness** untuk dibandingkan dengan data objektif hasil tes.

---

## BAB III: ARSITEKTUR ALGORITMA (THE ENGINE)

### 3.1 Item Response Theory (IRT) & Aktivasi CAT
- **Cold Start Procedure:** Algoritma IRT tidak langsung aktif. Di tahap awal produksi, sistem menggunakan skoring konvensional.
- **Activation Trigger:** Dibutuhkan minimal **500 - 1000 hasil ujian valid** sebagai data training untuk menentukan parameter item (*Difficulty*, *Discrimination*).
- **Fase Aktivasi:** Setelah data training terpenuhi, sistem beralih ke **Computerized Adaptive Testing (CAT)** di mana soal disajikan secara dinamis berdasarkan probabilitas kemampuan laten ($\theta$).

### 3.2 Hibridisasi SPK (PM-SAW)
- **Profile Matching (PM) - 70%:** Memproses **Indikator Kritis** (Syarat Mutlak Profesi). Menghitung kesenjangan (GAP) profil siswa vs profil profesi.
- **Simple Additive Weighting (SAW) - 30%:** Memproses **Indikator Informatif** (Success Booster) dan Nilai Kerja. Menentukan peringkat probabilitas sukses.

### 3.3 Logika Percabangan Kontekstual (Branching Logic)
Indikator Informatif (seperti toleransi lingkungan I1-I15) berfungsi sebagai penentu jalur subspesialisasi:
- *Contoh:* Minat Tinggi di Kesehatan + Toleransi Darah Rendah = **Apoteker/Peneliti**.
- *Contoh:* Minat Tinggi di IT + Preferensi Individu Tinggi = **Freelance/Independent Dev**.

---

## BAB IV: DATABASE BANK INSTRUMEN (176 ITEM)

*Setiap modul menyertakan butir reflektif untuk deteksi fraud jawaban asal-asalan.*

### 4.1 Rincian Modul Pertanyaan
1. **Modul Karakter (50 Item):** Extraversion, Agreeableness, Conscientiousness, Emotional Stability, Openness. (Skala 1-5).
2. **Modul Minat RIASEC (54 Item):** Realistic, Investigative, Artistic, Social, Enterprising, Conventional. (Skala Ya/Tidak).
3. **Modul Nilai Kerja (36 Item):** Uang, Pengabdian, Status, Stabilitas, Otonomi, Kreativitas.
4. **Modul Lingkungan (36 Item):** 15 Indikator (I1-I15) termasuk Formalitas, Kolaborasi, dan Mobilitas.

---

## BAB V: KATALOG DOMAIN & PEMETAAN PROFESI

### 5.1 12 Domain Utama & Sub-Domain
Sesuai folder 'dokumen Chat gpt', sistem memetakan 12 domain utama:
1. **Teknologi, Teknik & Sistem:** Sub: Software, Hardware, AI, Game.
2. **Bisnis & Manajemen:** Sub: Finance, HRD, Business Dev.
3. **Kesehatan & Perawatan:** Sub: Medical, Pharma, Lab.
4. **Seni & Industri Kreatif:** Sub: Design, Content, Fashion.
5. **Pendidikan & Humaniora:** Sub: Teaching, Counseling, Research.
6. **Media & Komunikasi:** Sub: Journalism, Copywriting.
7. **Pertanian & Hayati:** Sub: Bio-tech, Agriculture.
8. **Hukum & Keadilan:** Sub: Advocate, Judiciary.
9. **ASN & Pelayanan Publik:** Sub: Bureaucracy, Diplomacy.
10. **Pariwisata & Hospitality:** Sub: Chef, Tour Guide.
11. **Keagamaan & Spiritual:** Sub: Spiritual Leadership.
12. **Transportasi & Logistik:** Sub: Pilot, Supply Chain.

### 5.2 Matriks Profesi, Syarat, & Gaji
Sistem menyajikan rekomendasi tidak terbatas, namun melakukan highlight **Top 3**.

| Profesi | RIASEC (Kritis) | Big Five (Kritis) | Gaji (Entry-Senior) | Vertikal |
| :--- | :--- | :--- | :--- | :--- |
| Software Engineer | I-R-C | High Consc. | 8jt - 35jt | CTO |
| Data Analyst | I-C-R | High Consc. | 7jt - 25jt | Data Lead |
| Dokter Bedah | I-S-R | High Emot. Stab.| 20jt - 80jt | Komite Medik|
| Content Creator | A-E-S | High Extrav. | 4jt - 100jt+ | Media Owner |

---

## BAB VI: MODUL WELL-BEING & KONSELING AI

### 6.1 Personalized Lifestyle & Skill Synergy (PLSS)
- **Jalur Sinergis:** Menyarankan hobi penguat skill (Informatika + DKV = UI/UX).
- **Jalur Regeneratif:** Menyarankan kegiatan pereda stres (Teknik + UKM Olahraga).
- **Update UKM Lokal:** Admin Institusi menginput data unit kegiatan secara manual di dashboard.

### 6.2 Chatbot Konseling & Eskalasi BK
- AI Gemini menggunakan **Socratic Questioning** (Reflexive Mirror).
- Tombol **"Hubungi Guru BK"** otomatis jika:
    - Skor Emotional Stability < 20%.
    - Jawaban soal reflektif menunjukkan pola krisis.
    - Diskrepansi cita-cita vs hasil tes > 60%.

---

## BAB VII: PEMELIHARAAN & ROADMAP RISET

### 7.1 Mekanisme Mika (Adaptive Inventory)
AI Vertex melakukan audit tahunan untuk pergeseran kebutuhan skill dan estimasi gaji.

### 7.2 Pemetaan Potensi Daerah
Fitur masa depan untuk menghubungkan SDM lokal dengan cluster industri regional.

### 7.3 Character Computing
Implementasi *Video-based Gait Analysis* untuk validasi kepribadian non-invasif.

---

**Status:** FIXED. Digunakan sebagai acuan mutlak tahap implementasi kode.
