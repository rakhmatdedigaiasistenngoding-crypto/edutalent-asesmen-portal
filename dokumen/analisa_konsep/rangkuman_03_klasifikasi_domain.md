# Rangkuman 03: Klasifikasi Bidang & Domain Profesi
**Sumber File:**
1. `Gpt_Assesmen_BidangProfesi_v07.txt`
2. `Gpt_Assesmen_KlasifikasiBidang_v02.txt`
3. `Gpt_Assesmen_v11a.txt`
4. `ProfessionEngine_v06.md`

## Intisari Konsep
Kelompok dokumen ini mengatur "pohon kategori" (Taksonomi) yang digunakan oleh SPK untuk mengklasifikasikan profesi. Terdapat evolusi dari pembagian yang sangat umum (5 klasifikasi) menjadi sangat rinci (16 Klaster Makro).

### 1. Evolusi Struktur Domain
- Awalnya hanya 5 Klasifikasi (`KlasifikasiBidang_v02`): Teknologi, ASN, Bisnis, Seni, Humaniora.
- Kemudian berkembang menjadi 12 Bidang Profesi (`BidangProfesi_v07`), meliputi tambahan seperti Pertanian, Hukum, Transportasi, Media, Pariwisata, dll.
- **Versi Terakhir (`v11a`):** Berkembang final menjadi **16 Klaster Makro**. Penambahan signifikan ada di klaster 13-16 yang mengakomodasi tren **Global, Remote, dan Kreator Independen** (seperti Pekerja Migran, Freelancer Digital, dll).

### 2. Aturan Penting untuk SPK (Sistem Pendukung Keputusan)
- **Tipe Peran:** Di dalam setiap domain, profesi tidak hanya disebut namanya (misal: Programmer), tapi harus ada *Tipe Peran*-nya (Praktisi, Pendidik, Manajer, Kreator).
- **Konteks Global:** Klaster kerja global/remote tidak memaksa pengguna ke jalur tersebut, melainkan SPK akan menambahkannya sebagai opsi/konteks (beserta risiko psikologisnya) jika hasil karakter pengguna cocok untuk bekerja jarak jauh atau di luar negeri.
- `ProfessionEngine_v06` dan `Blueprint` dalam format `.md` kosong dan hanya merujuk ke arsitektur utama.

### Keterkaitan dengan Rangkuman Sebelumnya
Jika Rangkuman 01 mengatur jalannya proyek secara umum, Rangkuman 03 ini mendefinisikan "Daftar Kategori" (Enum) yang nantinya harus ada di Database (tabel `domains` atau `clusters`). Dokumen ini memastikan SPK tidak ketinggalan zaman dengan memasukkan faktor *Remote Working*.
