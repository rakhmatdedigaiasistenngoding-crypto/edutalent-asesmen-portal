# Rangkuman 07: Sistem Pendukung Keputusan (SPK) & Implementasi V1
**Sumber File:** Folder `dokumen\konsep\Implementasi Sistem Asesmen Mandiri Karakter\sistem SPK\` (khususnya `STARTER_DEV_PROMPT_V1.md` dan log terkait).

## Intisari Konsep
Folder ini tidak berisi konsep teoritis psikologi, melainkan **Dokumen Transisi Teknis** yang digunakan untuk menjembatani teori besar dari Januari 2026 menjadi kode aplikasi Laravel nyata di bulan April 2026 (Versi 1 / MVP).

### 1. Formula Matematika SPK (Telah Diimplementasikan)
Dokumen `STARTER_DEV_PROMPT_V1` merumuskan cara penghitungan yang harus digunakan oleh aplikasi:
- **Rumus Similarity (Kemiripan):** `1 - |user - profesi|`
- **Rumus Nilai Akhir (Final Score):** `(trait × 0.5) + (riasec × 0.3) + (environment × 0.2)`
*(Catatan Audit: Rumus ini sudah berhasil dan akurat diimplementasikan secara persis di dalam `EngineService.php` kode saat ini).*

### 2. Tujuan Pengembangan V1 (MVP)
- Membangun aplikasi yang "ringan, cepat, dan bisa mengumpulkan data nyata".
- Fokus utamanya adalah struktur *backend* (Laravel), dan disarankan untuk menghindari *frontend* yang berat (seperti React SPA penuh).
- Harus menyimpan *logging* dari input, output, dan *feedback* pengguna untuk dianalisis sebagai bahan penelitian ke V2.

### Keterkaitan dengan Rangkuman Sebelumnya & Temuan Hutang Teknis
1. Di dokumen `Environment_Layer_v1.json` (di dalam folder ini), tertulis jelas bahwa **6 Dimensi Lingkungan** harus dibuat (indoor_outdoor, individual_team, dll). 
2. Ini memperkuat temuan di Rangkuman 06 bahwa kuesioner `QuestionSeeder` saat ini yang hanya memuat **3 dimensi lingkungan** adalah penyimpangan yang sangat signifikan, karena bahkan draf implementasi V1 saja menuntut 6 dimensi.
