# Global Code Lock Registry (`docs/locks/LOCKED_GLOBAL.md`)

Berkas ini berfungsi sebagai **RADAR UTAMA** bagi seluruh agen AI untuk mencegah modifikasi ceroboh pada bagian inti yang telah dikunci dan diverifikasi.

## Mekanisme Pengecekan AI
1. Sebelum mengedit file aplikasi mana pun, periksa apakah path file tersebut tercantum pada tabel di bawah ini.
2. Jika cocok (baik exact match maupun wildcard `/*`), AI **DILARANG** langsung mengedit sebelum membaca detail kunci dan mendapat izin eksplisit pengguna.

---

## Daftar Kunci Aktif

| Modul | File / Direktori Terkunci | ID Kunci | Status & Alasan |
| :--- | :--- | :--- | :--- |
| **Dual-Layer KB** | `ai_asesmen/knowledge_base/kb_master.json` | `LCK-KB-01` | Wajib sinkron dengan 6 dokumen Markdown KB & lolos `asesmen_cli.py audit-kb`. |
| **Core SPK & Scoring** | *(Akan dikunci setelah refaktorisasi P1 lulus QA)* | `LCK-SPK-PENDING` | Saat ini berstatus **terbuka untuk perbaikan P1** (perbaikan `environment_pref`, polaritas, `work_values`, & skala). |
