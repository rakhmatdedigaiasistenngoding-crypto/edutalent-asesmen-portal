# 08. Basis Pengetahuan Profil Mitra & Institusi (`Kampus / Sekolah / Lembaga`)

Dokumen ini menjadi **Lapisan 1 (Human-Readable)** untuk penyimpanan informasi resmi kampus, sekolah, perusahaan, maupun organisasi mitra yang dipasangkan dengan data terstruktur **Lapisan 2** pada [`platform_core/ssot/institutions_kb_v1.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/institutions_kb_v1.json) dan spesifikasi tabel relasional di [`docs/DB_MIGRATIONS.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/docs/DB_MIGRATIONS.md).

> **Prinsip Anti-Halusinasi Pemasaran (`KB-MKT-01`):** Seluruh klaim akreditasi, program studi, peringkat, prestasi, beasiswa, dan organisasi kemahasiswaan **wajib** merujuk sumber resmi institusi yang terverifikasi beserta tanggal pengecekannya (`verified_at`). Dilarang mengarang prodi, peringkat, atau angka promosi.

---

## 1. Arsitektur Penyimpanan Pengetahuan Institusi (3 Tingkatan Produk)

1. **Edisi Lite (Statis Zero-CDN):** Profil institusi terkurasi diambil selektif dari `institutions_kb_v1.json` hanya untuk edisi bermerek (mis. `edutalent_lite_teknokrat.html` atau `edutalent_lite_smk_budikarya.html`) melalui konfigurasi `campus_showcase`, **tanpa membocorkan satu byte pun ke edisi Polos**.
2. **Edisi Standard (Laravel Multi-Tenant DB):** Data disimpan pada tabel generik **`institution_profiles`** dan **`institution_knowledge_items`** (terhubung ke `tenants.id`) sehingga satu skema database mampu menampung banyak kampus, SMP/SMA/SMK, perusahaan, maupun instansi pemerintah.
3. **Edisi Enterprise (RAG Chatbot & Konseling):** Butir pada `institution_knowledge_items` (termasuk pemetaan `related_riasec_codes` dan `related_prodi_keys`) menjadi konteks terkurasi (*grounded*) saat asisten memberi rekomendasi UKM, prodi, jalur beasiswa, dan prospek lulusan.

---

## 2. Profil Lengkap Terverifikasi: Universitas Teknokrat Indonesia (`uti_teknokrat`)

*Terverifikasi langsung dari situs resmi `teknokrat.ac.id`, `quality.teknokrat.ac.id`, `spmb.teknokrat.ac.id`, `kemahasiswaan.teknokrat.ac.id`, dan `pascasarjana.teknokrat.ac.id` pada **7 Desember 2026**.*

### A. Identitas & Visi-Misi
- **Nama Resmi:** Universitas Teknokrat Indonesia (**UTI**) — *Kampus Sang Juara* (`ASEAN's Best Private University`)
- **Motto:** *Disiplin, Bermutu, Kreatif, dan Inovatif*
- **Cikal Bakal Berdiri:** 19 Februari 1986 (*Kursus dan Bimbingan Teknokrat*)
- **Rektor:** Prof. Dr. H.M. Nasrullah Yusuf, S.E., M.B.A.
- **Alamat:** Jl. Zainal Abidin Pagaralam No. 9-11, Labuhan Ratu, Kota Bandar Lampung, Lampung 35132
- **Kontak Resmi:** Telp `(+62721) 702022` | WhatsApp Layanan `6282279920145` / `6288268085279` | WA Beasiswa `0858-3051-2141`
- **Visi:** *"Menjadi universitas unggul yang berstandar internasional dan mampu berperan aktif dalam pembangunan bangsa melalui proses pendidikan, penelitian, dan pengabdian kepada masyarakat."*
- **Misi (4 Pilar):** (1) Pendidikan tinggi profesional; (2) Penelitian pengembangan IPTEK, seni & humaniora; (3) Pengabdian kepada masyarakat & inovasi berdampak nasional-global; (4) Kolaborasi nasional & internasional untuk pembangunan berkelanjutan.

