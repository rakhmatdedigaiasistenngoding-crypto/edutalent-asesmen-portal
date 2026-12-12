# PROMPT KURASI DATA: Pemetaan Profesi, Kompetensi & Jalur Akademik
# Untuk Proyek ShiroAsesmen — Universitas Teknokrat Indonesia
# Versi: 1.0 | Status: AKTIF

---

## KONTEKS SISTEM

Kami sedang membangun sistem **Asesmen Mandiri Karakter "ShiroAsesmen"** untuk siswa SMA/SMK dan mahasiswa Universitas Teknokrat Indonesia (UTI). Sistem ini menganalisis karakter dan minat peserta menggunakan 4 modul psikometri:

1. **Big Five Personality** (Openness, Conscientiousness, Extraversion, Agreeableness, Emotional Stability)
2. **RIASEC** (Realistic, Investigative, Artistic, Social, Enterprising, Conventional)
3. **Work Values** (Stabilitas, Pencapaian, Kontribusi Sosial, Otonomi, Kreativitas, Keseimbangan Hidup)
4. **Preferensi Lingkungan Kerja** (Teknis vs Komunikasi, Mandiri vs Kolaboratif, Statis vs Dinamis, Low vs High Pressure, Formal vs Santai, Indoor vs Outdoor)

---

## TUJUAN DATA YANG DIKUMPULKAN

Sistem menampilkan hasil asesmen dalam **3 lapisan berurutan**:

```
[Karakter & Minat Peserta]
        ↓
    LAYER 1: BIDANG KARIER (Domain)
        ↓
    LAYER 2: JALUR AKADEMIK (SMA/SMK → Kuliah → Program Studi UTI)
        ↓
    LAYER 3: PROFESI-PROFESI di bidang tersebut
```

Kami membutuhkan data yang mengisi tiga layer tersebut.

---

## TUGAS YANG DIMINTA

### TUGAS 1: PEMETAAN 12 DOMAIN BIDANG → PROFIL KARAKTER & MINAT

Untuk masing-masing dari **12 domain bidang** di bawah ini, tentukan:
- Profil **Big Five** dominan yang cocok (5 nilai, skala 0.0–1.0)
- Profil **RIASEC** dominan (6 nilai, skala 0.0–1.0, urutan R-I-A-S-E-C)
- Profil **Work Values** dominan (6 nilai, skala 0.0–1.0)
- Profil **Lingkungan Kerja** dominan (6 nilai, skala 0.0–1.0)
- Deskripsi singkat bidang (max 2 kalimat)
- Kata kunci karakter yang paling menonjol (3–5 kata)

**12 Domain Bidang (dari BidangProfesi_v07):**
1. Teknologi, Teknik & Sistem
2. Kesehatan & Perawatan
3. Bisnis, Manajemen & Administrasi
4. ASN, Kedinasan & Layanan Publik
5. Seni, Desain & Industri Kreatif
6. Pendidikan & Pengembangan Manusia
7. Pertanian & Sumber Daya Alam
8. Transportasi & Mobilitas
9. Hukum & Peradilan
10. Pariwisata & Hospitality
11. Media & Jurnalistik
12. Keagamaan, Spiritual & Pembinaan Masyarakat

**Format output yang diinginkan (JSON array):**

```json
[
  {
    "id": "teknologi",
    "label": "Teknologi, Teknik & Sistem",
    "deskripsi": "Bidang yang berfokus pada perancangan, pembangunan, dan pemeliharaan sistem teknologi, perangkat lunak, dan infrastruktur.",
    "karakter_kunci": ["Analitis", "Teliti", "Logis", "Mandiri"],
    "profil": {
      "trait":       [0.85, 0.90, 0.40, 0.55, 0.80],
      "riasec":      [0.50, 0.90, 0.40, 0.25, 0.55, 0.80],
      "work_values": [0.75, 0.85, 0.35, 0.85, 0.80, 0.65],
      "environment": [0.20, 0.65, 0.75, 0.70, 0.30, 0.15]
    }
  }
]
```

---

### TUGAS 2: PEMETAAN PROFESI PER DOMAIN

Untuk setiap domain, buatkan **5–10 profesi** yang representatif. Untuk setiap profesi, sertakan:

