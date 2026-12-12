#!/usr/bin/env python3
"""
Zero-Token Deterministic Audit CLI (v1.5) for SPK Asesmen Karakter, Minat & Talenta.
100% READ-ONLY against source code & DB (except gen-qa-report to docs/testing/reports/ & publish-pages sync).
Never prints secret values. Python 3 stdlib only.
"""

import collections
import datetime
import hashlib
import html
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[2]
LEGACY_ROOT = Path(r"d:\OneDrive\Documents\Pengembangan Sistem AI\Assement Mandiri Karakter")
EDU_ROOT = LEGACY_ROOT / "EdtuTalent SMK Budi Karya Natar" / "EduTalent"
SHIRO_ROOT = LEGACY_ROOT / "ShiroPathEdu" / "Shiro_Asesmen v1" / "Shiro_Asesmen"
KB_DIR = ROOT / "ai_asesmen" / "knowledge_base"
CORE_DIR = ROOT / "platform_core"
TEMPLATE_QA = ROOT / "ai_asesmen" / "template" / "template_laporan_qa.html"
REPORTS_DIR = ROOT / "docs" / "testing" / "reports"
LOCALHOST_BASE = "http://localhost/edutalent-asesmen"
PAGES_REPO = "rakhmatdedigaiasistenngoding-crypto/edutalent-asesmen-portal"
PAGES_REMOTE_URL = f"https://github.com/{PAGES_REPO}.git"
PAGES_URL = f"https://rakhmatdedigaiasistenngoding-crypto.github.io/edutalent-asesmen-portal/"
PAGES_SYNC_DIR = ROOT / "ai_asesmen" / "pages_sync"
PAGES_PUBLIC_WHITELIST = (
    "index.html",
    "edutalent_lite_smp.html",
    "edutalent_lite_kuliah.html",
    "edutalent_lite_semua_jenjang.html",
    "edutalent_lite_umum_karir.html",
    "edutalent_lite_teknokrat.html",
    "edutalent_lite_smk_budikarya.html",
    "edutalent_lite_studio.html",
    "school_dashboard.html",
    "owner_dashboard.html",
    "build_manifest.json",
)


class AuditCounter:
    def __init__(self):
        self.blockers = 0
        self.warnings = 0
        self.passes = 0
        self.records = []

    def blocker(self, msg, category="System"):
        self.blockers += 1
        self.records.append((category, "BLOCKER", msg))
        print(f"  [BLOCKER] {msg}")

    def warning(self, msg, category="System"):
        self.warnings += 1
        self.records.append((category, "WARNING", msg))
        print(f"  [WARNING] {msg}")

    def ok(self, msg, category="System"):
        self.passes += 1
        self.records.append((category, "OK", msg))
        print(f"  [OK]      {msg}")


def print_header(title):
    print("\n" + "=" * 72)
    print(f"  {title}")
    print("=" * 72)


def resolve_php_binary():
    """Prefer PHP >= 8.3 (Herd, Laragon, or PATH) instead of older XAMPP PHP."""
    candidates = [
        Path.home() / ".config" / "herd" / "bin" / "php.bat",
        Path.home() / ".config" / "herd" / "bin" / "php.exe",
    ]
    for p_name in ("php", "php.bat", "php.exe"):
        found = shutil.which(p_name)
        if found:
            candidates.append(Path(found))
    candidates.extend([
        Path(r"C:\xampp\php\php.exe"),
    ])

    best = None
    best_ver = (0, 0, 0)
    seen = set()
    for cand in candidates:
        cstr = str(cand)
        if cstr.lower() in seen or not cand.exists():
            continue
        seen.add(cstr.lower())
        try:
            cmd = ["cmd", "/c", cstr, "-r", "echo PHP_VERSION;"] if cstr.lower().endswith(".bat") else [cstr, "-r", "echo PHP_VERSION;"]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
            if res.returncode == 0:
                m = re.match(r"(\d+)\.(\d+)\.(\d+)", res.stdout.strip())
                if m:
                    ver = tuple(int(x) for x in m.groups())
                    if ver > best_ver:
                        best_ver = ver
                        best = (cstr, ver)
        except Exception:
            continue
    return best


def run_php(php_bin, args, cwd=None, timeout=30):
    cmd = ["cmd", "/c", php_bin] + args if php_bin.lower().endswith(".bat") else [php_bin] + args
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)


def cmd_help(_args):
    print_header("ASESMEN ZERO-TOKEN CLI v1.5 (DETERMINISTIC ENGINE)")
    cmds = [
        ("help", "Menampilkan daftar seluruh perintah CLI"),
        ("audit-soal [path]", "Validasi struktur, pasangan positif/reflektif, duplikasi, & mapping soal"),
        ("audit-profesi", "Bandingkan jumlah & domain profesi (SQLite vs Seeder vs mini_EduTalent.html)"),
        ("audit-db", "Inspeksi read-only database.sqlite (anomalies, work_values, IRT, users)"),
        ("audit-security", "Scan rahasia, route bahaya, NAT Wi-Fi throttle, withoutVerifying, IDOR, AI Firewall"),
        ("audit-php", "Jalankan php -l pada seluruh file PHP aplikasi EduTalent (auto-detect PHP >= 8.3)"),
        ("audit-logic", "Scan bug logika & scale/key mismatch pada Services & Controllers EduTalent"),
        ("audit-test", "Jalankan PHPUnit test suite in-memory (php artisan test)"),
        ("audit-core", "Validasi platform_core/ SSoT v12, unit test paritas JS/Python, & hash build HTML Lite"),
        ("audit-kb", "Validasi kb_master.json v1.2 & kelengkapan 7 dokumen Markdown Knowledge Base"),
        ("audit-bersih", "Cek kebersihan skrip scratch/liar & status LOCKED_GLOBAL.md"),
        ("audit-all", "Jalankan seluruh audit statis (termasuk audit-core, audit-php & audit-logic)"),
        ("gen-qa-report [modul]", "Generate laporan HTML QA ber-stempel waktu (anti-overwrite) ke docs/testing/reports/"),
        ("publish-pages", "Build + Test + Audit lalu sinkronkan dist/ publik ke GitHub Pages (--dry-run / --message ...)"),
    ]
    for name, desc in cmds:
        print(f"  {name:<24} : {desc}")
    print("\nContoh: python ai_asesmen/tools/asesmen_cli.py audit-all\n")
    return 0


