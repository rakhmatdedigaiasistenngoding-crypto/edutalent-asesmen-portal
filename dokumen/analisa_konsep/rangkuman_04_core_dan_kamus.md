# Rangkuman 04: Sistem Inti (CORE) & Kamus Profesi
**Sumber File:**
1. `Gpt_Assesmen_CORE_v05_LOCKED.txt`
2. `Gpt_Assesmen_KamusProfesi_v03a_LOCKED.txt`

## Intisari Konsep
Dua dokumen ini adalah fondasi paling absolut (*Ground Truth*) dari ShiroAsesmen. Jika ada kode yang menyimpang dari dokumen ini, maka harus dicatat sebagai *Tech Debt* (Hutang Teknis).

### 1. Filosofi & Engine Inti (CORE)
- **Sifat:** Non-diagnostik, Non-labeling, Dinamis & Reflektif. (Ini membenarkan penggunaan *Ipsative Scoring* yang kita bahas sebelumnya).
- **Komponen SPK Hybrid:**
  1. Big Five (50 item pertanyaan).
  2. RIASEC.
  3. Modul Kondisi & Operasional (**15 Indikator** seperti Outdoor, Bising, Darah/Luka, dll).
  4. Bobot perhitungan Domain 50:50.
- **Logika Penyesuaian (*Adjustment Logic*):** 15 Indikator Operasional digunakan untuk *menurunkan* atau *menyesuaikan* kecocokan profesi dengan aturan ketat:
  - Maksimal skor hanya boleh turun 1 tingkat kategori.
  - Maksimal pengaruh total penyesuaian hanya 15%.
  - Maksimal hanya ada 2 indikator kritikal per profesi.
- **Target Pengguna (User Mode):** Sistem harus membedakan output untuk Siswa SMP, SMA/SMK, Mahasiswa, dan Umum.

### 2. Struktur Database Kamus Profesi
Dokumen Kamus Profesi tidak menyimpan nilai/angka bobot, melainkan menyimpan **Atribut (Metadata)** dari setiap pekerjaan. Atribut wajib yang harus ada di database untuk setiap profesi:
1. **Aktivitas Inti** (Deskripsi ringkas).
2. **Karakter Aktivitas** (Maksimal 3: Analitis, Kreatif, Sosial, Teknis, Fisik, Administratif, Lapangan, Digital, Artistik, Riset, Spasial).
3. **Lingkungan Umum** (Dalam/Luar Ruangan, Campuran, Mobile, Remote).
4. **Modalitas Aktivitas Dominan** (Visual, Auditori, Kinestetik, dll).
5. **Mode Komunikasi Dominan** (Verbal Interaktif, Non-Verbal, Tertulis, dll).

### Keterkaitan dengan Rangkuman Sebelumnya
Jika Rangkuman 03 mengatur nama-nama kategorinya, Rangkuman 04 ini mengatur isi perut dari setiap profesi dan bagaimana mesin matematika (SPK) menghitung nilainya. Dokumen ini juga mengatur bahwa profesi seperti MUA (Visual, Sensorik), Atlet Esport (Simbolik, Digital), dan Perfumer diakui setara dengan profesi formal.
