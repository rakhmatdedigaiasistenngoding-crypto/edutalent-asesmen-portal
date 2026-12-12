# 02. Metode & Teknik SPK, Deteksi Validitas Respons, Fairness, dan XAI

Dokumen ini mengatur desain matematis mesin pengambil keputusan (**SPK / MCDM**), teknik penyaringan kualitas respons, audit keadilan algoritmik, dan arsitektur AI generatif yang dapat dipertanggungjawabkan secara matematis.

---

## 1. Evaluasi Komparatif Metode MCDM untuk Asesmen Bakat-Karakter

| Metode | Prinsip Matematis | Kelebihan | Kelemahan & Jebakan Jika Salah Pakai | Rekomendasi Penggunaan di Platform |
| :--- | :--- | :--- | :--- | :--- |
| **Profile Matching (GAP)** | Menghitung selisih $g = x_j - t_j$ lalu memetakan $g$ ke bobot utilitas; memisahkan *Core Factor* (CF) & *Secondary Factor* (SF). | Intuitif bagi pengguna awam/HR; membedakan syarat inti vs pendukung. | 1) Kuantisasi `round()` memicu *cliff effect*.<br>2) Tabel GAP asimetris (`+1 > -1`) **keliru untuk trait bipolar** (Big Five/RIASEC/Env). | Pakai **Continuous Symmetric Fit** untuk trait bipolar; gunakan **Asymmetric Fit** hanya pada indikator kompetensi/kemampuan di mana surplus memang menguntungkan. |
| **Simple Additive Weighting (SAW)** | Normalisasi matriks keputusan $r_{ij}$ (*benefit*: $x_{ij}/\max x_j$, *cost*: $\min x_j/x_{ij}$) lalu $V_i = \sum_{j=1}^m w_j r_{ij}$ dengan $\sum w_j = 1$. | Transparan, cepat, linear, mudah dijelaskan (XAI). | Menamakan rumus jarak `1 - |u - t|` tak berbobot sebagai "SAW" adalah salah kaprah matematis. | Sah bila memakai bobot eksplisit per kriteria ($w_j$) dan normalisasi arah *benefit/cost* atau kesesuaian target yang terdefinisi jelas. |
| **TOPSIS** | Menentukan kedekatan relatif $C_i = \frac{D_i^-}{D_i^+ + D_i^-}$ terhadap solusi ideal positif ($A^+$) dan negatif ($A^-$). | Menangani jarak multi-dimensi secara geometris tanpa kuantisasi diskret; stabil untuk pemeringkatan ribuan posisi/profesi. | Membutuhkan definisi solusi ideal negatif yang cermat pada data berbasis profil target. | Sangat kuat untuk mode **Penempatan/Rekrutmen Karyawan & ASN** ketika membandingkan puluhan kandidat terhadap beberapa jabatan (atau sebaliknya). |
| **AHP / BWM** | Menurunkan vektor bobot kriteria $w_j$ melalui perbandingan berpasangan (*pairwise comparison*) + uji konsistensi ($CR < 0.10$). | Menghindari penentuan bobot kriteria secara asal (*arbitrary weighting*) lewat konsensus pakar/HR. | Tidak efisien jika dipakai langsung di runtime per peserta. | Gunakan secara **offline/konfigurasi** oleh panel pakar (psikolog/HR/BK) untuk menetapkan bobot SPK resmi per segmen di tabel `spk_configs`. |
| **Weighted Cosine & Euclidean Fit** | Mengukur keselarasan arah vektor (*Cosine*) dan besaran (*1 - Weighted Normalized L1/L2 Distance*). | Mempertahankan kontinuitas [0, 1], menangkap pola bentuk profil (*shape*) sekaligus kedekatan tingkat (*elevation*). | *Cosine* murni mengabaikan magnitudo jika semua skor rendah merata; *L1/L2* murni tidak membedakan pola bentuk. | **Kombinasi terbaik** untuk pencocokan profil minat/kepribadian multidimensi (mis. 60% Weighted L2/L1 Proximity + 40% Cosine Profile Shape). |

---

## 2. Spesifikasi Matematis Engine SPK yang Sah (Standar Platform)