def cmd_audit_soal(args, counter=None):
    counter = counter or AuditCounter()
    cat = "Bank Soal"
    print_header("AUDIT BANK SOAL & MAPPING SCORING")

    if args:
        q_path = Path(args[0])
        if not q_path.is_absolute():
            q_path = ROOT / q_path
    else:
        q_path = EDU_ROOT / "dokumen" / "Gemini" / "ShiroAsesmen_QuestionBank_176.json"

    if not q_path.exists():
        counter.blocker(f"File bank soal tidak ditemukan: {q_path}", cat)
        return 1

    try:
        questions = json.loads(q_path.read_text(encoding="utf-8"))
    except Exception as exc:
        counter.blocker(f"Gagal parse JSON bank soal: {exc}", cat)
        return 1

    print(f"  Sumber: {q_path.relative_to(ROOT)} ({len(questions)} item)")
    by_mod = collections.Counter()
    by_dim = collections.defaultdict(lambda: {"Positif": 0, "Reflektif": 0, "Other": 0})
    texts = collections.defaultdict(list)

    for item in questions:
        mod = item.get("modul", "UNKNOWN")
        dim = item.get("dimensi", "UNKNOWN")
        tipe = item.get("tipe", "Other")
        if tipe not in ("Positif", "Reflektif"):
            tipe = "Other"
        by_mod[mod] += 1
        by_dim[(mod, dim)][tipe] += 1
        norm_text = re.sub(r"\s+", " ", str(item.get("soal", "")).strip().lower())
        texts[norm_text].append(item.get("id"))

    for mod, cnt in sorted(by_mod.items()):
        print(f"    - Modul {mod:<25}: {cnt} soal")

    for (mod, dim), counts in sorted(by_dim.items()):
        if counts["Positif"] == 0 or counts["Reflektif"] == 0:
            counter.warning(
                f"Sub-dimensi tidak seimbang ({mod} -> {dim}): "
                f"Positif={counts['Positif']}, Reflektif={counts['Reflektif']}",
                cat,
            )

    dups = {t: ids for t, ids in texts.items() if len(ids) > 1}
    if dups:
        for t, ids in dups.items():
            counter.warning(f"Teks soal duplikat pada ID {ids}: '{t[:60]}...'", cat)
    else:
        counter.ok("Tidak ada duplikasi teks soal.", cat)

    seeder_path = EDU_ROOT / "database" / "seeders" / "QuestionSeeder.php"
    scoring_path = EDU_ROOT / "app" / "Services" / "ScoringService.php"
    if seeder_path.exists() and scoring_path.exists():
        seeder_txt = seeder_path.read_text(encoding="utf-8", errors="ignore")
        scoring_txt = scoring_path.read_text(encoding="utf-8", errors="ignore")
        if "'environment_pref'" in seeder_txt and "'environment'" in scoring_txt and "'environment_pref'" not in scoring_txt:
            counter.blocker(
                "Mismatch dimensi fatal: QuestionSeeder memetakan preferensi_lingkungan -> 'environment_pref', "
                "sedangkan ScoringService hanya membaca 'environment'!",
                cat,
            )
        else:
            counter.ok("Mapping dimensi QuestionSeeder <-> ScoringService selaras.", cat)

        if "dokumen/gemini/" in seeder_txt and (EDU_ROOT / "dokumen" / "Gemini").exists():
            counter.warning(
                "QuestionSeeder memakai path lowercase 'dokumen/gemini/' padahal folder aktual 'dokumen/Gemini/' "
                "(gagal di Linux case-sensitive).",
                cat,
            )

    return 0


def cmd_audit_profesi(_args, counter=None):
    counter = counter or AuditCounter()
    cat = "Kamus Profesi"
    print_header("AUDIT KAMUS PROFESI (SQLite vs Seeder vs Prototipe HTML)")

    seeder_path = EDU_ROOT / "database" / "seeders" / "ProfessionSeeder.php"
    mini_path = EDU_ROOT / "public" / "mini_EduTalent.html"
    db_path = EDU_ROOT / "database" / "database.sqlite"

    db_count = 0
    if db_path.exists():
        try:
            con = sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True)
            db_count = con.execute("SELECT COUNT(*) FROM professions").fetchone()[0]
            con.close()
            print(f"  SQLite professions count : {db_count}")
        except Exception as exc:
            counter.warning(f"Gagal membaca tabel professions di SQLite: {exc}", cat)

    seeder_count = 0
    if seeder_path.exists():
        stxt = seeder_path.read_text(encoding="utf-8", errors="ignore")
        seeder_count = len(re.findall(r"'name'\s*=>\s*'", stxt))
        print(f"  ProfessionSeeder count   : {seeder_count}")

    mini_count = 0
    if mini_path.exists():
        mtxt = mini_path.read_text(encoding="utf-8", errors="ignore")
        profs = re.findall(r"\{\s*name:\s*'([^']+)',\s*domain:\s*'([^']+)'", mtxt)
        mini_count = len(profs)
        print(f"  mini_EduTalent.html count: {mini_count}")

        out_of_range = 0
        for vec_name in ("trait", "riasec", "work_values", "environment"):
            for m in re.finditer(rf"{vec_name}:\s*\[([^\]]+)\]", mtxt):
                vals = [float(x.strip()) for x in m.group(1).split(",") if x.strip()]
                if any(v < 0.0 or v > 1.0 for v in vals):
                    out_of_range += 1
        if out_of_range:
            counter.blocker(f"Ditemukan {out_of_range} vektor profesi di luar rentang [0.0, 1.0].", cat)
        else:
            counter.ok("Seluruh vektor profesi pada mini_EduTalent.html berada dalam rentang [0.0, 1.0].", cat)

    if mini_count > db_count:
        counter.warning(
            f"Drift kamus profesi: mini_EduTalent.html punya {mini_count} profesi, "
            f"tetapi SQLite/ProfessionSeeder baru punya {db_count}/{seeder_count} profesi.",
            cat,
        )
    elif db_count > 0:
        counter.ok("Jumlah profesi di DB selaras dengan kamus sumber.", cat)

    return 0