### B. Status Akreditasi Institusi, Mutu & Internasional
- **Akreditasi Perguruan Tinggi (BAN-PT):** Status **Terakreditasi** (Instrumen BAN-PT 2.0, AQAF Compliance) berdasarkan **SK No. `600/SK/BAN-PT/Ak/2.0/PT/IX/2026`**, berlaku **22 September 2026 s.d. 22 September 2034** (melanjutkan capaian sebelumnya sebagai PTS pertama di Sumatera berakreditasi *Baik Sekali*).
- **Standar Mutu Internasional:** Tersertifikasi **ISO 9001:2015**.
- **Akreditasi Internasional Program Studi (7 Prodi):**
  - **ACQUIN (Jerman) — *Unconditional Accreditation* (Penuh Tanpa Syarat, berlaku 6 tahun, rilis Sept 2026):** `S1 Sastra Inggris`, `S1 Pendidikan Bahasa Inggris`, `S1 Manajemen`, dan `S1 Akuntansi`.
  - **IABEE (Keteknikan & Komputasi):** `S1 Informatika`, `S1 Sistem Informasi`, dan `S1 Teknik Elektro` (*Provisional*).

### C. Daftar 14 Program Studi Resmi (`12 S1 + 2 S2`)

| Fakultas | Jenjang & Program Studi | Akreditasi Nasional | Akreditasi Internasional | Fokus Unggulan & Minat RIASEC |
| :--- | :--- | :--- | :--- | :--- |
| **FTIK** | **S1 Informatika** | Baik Sekali | **IABEE** | *AI/ML, Software & Data Engineering, Game Dev* (`I, R, C`) |
| **FTIK** | **S1 Sistem Informasi** | **Unggul** | **IABEE** | *Enterprise Systems, Business Intelligence, Data Science* (`I, C, E`) |
| **FTIK** | **S1 Teknologi Informasi** | Baik Sekali | — | *Cyber Security, Cloud & Network Infrastructure, IT Governance* (`R, I, C`) |
| **FTIK** | **S1 Teknik Elektro** | Baik Sekali | **IABEE** *(Prov.)* | *Power Systems, Energi Terbarukan, Kendali Otomatis* (`R, I`) |
| **FTIK** | **S1 Teknik Komputer** | **Unggul** | — | *Embedded Systems, IoT, Robotika & Otomasi Cerdas* (`R, I`) |
| **FTIK** | **S1 Teknik Sipil** | Baik Sekali | — | *Infrastruktur Berbasis TIK, Konstruksi Hijau, Kebencanaan* (`R, I, C`) |
| **FEB** | **S1 Manajemen** | Baik Sekali | **ACQUIN Jerman** *(Unconditional)* | *Digital Marketing, Keuangan, HR & Kewirausahaan* (`E, C, S`) |
| **FEB** | **S1 Akuntansi** | Baik Sekali | **ACQUIN Jerman** *(Unconditional)* | *Audit, Perpajakan, SIA & Keuangan Korporat* (`C, E, I`) |
| **FSIP** | **S1 Sastra Inggris** | B *(Setara Baik Sekali)* | **ACQUIN Jerman** *(Unconditional)* | *Linguistik, Penerjemahan, Public Speaking & Media Global* (`A, S, E`) |
| **FSIP** | **S1 Pendidikan Bahasa Inggris** | Baik Sekali | **ACQUIN Jerman** *(Unconditional)* | *TEFL Berbasis Teknologi, EdTech & Kurikulum* (`S, A, E`) |
| **FSIP** | **S1 Pendidikan Matematika** | Baik Sekali | — | *Pedagogi Matematika Inovatif & Media Pembelajaran Digital* (`I, S, C`) |
| **FSIP** | **S1 Pendidikan Olahraga** | Baik Sekali | — | *Sport Science, Kepelatihan, Manajemen Olahraga* (`R, S, E`) |
| **Pascasarjana** | **S2 Ilmu Komputer** *(Magister)* | **Unggul** *(SK LAM INFOKOM `009/2026`, 2026–2029)* | — | *RPL, Jaringan & Sistem Cerdas / AI, ICT Project Manager* (`I, R, C`) |
| **Pascasarjana** | **S2 Bahasa Inggris** *(Magister)* | Izin Resmi Kemendikbudristek *(27 Mei 2024; siklus akreditasi berjalan)* | — | *Sastra, Linguistik Terapan, Pendidikan B. Inggris Berbasis OBE* (`A, S, I`) |

