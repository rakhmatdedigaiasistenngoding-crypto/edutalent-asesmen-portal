/**
 * EduTalent Asesmen Mandiri — MASTER OWNER RECEIVER & DASHBOARD API (5 TAB EVIDEN)
 * Dikembangkan oleh Rakhmat Dedi Gunawan & Team • Bandar Lampung
 *
 * PRIVASI & KEAMANAN MUTLAK (OWNER-ONLY):
 * - Endpoint TULIS (doPost): hanya menerima kiriman eviden & penilaian dari aplikasi tanpa bisa membaca data apa pun.
 * - Endpoint BACA (doGet): wajib menyertakan OWNER_ADMIN_KEY yang disimpan secara rahasia di Script Properties Google Anda
 *   (TIDAK PERNAH ditanam di HTML / GitHub Pages publik).
 *
 * Cara Pasang Sekali Jalan (~2 Menit):
 * 1. Buka Spreadsheet Master Pribadi Anda -> Ekstensi -> Apps Script, hapus Code.gs lama, lalu tempel seluruh skrip ini.
 * 2. Buka ikon Gerigi (Project Settings / Setelan Proyek) -> Script Properties -> Add script property:
 *    - Property: OWNER_ADMIN_KEY
 *    - Value   : buat kata sandi/kunci rahasia kuat milik Anda sendiri (jangan dibagikan ke siapa pun)
 * 3. Klik Terapkan (Deploy) -> Deployment Baru -> Jenis: Aplikasi Web (Web App):
 *    - Execute as (Jalankan sebagai): Me (Saya)
 *    - Who has access (Yang memiliki akses): Anyone (Siapa saja — agar kiriman eviden siswa bisa masuk tanpa login Google)
 * 4. Salin URL Web App (/exec) -> masukkan di Studio / Owner Portal Anda untuk sinkronisasi otomatis.
 * 5. Untuk melihat/mengunduh seluruh tab di Owner Portal, buka owner_dashboard.html dan masukkan URL /exec + OWNER_ADMIN_KEY Anda.
 */

var SHEET_NAMES = {
  RINGKASAN: '01_Ringkasan_Hasil',
  VEKTOR: '02_Vektor_29_Dimensi',
  MENTAH: '03_Eviden_Jawaban_Mentah',
  ULASAN: '04_Penilaian_User_UX',
  KUNJUNGAN: '05_Statistik_Kunjungan'
};

var HEADERS_RINGKASAN = [
  'Session_ID', 'Tanggal', 'Waktu', 'Profile_ID', 'Jalur_Asesmen', 'Audience_Wording',
  'Mode_Tes', 'Total_Soal', 'Nama_Peserta', 'Jenjang_Kelas', 'Asal_Sekolah',
  'Status_Validitas', 'Flags_Validitas', 'IRV', 'Max_Longstring', 'Avg_Detik_Item',
  'Inconsistency_Rate', 'Tingkat_Keyakinan', 'Kode_RIASEC', 'SMA_Pct', 'SMK_Pct',
  'Top_1_Profesi', 'Skor_Top_1', 'Top_2_Profesi', 'Top_3_Profesi',
  'Top_1_SMK', 'Top_1_SMA_FaseF', 'Top_1_Prodi_SNBP', 'Engine_Version', 'Synced_At_ISO'
];

var HEADERS_VEKTOR = [
  'Session_ID', 'Tanggal', 'Jalur_Asesmen', 'Mode_Tes', 'Status_Validitas',
  'realistic', 'investigative', 'artistic', 'social', 'enterprising', 'conventional',
  'openness', 'conscientiousness', 'extraversion', 'agreeableness', 'emotional_stability',
  'stabilitas', 'pencapaian', 'kontribusi_sosial', 'otonomi', 'kreativitas', 'keseimbangan_hidup',
  'env_teknis', 'env_kolaboratif', 'env_terstruktur', 'env_tekanan', 'env_formal', 'env_outdoor',
  'acad_vokasi_praktik', 'acad_stem_komputasi', 'acad_sains_hayati', 'acad_ekonomi_bisnis', 'acad_sosial_hukum', 'acad_seni_bahasa'
];