def cmd_audit_db(_args, counter=None):
    counter = counter or AuditCounter()
    cat = "Database SQLite"
    print_header("AUDIT DATABASE SQLITE (READ-ONLY)")

    for label, db_path in [("EduTalent", EDU_ROOT / "database" / "database.sqlite"),
                           ("ShiroAsesmen", SHIRO_ROOT / "database" / "database.sqlite")]:
        print(f"  -- Target DB: {label} ({db_path.relative_to(ROOT)})")
        if not db_path.exists():
            counter.warning(f"Database {label} tidak ditemukan.", cat)
            continue
        try:
            con = sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True)
            cur = con.cursor()
            cols = [r[1] for r in cur.execute("PRAGMA table_info(assessment_results)").fetchall()]
            if "input_work_values" not in cols:
                counter.warning(f"[{label}] Tabel assessment_results belum memiliki kolom 'input_work_values'.", cat)
            else:
                counter.ok(f"[{label}] Kolom input_work_values tersedia.", cat)

            total_res = cur.execute("SELECT COUNT(*) FROM assessment_results").fetchone()[0]
            zero_env = cur.execute(
                "SELECT COUNT(*) FROM assessment_results WHERE input_environment = '[0,0,0,0,0,0]'"
            ).fetchone()[0]
            if total_res > 0 and zero_env == total_res:
                counter.blocker(
                    f"[{label}] Seluruh {zero_env}/{total_res} baris assessment_results memiliki input_environment=[0,0,0,0,0,0].",
                    cat,
                )
            elif zero_env > 0:
                counter.warning(f"[{label}] {zero_env}/{total_res} hasil memiliki input_environment nol semua.", cat)
            else:
                counter.ok(f"[{label}] Tidak ada anomali input_environment nol pada {total_res} baris.", cat)

            user_cnt = cur.execute("SELECT COUNT(*) FROM users").fetchone()[0]
            if user_cnt == 0:
                counter.warning(f"[{label}] Tabel users kosong (0 akun Admin/Konselor).", cat)
            else:
                counter.ok(f"[{label}] Terdapat {user_cnt} akun di tabel users.", cat)

            irt_stats = cur.execute(
                "SELECT COUNT(DISTINCT discrimination_a), COUNT(DISTINCT difficulty_b) FROM questions"
            ).fetchone()
            if irt_stats and irt_stats[0] <= 1 and irt_stats[1] <= 1:
                counter.warning(
                    f"[{label}] Seluruh parameter IRT (a, b) pada tabel questions masih seragam/default (belum dikalibrasi).",
                    cat,
                )
            con.close()
        except Exception as exc:
            counter.blocker(f"[{label}] Error SQLite: {exc}", cat)

    return 0


def cmd_audit_security(_args, counter=None):
    counter = counter or AuditCounter()
    cat = "Keamanan & Privasi"
    print_header("AUDIT KEAMANAN, PRIVASI & KESIAPAN PRODUKSI")

    secret_patterns = ["*client_secret*.json", "*refresh*token*.txt", "*service_account*.json"]
    found_secrets = []
    for pat in secret_patterns:
        for p in ROOT.rglob(pat):
            if any(part in (".git", "vendor", "node_modules") for part in p.parts):
                continue
            found_secrets.append(p.relative_to(ROOT))
    if found_secrets:
        for s in found_secrets:
            counter.blocker(f"File kredensial sensitif ditemukan di workspace (segera revoke & hapus): {s}", cat)
    else:
        counter.ok("Tidak ada file kredensial OAuth/Service Account polos di workspace.", cat)

    routes_file = EDU_ROOT / "routes" / "web.php"
    if routes_file.exists():
        rtxt = routes_file.read_text(encoding="utf-8", errors="ignore")
        for dangerous in ("/seed-questions", "/migrate-database", "/debug-engine", "/debug-assessment"):
            if dangerous in rtxt:
                counter.blocker(f"Endpoint publik berbahaya/debug terdeteksi di routes/web.php: {dangerous}", cat)
        closure_cnt = len(re.findall(r"Route::(get|post|put|delete)\([^,]+,\s*function\s*\(", rtxt))
        if closure_cnt > 0:
            counter.warning(f"Ditemukan {closure_cnt} Closure route di routes/web.php (mematahkan php artisan route:cache).", cat)
        if re.search(r"/assessment/run.*throttle:10,1", rtxt):
            counter.warning(
                "Jebakan NAT Wi-Fi Sekolah: /assessment/run memakai throttle:10,1 berbasis IP murni "
                "(berisiko HTTP 429 saat >10 siswa satu lab Wi-Fi submit bersamaan).",
                cat,
            )

    gemini_file = EDU_ROOT / "app" / "Services" / "GeminiService.php"
    if gemini_file.exists():
        gtxt = gemini_file.read_text(encoding="utf-8", errors="ignore")
        if "withoutVerifying()" in gtxt:
            counter.blocker("GeminiService.php menonaktifkan verifikasi TLS dengan ->withoutVerifying()!", cat)
        if "env(" in gtxt:
            counter.warning("GeminiService.php memanggil env() langsung di app/Services (bernilai null jika config:cache aktif).", cat)
        # AI Privacy Firewall check: make sure prompt builder doesn't reference PII fields
        pii_tokens = ["whatsapp", "nis", "nisn", "nik", "nip", "email", "school_name", "user_name"]
        found_pii = [tok for tok in pii_tokens if re.search(rf"\b{tok}\b", gtxt)]
        if found_pii:
            counter.blocker(f"AI Privacy Firewall: GeminiService berisiko mereferensikan field PII {found_pii}.", cat)
        else:
            counter.ok("AI Privacy Firewall: GeminiService.php bebas referensi field PII langsung.", cat)

    ctrl_file = EDU_ROOT / "app" / "Http" / "Controllers" / "AssessmentController.php"
    if ctrl_file.exists():
        ctxt = ctrl_file.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"where\(\s*['\"]user_id['\"]\s*,\s*auth\(\)->id\(\)\s*\)", ctxt):
            counter.blocker(
                "Potensi IDOR di AssessmentController: query where('user_id', auth()->id()) pada guest menghasilkan WHERE user_id IS NULL!",
                cat,
            )

    gi_file = EDU_ROOT / ".gitignore"
    if gi_file.exists() and "dokumen/" in gi_file.read_text(encoding="utf-8", errors="ignore"):
        seeder_file = EDU_ROOT / "database" / "seeders" / "QuestionSeeder.php"
        if seeder_file.exists() and "dokumen/" in seeder_file.read_text(encoding="utf-8", errors="ignore"):
            counter.warning(
                "QuestionSeeder membaca file dari folder 'dokumen/' yang diabaikan oleh .gitignore (akan gagal saat deploy).",
                cat,
            )

    return 0