### D. Peringkat & Rekognisi Global / Nasional (2025–2026)
1. **WURI 2026:** **Peringkat 1 Dunia** kategori *SDG and ESG-Based Responses* (Inovasi).
2. **AppliedHE ASEAN & Indonesia:** **PTS Terbaik #1 di ASEAN** kategori Riset (2025) dan jajaran **Top 10 PTS Indonesia** (#47 ASEAN edisi 2026).
3. **Webometrics (Februari 2026):** **PTS Terbaik ke-2 di Indonesia** kategori *Impact Rank*.
4. **4ICU UniRank 2026:** **Universitas Terbaik di Lampung**.
5. **UI GreenMetric 2025:** **PTS Terbaik di Sumatera Bagian Selatan (Sumbagsel)**.
6. **Peringkat Riset Indonesia 2026 (ITS Research Solution):** **PTS #1 Sumbagsel & LLDikti II**, peringkat **#88 Nasional** dari 571 perguruan tinggi (`1.928` publikasi & `11.899` sitasi periode 2021–2025).
7. **SciRank Global Scientist Index 2026:** **7 Dosen UTI masuk Top 5% Peneliti Dunia**.
8. **KSTI 2026 (Kemdiktisaintek):** **Tembus 4 Besar Nasional** meloloskan **21 produk inovasi** hilirisasi riset dosen & mahasiswa.
9. **Kemdiktisaintek 2026:** **Peraih Terbanyak ke-2 Nasional** Insentif Video Pembelajaran Berbasis Riset (4 dosen dari total 85 penerima nasional).

### E. Sorotan Prestasi Mahasiswa Terkini (2026)
- **Timnas & Olahraga:** Mahasiswi S1 Pendidikan Olahraga (Siti Novita Sari) dipanggil menjadi **Asisten Pelatih Kiper Timnas Indonesia U-17**; kontingen mahasiswa/alumni memborong puluhan medali **PORPROV Lampung X 2026** (termasuk cabang gulat oleh Ketua BEM FEB).
- **Teknologi, Siber & Rekayasa:** **Medali Emas** *International Innovation Expo 2026* (Teknik Sipil), **Juara Nasional** kompetisi keamanan siber *Rise The Ranger 2*, serta produk inovasi **DesaKita AI**, *Metaverse* pendidikan, dan **Smart Pellet Maker IoT** (CoE Smart Agriculture).
- **Bahasa, Budaya & Kreativitas:** **Juara 1 Nasional** *Newscasting* EFEST 2026 di UNDIP (Sastra Inggris), **Best Talent** & 3 gelar nasional *Putra Kebudayaan Nusantara 2026* (Informatika), dan **Juara Intelegensia** *Miss Beauty Indonesia 2026*.

### F. Ekosistem Kemahasiswaan (`44` Wadah Aktif: `4 BEM + 13 HIMA + 22 UKM + 5 Komunitas`)
- **BEM (4):** BEM Universitas, BEM FTIK, BEM FEB, BEM FSIP.
- **HIMA (13):** Informatika, Sistem Informasi, Teknologi Informasi, Teknik Komputer, Teknik Elektro, Teknik Sipil, Sistem Informasi Akuntansi, Akuntansi, Manajemen, Sastra Inggris, Pendidikan Bahasa Inggris, Pendidikan Matematika, Pendidikan Olahraga.
- **UKM (22):**
  - *Penalaran, Teknologi & Kewirausahaan:* `Teknokrat English Club`, `Programming`, `Animedia`, `Robotic`, `Entrepreneur`, `Teknokrat TV`.
  - *Olahraga & Bela Diri:* `Basket`, `Futsal`, `Bola Voli`, `Karate`, `Bulu Tangkis`, `Taekwondo`, `Pencak Silat`.
  - *Kerohanian:* `Islam Ar-Rahman`, `Christian Youth of Teknokrat`, `Katolik Lumine Christie`, `Hindu Dharma Teknokrat`.
  - *Seni, Budaya & Kepemimpinan:* `Paduan Suara`, `Band Teknokrat`, `Seni Tari`, `Duta Teknokrat`, `Resimen Mahasiswa`.
- **Komunitas (5):** `Teknokrat Roboboat`, `Mobil Listrik`, `Panahan`, `Sepak Bola`, `E-Sport`.

### G. Program Pengembangan Karakter & Internasionalisasi
- **Enrichment Track (Wajib SKPI 30 Poin Kredit):** Mahasiswa minimal mengikuti 2 *track* per semester (magang/pelatihan, penelitian, pengabdian, ormawa/kepanitiaan, kompetisi Puspresnas/internasional, hibah, kewirausahaan) hingga mengumpulkan **30 poin kredit** sebagai sertifikat pendamping ijazah (SKPI).
- **Teknokrat Global Connect (TGC):** Kursus singkat internasional 2 minggu (*tatap muka*) bersama peserta ASEAN, Asia, Australia, Eropa, & Amerika.
- **Fasilitas & Layanan Digital:** Gedung Maroon bercorak Siger Lampung, Gelanggang Mahasiswa Indoor Dr. H.M. Nasrullah Yusuf, Masjid Asmaul Yusuf, Lab Komputer Bisnis Digital/Robotika/Bahasa, **SPADA & MOOCs**, **e-Parent** (pantauan orang tua), **CoE**, **Juara Inbis**, **Layanan Disabilitas**, dan **CSIRT**.

