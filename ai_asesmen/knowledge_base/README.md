# Dual-Layer Knowledge Base (`ai_asesmen/knowledge_base/`)

Basis pengetahuan ini merupakan **sumber kebenaran ilmiah, hukum, psikometrik, teknis SPK, keamanan data, dan arsitektur multi-segmen** bagi Platform SPK Asesmen Karakter, Minat & Talenta Multi-Sektor. Mengadopsi arsitektur *Dual-Layer Knowledge Base* dari proyek SIMRS (`ai_simrs/knowledge_base_medis/`):
- **Lapisan 1 — Human-Readable (Markdown):** 8 dokumen mendalam yang dapat dibaca dan ditinjau oleh akademisi, psikolog, konselor, tim hukum, tim pemasaran mitra, maupun pengembang.
- **Lapisan 2 — Machine-Readable (JSON):** [`kb_master.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/kb_master.json) dan SSoT mitra [`institutions_kb_v1.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/platform_core/ssot/institutions_kb_v1.json) yang dibaca secara deterministik oleh `asesmen_cli.py`, unit test, dan agen AI sebagai kontrak aturan berkode (`KB-LAW-*`, `KB-PSY-*`, `KB-SPK-*`, `KB-SEC-*`, `KB-SCALE-*`, `KB-MKT-*`).

---

## Peta Dokumen Basis Pengetahuan

