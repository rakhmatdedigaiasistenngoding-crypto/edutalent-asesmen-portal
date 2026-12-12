# Backlog & Future Ideas (`docs/BACKLOG_FUTURE_IDEAS.md`)

Daftar fitur lanjutan, peningkatan riset psikometrik, dan pengembangan lintas edisi (*Lite / Standard / Enterprise*) agar tersimpan rapi mengikuti standar dokumentasi **SIMRS**.

---

## Prioritas Menengah — Penyempurnaan Edisi Lite & Ekosistem Sekolah
- [ ] **Opsi Ekspor Data Ramah Guru BK** *(Menunggu keputusan pengguna pada Poin #2)*: pilihan antara CSV siap buka di Excel, sinkronisasi otomatis Google Sheet sekolah, atau kode ringkas/QR lembar konseling.
- [ ] **Modul Gaya Belajar & Kondisi Pemicu Kritis (I1–I15):** Penambahan indikator toleransi khusus (mis. ketahanan terhadap darah/medis, kerja malam/shift, aktivitas ketinggian/lapangan ekstrem) dengan penalti transparan maksimal $-15\%$.
- [ ] **Penerbitan Otomatis GitHub Pages:** Skrip rilis *one-command* (pasca Gate 3 Release Sign-Off) untuk menayangkan demo Edisi Lite Polos di GitHub Pages publik.

---

## Prioritas Berikutnya — Edisi Standard (Core Multi-Tenant Laravel 13 + DB)
- [ ] **Konsolidasi Core Repository:** Memindahkan arsitektur Laravel dari referensi lama (`EdtuTalent/`) ke `platform_core/app_laravel/` yang bersih, bebas duplikasi, menggunakan MySQL/PostgreSQL, dan terhubung langsung ke SSoT `v12`.
- [ ] **Multi-Tenant & RBAC Lengkap:** Isolasi `tenant_id` untuk SMP, SMA/MA, SMK, PTN/PTS, Umum, Perusahaan/BUMN, & Instansi ASN; pemisahan login Admin/Guru BK/HR/Assessor dari sesi peserta.
- [ ] **Kepatuhan UU PDP Penuh:** Tabel `user_consents`, mekanisme *parental consent* digital terverifikasi, portal hak subjek data (Pasal 10 *human review* & penghapusan/anonimisasi data), dan enkripsi PII *at-rest*.
- [ ] **Batch Placement & Skalabilitas NAT Sekolah:** Algoritma *Capacitated Hungarian/ILP* untuk penempatan kuota jurusan SMK/jabatan perusahaan, *session/token rate limiting* anti-blokir Wi-Fi sekolah, ekspor batch PDF/Excel asinkron via Laravel Queue, serta *adverse impact audit* (4/5ths Rule).

---

## Prioritas Lanjutan — Edisi Enterprise (Grounded Intimate AI + RAG)
- [ ] **AI Privacy Firewall + Grounded Intimate Narrative:** Layanan Gemini berbasis Queue yang hanya menerima ringkasan vektor SPK v11.1 (*0 PII*), menyesuaikan gaya tutur dengan persona/usia (`smp`, `sma`, `mahasiswa`, `pekerja`, `umum`) agar hangat dan manusiawi tanpa memfabrikasi angka.
- [ ] **Chatbot Konsultasi Hasil Berbasis RAG:** Tanya-jawab interaktif yang menggabungkan profil skor peserta dengan korpus terkurasi & terkini (riset karier, BPS Sakernas, WEF *Future of Jobs*, Kepmendikbudristek 345/M/2022 & 244/M/2024, PermenPANRB 38/2017).

---

## Agenda Validasi Empiris & Akademik (Pra-Klaim Psikometrik Resmi)
- [ ] **Expert Judgment Panel (CVI / Aiken's V):** Validasi isi `196` butir SSoT `v12` beserta 5 varian bahasa oleh Psikolog ber-STR/SILP, Guru BK SMP/SMA/SMK, & praktisi industri.
- [ ] **Uji Coba Lapangan ($N \ge 500–1.000$):** Perhitungan Cronbach's $\alpha$, McDonald's $\omega$, CFA (*Confirmatory Factor Analysis*), norma persentil Indonesia, audit DIF (*Differential Item Functioning* lintas gender & daerah), serta kalibrasi GRM sebelum CAT politomus diaktifkan.
- [ ] **Pemetaan Baku KBJI & SKKNI:** Penautan setiap dari `132+` profesi dengan kode baku **KBJI (BPS/Kemnaker)**, **O\*NET SOC**, dan unit **SKKNI/KKNI**.