### H. Jalur Pendaftaran (SPMB) & Beasiswa Resmi
- **6 Jalur S1 (`spmb.teknokrat.ac.id`):** Seleksi Reguler, **Jalur Nilai Rapor**, **Beasiswa Yayasan & Prestasi** (Atlet, Siswa Berprestasi, Tahfidz Qur'an), **Beasiswa KIP-Kuliah** *(formulir gratis/tidak berbayar)*, **Kelas Karyawan**, dan **Jalur RPL** (*Rekognisi Pembelajaran Lampau*).
- **2 Jalur S2 (`pascasarjana.teknokrat.ac.id`):** Magister Ilmu Komputer (`Unggul`) dan Magister Bahasa Inggris (Gelombang 1 Nov–Feb & Gelombang 2 Feb–Sept).

### I. Pilar Narasi & Pendekatan Pemasaran (*Consultative Enrollment Marketing* — Non-Lebay)
Pendekatan pemasaran pada edisi UTI dirancang **tanpa *hard-sell* atau klaim berlebihan**, berfokus pada konsultasi pendidikan berbasis kecocokan hasil asesmen:
1. **Mutu Diakui Dunia (*Fact-Backed Authority*):** 7 prodi mengantongi akreditasi internasional (ACQUIN Jerman & IABEE), kampus tersertifikasi ISO 9001:2015, dan peringkat #1 Dunia inovasi SDG/ESG WURI 2026.
2. **Pembinaan Menyeluruh & Siap Kerja:** Ekosistem 44 UKM/Komunitas/Ormawa + program wajib *Enrichment Track* (SKPI) mencetak juara nasional-internasional dan lulusan bertalenta industri.
3. **Akses Beasiswa & *Parent Trust Anchor*:** Tersedia Beasiswa KIP-Kuliah (gratis formulir), Beasiswa Yayasan/Atlet/Tahfidz, Jalur Nilai Rapor, serta portal **e-Parent** agar orang tua tenang memantau kemajuan studi.
4. **Konsultasi WhatsApp Terpersonalisasi (*Smart Faculty Routing*):** Di halaman hasil, peserta langsung diarahkan ke narahubung **FTIK / FEB / FSIP / Pascasarjana** atau **Beasiswa** dengan draf pesan WhatsApp otomatis berisi kode **RIASEC** dan prodi yang paling selaras (*Assessment-to-Advisor Bridge*).

### J. Direktori Narahubung (*Contact Person*) Resmi UTI
- **Sekretariat Informasi & SPMB (Gedung Utama A):** Telepon `(+62721) 702022` (Hunting) | WA Admin 1 `+62 822-7992-0145` | WA Admin 2 `+62 882-6808-5279` | WA Admin 3 `+62 857-0960-4066`
- **Narahubung Per Fakultas & Pascasarjana:**
  - **FTIK:** `+62 812-7811-5505`
  - **FEB:** `+62 815-3939-0065`
  - **FSIP:** `+62 823-8010-5115`
  - **Pascasarjana (S2):** `+62 822-7865-1992`
- **Narahubung Beasiswa (KIP-Kuliah & Yayasan):** `+62 858-3051-2141` (`https://linktr.ee/beasiswateknokrat`)
- **Media Sosial Resmi UTI:**
  - **Instagram Resmi Kampus:** `@teknokrat_official` (`https://www.instagram.com/teknokrat_official/`)
  - **Instagram Resmi PMB/SPMB:** `@pmbteknokrat` (`https://www.instagram.com/pmbteknokrat/`)
  - **TikTok Resmi:** `@teknokrat_university` (`https://www.tiktok.com/@teknokrat_university`)
  - **YouTube Resmi:** `Universitas Teknokrat Indonesia` (`https://www.youtube.com/@UNIVERSITASTEKNOKRATINDONESIA`)
  - **Facebook Resmi:** `teknokrat` (`https://www.facebook.com/teknokrat`)
  - **X / Twitter Resmi:** `@teknokrat_id` (`https://twitter.com/teknokrat_id`)

---

## 3. Profil Mitra Percontohan Sekolah: SMK Budi Karya Natar (`smk_budi_karya_natar`)

Digunakan pada profil [`kemitraan_uti_smk_budikarya.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/lite/profiles/kemitraan_uti_smk_budikarya.json) untuk PPDB SMP Kelas IX ke **4 Konsentrasi Keahlian SMK**:
- `tjkt_tkj` (Teknik Komputer dan Jaringan)
- `tm_pemesinan` (Teknik Pemesinan)
- `to_tkr` (Teknik Kendaraan Ringan)
- `to_tsm` (Teknik Sepeda Motor)
