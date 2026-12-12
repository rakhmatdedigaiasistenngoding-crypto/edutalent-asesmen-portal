# MASTER SINTESIS KONSEP: SHIRO ASESMEN

Dokumen ini adalah hasil sintesis/peleburan dari 7 dokumen rangkuman sebelumnya (`rangkuman_01` hingga `rangkuman_07`). Ini merupakan "Kitab Suci" yang memuat rancang bangun utuh (Blueprint) dari ShiroAsesmen yang sesungguhnya.

## 1. Visi & Pendekatan Sistem
- **Fungsi Utama:** Sistem pendukung keputusan (SPK) untuk arah pendidikan dan profesi.
- **Sifat Wajib:** Non-diagnostik, Non-labeling, Dinamis, Reflektif. (Sistem tidak boleh menghakimi atau menutup jalur karir seseorang).
- **Target Mode:** Harus bisa membedakan keluaran (*output*) untuk Siswa SMP, SMA, Mahasiswa, dan Umum.

## 2. Arsitektur SPK (Engine Inti)
Sistem Penilaian Kecocokan Profesi (*Matching Engine*) harus menggunakan bobot matematis berikut:
1. **Trait (Karakter)**: Bobot 50%. (Menggunakan *Big Five* - 50 item pertanyaan).
2. **RIASEC (Minat)**: Bobot 30%.
3. **Environment (Lingkungan)**: Bobot 20%.

**Rumus Similarity Dasar:** `1 - |user - profesi|`

## 3. Aturan Pemotongan Skor (*Adjustment Logic*)
Setelah SPK menghitung skor awal di atas, skor tersebut **wajib** dikurangi/disesuaikan jika karakter pengguna tidak cocok dengan **15 Indikator Operasional Pekerjaan (I1-I15)** (seperti kerja lapangan, bising, suhu ekstrem, shift malam, dll).
- Maksimal pemotongan pengaruh adalah 15%.
- Pemotongan didasarkan pada *Critical Indicators* yang sudah dipetakan secara spesifik di `ProfessionEngine_LOCKED` (Misal: Pekerjaan Programmer memotong skor jika pengguna tidak tahan konsentrasi tinggi).

## 4. Struktur Data di Database
### A. Kamus Profesi (Tabel `professions`)
Selain nama profesi, database wajib mencatat atribut metadata: Aktivitas Inti, Karakter Aktivitas, Mode Komunikasi Dominan (Verbal/Tertulis), dan Modalitas.
### B. Klasifikasi Domain
Terdapat 16 Klaster Makro. Sistem harus mampu membaca klaster khusus seperti pekerjaan *Remote*, *Global*, dan *Kreator Independen*.

## 5. Komponen Instrumen Asesmen Lingkungan
Kuesioner untuk asesmen Lingkungan (Environment) **wajib** memiliki 6 Dimensi:
1. Struktur vs Fleksibilitas
2. Individu vs Kolaboratif
3. Stabil vs Dinamis
4. Tekanan Rendah vs Tinggi
5. Formal vs Santai
6. Lapangan vs Ruang Tertutup
*(Menggunakan 30 soal spesifik dengan skala Likert 1-5).*

## 6. Output & Intelligence Layer (UI Hasil)
- Sistem tidak boleh sekadar menampilkan angka kaku.
- **AI Explanation:** Harus ada penjelasan narasi yang dihasilkan oleh AI secara dinamis, di mana nadanya berubah tergantung pada selisih margin skor (apakah menang telak atau beda tipis).
- Output dibagi dalam layer: *Highlight* (Saran utama), *Detail* (Alternatif & saran adaptasi), dan *Reflektif* (Profil karakter umum).
