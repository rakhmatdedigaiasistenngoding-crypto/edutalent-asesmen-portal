---
name: asesmen-db-safe
description: Prosedur aman untuk perubahan skema database (DDL), migrasi Laravel, pembaruan seeder SSoT bank soal/profesi, serta anonimisasi/pseudonimisasi dataset penelitian sesuai UU PDP No. 27 Tahun 2022.
---

# Database Safety, Multi-Tenant Isolation & Research Anonymization (`asesmen-db-safe`)

Skill ini wajib diaktifkan sebelum menyentuh migrasi, seeder data master, relasi antar-tabel, atau penarikan dataset riset.

## 1. Aturan Modifikasi Skema (DDL) & Migrasi
1. **Periksa Level Tabel (`AGENTS.md` Bagian 7):**
   - Tabel Level 1 (`questions`, `professions`, `spk_configs`, `competency_frameworks`) & Level 2 (`users`, `identities`, `assessment_results`, `user_consents`) membutuhkan **3-Gate Audit** dan ACC pengguna.
2. **Backup Sebelum Aksi:** Cadangkan database lokal (`ai_asesmen/_archive/releases/`) dan catat SQL migrasi + skrip *rollback* di `docs/DB_MIGRATIONS.md`.
3. **Idempotensi Seeder:** Pembaruan bank soal/kamus profesi melalui seeder (`database/data/*.json`) tidak boleh merusak referensi historis `assessment_results` (gunakan `updateOrCreate` berbasis kode/slug stabil, bukan `TRUNCATE` membabi buta bila ada FK aktif).
4. **Kompatibilitas SQLite ↔ MySQL/PostgreSQL:** Hindari sintaks spesifik satu vendor saja dan pastikan seluruh kolom PII & `tenant_id` terindeks dengan benar.

## 2. Protokol Ekstraksi Dataset Riset (Zero PII — UU PDP 27/2022)
Setiap ekspor data hasil asesmen untuk analisis statistik/psikometri (SPSS, R, Python, jurnal) **WAJIB**:
- Menghapus seluruh PII (`name`, `whatsapp`, `email`, `nis`, `nik`, `nip`, `ip_address`, `user_agent`).
- Mengganti ID subjek dengan *pseudonym hash* satu arah (`HMAC-SHA256` dengan salt rahasia terpisah).
- Memastikan hanya data subjek dengan status `consent_research = true` yang diekspor.