var HEADERS_MENTAH = [
  'Session_ID', 'Tanggal', 'Profile_ID', 'Jalur_Asesmen', 'Audience_Wording',
  'Mode_Tes', 'Status_Validitas', 'Total_Terjawab', 'Answers_JSON', 'Timings_MS_JSON', 'Top5_Breakdown_JSON'
];

var HEADERS_ULASAN = [
  'Session_ID', 'Tanggal', 'Waktu', 'Profile_ID', 'Jalur_Asesmen', 'Jenjang_Kelas',
  'Mode_Tes', 'Kode_RIASEC', 'Top_1_Profesi', 'Status_Validitas',
  'Sesuai_Profil_1_5', 'Persen_Sesuai_Diri', 'Sesuai_Rekomendasi_1_5',
  'UX_Kemudahan_1_5', 'UX_Bahasa_1_5', 'UX_Laporan_1_5', 'Saran_Perbaikan',
  'Timestamp_ISO', 'Synced_At_ISO'
];

var HEADERS_KUNJUNGAN = [
  'Tanggal_WIB', 'Waktu_WIB', 'Page_ID', 'Visitor_ID_Anon', 'Tipe_Kunjungan', 'Referrer_Host', 'Bahasa', 'Synced_At_ISO'
];

function _safeSheetCell(val) {
  if (val === null || val === undefined) return '';
  var s = String(val);
  if (s && /^[=+\-@\t\r]/.test(s)) {
    return "'" + s;
  }
  return s;
}

function _safeEqual(a, b) {
  var sa = String(a || '');
  var sb = String(b || '');
  var len = Math.max(sa.length, sb.length);
  var diff = sa.length ^ sb.length;
  for (var i = 0; i < len; i++) {
    var ca = i < sa.length ? sa.charCodeAt(i) : 0;
    var cb = i < sb.length ? sb.charCodeAt(i) : 0;
    diff |= (ca ^ cb);
  }
  return sa.length > 0 && diff === 0;
}

function _getOrCreateSheet(ss, sheetName, headers) {
  var sh = ss.getSheetByName(sheetName);
  if (!sh) {
    sh = ss.insertSheet(sheetName);
  }
  if (sh.getLastRow() === 0) {
    sh.appendRow(headers);
    sh.getRange(1, 1, 1, headers.length).setFontWeight('bold');
    sh.setFrozenRows(1);
  }
  return sh;
}

function _readSheetObjects(ss, sheetName, expectedHeaders) {
  var sh = ss.getSheetByName(sheetName);
  if (!sh || sh.getLastRow() <= 1) {
    return { headers: expectedHeaders, rows: [] };
  }
  var values = sh.getDataRange().getValues();
  var hdr = values[0].map(function (h) { return String(h); });
  var rows = [];
  for (var i = 1; i < values.length; i++) {
    var obj = {};
    for (var c = 0; c < hdr.length; c++) {
      obj[hdr[c]] = values[i][c];
    }
    rows.push(obj);
  }
  return { headers: hdr, rows: rows };
}

function _avgField(rows, key) {
  var sum = 0, cnt = 0;
  for (var i = 0; i < rows.length; i++) {
    var n = Number(rows[i][key]);
    if (!isNaN(n) && rows[i][key] !== '' && rows[i][key] !== null) {
      sum += n;
      cnt++;
    }
  }
  return cnt > 0 ? Math.round((sum / cnt) * 100) / 100 : null;
}

