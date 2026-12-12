import hashlib
import json
import pathlib
import re
import subprocess
import tempfile
import unittest

CORE_DIR = pathlib.Path(__file__).resolve().parent.parent
DIST_DIR = CORE_DIR / "dist"


class TestLiteHtmlSmoke(unittest.TestCase):
    def _extract_scripts(self, html_text: str) -> str:
        blocks = re.findall(r"<script>(.*?)</script>", html_text, re.S)
        return "\n;\n".join(blocks)

    def test_dist_manifest_and_hashes(self):
        manifest = json.loads((DIST_DIR / "build_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest.get("engine_version"), "v11.1.0")
        self.assertGreaterEqual(len(manifest["builds"]), 7)
        for item in manifest["builds"]:
            fpath = DIST_DIR / item["output_file"]
            self.assertTrue(fpath.is_file(), f"Missing output {fpath}")
            self.assertEqual(hashlib.sha256(fpath.read_bytes()).hexdigest(), item["sha256"])

    def test_zero_cdn_and_js_syntax_and_e2e_modes(self):
        app_files = (
            "edutalent_lite_smp.html",
            "edutalent_lite_kuliah.html",
            "edutalent_lite_semua_jenjang.html",
            "edutalent_lite_umum_karir.html",
            "edutalent_lite_teknokrat.html",
            "edutalent_lite_smk_budikarya.html",
        )
        for fname in app_files:
            fpath = DIST_DIR / fname
            html = fpath.read_text(encoding="utf-8")
            self.assertLess(len(html.encode("utf-8")), 1024 * 1024)
            self.assertNotRegex(html, r'<script[^>]+src=["\']https?://')
            self.assertNotRegex(html, r'<link[^>]+href=["\']https?://')
            self.assertIn("Rakhmat Dedi Gunawan & Team", html)
            self.assertIn("Bandar Lampung", html)
            self.assertIn("23/2022", html)
            self.assertIn("27/2022", html)
            self.assertNotIn("Semua 12 Domain Profesi", html)
            # Raw JSON export hidden by default unless show_research_json_export: true
            self.assertRegex(html, r'"show_research_json_export"\s*:\s*false')

            combined_js = self._extract_scripts(html)
            with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
                tf.write(combined_js)
                tf_path = tf.name
            try:
                subprocess.run(["node", "--check", tf_path], check=True, capture_output=True, text=True)
            finally:
                pathlib.Path(tf_path).unlink(missing_ok=True)

            # E2E headless JS execution across Cepat / Standar / Lengkap via Node vm
            e2e_runner = """
const fs = require('fs');
const vm = require('vm');
const html = fs.readFileSync(process.argv[1], 'utf8');
const scripts = [...html.matchAll(/<script>([\\s\\S]*?)<\\/script>/g)].map(m => m[1]);
const sandbox = { console, Math, JSON, Date, Object, Array, Number, String, Boolean, Error, setTimeout, clearTimeout, globalThis: {} };
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(scripts[0], sandbox);
vm.runInContext(scripts[1], sandbox);
vm.runInContext(`
['cepat', 'standar', 'lengkap'].forEach(mode => {
  const qs = SpkEngineV11.selectQuestionsForMode(SSOT_DATA.questions, mode, PROFILE_CONFIG.target_pathway_type);
  const ans = {};
  const tim = {};
  qs.forEach((q, i) => {
    ans[q.id] = q.dimension_key === 'realistic' ? (q.tipe === 'Positif' ? 5 : 1) : ((i % 4) + 2);
    tim[q.id] = 3200;
  });
  const res = SpkEngineV11.runFullAssessment(
    SSOT_DATA.questions, ans, tim,
    SSOT_DATA.professions, SSOT_DATA.pathways,
    SSOT_DATA.dimensions, PROFILE_CONFIG, mode
  );
  if (res.scoring.measuredDims < 23) throw new Error(mode + ' expected >=23 dims, got ' + res.scoring.measuredDims);
  if (res.top_professions.length < 5) throw new Error(mode + ' expected >=5 professions');
  if (res.jalur_pendidikan.smk_national_ranked.length !== 34) throw new Error('expected 34 SMK');
  if (res.jalur_pendidikan.ma_mak_ranked.length !== 3) throw new Error('expected 3 MA/MAK');
  if (res.jalur_pendidikan.prodi_snbp_ranked.length !== 38) throw new Error('expected 38 Prodi SNBP');
  if (res.jalur_pendidikan.smk_tendency_pct + res.jalur_pendidikan.sma_tendency_pct !== 100) throw new Error('SMK+SMA != 100');
});
`, sandbox);
"""
            subprocess.run(["node", "-e", e2e_runner, str(fpath)], check=True, capture_output=True, text=True)

    def test_polos_has_zero_partner_leaks_and_zero_data_uri(self):
        expected_owner_exec = "https://script.google.com/macros/s/AKfycbyU1D2z8nW2wtlKiBaRupESpFr_ledOdiNGsGUrdfMRpmhmMUJJQHXpU-t03ajZOf-D/exec"
        polos_files = (
            "edutalent_lite_smp.html",
            "edutalent_lite_kuliah.html",
            "edutalent_lite_semua_jenjang.html",
            "edutalent_lite_umum_karir.html",
        )
        for fname in polos_files:
            polos = (DIST_DIR / fname).read_text(encoding="utf-8")
            self.assertNotIn("Teknokrat", polos)
            self.assertNotIn("SMK Budi Karya", polos)
            self.assertRegex(polos, r'"gsheet_url"\s*:\s*null')
            self.assertIn(expected_owner_exec, polos)
            self.assertNotRegex(polos, r"OWNER_ADMIN_KEY\s*[:=]\s*['\"][^'\"]+['\"]")
            self.assertNotIn("data:image/", polos)
            self.assertNotIn("rel=\"icon\"", polos)
            self.assertNotIn("__FAVICON_TAG__", polos)
            self.assertNotIn("Edisi Demo Umum", polos)
            self.assertNotIn("theme-uti", polos)
            self.assertIn("Bandar Lampung", polos)
        smp_html = (DIST_DIR / "edutalent_lite_smp.html").read_text(encoding="utf-8")
        self.assertRegex(smp_html, r'"audience_wording"\s*:\s*"smp"')

        uti = (DIST_DIR / "edutalent_lite_teknokrat.html").read_text(encoding="utf-8")
        self.assertIn('class="theme-uti"', uti)
        self.assertIn("Universitas Teknokrat Indonesia", uti)
        self.assertIn("Kampus Sang Juara", uti)
        self.assertIn("data:image/png;base64,", uti)
        self.assertIn('<link rel="icon" type="image/png" href="data:image/png;base64,', uti)
        self.assertNotIn("__FAVICON_TAG__", uti)
        self.assertIn("Tersedia di ", uti)
        self.assertRegex(uti, r'"audience_wording"\s*:\s*"sma"')
        self.assertRegex(uti, r'"target_pathway_type"\s*:\s*"sma_to_kuliah"')
        self.assertRegex(uti, r'"school"\s*:\s*\{[^}]*"enabled"\s*:\s*false')
        self.assertNotIn("SMK Budi Karya", uti)
        self.assertIn("Rakhmat Dedi Gunawan & Team", uti)
        self.assertIn("Bandar Lampung", uti)

        mitra = (DIST_DIR / "edutalent_lite_smk_budikarya.html").read_text(encoding="utf-8")
        self.assertIn("Universitas Teknokrat Indonesia", mitra)
        self.assertIn("SMK Budi Karya Natar", mitra)
        self.assertIn("Bandar Lampung", mitra)
        self.assertIn("data:image/png;base64,", mitra)
        self.assertIn("data:image/jpeg;base64,", mitra)
        self.assertNotIn('rel="icon"', mitra)
        self.assertNotIn("__FAVICON_TAG__", mitra)

    def test_portal_index_zero_cdn_links_and_no_local_path_leaks(self):
        portal_path = DIST_DIR / "index.html"
        self.assertTrue(portal_path.is_file(), f"Missing portal index: {portal_path}")
        manifest = json.loads((DIST_DIR / "build_manifest.json").read_text(encoding="utf-8"))
        portal_entries = [b for b in manifest.get("builds", []) if b.get("output_file") == "index.html"]
        self.assertEqual(len(portal_entries), 1, "index.html missing from build_manifest.json")
        self.assertEqual(hashlib.sha256(portal_path.read_bytes()).hexdigest(), portal_entries[0]["sha256"])

        portal_html = portal_path.read_text(encoding="utf-8")
        self.assertNotRegex(portal_html, r'<script[^>]+src=["\']https?://')
        self.assertNotRegex(portal_html, r'<link[^>]+href=["\']https?://')
        self.assertRegex(portal_html, r"Rakhmat Dedi Gunawan &(?:amp;)? Team")
        self.assertIn("Bandar Lampung", portal_html)
        self.assertIn("23/2022", portal_html)
        self.assertIn("27/2022", portal_html)

        for target in (
            "./edutalent_lite_smp.html",
            "./edutalent_lite_kuliah.html",
            "./edutalent_lite_semua_jenjang.html",
            "./edutalent_lite_umum_karir.html",
            "./edutalent_lite_teknokrat.html",
            "./edutalent_lite_smk_budikarya.html",
            "./edutalent_lite_studio.html",
            "./school_dashboard.html",
            "./owner_dashboard.html",
        ):
            self.assertIn(target, portal_html)

        for leak_token in ("file:///", "localhost", "d:\\OneDrive", "D:\\OneDrive", "C:\\Users", "C:\\xampp", "$\\rightarrow$"):
            self.assertNotIn(leak_token, portal_html)
        self.assertIn("portal-visit-bar", portal_html)
        self.assertNotIn("__OWNER_TELEMETRY_URL__", portal_html)

    def test_export_abc_qr_svg_excel_csv_injection_and_gsheet_hooks(self):
        fpath = DIST_DIR / "edutalent_lite_smp.html"
        html = fpath.read_text(encoding="utf-8")
        self.assertIn("Kartu Tindak Lanjut Peserta", html)
        self.assertIn("Penilaian Kesesuaian Hasil", html)
        self.assertIn("Unduh Excel (.csv)", html)
        self.assertIn("Rekap Kelas Offline", html)
        self.assertIn("sendRecordToGsheet", html)
        self.assertIn("Buka Semua Detail", html)
        self.assertNotIn("Unduh Rekap Ulasan", html)

        karir_html = (DIST_DIR / "edutalent_lite_umum_karir.html").read_text(encoding="utf-8")
        self.assertIn("Kartu Aksi Pengembangan Karier", karir_html)

        runner = r"""
const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const html = fs.readFileSync(process.argv[1], 'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
const sandbox = { console, Math, JSON, Date, Object, Array, Number, String, Boolean, Error, setTimeout, clearTimeout, assert, globalThis: {} };
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(scripts[0], sandbox);
vm.runInContext(scripts[1], sandbox);
vm.runInContext(scripts[2], sandbox);
vm.runInContext(`
  const H = EduTalentExportHelpers;
  assert(H && typeof H.generateQrSvg === 'function', 'EduTalentExportHelpers missing');
  assert(typeof H.buildFeedbackCsvContent === 'function', 'buildFeedbackCsvContent missing');

  const svgShort = H.generateQrSvg('EDUTALENT|BUDI|IX|SR|2026', 140);
  assert(svgShort.startsWith('<svg ') && svgShort.includes('<rect ') && svgShort.includes('<path d="M'), 'Invalid short QR SVG');

  const qs = SpkEngineV11.selectQuestionsForMode(SSOT_DATA.questions, 'cepat', 'smp_to_smasmk');
  const ans = {}, tim = {};
  qs.forEach((q, i) => { ans[q.id] = (i % 4) + 2; tim[q.id] = 3500; });
  const res = SpkEngineV11.runFullAssessment(SSOT_DATA.questions, ans, tim, SSOT_DATA.professions, SSOT_DATA.pathways, SSOT_DATA.dimensions, PROFILE_CONFIG, 'cepat');

  const maliciousParticipant = { name: '=SUM(A1:A5)', originSchool: '+cmd|evil', grade: '@Kelas IX', nisn: '123456' };
  const qrSmp = H.buildCompactQrCodeText(maliciousParticipant, res, 'smp_to_smasmk');
  const qrKuliah = H.buildCompactQrCodeText(maliciousParticipant, res, 'sma_to_kuliah');
  const qrKarir = H.buildCompactQrCodeText(maliciousParticipant, res, 'umum_karir');
  assert(qrSmp.includes('SMA:') && qrSmp.includes('/SMK:'), 'SMP QR missing SMA/SMK');
  assert(qrKuliah.includes('Prodi:') && !qrKuliah.includes('SMA:'), 'Kuliah QR must prioritize Prodi');
  assert(qrKarir.includes('Dom:') && !qrKarir.includes('SMA:'), 'Karir QR must prioritize Domain');
  assert(qrSmp.length <= 220, 'Invalid compact QR text length');
  const svgLong = H.generateQrSvg(qrSmp, 140);
  assert(svgLong.includes('viewBox="0 0 ') && svgLong.includes('<path d="M'), 'Invalid long QR SVG');

  const rec = H.buildRecordObject(maliciousParticipant, res, qrSmp);
  assert.strictEqual(Object.keys(rec).length, 27);
  const csv = H.buildCsvContent([rec]);
  assert(csv.startsWith('\\uFEFF'), 'Missing UTF-8 BOM');
  const lines = csv.slice(1).split('\\r\\n');
  assert.strictEqual(lines.length, 2);
  assert.strictEqual(lines[0].split(';').length, 27);
  assert(lines[1].includes("'=SUM(A1:A5)"), 'Failed to neutralize = formula');
  assert(lines[1].includes("'+cmd|evil"), 'Failed to neutralize + formula');
  assert(lines[1].includes("'@Kelas IX"), 'Failed to neutralize @ formula');

  const fbRec = H.buildFeedbackRecord(maliciousParticipant, res, {
    fit_profile: 5, fit_pct: 90, fit_rec: 4, ux_ease: 5, ux_lang: 5, ux_report: 4, note: '=1+1 saran'
  }, 'ET-TEST-001');
  assert.strictEqual(fbRec.Session_ID, 'ET-TEST-001', 'Session_ID override mismatch');
  const fbCsv = H.buildFeedbackCsvContent([fbRec]);
  assert(fbCsv.startsWith('\\uFEFF'), 'Feedback CSV missing UTF-8 BOM');
  const fbLines = fbCsv.slice(1).split('\\r\\n');
  assert.strictEqual(fbLines.length, 2);
  assert.strictEqual(fbLines[0].split(';').length, 16);
  assert(fbLines[0].includes('Persen_Sesuai_Diri') && fbLines[0].includes('UX_Kemudahan_1_5'));
  assert(fbLines[1].includes("'=1+1 saran"), 'Feedback CSV failed formula neutralization');

  const bundle = H.buildEvidenceBundle('ET-TEST-001', maliciousParticipant, res, ans, tim, 'smp');
  assert.strictEqual(bundle.session_id, 'ET-TEST-001');
  assert.strictEqual(Object.keys(bundle.summary).length, 29, 'summary field count mismatch');
  assert.strictEqual(Object.keys(bundle.vectors_29).length, 34, 'vectors_29 field count mismatch');
  assert.strictEqual(bundle.raw_evidence.Total_Terjawab, qs.length);
  assert.strictEqual(Object.keys(JSON.parse(bundle.raw_evidence.Answers_JSON)).length, qs.length);
  assert.strictEqual(Object.keys(JSON.parse(bundle.raw_evidence.Timings_MS_JSON)).length, qs.length);
  assert.strictEqual(JSON.parse(bundle.raw_evidence.Top5_Breakdown_JSON).length, 5);

  const chars = H.deriveProfessionCharacters(SSOT_DATA.professions[0]);
  assert.strictEqual(chars.length, 6, 'deriveProfessionCharacters expected 6 items');
  const acc = H.renderProfessionAccordion(SSOT_DATA.professions[0], '');
  assert(acc.startsWith('<details class="prof-acc">'), 'accordion must stay closed by default');
  assert(!acc.includes('<details class="prof-acc" open'), 'accordion must not be open by default');
  assert(acc.includes('Skill Utama') && acc.includes('Skill Pendukung') && acc.includes('Jalur Peningkatan Non-Formal'));
`, sandbox);
"""
        subprocess.run(["node", "-e", runner, str(fpath)], check=True, capture_output=True, text=True)

    def test_owner_dashboard_zero_cdn_no_hardcoded_secret_and_excel_4sheet_xml(self):
        dash_path = DIST_DIR / "owner_dashboard.html"
        self.assertTrue(dash_path.is_file(), f"Missing owner dashboard: {dash_path}")
        manifest = json.loads((DIST_DIR / "build_manifest.json").read_text(encoding="utf-8"))
        entries = [b for b in manifest.get("builds", []) if b.get("output_file") == "owner_dashboard.html"]
        self.assertEqual(len(entries), 1, "owner_dashboard.html missing from build_manifest.json")
        self.assertEqual(entries[0].get("type"), "owner_dashboard")
        self.assertEqual(hashlib.sha256(dash_path.read_bytes()).hexdigest(), entries[0]["sha256"])

        html = dash_path.read_text(encoding="utf-8")
        self.assertNotRegex(html, r'<script[^>]+src=["\']https?://')
        self.assertNotRegex(html, r'<link[^>]+href=["\']https?://')
        self.assertRegex(html, r"Rakhmat Dedi Gunawan &(?:amp;)? Team")
        self.assertIn("Bandar Lampung", html)
        self.assertNotIn("file:///", html)
        self.assertNotRegex(html, r"OWNER_ADMIN_KEY\s*[:=]\s*['\"][^'\"]+['\"]")

        runner = r"""
const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const html = fs.readFileSync(process.argv[1], 'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
const sandbox = { console, Math, JSON, Date, Object, Array, Number, String, Boolean, Error, assert, globalThis: {} };
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(scripts[0], sandbox);
vm.runInContext(scripts[1], sandbox);
vm.runInContext(`
  const H = OwnerDashboardHelpers;
  assert(H && typeof H.buildMultiSheetExcelXml === 'function', 'OwnerDashboardHelpers missing');
  const sheets = {
    ringkasan: { headers: ['Session_ID', 'Nama_Peserta'], rows: [{ Session_ID: 'ET-1', Nama_Peserta: 'Budi' }] },
    vektor: { headers: ['Session_ID', 'realistic'], rows: [{ Session_ID: 'ET-1', realistic: 78.5 }] },
    jawaban_mentah: { headers: ['Session_ID', 'Total_Terjawab'], rows: [{ Session_ID: 'ET-1', Total_Terjawab: 44 }] },
    ulasan: { headers: ['Session_ID', 'Persen_Sesuai_Diri', 'Saran_Perbaikan'], rows: [{ Session_ID: 'ET-1', Persen_Sesuai_Diri: 92, Saran_Perbaikan: '=EVIL()' }] }
  };
  const xml = H.buildMultiSheetExcelXml(sheets);
  assert(xml.includes('<Worksheet ss:Name="01_Ringkasan_Hasil">'));
  assert(xml.includes('<Worksheet ss:Name="02_Vektor_29_Dimensi">'));
  assert(xml.includes('<Worksheet ss:Name="03_Eviden_Jawaban_Mentah">'));
  assert(xml.includes('<Worksheet ss:Name="04_Penilaian_User_UX">'));
  assert(xml.includes('&apos;=EVIL()'), 'Excel XML failed OWASP formula neutralization');
  const csv = H.buildTabCsv(sheets.ulasan.headers, sheets.ulasan.rows);
  assert(csv.startsWith('\\uFEFF') && csv.includes("'=EVIL()"));
`, sandbox);
"""
        subprocess.run(["node", "-e", runner, str(dash_path)], check=True, capture_output=True, text=True)

    def test_school_dashboard_zero_cdn_isolation_and_excel_export(self):
        dash_path = DIST_DIR / "school_dashboard.html"
        self.assertTrue(dash_path.is_file(), f"Missing school dashboard: {dash_path}")
        manifest = json.loads((DIST_DIR / "build_manifest.json").read_text(encoding="utf-8"))
        entries = [b for b in manifest.get("builds", []) if b.get("output_file") == "school_dashboard.html"]
        self.assertEqual(len(entries), 1, "school_dashboard.html missing from build_manifest.json")
        self.assertEqual(entries[0].get("type"), "school_dashboard")
        self.assertEqual(hashlib.sha256(dash_path.read_bytes()).hexdigest(), entries[0]["sha256"])

        html = dash_path.read_text(encoding="utf-8")
        self.assertNotRegex(html, r'<script[^>]+src=["\']https?://')
        self.assertNotRegex(html, r'<link[^>]+href=["\']https?://')
        self.assertRegex(html, r"Rakhmat Dedi Gunawan &(?:amp;)? Team")
        self.assertIn("Bandar Lampung", html)
        self.assertNotIn("file:///", html)
        self.assertNotIn("04_Penilaian_User_UX", html)
        self.assertNotIn("1KJL_WC2NyZRZpnA8O7OlNYJqt4KoSRjUhPS8YBkK-Q8", html)
        self.assertNotRegex(html, r"SCHOOL_ACCESS_KEY\s*[:=]\s*['\"][^'\"]+['\"]")
        self.assertNotRegex(html, r"OWNER_ADMIN_KEY\s*[:=]\s*['\"][^'\"]+['\"]")

        runner = r"""
const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const html = fs.readFileSync(process.argv[1], 'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
const sandbox = { console, Math, JSON, Date, Object, Array, Number, String, Boolean, Error, assert, globalThis: {} };
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(scripts[0], sandbox);
vm.runInContext(scripts[1], sandbox);
vm.runInContext(`
  const S = SchoolDashboardHelpers;
  assert(S && typeof S.buildSchoolExcelXml === 'function', 'SchoolDashboardHelpers missing');
  const rows = [{
    Tanggal: '05/12/2026', Waktu: '09:00', Nama_Peserta: '=EVIL()', Jenjang_Kelas: 'IX A',
    Asal_Sekolah: 'SMPN 1', NIS_NISN: '123', Mode_Tes: 'STANDAR', Status_Validitas: 'VALID',
    Tingkat_Keyakinan: 'Tinggi', Kode_RIASEC: 'IR', R_Pct: 72, I_Pct: 88, A_Pct: 45, S_Pct: 50,
    E_Pct: 48, C_Pct: 60, SMA_Pct: 62, SMK_Pct: 38, Top_1_Profesi: 'Software Engineer',
    Skor_Top_1: 89.4, Top_2_Profesi: 'Data Scientist', Top_3_Profesi: 'Cloud Architect',
    Jalur_Utama: 'SMA Fase F', Top_1_SMK: 'PPLG', Top_1_SMA_FaseF: 'MIPA',
    Top_1_Prodi_SNBP: 'S1 Informatika', Kode_Ringkas_QR: 'EDUTALENT|IXA|IR'
  }];
  const xml = S.buildSchoolExcelXml(rows, { session_label: '05/12/2026 | STANDAR', grade_label: 'IX A' });
  assert(xml.includes('<Worksheet ss:Name="01_Ringkasan_Sesi">'));
  assert(xml.includes('<Worksheet ss:Name="02_Data_Siswa_Sesi">'));
  assert(xml.includes('&apos;=EVIL()'), 'School Excel XML failed OWASP formula neutralization');
  const csv = S.buildSchoolCsv(rows);
  assert(csv.startsWith('\\uFEFF') && csv.includes("'=EVIL()"), 'School CSV failed OWASP neutralization');
  const parsed = S.parseCsvText(csv);
  assert.strictEqual(parsed.length, 1);
  assert.strictEqual(parsed[0].Kode_RIASEC, 'IR');
`, sandbox);
"""
        subprocess.run(["node", "-e", runner, str(dash_path)], check=True, capture_output=True, text=True)

    def test_uti_prodi_matcher_zero_false_positives(self):
        uti_path = DIST_DIR / "edutalent_lite_teknokrat.html"
        runner = r"""
const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const html = fs.readFileSync(process.argv[1], 'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
const sandbox = { console, Math, JSON, Date, Object, Array, Number, String, Boolean, Error, setTimeout, clearTimeout, assert, globalThis: {} };
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(scripts[0], sandbox);
vm.runInContext(scripts[1], sandbox);
vm.runInContext(scripts[2], sandbox);
vm.runInContext(`
  const H = EduTalentExportHelpers;
  assert(H && typeof H.isCampusPartnerProdi === 'function', 'isCampusPartnerProdi missing');
  assert.strictEqual(PROFILE_CONFIG.campus_partner_prodi.length, 14, 'Expected exact 14 UTI prodis (12 S1 + 2 S2)');

  const trueCases = [
    'S1 Informatika',
    'S1 Teknik Informatika',
    'S1 Sistem Informasi',
    'S1 Teknologi Informasi',
    'S1 Teknik Elektro',
    'S1 Teknik Komputer',
    'S1 Teknik Sipil',
    'S1 Manajemen',
    'S1 Akuntansi',
    'S1 Sastra Inggris',
    'S1 Pendidikan Bahasa Inggris',
    'S1 Pendidikan Matematika',
    'S1 Pendidikan Olahraga',
    'S2 Ilmu Komputer',
    'S2 Ilmu Komputer (Lanjut Pascasarjana)',
    'S2 Magister Ilmu Komputer',
    'S2 Bahasa Inggris',
    'S2 Bahasa Inggris (Lanjut Pascasarjana)',
    'S2 Magister Bahasa Inggris'
  ];
  trueCases.forEach(c => assert.strictEqual(H.isCampusPartnerProdi(c), true, 'Expected true for ' + c));

  const falseCases = [
    'D4 Transportasi Udara / Manajemen Lalu Lintas Udara',
    'D4 Manajemen Keselamatan Transportasi Jalan (PKTJ)',
    'D4 Sistem Informasi Geografis',
    'D4 Teknik Informatika (Politeknik)',
    'D4 Keamanan Sistem Informasi / Poltek SSN',
    'D3 Manajemen Informatika',
    'D4 / S1 Manajemen Perhotelan (Poltekpar)',
    'D4 Akuntansi Sektor Publik / Manajemen Keuangan Negara (PKN STAN)',
    'S1 Manajemen Sumberdaya Perairan',
    'S1 Manajemen Zakat & Wakaf',
    'S1 Manajemen Transportasi',
    'S1 Manajemen Perhotelan',
    'S1 Akuntansi Syariah',
    'S1 Pendidikan Teknologi Informasi',
    'PPG Pendidikan Jasmani',
    'S1 Matematika / Ilmu Komputer',
    'S2 Kesehatan Masyarakat (M.K.M.)',
    'S2 Psikologi Pendidikan / Klinis',
    'S2 Linguistik Terapan',
    'S1 + S2 / S3 Bidang Ilmu Spesifik',
    'S1 & S2 Bidang Riset Terkait'
  ];
  falseCases.forEach(c => assert.strictEqual(H.isCampusPartnerProdi(c), false, 'False positive for ' + c));

  let foundS2Ilkom = false;
  let foundS2Bing = false;
  SSOT_DATA.professions.forEach(p => {
    (p.akademik.kuliah_prodi || []).forEach(pr => {
      if (pr === 'S2 Ilmu Komputer (Lanjut Pascasarjana)') {
        foundS2Ilkom = true;
        assert.strictEqual(H.isCampusPartnerProdi(pr), true, 'Expected UTI badge for S2 Ilmu Komputer');
      }
      if (pr === 'S2 Bahasa Inggris (Lanjut Pascasarjana)') {
        foundS2Bing = true;
        assert.strictEqual(H.isCampusPartnerProdi(pr), true, 'Expected UTI badge for S2 Bahasa Inggris');
      }
      if (/^(D3|D4|PPG)\b/i.test(pr.trim())) {
        assert.strictEqual(H.isCampusPartnerProdi(pr), false, 'Non-S1/S2 prodi leaked UTI badge: ' + pr);
      }
    });
  });
  assert(foundS2Ilkom && foundS2Bing, 'Expected S2 UTI continuation pathways in SSOT_DATA.professions');
`, sandbox);
"""
        subprocess.run(["node", "-e", runner, str(uti_path)], check=True, capture_output=True, text=True)

    def test_lite_dark_mode_and_bilingual_id_en_paket1(self):
        """Pastikan Dark Mode & Bilingual ID/EN Paket 1 aktif di Lite (Polos & UTI) tanpa leak & tanpa campuran kredit."""
        smp_path = DIST_DIR / "edutalent_lite_smp.html"
        uti_path = DIST_DIR / "edutalent_lite_teknokrat.html"

        smp_html = smp_path.read_text(encoding="utf-8")
        uti_html = uti_path.read_text(encoding="utf-8")

        for label, html in [("SMP", smp_html), ("UTI", uti_html)]:
            self.assertIn("body.dark-mode", html, f"{label} harus punya CSS dark-mode")
            self.assertIn("id=\"btn-toggle-dark\"", html, f"{label} harus punya tombol dark mode")
            self.assertIn("id=\"btn-lang-id\"", html, f"{label} harus punya tombol ID")
            self.assertIn("id=\"btn-lang-en\"", html, f"{label} harus punya tombol EN")
            self.assertIn("@media print", html, f"{label} harus punya media print")

        self.assertNotIn("theme-uti", smp_html, "Polos tidak boleh mengandung CSS theme-uti")
        self.assertNotIn("data:image/webp;base64,", smp_html, "Polos tidak boleh menyematkan data URI banner mitra")
        self.assertIn("body.theme-uti.dark-mode", uti_html, "UTI harus mengandung CSS body.theme-uti.dark-mode")
        self.assertIn("data:image/webp;base64,", uti_html, "UTI harus menyematkan data URI banner gedung kampus")

        runner = r"""
const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
function runLiteCheck(filePath, expectedAudienceId, expectUti) {
  const html = fs.readFileSync(filePath, 'utf8');
  const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
  const storage = new Map();
  const sandbox = {
    console, Math, JSON, Date, Object, Array, Number, String, Boolean, Error, setTimeout, clearTimeout, assert,
    localStorage: {
      getItem: (k) => storage.has(k) ? storage.get(k) : null,
      setItem: (k, v) => storage.set(k, String(v))
    },
    globalThis: {}
  };
  sandbox.globalThis = sandbox;
  vm.createContext(sandbox);
  vm.runInContext(scripts[0], sandbox);
  vm.runInContext(scripts[1], sandbox);
  vm.runInContext(scripts[2], sandbox);
  vm.runInContext(`
    const H = EduTalentExportHelpers;
    assert.strictEqual(typeof H.setLang, 'function', 'setLang missing');
    assert.strictEqual(typeof H.setDarkMode, 'function', 'setDarkMode missing');
    assert.strictEqual(typeof H.getDevName, 'function', 'getDevName missing');
    assert.strictEqual(typeof H.getUiText, 'function', 'getUiText missing');
    assert.strictEqual(typeof H.getDimLabel, 'function', 'getDimLabel missing');
    assert.strictEqual(typeof H.resolveAudienceWording, 'function', 'resolveAudienceWording missing');

    // Mode ID (default)
    H.setLang('id');
    assert.strictEqual(H.resolveAudienceWording(), ${JSON.stringify(expectedAudienceId)});
    assert.strictEqual(H.getUiText('dev_by'), 'Dikembangkan oleh');
    assert.strictEqual(H.getDevName(), 'Rakhmat Dedi Gunawan & Tim');
    const allDims = (SSOT_DATA.dimensions.groups || []).flatMap(g => g.dimensions || []);
    const dimRealistic = allDims.find(d => d.key === 'realistic');
    assert(dimRealistic, 'realistic dim missing');
    assert.strictEqual(H.getDimLabel(dimRealistic), dimRealistic.student_label || dimRealistic.label);

    // Mode EN (Paket 1)
    H.setLang('en');
    assert.strictEqual(H.resolveAudienceWording(), 'en');
    assert.strictEqual(H.getUiText('dev_by'), 'Developed by');
    assert.strictEqual(H.getDevName(), 'Rakhmat Dedi Gunawan & Team');
    assert.strictEqual(H.getDimLabel(dimRealistic), 'Realistic (Practical & Hands-On)');

    // Verify all 196 questions have >= 20-char English wording & active text
    assert.strictEqual(SSOT_DATA.questions.length, 196);
    SSOT_DATA.questions.forEach(q => {
      assert(q.wording && typeof q.wording.en === 'string' && q.wording.en.trim().length >= 20, 'Short/missing EN wording: ' + q.id);
      assert.strictEqual(SpkEngineV11.getQuestionText(q, H.resolveAudienceWording()), q.wording.en, 'getQuestionText did not switch to EN for ' + q.id);
    });

    // Verify Paket 1 profession accordion headings translated while preserving proper campus/prodi names
    const profSample = SSOT_DATA.professions.find(p => (p.akademik.kuliah_prodi || []).some(pr => pr.includes('S1 Informatika'))) || SSOT_DATA.professions[0];
    const campusShort = (PROFILE_CONFIG.branding && PROFILE_CONFIG.branding.campus && PROFILE_CONFIG.branding.campus.short_name) || '';
    const accEn = H.renderProfessionAccordion(profSample, campusShort);
    assert(accEn.includes('Core Skills'), 'Accordion EN missing Core Skills');
    assert(accEn.includes('Supporting Skills'), 'Accordion EN missing Supporting Skills');
    assert(accEn.includes('Non-Formal Upskilling Pathways'), 'Accordion EN missing Non-Formal Upskilling Pathways');
    assert(accEn.includes('S1 Informatika'), 'Official prodi name must stay untranslated');
    if (${expectUti ? 'true' : 'false'}) {
      assert(accEn.includes('Available at UTI'), 'UTI accordion EN missing Available at UTI');
      assert(accEn.includes('Universitas Teknokrat Indonesia') || htmlCheckIncludesKampus, 'Kampus check');
    }

    // Dark mode state toggle
    H.setDarkMode(true);
    assert.strictEqual(storageGet('edutalent_pref_theme'), 'dark');
    H.setDarkMode(false);
    assert.strictEqual(storageGet('edutalent_pref_theme'), 'light');
  `, Object.assign(sandbox, {
    htmlCheckIncludesKampus: true,
    storageGet: (k) => storage.get(k)
  }));
}
runLiteCheck(process.argv[1], 'smp', false);
runLiteCheck(process.argv[2], 'sma', true);
"""
        subprocess.run(["node", "-e", runner, str(smp_path), str(uti_path)], check=True, capture_output=True, text=True)

    def test_uti_campus_showcase_card_and_polos_isolation(self):
        """Pastikan Card Campus Showcase UTI terhidrasi lengkap dengan gambar & link resmi, sementara Polos tetap nol kebocoran."""
        uti_path = DIST_DIR / "edutalent_lite_teknokrat.html"
        smp_path = DIST_DIR / "edutalent_lite_smp.html"
        studio_path = DIST_DIR / "edutalent_lite_studio.html"

        self.assertLess(uti_path.stat().st_size, 1024 * 1024, "edutalent_lite_teknokrat.html exceeded 1 MB")
        self.assertLess(studio_path.stat().st_size, 1024 * 1024, "edutalent_lite_studio.html exceeded 1 MB")

        runner = r"""
const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
function inspectHtml(p) {
  const html = fs.readFileSync(p, 'utf8');
  const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
  const sandbox = { console, Math, JSON, Date, Object, Array, Number, String, Boolean, Error, setTimeout, clearTimeout, assert, globalThis: {} };
  sandbox.globalThis = sandbox;
  vm.createContext(sandbox);
  vm.runInContext(scripts[0], sandbox);
  vm.runInContext(scripts[1], sandbox);
  vm.runInContext(scripts[2], sandbox);
  return sandbox;
}

const utiSb = inspectHtml(process.argv[1]);
vm.runInContext(`
  assert(PROFILE_CONFIG.campus_showcase && PROFILE_CONFIG.campus_showcase.enabled === true, 'UTI showcase must be enabled');
  assert.strictEqual(PROFILE_CONFIG.campus_showcase.gallery_photos.length, 4, 'Expected 4 UTI showcase photos');
  PROFILE_CONFIG.campus_showcase.gallery_photos.forEach(ph => {
    assert(ph.data_uri && ph.data_uri.startsWith('data:image/webp;base64,'), 'Missing webp data URI in gallery');
  });
  const menuCard = EduTalentExportHelpers.renderCampusShowcaseCard('menu', []);
  assert(menuCard.includes('campus-showcase-menu'), 'Missing showcase section ID');
  assert(menuCard.includes('ACQUIN') && menuCard.includes('IABEE') && menuCard.includes('WURI'), 'Missing key UTI facts');
  assert(menuCard.includes('UKM Robotic') && menuCard.includes('spmb.teknokrat.ac.id'), 'Missing UKM/SPMB link');
  assert(menuCard.includes('target="_blank"'), 'Missing external target=_blank links');

  const socialUrls = [
    'https://www.instagram.com/teknokrat_official/',
    'https://www.instagram.com/pmbteknokrat/',
    'https://www.tiktok.com/@teknokrat_university',
    'https://www.youtube.com/@UNIVERSITASTEKNOKRATINDONESIA',
    'https://www.facebook.com/teknokrat',
    'https://twitter.com/teknokrat_id'
  ];
  socialUrls.forEach(u => assert(menuCard.includes(u), 'Missing social URL on menuCard: ' + u));

  const resCard = EduTalentExportHelpers.renderCampusShowcaseCard('result', ['I', 'R', 'C']);
  assert(resCard.includes('campus-showcase-result') && resCard.includes('IRC'), 'Missing RIASEC personalization on result showcase');
  assert(resCard.includes('S1 Informatika'), 'Expected IRC prodi recommendation');
  assert(resCard.includes('https://wa.me/6281278115505'), 'Missing smart FTIK faculty WA routing on IRC result');
  assert(resCard.includes('https://wa.me/6282279920145'), 'Missing primary SPMB WA link');
  assert(resCard.includes('https://wa.me/6285830512141'), 'Missing Beasiswa WA link');
  assert(resCard.includes('https://wa.me/6282278651992'), 'Missing Pascasarjana WA link in CP Hub');
  assert(resCard.includes('IRC'), 'Expected prefilled RIASEC code inside WA consultative flow');
  socialUrls.forEach(u => assert(resCard.includes(u), 'Missing social URL on resCard: ' + u));
`, utiSb);

const smpSb = inspectHtml(process.argv[2]);
vm.runInContext(`
  const emptyCard = EduTalentExportHelpers.renderCampusShowcaseCard('menu', []);
  assert.strictEqual(emptyCard, '', 'Polos must return empty showcase string');
`, smpSb);
"""
        subprocess.run(["node", "-e", runner, str(uti_path), str(smp_path)], check=True, capture_output=True, text=True)

    def test_visitor_counter_near_footer_and_apps_script_visit_tab(self):
        """Pastikan pembaca & penghitung kunjungan dekat footer aktif di Portal & Lite, serta Apps Script memuat 05_Statistik_Kunjungan sambil menjaga OWNER_ADMIN_KEY."""
        for fname in ("edutalent_lite_teknokrat.html", "edutalent_lite_smp.html"):
            html = (DIST_DIR / fname).read_text(encoding="utf-8")
            self.assertIn("initVisitCounter", html)
            self.assertIn("visit-counter-bar", html)
            self.assertIn("btn-scroll-top", html)
            self.assertIn("scroll-top-btn", html)

        uti_html = (DIST_DIR / "edutalent_lite_teknokrat.html").read_text(encoding="utf-8")
        smp_html = (DIST_DIR / "edutalent_lite_smp.html").read_text(encoding="utf-8")
        portal_html = (DIST_DIR / "index.html").read_text(encoding="utf-8")
        self.assertIn("body.theme-uti .scroll-top-btn", uti_html)
        self.assertNotIn("body.theme-uti .scroll-top-btn", smp_html)
        self.assertIn("btn-scroll-top", portal_html)
        self.assertIn("scroll-top-btn", portal_html)

        gs_path = CORE_DIR / "lite" / "owner_evidence_apps_script.gs"
        gs_txt = gs_path.read_text(encoding="utf-8")
        self.assertIn("05_Statistik_Kunjungan", gs_txt)
        self.assertIn("params.action === 'visit'", gs_txt)
        self.assertIn("OWNER_ADMIN_KEY", gs_txt)


if __name__ == "__main__":
    unittest.main()
