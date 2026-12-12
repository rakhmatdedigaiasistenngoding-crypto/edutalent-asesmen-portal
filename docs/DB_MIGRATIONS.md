# Database Migrations Log (`docs/DB_MIGRATIONS.md`)

Setiap perubahan skema database (DDL) dan migrasi data master (DML) **WAJIB** dicatat di sini beserta query SQL produksi dan skrip *rollback*-nya sebelum dieksekusi.

---

## Rencana Migrasi Mendatang (Draft — Belum Dieksekusi)

1. **`assessment_results`:** Penambahan kolom `input_work_values` (JSON nullable untuk kompatibilitas historis), `validity_flags` (JSON), dan `tenant_id` (indexed FK).
2. **`tenants` & `assessment_profiles`:** Tabel konfigurasi multi-tenant dinamis (segmen sekolah/kampus/umum/perusahaan/ASN, branding, jurusan/jabatan lokal, bobot SPK).
3. **`user_consents`:** Tabel pencatatan persetujuan UU PDP (kebijakan privasi, persetujuan orang tua/wali untuk usia <18 thn, opt-in riset, status pencabutan).
4. **`audit_logs`:** Tabel *append-only* untuk jejak akses/ekspor/hapus data hasil asesmen.
5. **`institution_profiles`:** Tabel profil induk multi-institusi (`university`, `school_smp`, `school_sma`, `school_smk`, `corporate`, `government`, `organization`) terhubung ke `tenants.id` — menyimpan identitas resmi, visi-misi, status akreditasi institusi, kontak, dan metadata JSON terverifikasi.
6. **`institution_knowledge_items`:** Tabel butir pengetahuan terstruktur lintas institusi (mendukung Edisi Standard, `campus_showcase` Lite, dan RAG Chatbot Enterprise).

```sql
-- Draft DDL (Belum Dieksekusi ke DB Produksi — Saat ini masih menggunakan SSoT JSON: platform_core/ssot/institutions_kb_v1.json)
CREATE TABLE institution_profiles (
  id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  tenant_id BIGINT UNSIGNED NULL,
  institution_code VARCHAR(64) NOT NULL UNIQUE,
  institution_type ENUM('university','school_smp','school_sma','school_smk','corporate','government','organization') NOT NULL,
  official_name VARCHAR(200) NOT NULL,
  short_name VARCHAR(64) NULL,
  nickname VARCHAR(120) NULL,
  motto VARCHAR(255) NULL,
  website_url VARCHAR(255) NULL,
  institutional_accreditation VARCHAR(255) NULL,
  vision_text TEXT NULL,
  mission_json JSON NULL,
  metadata_json JSON NULL,
  is_active TINYINT(1) NOT NULL DEFAULT 1,
  verified_at DATE NOT NULL,
  created_at TIMESTAMP NULL,
  updated_at TIMESTAMP NULL,
  INDEX idx_inst_type_active (institution_type, is_active),
  INDEX idx_inst_tenant (tenant_id)
);

CREATE TABLE institution_knowledge_items (
  id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  institution_id BIGINT UNSIGNED NOT NULL,
  category ENUM('program_studi','akreditasi','peringkat','prestasi','ukm_organisasi','komunitas','fasilitas','beasiswa','jalur_pendaftaran','program_unggulan','keunggulan_marketing','faq') NOT NULL,
  sub_category VARCHAR(80) NULL,
  title VARCHAR(255) NOT NULL,
  summary_text TEXT NOT NULL,
  detail_json JSON NULL,
  related_prodi_keys JSON NULL,
  related_riasec_codes JSON NULL,
  source_url VARCHAR(500) NULL,
  display_order INT NOT NULL DEFAULT 0,
  is_published TINYINT(1) NOT NULL DEFAULT 1,
  verified_at DATE NOT NULL,
  created_at TIMESTAMP NULL,
  updated_at TIMESTAMP NULL,
  CONSTRAINT fk_iki_institution FOREIGN KEY (institution_id) REFERENCES institution_profiles(id) ON DELETE CASCADE,
  INDEX idx_iki_inst_cat (institution_id, category, is_published)
);

-- Rollback Draft:
-- DROP TABLE IF EXISTS institution_knowledge_items;
-- DROP TABLE IF EXISTS institution_profiles;
```

*(Catatan: Eksekusi migrasi wajib mengikuti skill `asesmen-db-safe` dan 3-Gate Audit).*