### 2.1 Normalisasi & Penanganan Polaritas
- Setiap skor item positif skala Likert $[1, 5]$ dipetakan ke $[0.0, 1.0]$ dengan $s = (x - 1) / 4$.
- Item reflektif (*reverse-scored*) wajib dibalik lebih dulu: $x_{\text{rev}} = 6 - x$, baru dirata-ratakan pada sub-dimensinya.
- **Aturan Wajib Polaritas:** Setiap sub-dimensi pada bank soal, vektor profesi, label UI, dan prompt AI harus mendefinisikan kutub `0.0` dan `1.0` secara identik dalam satu kamus master (*Trait & Dimension Dictionary*).

### 2.2 Penanganan Dimensi Tak Teruji pada Mode Singkat
Jika peserta mengambil Mode Trial (20 soal) atau Mode Cepat (40 soal) dan ada sub-dimensi $j$ dengan jumlah item terjawab $n_j = 0$:
- Nilai sub-dimensi tersebut **WAJIB bernilai `null`** (bukan `0.0`).
- Perhitungan skor kecocokan hanya menjumlahkan kriteria $j \in \mathcal{M}_{\text{valid}}$ dengan **renormalisasi bobot**:
  $$w'_j = \frac{w_j}{\sum_{k \in \mathcal{M}_{\text{valid}}} w_k}$$
- Laporkan pula metrik **Coverage Ratio** ($|\mathcal{M}_{\text{valid}}| / |\mathcal{M}_{\text{total}}|$) sebagai bagian dari tingkat keyakinan (*Confidence Level*).

### 2.3 Integrasi Indikator Lingkungan Kritis (I1–I15 / Dealbreaker Adjustment)
Untuk mencegah rekomendasi profesi yang bertentangan dengan toleransi fisik/psikis nyata (misalnya toleransi darah, kerja malam, ketinggian, isolasi sosial):
- Indikator kritis bekerja sebagai **penalti terukur** dengan batas atas jelas (*capped penalty*, misal maksimal $-15\%$ poin kecocokan) dan **alasan eksplisit yang ditampilkan** ke pengguna, bukan pemotongan diam-diam.

### 2.4 Aturan Re-Ranking Keputusan (`DecisionService`) yang Bermakna
Menambahkan konstanta skalar yang sama (seperti `stability * w`) ke seluruh alternatif **tidak mengubah urutan peringkat**. Agar mode preferensi (`stability` vs `exploration`) benar-benar bermakna:
- Mode **`stability`** memprioritaskan profesi/jalur dengan **risiko rendah** (varians historis kecil, *congruence* tinggi pada dimensi inti yang stabil, dan penalti ketidakpastian rendah).
- Mode **`exploration`** memberi ruang bagi alternatif ber-**growth potential** (kedekatan pada minat sekunder yang sedang naik trennya atau klaster bidang baru dengan jarak profil dekat).

---

## 3. Teknik Deteksi Kualitas Respons (*Careless Responding*)

Mengacu pada **Meade, A. W., & Craig, S. B. (2012)**, *Identifying careless responses in survey data*, *Psychological Methods*:
1. **Response Time / Speeding Check:** Catat waktu pengerjaan per item atau total sesi; rata-rata < **1,5–2,0 detik per butir** mengindikasikan *speeding* tanpa membaca soal.
2. **Longstring Index:** Mendeteksi deretan jawaban identik berturut-turut terpanjang (misalnya memilih `4` sebanyak $\ge 10$–$12$ soal beruntun meskipun melewati item reflektif).
3. **Intra-Individual Response Variability (IRV):** Simpangan baku antar-skor jawaban individu sebelum *reverse-scoring*; IRV mendekati `0` menandakan jawaban datar (*straight-lining*).
4. **Consistency / Psychometric Antonyms Check:** Pasangan item positif dan reflektif pada sub-dimensi yang sama tidak boleh sama-sama bernilai ekstrem searah (mis. skor $\ge 4$ pada keduanya secara berulang).
5. **Tindakan Sistem:** Jangan sekadar memblokir dengan pesan generik; tampilkan peringatan edukatif transparan, catat *validity flags* di metadata hasil, dan turunkan label *Confidence Level* bila pengguna tetap melanjutkan.

---