function _handlePublicVisit(params) {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var pageId = String(params.page || 'portal_index').replace(/[^a-zA-Z0-9_-]/g, '').slice(0, 48) || 'portal_index';
    var vid = String(params.vid || '').replace(/[^a-zA-Z0-9_-]/g, '').slice(0, 32);
    var mode = params.mode === 'read' ? 'read' : 'hit';
    var isNewP = params.new_p === '1';
    var isNewT = params.new_t === '1';
    var refHost = String(params.ref || '').replace(/[^a-zA-Z0-9._-]/g, '').slice(0, 64);
    var lang = params.lang === 'en' ? 'en' : 'id';
    var now = new Date();
    var wibDate = Utilities.formatDate(now, 'Asia/Jakarta', 'yyyy-MM-dd');
    var wibTime = Utilities.formatDate(now, 'Asia/Jakarta', 'HH:mm:ss');
    var props = PropertiesService.getScriptProperties();
    var stats = { total_views: 0, total_unique: 0, today_date: wibDate, today_views: 0, pages: {} };
    try {
      var raw = props.getProperty('VISIT_STATS_V1');
      if (raw) stats = JSON.parse(raw) || stats;
    } catch (err) {}
    if (!stats.pages) stats.pages = {};
    if (!stats.pages[pageId]) stats.pages[pageId] = { views: 0, unique: 0 };
    if (stats.today_date !== wibDate) {
      stats.today_date = wibDate;
      stats.today_views = 0;
    }
    if (mode === 'hit') {
      stats.total_views = (stats.total_views || 0) + 1;
      stats.today_views = (stats.today_views || 0) + 1;
      stats.pages[pageId].views = (stats.pages[pageId].views || 0) + 1;
      if (isNewT) stats.total_unique = (stats.total_unique || 0) + 1;
      if (isNewP) stats.pages[pageId].unique = (stats.pages[pageId].unique || 0) + 1;
      props.setProperty('VISIT_STATS_V1', JSON.stringify(stats));
      var ss = SpreadsheetApp.getActiveSpreadsheet();
      var kSheet = _getOrCreateSheet(ss, SHEET_NAMES.KUNJUNGAN, HEADERS_KUNJUNGAN);
      kSheet.appendRow([
        _safeSheetCell(wibDate), _safeSheetCell(wibTime), _safeSheetCell(pageId), _safeSheetCell(vid),
        _safeSheetCell(isNewP ? 'Baru' : 'Kembali'), _safeSheetCell(refHost), _safeSheetCell(lang), _safeSheetCell(now.toISOString())
      ]);
    }
    var ps = stats.pages[pageId] || { views: 0, unique: 0 };
    return ContentService.createTextOutput(JSON.stringify({
      status: 'ok',
      scope: 'global',
      page_id: pageId,
      page_views: ps.views || 0,
      page_unique: ps.unique || 0,
      today_views: stats.today_views || 0,
      total_views: stats.total_views || 0,
      total_unique: stats.total_unique || 0
    })).setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}