- Nama profesi
- Domain induk
- Profil ideal Big Five, RIASEC, Work Values, Lingkungan (skala 0.0–1.0)
- Deskripsi aktivitas inti (1–2 kalimat)
- Kompetensi/skill utama yang dibutuhkan (**3–5 kompetensi spesifik**)
- Estimasi gaji di Indonesia (range dalam juta rupiah)
- Tingkat pendidikan minimum (SMA/SMK, D3, S1, S2, Profesi)

**Format output yang diinginkan (JSON array, satu entry per profesi):**

```json
[
  {
    "nama": "Software Engineer",
    "domain_id": "teknologi",
    "domain_label": "Teknologi, Teknik & Sistem",
    "deskripsi_aktivitas": "Merancang dan membangun sistem perangkat lunak skala besar, mulai dari desain arsitektur hingga implementasi dan pengujian.",
    "profil_ideal": {
      "trait":       [0.90, 0.90, 0.40, 0.60, 0.80],
      "riasec":      [0.30, 0.90, 0.50, 0.20, 0.50, 0.80],
      "work_values": [0.80, 0.90, 0.40, 0.90, 0.90, 0.70],
      "environment": [0.20, 0.70, 0.80, 0.80, 0.30, 0.20]
    },
    "kompetensi_utama": [
      "Pemrograman (Python, Java, JavaScript)",
      "Desain Algoritma & Struktur Data",
      "Pengujian Perangkat Lunak (Testing & Debugging)",
      "Pemahaman Arsitektur Sistem",
      "Version Control (Git)"
    ],
    "gaji_range": "8jt - 35jt",
    "pendidikan_minimum": "S1"
  }
]
```

---

### TUGAS 3: PEMETAAN KOMPETENSI → JALUR AKADEMIK

Ini adalah data yang paling kritis. Untuk setiap kompetensi utama yang muncul di Tugas 2, petakan:

**A. Jalur SMA/SMK** yang menghasilkan fondasi kompetensi tersebut:
- Mata pelajaran fokus di SMA (jika dari SMA)
- Kompetensi Keahlian di SMK yang relevan

**B. Jalur Perguruan Tinggi & Ekosistem Pendukung UTI:**
- Program studi S1/D3/Vokasi yang menghasilkan kompetensi tersebut.
- Identifikasi **Program Studi di Universitas Teknokrat Indonesia (UTI)** yang sesuai.
- Rekomendasikan **Unit Kegiatan Mahasiswa (UKM)** dan **Center of Excellence (CoE)** di UTI yang relevan dengan pengembangan skill untuk profesi/domain tersebut.

> **Informasi Lengkap Ekosistem Universitas Teknokrat Indonesia (UTI):**
> 
> **Fakultas & Program Studi:**
> 1. FTIK: S1 Informatika, S1 Sistem Informasi, S1 Teknik Elektro, S1 Teknik Sipil.
> 2. FEB: S1 Manajemen, S1 Akuntansi.
> 3. FSIP: S1 Sastra Inggris, S1 Pendidikan Bahasa Inggris, S1 Pendidikan Matematika, S1 Pendidikan Olahraga.
> 
> **Daftar Center of Excellence (CoE):**
> 1. CoE Metaverse (JUARAMETA) 2. CoE Artificial Intelligence (AI) & Machine Learning 3. CoE Software Development & Web Engineering 4. CoE Smart Agriculture & Internet of Things (IoT) 5. CoE Robotics and Automation 6. CoE Renewable Energy 7. CoE Entrepreneurship & Business Innovation 8. CoE Cyber Security 9. CoE Literature, Culture and Education (LCE) 10. CoE Sport Science 11. CoE Building Information Modeling (BIM) & Civil Engineering.
> 
> **Unit Kegiatan Mahasiswa (UKM) Utama:**
> - *Keahlian/Akademik:* UKM Pemrograman Komputer, Robotik, Entrepreneur, Teknokrat TV, English Club, Animedia.
> - *Seni/Komunitas:* UKM Tari, Duta Teknokrat, Paduan Suara, Band.
> - *Olahraga:* UKM Taekwondo, Silat, Esport, Basket, Futsal.
> - *Kerohanian:* UKM Islam AR-Rahman, Christian Youth, Katolik Lumine Christie, Hindu Dharma.

