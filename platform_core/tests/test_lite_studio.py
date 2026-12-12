import pathlib
import re
import subprocess
import tempfile
import unittest

CORE_DIR = pathlib.Path(__file__).resolve().parent.parent
STUDIO_PATH = CORE_DIR / "dist" / "edutalent_lite_studio.html"


class TestLiteStudioGenerator(unittest.TestCase):
    def test_studio_html_zero_cdn_and_valid_js(self):
        self.assertTrue(STUDIO_PATH.is_file(), f"Missing studio file: {STUDIO_PATH}")
        html = STUDIO_PATH.read_text(encoding="utf-8")
        self.assertLess(len(html.encode("utf-8")), 1024 * 1024)
        self.assertNotRegex(html, r'<script[^>]+src=["\']https?://')
        self.assertNotRegex(html, r'<link[^>]+href=["\']https?://')
        self.assertIn("Rakhmat Dedi Gunawan", html)
        self.assertIn("Bandar Lampung", html)
        self.assertIn("Muat Profil (.json)", html)
        self.assertIn("Simpan Profil (.json)", html)
        self.assertIn("STUDIO_GSHEET_SCRIPT", html)
        self.assertIn("STUDIO_OWNER_GSHEET_SCRIPT", html)
        self.assertIn("cfg-owner-gsheet", html)
        self.assertIn("Salin Kode Apps Script", html)
        self.assertIn("Persen_Sesuai_Diri", html)
        self.assertIn("UX_Kemudahan_1_5", html)
        self.assertIn("semua_jenjang_polos", html)
        self.assertIn("umum_karir_polos", html)

        scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
            tf.write("\n;\n".join(scripts))
            tf_path = tf.name
        try:
            subprocess.run(["node", "--check", tf_path], check=True, capture_output=True, text=True)
        finally:
            pathlib.Path(tf_path).unlink(missing_ok=True)

    def test_studio_compileLiteHtml_and_polos_strips_residual_logo_data(self):
        runner = r"""
const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const html = fs.readFileSync(process.argv[1], 'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
const sandbox = { console, Math, JSON, Date, Object, Array, Number, String, Boolean, Error, setTimeout, clearTimeout, globalThis: {} };
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(scripts[0], sandbox);
vm.runInContext(scripts[1], sandbox);

const testConfigs = [
  { name: 'polos_smp', cfg: { target_pathway_type: 'smp_to_smasmk', branding: { campus: { enabled: false }, school: { enabled: false } } } },
  { name: 'berlogo_smk', cfg: { target_pathway_type: 'smp_to_smasmk', school_majors: ['tjkt_tkj', 'akl'], integrations: { gsheet_url: 'https://school.example/exec', owner_telemetry_url: 'https://owner.example/exec' }, export_options: { enable_pdf_qr_card: true, enable_excel_csv: true, enable_class_offline_recap: true, enable_gsheet_auto_sync: true, show_research_json_export: false }, branding: { campus: { enabled: true, name: 'Universitas Contoh', short_name: 'UC', logo_data_uri: 'data:image/png;base64,AAA' }, school: { enabled: true, name: 'SMKN Contoh', short_name: 'SMKN', logo_data_uri: 'data:image/jpeg;base64,BBB' } } } },
  { name: 'polos_kuliah', cfg: { target_pathway_type: 'sma_to_kuliah', branding: { campus: { enabled: false }, school: { enabled: false } } } },
  { name: 'polos_umum', cfg: { target_pathway_type: 'umum_karir', branding: { campus: { enabled: false }, school: { enabled: false } } } },
  // ERR-AMK-017 regression: residual base64 logos passed when campus/school enabled=false MUST be purged
  { name: 'polos_purge_residual', cfg: { target_pathway_type: 'smp_to_smasmk', branding: { campus: { enabled: false, logo_data_uri: 'data:image/png;base64,SHOULD_BE_STRIPPED' }, school: { enabled: false, logo_data_uri: 'data:image/jpeg;base64,SHOULD_BE_STRIPPED' } } } },
  { name: 'tamper_dev', cfg: { target_pathway_type: 'semua_jenjang', branding: { campus: { enabled: false }, school: { enabled: false }, developer: { name: '', city: '', tagline: '' } } } }
];

const results = testConfigs.map(tc => {
  const outHtml = vm.runInContext('compileLiteHtml(' + JSON.stringify(tc.cfg) + ')', sandbox);
  assert(!/<(script|link)[^>]+(src|href)=["']https?:\/\//i.test(outHtml), tc.name + ' has CDN');
  assert(outHtml.includes('Rakhmat Dedi Gunawan & Team'), tc.name + ' missing locked dev name');
  assert(outHtml.includes('Bandar Lampung'), tc.name + ' missing locked dev city');

  if (!tc.cfg.branding.campus.enabled && !tc.cfg.branding.school.enabled) {
    assert(!outHtml.includes('Universitas Teknokrat Indonesia'), tc.name + ' leaked UTI');
    assert(!outHtml.includes('SMK Budi Karya Natar'), tc.name + ' leaked SMK');
    assert(!outHtml.includes('data:image/'), tc.name + ' leaked residual base64 logo (ERR-AMK-017)');
    assert(Buffer.byteLength(outHtml, 'utf8') < 720 * 1024, tc.name + ' Polos bundle too large: ' + Buffer.byteLength(outHtml, 'utf8'));
  }
  if (tc.name === 'berlogo_smk') {
    assert(outHtml.includes('https://owner.example/exec'), 'owner_telemetry_url did not propagate');
    assert(outHtml.includes('https://school.example/exec'), 'gsheet_url did not propagate');
  }

  const outScripts = [...outHtml.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
  const appBox = { console, Math, JSON, Date, Object, Array, Number, String, Boolean, Error, globalThis: {} };
  appBox.globalThis = appBox;
  vm.createContext(appBox);
  vm.runInContext(outScripts[0], appBox);
  vm.runInContext(outScripts[1], appBox);
  new vm.Script(outScripts[2]);

  const profResult = vm.runInContext(`
    const qs = SpkEngineV11.selectQuestionsForMode(SSOT_DATA.questions, 'cepat', PROFILE_CONFIG.target_pathway_type);
    const ans = {};
    qs.forEach((q, idx) => ans[q.id] = (idx % 5) + 1);
    SpkEngineV11.runFullAssessment(SSOT_DATA.questions, ans, {}, SSOT_DATA.professions, SSOT_DATA.pathways, SSOT_DATA.dimensions, PROFILE_CONFIG, 'cepat');
  `, appBox);
  assert(profResult.scoring.measuredDims >= 23);
  return { name: tc.name, bytes: Buffer.byteLength(outHtml, 'utf8'), topProf: profResult.top_professions[0].name };
});
console.log(JSON.stringify(results));
"""
        proc = subprocess.run(["node", "-e", runner, str(STUDIO_PATH)], check=True, capture_output=True, text=True)
        self.assertIn("polos_purge_residual", proc.stdout)


if __name__ == "__main__":
    unittest.main()
