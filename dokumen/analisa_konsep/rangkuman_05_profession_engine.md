# Rangkuman 05: Logika Mesin Profesi (ProfessionEngine)
**Sumber File:** `Gpt_Assesmen_ProfessionEngine_v01_LOCKED` sampai `v05_LOCKED`

## Intisari Konsep
Seri dokumen *ProfessionEngine* ini tidak melakukan perhitungan psikologis, melainkan bertugas sebagai jembatan yang menghubungkan **Profesi** dengan **15 Indikator Operasional (I1-I15)** yang telah dibahas di Rangkuman 04.

### 1. Pemetaan Indikator Operasional
Dari 5 file yang ada, sistem telah memetakan 5 Domain awal:
1. **Kesehatan:** (Dokter Umum, Spesialis, Perawat, dll). Contoh: *Critical* = I6 (Darah/Luka), I15 (Situasi Darurat).
2. **Teknik & Rekayasa:** (Programmer, Civil Engineer, dll). Contoh: Programmer *Critical* = I14 (Konsentrasi), I15 (Tekanan). Civil Engineer Site *Critical* = I1 (Outdoor), I12 (Mobilitas).
3. **Sains & Riset:** (Lab Researcher, Field Researcher).
4. **Bisnis & Manajemen:** (Entrepreneur, Sales, HR, Akuntan).
5. **Pendidikan:** (Guru PAUD, Dosen, Asesor).

### 2. Aturan Kritis (Critical vs Informative)
Setiap profesi dipetakan dengan dua jenis indikator:
- **Critical (Maksimal 2):** Ini adalah indikator yang akan "memotong skor" pengguna jika pengguna tidak tahan dengan kondisi tersebut. (Sesuai aturan *Adjustment Logic* di dokumen CORE).
- **Informative:** Indikator tambahan yang hanya akan ditampilkan sebagai teks penjelasan/peringatan di UI, tetapi **tidak memengaruhi** pengurangan skor matematis sama sekali.

### Keterkaitan dengan Rangkuman Sebelumnya
Dokumen ini adalah "Daftar Aturan" (*Rulebook*) yang harus digunakan oleh *EngineService* saat melakukan penyesuaian skor. Jika di Rangkuman 04 disebutkan bahwa skor maksimal bisa dipotong 15% berdasarkan indikator operasional, maka Rangkuman 05 ini memberikan daftar pasti "Indikator mana yang memotong skor profesi A, dan mana yang memotong skor profesi B".
*(Catatan Hutang Teknis: Saat ini tabel mapping I1-I15 per profesi belum ada di struktur database seeders)*.