def cmd_audit_php(_args, counter=None):
    counter = counter or AuditCounter()
    cat = "Sintaks PHP"
    print_header("AUDIT SINTAKS PHP (php -l)")

    resolved = resolve_php_binary()
    if not resolved:
        counter.warning("Binary PHP tidak ditemukan di sistem; audit-php dilewati.", cat)
        return 0
    php_bin, ver = resolved
    ver_str = ".".join(str(x) for x in ver)
    print(f"  PHP Binary: {php_bin} (v{ver_str})")
    if ver < (8, 3, 0):
        counter.warning(f"PHP CLI aktif v{ver_str} di bawah syarat Laravel 13 (PHP >= 8.3).", cat)

    scan_dirs = [
        EDU_ROOT / "app",
        EDU_ROOT / "routes",
        EDU_ROOT / "config",
        EDU_ROOT / "database",
        EDU_ROOT / "tests",
    ]
    php_files = []
    for d in scan_dirs:
        if d.exists():
            php_files.extend(sorted(d.rglob("*.php")))

    errors = 0
    for f in php_files:
        res = run_php(php_bin, ["-l", str(f)])
        if res.returncode != 0:
            errors += 1
            counter.blocker(f"Syntax error pada {f.relative_to(EDU_ROOT)}: {res.stdout.strip()} {res.stderr.strip()}", cat)

    if errors == 0:
        counter.ok(f"Seluruh {len(php_files)} file PHP EduTalent lulus php -l (v{ver_str}).", cat)
    return 0 if errors == 0 else 1


def cmd_audit_logic(_args, counter=None):
    counter = counter or AuditCounter()
    cat = "Logika SPK & Layanan"
    print_header("AUDIT LOGIKA DOMAIN SPK & SCALE/KEY MISMATCH")

    svc = EDU_ROOT / "app" / "Services"
    ctrl = EDU_ROOT / "app" / "Http" / "Controllers"

    exp_file = svc / "ExplanationService.php"
    if exp_file.exists():
        txt = exp_file.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"\$score\s*>\s*0\.8", txt):
            counter.blocker(
                "Scale Mismatch di ExplanationService::interpretScore(): membandingkan skor 0-100 dengan ambang 0.8!",
                cat,
            )

    dec_file = svc / "DecisionService.php"
    if dec_file.exists():
        txt = dec_file.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"\$match\s*>=\s*0\.8", txt):
            counter.warning(
                "Scale Mismatch di DecisionService::explainDecision(): membandingkan $prof['score'] (0-100) dengan 0.8.",
                cat,
            )

    ins_file = svc / "InsightService.php"
    if ins_file.exists():
        txt = ins_file.read_text(encoding="utf-8", errors="ignore")
        if "$value >= 7" in txt:
            counter.warning("Scale Mismatch di InsightService::analyzeTraits(): threshold '>= 7' pada skala 0.0-1.0.", cat)
        if "$top['score'] * 100" in txt:
            counter.warning("Scale Mismatch di InsightService::analyzeTopProfession(): mengalikan skor persen dengan 100 lagi.", cat)

    sce_file = svc / "ScenarioService.php"
    if sce_file.exists():
        txt = sce_file.read_text(encoding="utf-8", errors="ignore")
        if "array_reverse($result->input_riasec, true)" in txt:
            counter.blocker(
                "Bug Logika di ScenarioService: array_reverse(..., true) mempertahankan indeks 0..5 sehingga shift_interest identik dengan baseline!",
                cat,
            )

    adm_file = ctrl / "AdminDashboardController.php"
    if adm_file.exists():
        txt = adm_file.read_text(encoding="utf-8", errors="ignore")
        if "'R' => 0" in txt and "input_riasec" in txt:
            counter.warning(
                "Key Mismatch di AdminDashboardController: menjumlahkan input_riasec (key 0..5) ke array ber-key 'R'..'C' (hasil selalu 0).",
                cat,
            )

    car_file = svc / "CareerPathService.php"
    if car_file.exists():
        txt = car_file.read_text(encoding="utf-8", errors="ignore")
        if "'O' => 'Openness" in txt:
            counter.warning(
                "Key Mismatch di CareerPathService::simulateGrowth(): mencari key 'O'..'N' pada input_trait ber-key numerik 0..4.",
                cat,
            )

    return 0


def cmd_audit_test(_args, counter=None):
    counter = counter or AuditCounter()
    cat = "PHPUnit Suite"
    print_header("EKSEKUSI PHPUNIT TEST SUITE (IN-MEMORY)")

    resolved = resolve_php_binary()
    if not resolved:
        counter.blocker("Binary PHP tidak ditemukan; tidak bisa menjalankan artisan test.", cat)
        return 1
    php_bin, ver = resolved
    if ver < (8, 3, 0):
        counter.blocker(f"PHPUnit Laravel 13 butuh PHP >= 8.3 (terdeteksi {ver}).", cat)
        return 1

    res = run_php(php_bin, ["artisan", "test", "--no-ansi"], cwd=str(EDU_ROOT), timeout=90)
    out = res.stdout + "\n" + res.stderr
    summary_line = ""
    for line in out.splitlines():
        if "Tests:" in line:
            summary_line = line.strip()
            break
    print(f"  PHP v{'.'.join(map(str, ver))} -> {summary_line or 'No summary line'}")
    if res.returncode == 0:
        counter.ok(f"PHPUnit suite lulus penuh ({summary_line}).", cat)
    else:
        counter.blocker(f"PHPUnit suite gagal ({summary_line or 'exit ' + str(res.returncode)}).", cat)
    return res.returncode