**Format output yang diinginkan (JSON array per domain):**

```json
{
  "domain_id": "teknologi",
  "jalur_akademik": [
    {
      "level": "SMA",
      "pilihan": [
        {
          "label": "SMA (Peminatan MIPA)",
          "fokus_mapel": ["Matematika Peminatan", "Fisika", "Informatika"],
          "kompetensi_dihasilkan": ["Logika Dasar", "Pemrograman Dasar", "Matematika Diskrit"]
        }
      ]
    },
    {
      "level": "SMK",
      "pilihan": [
        {
          "label": "SMK Teknik Komputer & Jaringan (TKJ)",
          "fokus_mapel": ["Administrasi Infrastruktur Jaringan", "Keamanan Jaringan"],
          "kompetensi_dihasilkan": ["Administrasi Jaringan", "Keamanan Siber Dasar"]
        },
        {
          "label": "SMK Rekayasa Perangkat Lunak (RPL)",
          "fokus_mapel": ["Pemrograman Berbasis Web", "Basis Data", "Desain Grafis"],
          "kompetensi_dihasilkan": ["Pemrograman Web", "Manajemen Database"]
        }
      ]
    },
    {
      "level": "Kuliah",
      "pilihan": [
        {
          "label": "S1 Teknik Informatika",
          "kompetensi_dihasilkan": ["Pemrograman Lanjut", "Kecerdasan Buatan", "Rekayasa Perangkat Lunak"],
          "tersedia_di_UTI": true,
          "catatan_UTI": "Salah satu prodi unggulan UTI dengan akreditasi Unggul"
        },
        {
          "label": "S1 Sistem Informasi",
          "kompetensi_dihasilkan": ["Analisis Bisnis", "Manajemen Database", "Pemrograman Terapan"],
          "tersedia_di_UTI": true,
          "catatan_UTI": ""
        },
        {
          "label": "S1 Ilmu Komputer",
          "kompetensi_dihasilkan": ["Algoritma & Komputasi", "Jaringan Komputer", "Keamanan Sistem"],
          "tersedia_di_UTI": false,
          "catatan_UTI": ""
        }
      ]
    }
  ]
}
```

---

## CAKUPAN OUTPUT YANG DIMINTA

Harap lengkapi data untuk **semua 12 domain** dengan ketentuan:
- Minimum **5 profesi per domain** (total minimum 60 profesi)
- Setiap domain memiliki pemetaan jalur akademik lengkap (SMA/SMK/Kuliah)
- Tandai dengan jelas mana program studi yang tersedia di UTI (`tersedia_di_UTI: true/false`)

---

## FORMAT PENGIRIMAN HASIL

Harap kirimkan hasil dalam **3 file JSON terpisah**:

1. **`data_domain_bidang.json`** — hasil Tugas 1 (profil 12 domain)
2. **`data_profesi_lengkap.json`** — hasil Tugas 2 (semua profesi per domain)
3. **`data_jalur_akademik.json`** — hasil Tugas 3 (pemetaan jalur pendidikan per domain)

Pastikan semua file dalam format **JSON valid** (dapat divalidasi di jsonlint.com).

---

## CATATAN PENTING

- **Skala nilai profil (0.0–1.0):** Nilai 1.0 = sangat dominan/krusial, nilai 0.0 = tidak relevan sama sekali. Nilai 0.5 = netral/sedang.
- **Urutan dimensi harus konsisten** (lihat urutan di Tugas 1 & 2).
- **Profesi tidak harus formal/bergelar** — termasuk profesi wirausaha, freelance, dan non-formal yang sah.
- **Hindari stigmatisasi** — tidak ada profesi yang lebih rendah dari yang lain.
- **Konteks Indonesia** — sesuaikan nama jurusan, gaji, dan jalur dengan sistem pendidikan Indonesia (SMA/SMK → D3/S1/Profesi).
- **Bahasa:** Gunakan Bahasa Indonesia yang baku dan mudah dipahami siswa SMA.

---

*Prompt ini dibuat untuk keperluan pengisian data sistem ShiroAsesmen. Output yang dihasilkan akan langsung diinjeksi ke dalam mesin rekomendasi berbasis SPK (Sistem Pendukung Keputusan) Hybrid PM+SAW.*
