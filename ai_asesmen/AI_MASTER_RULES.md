# AI Master Rules — Quick Bootstrap (`ai_asesmen/AI_MASTER_RULES.md`)

Ringkasan eksekusi cepat bagi setiap agen AI yang baru memulai sesi pada workspace ini. Aturan penuh yang mengikat berada di [`.agents/AGENTS.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/.agents/AGENTS.md).

## 5 Langkah Wajib Sebelum Menulis Kode
1. **Baca Konteks Hidup:** Baca [`.agents/AGENTS.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/.agents/AGENTS.md), [`docs/AI_MISTAKES_LOG.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/docs/AI_MISTAKES_LOG.md), [`docs/locks/LOCKED_GLOBAL.md`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/docs/locks/LOCKED_GLOBAL.md), dan [`ai_asesmen/knowledge_base/kb_master.json`](file:///d:/OneDrive/Documents/Pengembangan%20Sistem%20AI/Assement%20Mandiri%20Karakter/ai_asesmen/knowledge_base/kb_master.json).
2. **Jalankan Baseline Zero-Token Check:** Eksekusi `python ai_asesmen/tools/asesmen_cli.py audit-all` untuk melihat kondisi empiris repositori tanpa membuang token.
3. **Verifikasi Kepatuhan Hukum & SPK:** Pastikan rancangan mematuhi UU PDP 27/2022 (*Zero PII to LLM*, *parental consent* anak), UU PLP 23/2022 (non-diagnostik), SIOP 2018 / UU ASN 20/2023 (*human-in-the-loop*), dan konsistensi polaritas/skala SPK.
4. **Micro-Backup & Isolasi:** Simpan backup di `ai_asesmen/_archive/micro_backups/` dan skrip sementara di `ai_asesmen/temp/`.
5. **Audit & Logging Penutup:** Jalankan 3-Gate Audit untuk perubahan berisiko tinggi, bersihkan `ai_asesmen/temp/`, dan catat ke `docs/CHANGELOG.md`.