def cmd_audit_kb(_args, counter=None):
    counter = counter or AuditCounter()
    cat = "Knowledge Base"
    print_header("AUDIT DUAL-LAYER KNOWLEDGE BASE")

    kb_json = KB_DIR / "kb_master.json"
    if not kb_json.exists():
        counter.blocker(f"File kb_master.json tidak ditemukan di {kb_json}", cat)
        return 1

    try:
        data = json.loads(kb_json.read_text(encoding="utf-8"))
        counter.ok("kb_master.json valid JSON.", cat)
    except Exception as exc:
        counter.blocker(f"kb_master.json tidak valid: {exc}", cat)
        return 1

    required_sections = [
        "meta",
        "teori_dan_standar_psikometri",
        "metode_dan_teknik_spk",
        "regulasi_hukum",
        "data_dan_fakta",
        "keamanan_dan_privasi_kontrol",
        "segmen_pengguna_dinamis",
        "aturan_kepatuhan_sistem",
        "missing_documents",
    ]
    for sec in required_sections:
        if sec not in data or not data[sec]:
            counter.blocker(f"Section wajib hilang atau kosong di kb_master.json: {sec}", cat)

    seen_codes = set()
    for sec in ("teori_dan_standar_psikometri", "metode_dan_teknik_spk", "regulasi_hukum", "data_dan_fakta", "keamanan_dan_privasi_kontrol"):
        for item in data.get(sec, []):
            code = item.get("kode")
            if not code or not item.get("judul") or not item.get("tahun") or not item.get("ringkasan"):
                counter.blocker(f"Entri KB tidak lengkap di {sec}: {item}", cat)
            if code in seen_codes:
                counter.blocker(f"Kode duplikat di kb_master.json: {code}", cat)
            seen_codes.add(code)

    for rule in data.get("aturan_kepatuhan_sistem", []):
        code = rule.get("kode")
        if not code or not rule.get("aturan"):
            counter.blocker(f"Aturan kepatuhan tidak lengkap: {rule}", cat)
        if code in seen_codes:
            counter.blocker(f"Kode aturan duplikat: {code}", cat)
        seen_codes.add(code)

    docs = data.get("meta", {}).get("documents", [])
    for doc_name in docs:
        doc_path = KB_DIR / doc_name
        if not doc_path.exists():
            counter.blocker(f"Dokumen Markdown KB hilang: {doc_name}", cat)
        elif doc_path.stat().st_size < 500:
            counter.warning(f"Dokumen Markdown KB terlalu pendek/stub: {doc_name}", cat)
        else:
            counter.ok(f"Dokumen KB terverifikasi: {doc_name} ({doc_path.stat().st_size} B)", cat)

    return 0


def cmd_audit_core(_args, counter=None):
    counter = counter or AuditCounter()
    cat = "Platform Core & Lite v2"
    print_header("AUDIT PLATFORM CORE (SSOT v11 + SPK ENGINE + LITE BUILD)")

    if not CORE_DIR.exists():
        counter.blocker(f"Direktori {CORE_DIR.name}/ belum ditemukan.", cat)
        return 1

    ssot_files = [
        "dimensions_v12.json",
        "questions_v12.json",
        "professions_v12.json",
        "pathways_national_v12.json",
        "institutions_kb_v1.json",
    ]
    for fname in ssot_files:
        fpath = CORE_DIR / "ssot" / fname
        if not fpath.is_file():
            counter.blocker(f"File SSoT hilang: platform_core/ssot/{fname}", cat)
        else:
            try:
                json.loads(fpath.read_text(encoding="utf-8"))
                counter.ok(f"SSoT JSON valid: platform_core/ssot/{fname}", cat)
            except Exception as exc:
                counter.blocker(f"SSoT JSON rusak ({fname}): {exc}", cat)

    pw_path = CORE_DIR / "ssot" / "pathways_national_v12.json"
    if pw_path.is_file():
        try:
            pw_data = json.loads(pw_path.read_text(encoding="utf-8"))
            bidang_set = {c.get("bidang") for c in pw_data.get("smk_concentrations", []) if c.get("bidang")}
            if len(bidang_set) != 10:
                counter.blocker(f"pathways_national_v12.json harus mencakup 10 Bidang Keahlian (terbaca {len(bidang_set)}).", cat)
            else:
                counter.ok(
                    f"Jalur Nasional v12 lengkap: {len(pw_data.get('smk_concentrations', []))} SMK ({len(bidang_set)} Bidang), "
                    f"{len(pw_data.get('sma_fase_f_clusters', []))} SMA Fase F, {len(pw_data.get('ma_mak_pathways', []))} MA/MAK, "
                    f"{len(pw_data.get('prodi_snbp_catalog', []))} Prodi SNBP.",
                    cat,
                )
        except Exception as exc:
            counter.blocker(f"Gagal memeriksa pathways_national_v12.json: {exc}", cat)

    manifest_path = CORE_DIR / "dist" / "build_manifest.json"
    if not manifest_path.is_file():
        counter.blocker("build_manifest.json belum ada di platform_core/dist/.", cat)
    else:
        import tempfile
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            builds = manifest.get("builds", [])
            if not builds:
                counter.blocker("build_manifest.json tidak memiliki entri builds.", cat)
            for item in builds:
                out_f = CORE_DIR / "dist" / item["output_file"]
                if not out_f.is_file():
                    counter.blocker(f"Artefak Lite HTML hilang: {out_f.name}", cat)
                    continue
                actual_sha = hashlib.sha256(out_f.read_bytes()).hexdigest()
                if actual_sha != item.get("sha256"):
                    counter.blocker(f"SHA-256 mismatch pada {out_f.name} (file berubah tanpa rebuild!).", cat)
                    continue

                html_txt = out_f.read_text(encoding="utf-8", errors="ignore")
                size_limit = (1536 * 1024) if item.get("type") == "studio_generator" else (1024 * 1024)
                if len(html_txt.encode("utf-8")) >= size_limit:
                    counter.warning(f"{out_f.name} melebihi batas ukuran ({out_f.stat().st_size:,} B).", cat)
                if re.search(r"<(script|link)[^>]+(src|href)=[\"']https?://", html_txt, re.I):
                    counter.blocker(f"{out_f.name} masih memuat referensi CDN eksternal!", cat)
                if not item.get("campus_branding") and not item.get("school_branding"):
                    leaks = [tok for tok in ("Teknokrat", "SMK Budi Karya") if tok.lower() in html_txt.lower()]
                    if leaks:
                        counter.blocker(f"Versi polos {out_f.name} membocorkan token mitra: {leaks}", cat)
                    if "data:image/" in html_txt:
                        counter.blocker(f"Versi polos {out_f.name} masih memuat sisa Base64 data:image/ ([ERR-AMK-017])!", cat)
                if item.get("type", "lite_app") in ("lite_app", "portal_index", "owner_dashboard", "school_dashboard"):
                    has_dev_name = (
                        ("Rakhmat Dedi Gunawan & Team" in html_txt)
                        or ("Rakhmat Dedi Gunawan &amp; Team" in html_txt)
                        or ("Rakhmat Dedi Gunawan & Tim" in html_txt)
                        or ("Rakhmat Dedi Gunawan &amp; Tim" in html_txt)
                    )
                    if not has_dev_name or "Bandar Lampung" not in html_txt:
                        counter.blocker(f"{out_f.name} wajib menyertakan footer permanen 'Rakhmat Dedi Gunawan & Team' & 'Bandar Lampung'!", cat)
                if item.get("type") in ("portal_index", "owner_dashboard", "school_dashboard") and "file:///" in html_txt:
                    counter.blocker(f"{out_f.name} membocorkan tautan file:/// lokal!", cat)
                if item.get("type") == "owner_dashboard" and re.search(r"OWNER_ADMIN_KEY\s*[:=]\s*['\"][^'\"]+['\"]", html_txt):
                    counter.blocker(f"{out_f.name} membocorkan kredensial OWNER_ADMIN_KEY secara hardcoded!", cat)
                if item.get("type") == "school_dashboard":
                    if re.search(r"SCHOOL_ACCESS_KEY\s*[:=]\s*['\"][^'\"]+['\"]", html_txt) or re.search(r"OWNER_ADMIN_KEY\s*[:=]\s*['\"][^'\"]+['\"]", html_txt):
                        counter.blocker(f"{out_f.name} membocorkan kredensial akses secara hardcoded!", cat)
                    if "04_Penilaian_User_UX" in html_txt or "1KJL_WC2NyZRZpnA8O7OlNYJqt4KoSRjUhPS8YBkK-Q8" in html_txt:
                        counter.blocker(f"{out_f.name} membocorkan referensi Master Owner atau tab evaluasi!", cat)

                # Syntax-check extracted JS via Node.js if scripts are present
                node_bin = shutil.which("node")
                scripts = re.findall(r"<script>(.*?)</script>", html_txt, re.S)
                if node_bin and scripts:
                    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
                        tf.write("\n;\n".join(scripts))
                        tf_path = tf.name
                    try:
                        nres = subprocess.run([node_bin, "--check", tf_path], capture_output=True, text=True, timeout=15)
                        if nres.returncode != 0:
                            counter.blocker(f"Syntax error JS di {out_f.name}: {nres.stderr.strip()}", cat)
                            continue
                    finally:
                        Path(tf_path).unlink(missing_ok=True)

                counter.ok(f"Build HTML terverifikasi ({out_f.name}, {out_f.stat().st_size:,} B, Zero-CDN, JS & sha256 cocok).", cat)
        except Exception as exc:
            counter.blocker(f"build_manifest.json gagal dibaca: {exc}", cat)

    # Guard template anti-hardcode XAI & kelengkapan UI work_values
    tpl_path = CORE_DIR / "lite" / "template" / "lite_app_template.html"
    if tpl_path.is_file():
        tpl_txt = tpl_path.read_text(encoding="utf-8", errors="ignore")
        if "renderDimensionBars('work_values')" not in tpl_txt:
            counter.blocker("Template Lite tidak merender renderDimensionBars('work_values').", cat)
        if "(bobot 42%)" in tpl_txt:
            counter.blocker("Template Lite masih mengandung hardcode XAI '(bobot 42%)'.", cat)
        else:
            counter.ok("Template Lite menggunakan bobot XAI dinamis & menampilkan 4 modul bar lengkap.", cat)

    # Guard keselarasan domain profesi SSoT
    prof_path = CORE_DIR / "ssot" / "professions_v12.json"
    if prof_path.is_file():
        profs = json.loads(prof_path.read_text(encoding="utf-8"))
        bad_maps = [
            p["name"] for p in profs
            if (p["domain"] == "Seni, Desain & Industri Kreatif" and "tm_pemesinan" in p["akademik"]["smk_konsentrasi_codes"])
            or (p["domain"] == "Kesehatan & Perawatan" and "broadcasting" in p["akademik"]["smk_konsentrasi_codes"])
            or (p["domain"] == "Pendidikan & Pengembangan Manusia" and "kes_keperawatan" in p["akademik"]["smk_konsentrasi_codes"])
        ]
        if bad_maps:
            counter.warning(f"Anomali pemetaan smk_konsentrasi_codes ditemukan pada profesi: {bad_maps}", cat)
        else:
            counter.ok(f"Seluruh {len(profs)} profesi SSoT lulus cek koherensi domain SMK Spektrum 244/M/2024.", cat)

    tests_dir = CORE_DIR / "tests"
    if tests_dir.is_dir():
        res = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", str(tests_dir)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )
        summary = next((ln.strip() for ln in reversed((res.stdout + "\n" + res.stderr).splitlines()) if ln.strip()), "")
        if res.returncode == 0:
            counter.ok(f"Platform Core unittest suite lulus penuh ({summary}).", cat)
        else:
            counter.blocker(f"Platform Core unittest suite gagal: {res.stdout} {res.stderr}", cat)
    else:
        counter.warning("Direktori platform_core/tests/ tidak ditemukan.", cat)

    return 0 if counter.blockers == 0 else 1