## 4. Audit Keadilan Algoritma (*Algorithmic Fairness*)

Untuk penggunaan di **Perusahaan (Rekrutmen/Penempatan)** dan **Instansi Pemerintah (ASN)**:
- **Four-Fifths Rule (Aturan 4/5 / 80% — EEOC Uniform Guidelines on Employee Selection Procedures, 1978):**
  $$\text{Impact Ratio} = \frac{\text{Selection Rate Kelompok B}}{\text{Selection Rate Kelompok Tertinggi}} \ge 0.80$$
  Jika rasio seleksi atau rasio rekomendasi suatu jalur jabatan/jurusan turun di bawah `0.80` antar kelompok gender, daerah, atau latar belakang sekolah, sistem wajib menandai peringatan *potential adverse impact* untuk ditinjau oleh Assessor/HR/Psikolog.
- **Protokol Anti-Bias Fitur:** Fitur sensitif (jenis kelamin, suku, agama, asal sekolah, status sosial-ekonomi) **dilarang keras** masuk sebagai variabel input dalam perhitungan skor SPK.

---

## 5. Arsitektur *Explainable AI (XAI)* & LLM yang Terkendali

Mengacu pada **NIST AI Risk Management Framework (NIST AI RMF 1.0, 2023)** (*Govern, Map, Measure, Manage*):
1. **Grounded Narrative Generation (Dilarang LLM Menghitung atau Mengarang Fakta):**
   - Seluruh angka kecocokan, faktor penentu teratas (*top positive contributors*), faktor penghambat (*gap contributors*), dan band keyakinan dihitung secara **deterministik** di PHP (`EngineService`, `ExplanationService`).
   - LLM (Gemini) hanya bertugas menyusun narasi komunikatif berdasarkan ringkasan terstruktur tersebut — dengan **0 PII** di dalam prompt.
2. **Transparansi Bobot:** Penjelasan faktor wajib mencerminkan bobot aktual konfigurasi segmen yang dipakai pada saat asesmen dijalankan.
3. **Human-in-the-Loop:** Di seluruh tampilan hasil untuk rekrutmen, penjurusan, maupun konseling, sistem menyertakan pernyataan bahwa hasil adalah **pendukung keputusan**, bukan keputusan final otomatis.

---

## 6. Perbedaan Matematis: Rekomendasi Individu vs Penempatan Posisi Massal (*Batch Placement*)

Dalam skala masif, kebutuhan siswa/umum berbeda secara matematis dengan kebutuhan HR perusahaan, BUMN, instansi ASN, maupun penempatan kuota jurusan SMK:

1. **Rekomendasi Individu (*Top-N Multi-Criteria Ranking*):**
   - Cocok untuk siswa, mahasiswa, dan masyarakat umum yang mengeksplorasi pilihan pribadi tanpa batasan kuota.
   - Engine mengurutkan alternatif berdasarkan skor kecocokan tertinggi (`Hybrid Continuous Fit + SAW/TOPSIS`).
2. **Penempatan Posisi Massal Berkuota (*Capacitated Assignment Problem*):**
   - Pada **penempatan posisi karyawan**, **rotasi/mutasi talenta ASN**, atau **penempatan konsentrasi keahlian SMK berkuota**, mengurutkan *Top-1* tiap individu akan menyebabkan puluhan orang menumpuk di satu posisi populer sementara posisi lain kosong.
   - **Solusi Matematis Baku:** Gunakan **Capacitated Linear Sum Assignment / Algoritma Hungarian (Kuhn-Munkres) / Integer Linear Programming (ILP)**:
     $$\max \sum_{i=1}^{N} \sum_{j=1}^{M} S_{ij} x_{ij}$$
     dengan kendala setiap peserta $i$ ditempatkan tepat pada satu posisi ($\sum_{j=1}^M x_{ij} = 1$), jumlah peserta pada posisi $j$ tidak melebihi kuota ($\sum_{i=1}^N x_{ij} \le c_j$), dan hanya mengizinkan penempatan jika skor memenuhi ambang kelayakan minimum (*minimum competency floor*, $S_{ij} \ge \tau_{\min}$) — tetap dengan persetujuan akhir oleh HR/Assessor (*Human-in-the-Loop*).