function doGet(e) {
  var params = (e && e.parameter) || {};
  if (params.action === 'visit') {
    return _handlePublicVisit(params);
  }
  var expectedKey = PropertiesService.getScriptProperties().getProperty('OWNER_ADMIN_KEY');
  var providedKey = params.admin_key || '';

  if (!expectedKey || !_safeEqual(providedKey, expectedKey)) {
    return ContentService
      .createTextOutput(JSON.stringify({
        status: 'unauthorized',
        message: 'Akses baca khusus Owner EduTalent. Endpoint tulis tetap aktif.'
      }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var ring = _readSheetObjects(ss, SHEET_NAMES.RINGKASAN, HEADERS_RINGKASAN);
  var vek = _readSheetObjects(ss, SHEET_NAMES.VEKTOR, HEADERS_VEKTOR);
  var raw = _readSheetObjects(ss, SHEET_NAMES.MENTAH, HEADERS_MENTAH);
  var uls = _readSheetObjects(ss, SHEET_NAMES.ULASAN, HEADERS_ULASAN);

  var validCount = 0;
  for (var i = 0; i < ring.rows.length; i++) {
    if (String(ring.rows[i].Status_Validitas || '').toUpperCase() === 'VALID') validCount++;
  }

  var vStats = {};
  try { vStats = JSON.parse(PropertiesService.getScriptProperties().getProperty('VISIT_STATS_V1') || '{}') || {}; } catch (err) {}

  var kpis = {
    total_sessions: ring.rows.length,
    total_reviews: uls.rows.length,
    total_visits: vStats.total_views || 0,
    total_unique_visitors: vStats.total_unique || 0,
    valid_pct: ring.rows.length > 0 ? Math.round((validCount / ring.rows.length) * 1000) / 10 : 0,
    avg_fit_pct: _avgField(uls.rows, 'Persen_Sesuai_Diri'),
    avg_fit_profile: _avgField(uls.rows, 'Sesuai_Profil_1_5'),
    avg_fit_rec: _avgField(uls.rows, 'Sesuai_Rekomendasi_1_5'),
    avg_ux_ease: _avgField(uls.rows, 'UX_Kemudahan_1_5'),
    avg_ux_lang: _avgField(uls.rows, 'UX_Bahasa_1_5'),
    avg_ux_report: _avgField(uls.rows, 'UX_Laporan_1_5')
  };

  return ContentService
    .createTextOutput(JSON.stringify({
      status: 'ok',
      generated_at: new Date().toISOString(),
      developer: 'Rakhmat Dedi Gunawan & Team • Bandar Lampung',
      kpis: kpis,
      sheets: {
        ringkasan: ring,
        vektor: vek,
        jawaban_mentah: raw,
        ulasan: uls
      }
    }))
    .setMimeType(ContentService.MimeType.JSON);
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(15000);
  try {
    var rawBody = (e && e.postData && e.postData.contents) ? e.postData.contents : '{}';
    var payload = JSON.parse(rawBody);
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var action = payload.action || 'evidence_bundle';
    var nowIso = new Date().toISOString();

    if (action === 'review') {
      var uSheet = _getOrCreateSheet(ss, SHEET_NAMES.ULASAN, HEADERS_ULASAN);
      var rd = payload.data || {};
      var uRow = HEADERS_ULASAN.map(function (col) {
        if (col === 'Profile_ID') return _safeSheetCell(rd.Profile_ID || payload.profile_id || '');
        if (col === 'Synced_At_ISO') return _safeSheetCell(nowIso);
        return _safeSheetCell(rd[col] !== undefined ? rd[col] : '');
      });
      uSheet.appendRow(uRow);
      return ContentService
        .createTextOutput(JSON.stringify({ status: 'ok', sheet: SHEET_NAMES.ULASAN }))
        .setMimeType(ContentService.MimeType.JSON);
    }

    if (action === 'evidence_bundle') {
      var bundle = payload.data || {};
      var sum = bundle.summary || {};
      var vec = bundle.vectors_29 || {};
      var raw = bundle.raw_evidence || {};

      var sSheet = _getOrCreateSheet(ss, SHEET_NAMES.RINGKASAN, HEADERS_RINGKASAN);
      var sRow = HEADERS_RINGKASAN.map(function (col) {
        if (col === 'Profile_ID') return _safeSheetCell(sum.Profile_ID || payload.profile_id || '');
        if (col === 'Synced_At_ISO') return _safeSheetCell(nowIso);
        return _safeSheetCell(sum[col] !== undefined ? sum[col] : '');
      });
      sSheet.appendRow(sRow);

      var vSheet = _getOrCreateSheet(ss, SHEET_NAMES.VEKTOR, HEADERS_VEKTOR);
      var vRow = HEADERS_VEKTOR.map(function (col) {
        return _safeSheetCell(vec[col] !== undefined ? vec[col] : '');
      });
      vSheet.appendRow(vRow);

      var mSheet = _getOrCreateSheet(ss, SHEET_NAMES.MENTAH, HEADERS_MENTAH);
      var mRow = HEADERS_MENTAH.map(function (col) {
        if (col === 'Profile_ID') return _safeSheetCell(raw.Profile_ID || payload.profile_id || '');
        return _safeSheetCell(raw[col] !== undefined ? raw[col] : '');
      });
      mSheet.appendRow(mRow);

      return ContentService
        .createTextOutput(JSON.stringify({ status: 'ok', session_id: bundle.session_id || sum.Session_ID || '' }))
        .setMimeType(ContentService.MimeType.JSON);
    }

    return ContentService
      .createTextOutput(JSON.stringify({ status: 'ignored', message: 'Unknown action' }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ status: 'error', message: String(err) }))
      .setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}