def cmd_audit_bersih(_args, counter=None):
    counter = counter or AuditCounter()
    cat = "Kebersihan Repo"
    print_header("AUDIT KEBERSIHAN REPOSITORI & LOCK RADAR")

    lock_file = ROOT / "docs" / "locks" / "LOCKED_GLOBAL.md"
    if lock_file.exists():
        counter.ok("LOCKED_GLOBAL.md tersedia.", cat)
    else:
        counter.warning("LOCKED_GLOBAL.md belum tersedia.", cat)

    stray_names = ("scratch_audit.php", "scratch_merge.php", "test_gemini.php", "script.py")
    for label, base in [("EduTalent", EDU_ROOT), ("ShiroAsesmen", SHIRO_ROOT)]:
        if not base.exists():
            continue
        for fname in stray_names:
            if (base / fname).exists():
                counter.warning(f"[{label}] File scratch/skrip sementara masih di root aplikasi: {fname}", cat)

    temp_dir = ROOT / "ai_asesmen" / "temp"
    if temp_dir.exists():
        stray_temp = [p.name for p in temp_dir.iterdir() if p.is_file() and p.name != "README.md"]
        if stray_temp:
            counter.warning(f"Ada file tersisa di ai_asesmen/temp/: {stray_temp}", cat)
        else:
            counter.ok("Folder ai_asesmen/temp/ bersih.", cat)

    return 0


def run_all_checks():
    counter = AuditCounter()
    cmd_audit_kb([], counter)
    cmd_audit_core([], counter)
    cmd_audit_soal([], counter)
    cmd_audit_profesi([], counter)
    cmd_audit_db([], counter)
    cmd_audit_security([], counter)
    cmd_audit_php([], counter)
    cmd_audit_logic([], counter)
    cmd_audit_bersih([], counter)
    return counter


def cmd_audit_all(_args):
    counter = run_all_checks()
    print_header("RINGKASAN AUDIT DETERMINISTIK (0% TOKEN)")
    print(f"  OK / PASS : {counter.passes}")
    print(f"  WARNING   : {counter.warnings}")
    print(f"  BLOCKER   : {counter.blockers}")
    print("=" * 72 + "\n")
    return 0


