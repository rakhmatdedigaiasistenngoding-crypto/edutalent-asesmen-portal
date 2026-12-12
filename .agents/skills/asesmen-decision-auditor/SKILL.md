---
name: asesmen-decision-auditor
description: Auditor keputusan arsitektur dan mekanisme 3-Gate Audit Risiko Tinggi (Offline Static Pre-Audit, Independent Living Auditor, Human Stop-Gate) untuk perubahan pada SPK, bank soal, database, otentikasi, multi-tenant, dan privasi.
---

# Decision & High-Risk Architecture Auditor (`asesmen-decision-auditor`)

Skill ini mencegah *band-aid bias*, kontradiksi antar-keputusan, regresi SPK/psikometri, dan pelanggaran hukum privasi sebelum kode ditulis atau dirilis.

## 1. Pre-Proposal Self-Audit Checklist (Sebelum Mengusulkan Desain)
1. **Anti-Band-Aid & Single Source of Truth:** Jika perubahan menyentuh $\ge 2$ segmen/file (mis. branding sekolah, jurusan, bobot SPK), wajib rancang solusi terpusat berbasis parameter *tenant*, bukan *copy-paste*.
2. **Kewarasan SPK & Psikometri:** Verifikasi polaritas, rentang skala (`0–1` vs `0–100%`), dan kebenaran definisi metode (`PM`, `SAW`, `GRM/IRT`).
3. **Kepatuhan Privasi & Hukum:** Pastikan zero-PII pada LLM payload, *consent* untuk anak (<18 thn), dan *human-in-the-loop* untuk seleksi kerja/ASN.
4. **Kesiapan Produksi Laravel 13:** Tanpa Closure route, tanpa `env()` di luar `config/`, tanpa N+1 query, dan bebas `->withoutVerifying()`.

## 2. Mekanisme 3-Gate Audit Risiko Tinggi
Wajib dijalankan untuk perubahan yang menyentuh `EngineService`, `ScoringService`, bank soal, skema DB, Auth/RBAC, Multi-Tenant, integrasi AI, atau berkas di `docs/locks/LOCKED_GLOBAL.md`:
1. **Gate 1 — Offline Static Pre-Audit (`0% Token`):**
   ```bash
   python ai_asesmen/tools/asesmen_cli.py audit-all
   ```
2. **Gate 2 — Independent Living Auditor (`asesmen-auditor`):**
   Delegasikan ke subagent `.agents/agents/asesmen-auditor.md` (mode **read-only**) untuk memverifikasi desain/diff terhadap `AGENTS.md`, `kb_master.json`, `AI_MISTAKES_LOG.md`, dan `LOCKED_GLOBAL.md`.
3. **Gate 3 — Human Stop-Gate:**
   Jika vonis auditor `BLOCKER` atau menyentuh DDL produksi / rumus SPK terkunci / privasi PII → **BERHENTI**, sajikan analisis risiko + rencana *rollback*, dan minta persetujuan eksplisit pengguna.

## 3. Protokol *Living Self-Upgrade*
Setiap kali ditemukan bug baru atau aturan baru:
1. Tambahkan pola deteksinya ke `ai_asesmen/tools/asesmen_cli.py`.
2. Perbarui checklist di `.agents/agents/asesmen-auditor.md` dan `docs/AI_MISTAKES_LOG.md`.
3. Catat pembaruan ke `docs/CHANGELOG.md`.