| Berkas | Fokus Utama |
| :--- | :--- |
| [`01_TEORI_PSIKOMETRI_DAN_PENELITIAN.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/01_TEORI_PSIKOMETRI_DAN_PENELITIAN.md) | Teori Big Five, RIASEC, TWA, P-E Fit, Super/Savickas/SCCT; CTT ($\alpha, \omega$, CFA); GRM/IRT politomus vs kesalahan 2PL biner; standar AERA/APA/NCME, ITC, SIOP 2018, ISO 10667. |
| [`02_METODE_TEKNIK_SPK_DAN_AI.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/02_METODE_TEKNIK_SPK_DAN_AI.md) | Komparasi PM, SAW, TOPSIS, AHP/BWM, Cosine/Euclidean; Continuous Symmetric Fit vs Asymmetric Fit; deteksi *Careless Responding*; *Fairness* 4/5ths rule; *Grounded XAI* & NIST AI RMF. |
| [`03_REGULASI_HUKUM_DAN_ETIKA.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/03_REGULASI_HUKUM_DAN_ETIKA.md) | UU PDP 27/2022, UU PLP 23/2022, UU ASN 20/2023, PermenPANRB 19 & 20/2025, PerBKN 26/2019, Permendikbud 111/2014, Kurikulum Merdeka, UU 13/2003, KKNI/SKKNI, PP 71/2019, PerBSSN 4/2021, EU AI Act Annex III. |
| [`04_KEAMANAN_DATA_DAN_PRIVASI.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/04_KEAMANAN_DATA_DAN_PRIVASI.md) | *Privacy-by-Design*, ISO 27001/SMKI, OWASP ASVS L2, isolasi multi-tenant, RBAC, AI Privacy Firewall (*Zero PII to LLM*), tabel `user_consents`, hak subjek data, hardening Laravel 13. |
| [`05_DATA_FAKTA_DAN_KONTEKS_NASIONAL.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/05_DATA_FAKTA_DAN_KONTEKS_NASIONAL.md) | Catatan kritis klaim "87% salah jurusan" (ICCN/Irene Guntur), data BPS Sakernas TPT SMK & PT, WEF *Future of Jobs 2025*, rasio BK 1:150, jembatan taksonomi O*NET–ISCO-08–KBJI. |
| [`06_ARSITEKTUR_MULTI_SEGMEN_DINAMIS.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/06_ARSITEKTUR_MULTI_SEGMEN_DINAMIS.md) | Arsitektur 1 Core Multi-Tenant Dinamis (`Assessment Profile Engine`) lintas 6 segmen: Sekolah, Kampus, Umum, Perusahaan (Rekrutmen/Penempatan), Instansi/ASN, dan Riset. |
| [`07_ARSITEKTUR_SKALA_MASIF_DAN_OPERASIONAL.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/07_ARSITEKTUR_SKALA_MASIF_DAN_OPERASIONAL.md) | Ketahanan skala masif: jebakan NAT Wi-Fi sekolah/kampus pada rate limiting, decoupling LLM dari critical path, progressive autosave, MySQL/PostgreSQL, & ekspor batch asinkron. |
| [`08_PROFIL_MITRA_DAN_INSTITUSI.md`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/08_PROFIL_MITRA_DAN_INSTITUSI.md) | Profil resmi terverifikasi kampus/sekolah/lembaga mitra (UTI akreditasi BAN-PT & internasional ACQUIN/IABEE, 14 prodi S1/S2, peringkat, prestasi, 44 BEM/HIMA/UKM/Komunitas, beasiswa, & SMK Budi Karya Natar). |
| [`kb_master.json`](file:///d:/OneDrive/Documents/Proyek_live/EduTalent-Asesmen-Mandiri/ai_asesmen/knowledge_base/kb_master.json) | Katalog terstruktur seluruh sumber, metrik, aturan kepatuhan (`KB-*`), daftar institusi mitra, dan dokumen yang belum tersedia. |

---

## Deklarasi Transparansi (`[MISSING_DOCUMENT]`)

Sesuai prinsip anti-halusinasi dan anti-fabrikasi (`asesmen-kb-auditor`), komponen berikut **belum tersedia** di repositori saat ini dan wajib disiapkan sebelum klaim validasi empiris atau penerapan produksi skala luas:
1. `[MISSING_DOCUMENT: DATASET_KALIBRASI_EMPIRIS_N500]` — Dataset uji coba lapangan valid ($N \ge 500–1.000$) untuk kalibrasi *Cronbach's $\alpha$*, CFA, norma persentil Indonesia, serta parameter GRM/DIF.
2. `[MISSING_DOCUMENT: EXPERT_JUDGMENT_CVI_PANEL]` — Berita acara atau matriks validasi isi (*Content Validity Index* / Aiken's V) oleh panel ahli psikologi, konselor BK, dan praktisi industri atas 176 item soal dan 120 profil profesi.
3. `[MISSING_DOCUMENT: NASKAH_PRIVACY_NOTICE_DAN_CONSENT_WALI]` — Dokumen hukum resmi *Kebijakan Privasi*, *Syarat & Ketentuan*, dan *Informed Consent* orang tua/wali sesuai UU PDP No. 27 Tahun 2022.
4. `[MISSING_DOCUMENT: DPIA_DOKUMEN_RESMI]` — Laporan *Data Protection Impact Assessment* (DPIA) formal untuk pemrosesan data anak dan pemrofilan otomatis berskala besar.
5. `[MISSING_DOCUMENT: MOU_PSIKOLOG_STR_SILP]` — Perjanjian kerja sama atau supervisi Psikolog ber-STR/SILP apabila platform akan menyediakan layanan asesmen psikologis mendalam di luar refleksi diri non-diagnostik (UU PLP No. 23 Tahun 2022).
6. `[MISSING_DOCUMENT: TABEL_KONVERSI_KBJI_SKKNI_LOCAL]` — Pemetaan terverifikasi 120+ profesi terhadap kode baku **KBJI (BPS/Kemnaker)**, **O\*NET SOC**, dan unit kompetensi **SKKNI**.
7. `[MISSING_DOCUMENT: TABEL_MAPEL_PENDUKUNG_SNBP_345]` — Tabel JSON terstruktur Mata Pelajaran Pendukung Program Studi sesuai Kepmendikbudristek No. 345/M/2022.
8. `[MISSING_DOCUMENT: TABEL_SPEKTRUM_SMK_244]` — Tabel JSON terstruktur Bidang/Program/Konsentrasi Keahlian SMK/MAK sesuai Kepmendikbudristek No. 244/M/2024.

---

## Tata Kelola Pemeliharaan
- Setiap perubahan kode yang menyentuh aturan psikometri, SPK, hukum, atau privasi wajib diperiksa terhadap `kb_master.json` via `asesmen-kb-auditor` dan `python ai_asesmen/tools/asesmen_cli.py audit-kb`.
- Perubahan pada dokumen Markdown wajib disinkronkan dengan `kb_master.json` dan dicatat di `docs/CHANGELOG.md`.