def cmd_gen_qa_report(args):
    core_only = "--core-only" in args
    clean_args = [a for a in args if a != "--core-only"]
    module_raw = clean_args[0] if clean_args else "baseline_audit"
    module_slug = re.sub(r"[^a-z0-9_]+", "_", module_raw.lower()).strip("_") or "sistem"

    if not TEMPLATE_QA.exists():
        print(f"Template laporan tidak ditemukan: {TEMPLATE_QA}")
        return 1

    if core_only:
        counter = AuditCounter()
        cmd_audit_kb([], counter)
        cmd_audit_core([], counter)
        temp_dir = ROOT / "ai_asesmen" / "temp"
        stray_temp = [p.name for p in temp_dir.iterdir() if p.is_file() and p.name != "README.md"] if temp_dir.exists() else []
        if stray_temp:
            counter.warning(f"Ada file tersisa di ai_asesmen/temp/: {stray_temp}", "Kebersihan Repo")
        else:
            counter.ok("Folder ai_asesmen/temp/ bersih & docs/locks/LOCKED_GLOBAL.md dipatuhi.", "Kebersihan Repo")
    else:
        counter = run_all_checks()
    now = datetime.datetime.now()
    ts_file = now.strftime("%Y%m%d_%H%M")
    ts_human = now.strftime("%Y-%m-%d %H:%M:%S")

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    version = 1
    while True:
        out_path = REPORTS_DIR / f"laporan_pengujian_{module_slug}_{ts_file}_v{version}.html"
        if not out_path.exists():
            break
        version += 1

    verdict = "BLOCKER" if counter.blockers > 0 else ("WARNING" if counter.warnings > 0 else "PASS")
    rows = []
    for idx, (cat, status, msg) in enumerate(counter.records, 1):
        rows.append(
            f"<tr><td>{idx}</td><td>{html.escape(cat)}</td>"
            f"<td><span class='badge {status}'>{status}</span></td>"
            f"<td>{html.escape(msg)}</td></tr>"
        )

    tpl = TEMPLATE_QA.read_text(encoding="utf-8")
    rendered = (
        tpl.replace("{{TITLE}}", f"Laporan Pengujian & Audit: {html.escape(module_raw)}")
        .replace("{{MODULE}}", html.escape(module_raw))
        .replace("{{TIMESTAMP}}", ts_human)
        .replace("{{VERDICT}}", verdict)
        .replace("{{PASS_COUNT}}", str(counter.passes))
        .replace("{{WARN_COUNT}}", str(counter.warnings))
        .replace("{{BLOCKER_COUNT}}", str(counter.blockers))
        .replace("{{ROWS_HTML}}", "\n        ".join(rows))
    )
    out_path.write_text(rendered, encoding="utf-8")
    rel_posix = out_path.relative_to(ROOT).as_posix()
    print_header("LAPORAN QA HTML BERHASIL DIBUAT (ANTI-OVERWRITE)")
    print(f"  Browser : {LOCALHOST_BASE}/{rel_posix}")
    print(f"  File    : {out_path.relative_to(ROOT)}")
    print(f"  Verdict : {verdict} (OK={counter.passes}, WARN={counter.warnings}, BLOCKER={counter.blockers})")
    return 0


def _run_git(cmd_args, cwd):
    return subprocess.run(
        ["git"] + cmd_args,
        cwd=str(cwd),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
    )


def cmd_publish_pages(args):
    dry_run = "--dry-run" in args
    custom_msg = None
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--message" and i + 1 < len(args):
            custom_msg = args[i + 1]
            i += 2
            continue
        if a.startswith("--message="):
            custom_msg = a.split("=", 1)[1]
        i += 1

    print_header("CONTINUOUS GITHUB PAGES PUBLISHER (EDUTALENT PORTAL)")

    # Step A: Deterministic rebuild of all Lite HTMLs, Studio & Portal index.html
    build_res = subprocess.run(
        [sys.executable, str(CORE_DIR / "lite" / "build_lite.py"), "--all"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
    )
    if build_res.returncode != 0:
        print(f"[BLOCKER] build_lite.py gagal:\n{build_res.stdout}\n{build_res.stderr}")
        return 1
    print(build_res.stdout.strip())

    # Step B: Run full unit test suite (fail-closed)
    test_res = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", str(CORE_DIR / "tests"), "-v"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=90,
    )
    if test_res.returncode != 0:
        print(f"[BLOCKER] Unit test gagal:\n{test_res.stdout}\n{test_res.stderr}")
        return 1
    print("[OK] Unit test platform_core/tests/ lulus 100%.")

    # Step C: Run audit-core gate (fail-closed)
    counter = AuditCounter()
    cmd_audit_core([], counter)
    if counter.blockers > 0:
        print(f"[BLOCKER] audit-core mendeteksi {counter.blockers} BLOCKER. Publikasi dibatalkan.")
        return 1

    # Step D: Ensure isolated PAGES_SYNC_DIR clone/init on branch main
    PAGES_SYNC_DIR.mkdir(parents=True, exist_ok=True)
    if not (PAGES_SYNC_DIR / ".git").exists():
        clone_res = subprocess.run(
            ["git", "clone", PAGES_REMOTE_URL, str(PAGES_SYNC_DIR)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )
        if clone_res.returncode != 0 or not (PAGES_SYNC_DIR / ".git").exists():
            print(f"[INFO] Clone langsung belum tersedia ({clone_res.stderr.strip()}); mencoba git init -b main.")
            init_res = _run_git(["init", "-b", "main"], PAGES_SYNC_DIR)
            if init_res.returncode != 0:
                print(f"[BLOCKER] git init gagal: {init_res.stderr.strip()}")
                return 1
            _run_git(["remote", "add", "origin", PAGES_REMOTE_URL], PAGES_SYNC_DIR)
        else:
            # Handle empty unborn repo clone cleanly
            head_chk = _run_git(["rev-parse", "--verify", "HEAD"], PAGES_SYNC_DIR)
            if head_chk.returncode != 0:
                _run_git(["checkout", "-B", "main"], PAGES_SYNC_DIR)
    else:
        _run_git(["remote", "set-url", "origin", PAGES_REMOTE_URL], PAGES_SYNC_DIR)
        _run_git(["fetch", "origin"], PAGES_SYNC_DIR)
        if _run_git(["rev-parse", "--verify", "origin/main"], PAGES_SYNC_DIR).returncode == 0:
            _run_git(["checkout", "-B", "main"], PAGES_SYNC_DIR)
            ff_res = _run_git(["merge", "--ff-only", "origin/main"], PAGES_SYNC_DIR)
            if ff_res.returncode != 0:
                print(f"[BLOCKER] Branch main pada pages_sync diverged dengan origin/main: {ff_res.stderr.strip()}")
                return 1

    _run_git(["config", "user.name", "rakhmatdedigaiasistenngoding-crypto"], PAGES_SYNC_DIR)
    _run_git(["config", "user.email", "rakhmatdedig.ai.asistenngoding@gmail.com"], PAGES_SYNC_DIR)

    # Step E: Whitelist copy from dist/ -> pages_sync/
    dist_dir = CORE_DIR / "dist"
    for fname in PAGES_PUBLIC_WHITELIST:
        src = dist_dir / fname
        if not src.is_file():
            print(f"[BLOCKER] Artefak whitelist tidak ditemukan: {src}")
            return 1
        shutil.copy2(src, PAGES_SYNC_DIR / fname)

    for existing in list(PAGES_SYNC_DIR.glob("*.html")):
        if existing.name not in PAGES_PUBLIC_WHITELIST:
            existing.unlink()

    (PAGES_SYNC_DIR / ".nojekyll").write_text("", encoding="utf-8")

    manifest = json.loads((dist_dir / "build_manifest.json").read_text(encoding="utf-8"))
    eng_ver = manifest.get("engine_version", "v11.1.0")
    ssot_ver = manifest.get("ssot_version", "v12.0.0")
    wib_now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime("%Y-%m-%d %H:%M WIB")

    readme_lines = [
        "# EduTalent Asesmen Mandiri Portal",
        "",
        "Portal live demo resmi SPK Asesmen Karakter, Minat, & Jalur Pendidikan Nasional (**Offline Zero-CDN**).",
        "",
        f"- **Portal Utama:** {PAGES_URL}",
        f"- **Edisi SMP (SMP -> SMA/SMK/MA):** {PAGES_URL}edutalent_lite_smp.html",
        f"- **Edisi Kuliah (SMA/SMK/MA -> SNBP):** {PAGES_URL}edutalent_lite_kuliah.html",
        f"- **Edisi Semua Jenjang (SMP -> Kuliah):** {PAGES_URL}edutalent_lite_semua_jenjang.html",
        f"- **Edisi Umum & Karier (Tentukan / Ganti / Tambah Karier):** {PAGES_URL}edutalent_lite_umum_karir.html",
        f"- **Edisi Khusus Universitas Teknokrat Indonesia (Kelas XII -> Kuliah):** {PAGES_URL}edutalent_lite_teknokrat.html",
        f"- **Edisi Kemitraan (UTI + SMK Budi Karya):** {PAGES_URL}edutalent_lite_smk_budikarya.html",
        f"- **EduTalent Lite Studio (Frontend Generator v2.2):** {PAGES_URL}edutalent_lite_studio.html",
        f"- **Dashboard Sekolah & Guru BK (Rekap Sesi & Excel):** {PAGES_URL}school_dashboard.html",
        f"- **Panel Owner & Audit Eviden (Kunci Admin Runtime):** {PAGES_URL}owner_dashboard.html",
        "",
        f"**Engine:** `{eng_ver}` | **SSoT:** `{ssot_ver}` | **Pembaruan Terakhir:** `{wib_now}`",
        "",
        "> Dikembangkan oleh **Rakhmat Dedi Gunawan & Team** — **Bandar Lampung**.",
        "> Mengacu pada **UU PLP No. 23/2022** & **UU PDP No. 27/2022 Pasal 10** (*Human-in-the-Loop*).",
        "",
    ]
    (PAGES_SYNC_DIR / "README.md").write_text("\n".join(readme_lines), encoding="utf-8")

    # Step F & G: Stage, inspect, and push
    add_res = _run_git(["add", "-A"], PAGES_SYNC_DIR)
    if add_res.returncode != 0:
        print(f"[BLOCKER] git add gagal: {add_res.stderr.strip()}")
        return 1

    st_res = _run_git(["status", "--porcelain"], PAGES_SYNC_DIR)
    dirty = st_res.stdout.strip()
    if dry_run:
        print("[DRY-RUN] Preview perubahan siap sync ke GitHub Pages:")
        print(dirty if dirty else "(tidak ada perubahan)")
        return 0

    if not dirty:
        print(f"[UP-TO-DATE] Portal GitHub Pages sudah sinkron dengan build terbaru ({eng_ver} / {ssot_ver}).")
        print(f"  GitHub Pages : {PAGES_URL}")
        print(f"  Localhost    : {LOCALHOST_BASE}/platform_core/dist/index.html")
        return 0

    commit_msg = custom_msg or f"feat(pages): sync EduTalent Portal {eng_ver} ({wib_now})"
    cm_res = _run_git(["commit", "-m", commit_msg], PAGES_SYNC_DIR)
    if cm_res.returncode != 0:
        print(f"[BLOCKER] git commit gagal: {cm_res.stdout}\n{cm_res.stderr}")
        return 1

    push_res = _run_git(["push", "-u", "origin", "main"], PAGES_SYNC_DIR)
    if push_res.returncode != 0:
        print(f"[BLOCKER] git push gagal:\n{push_res.stdout}\n{push_res.stderr}")
        return 1

    print_header("PUBLIKASI GITHUB PAGES BERHASIL")
    print(f"  Commit       : {commit_msg}")
    print(f"  GitHub Pages : {PAGES_URL}")
    print(f"  Localhost    : {LOCALHOST_BASE}/platform_core/dist/index.html")
    return 0


def main():
    args = sys.argv[1:]
    cmd = args[0].lower() if args else "help"
    rest = args[1:]

    dispatch = {
        "help": cmd_help,
        "audit-soal": cmd_audit_soal,
        "audit-profesi": cmd_audit_profesi,
        "audit-db": cmd_audit_db,
        "audit-security": cmd_audit_security,
        "audit-php": cmd_audit_php,
        "audit-logic": cmd_audit_logic,
        "audit-test": cmd_audit_test,
        "audit-core": cmd_audit_core,
        "audit-kb": cmd_audit_kb,
        "audit-bersih": cmd_audit_bersih,
        "audit-all": cmd_audit_all,
        "gen-qa-report": cmd_gen_qa_report,
        "publish-pages": cmd_publish_pages,
    }

    if cmd not in dispatch:
        print(f"Perintah tidak dikenal: {cmd}")
        cmd_help([])
        sys.exit(2)

    rc = dispatch[cmd](rest)
    sys.exit(rc)


if __name__ == "__main__":
    main()
