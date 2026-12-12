/**
 * EduTalent Asesmen Mandiri — Google Apps Script Receiver & Dashboard API Khusus Sekolah
 * Dikembangkan oleh Rakhmat Dedi Gunawan & Team • Bandar Lampung
 *
 * CATATAN PRIVASI:
 * Skrip sekolah ini HANYA menerima & membaca rekap hasil asesmen siswa (`Hasil_Asesmen`).
 * Evaluasi internal pengembang (Ulasan/UX) tidak dikirim ke spreadsheet sekolah.
 *
 * Cara Pasang (4 Langkah Cepat untuk Guru BK / Operator Sekolah):
 * 1. Buka Google Sheets baru (mis. "Rekap Asesmen EduTalent Sekolah") -> Ekstensi -> Apps Script.
 *    Hapus isi Code.gs lama, lalu tempel seluruh kode ini & Simpan.
 * 2. Buka Setelan Proyek (ikon Gerigi) -> Properti Skrip (Script Properties) -> Tambahkan:
 *    - Properti : SCHOOL_ACCESS_KEY
 *    - Nilai    : buat kata sandi sekolah pilihan Anda (dibagikan ke Guru BK saja)
 * 3. Klik Terapkan (Deploy) -> Deployment Baru -> Jenis: Aplikasi Web (Web App):
 *    - Jalankan sebagai (Execute as): Saya (Me)
 *    - Yang memiliki akses (Who has access): Siapa saja (Anyone)
 * 4. Salin URL Web App (/exec):
 *    - Tempel di EduTalent Lite Studio agar aplikasi sekolah otomatis mengirim hasil.
 *    - Gunakan URL (/exec) + SCHOOL_ACCESS_KEY di Dashboard Sekolah & Guru BK untuk melihat hasil per sesi & Export Excel.
 */

var SHEET_HEADERS = [
  'Tanggal',
  'Waktu',
  'Nama_Peserta',
  'Jenjang_Kelas',
  'Asal_Sekolah',
  'NIS_NISN',
  'Mode_Tes',
  'Status_Validitas',
  'Tingkat_Keyakinan',
  'Kode_RIASEC',
  'R_Pct',
  'I_Pct',
  'A_Pct',
  'S_Pct',
  'E_Pct',
  'C_Pct',
  'SMA_Pct',
  'SMK_Pct',
  'Top_1_Profesi',
  'Skor_Top_1',
  'Top_2_Profesi',
  'Top_3_Profesi',
  'Jalur_Utama',
  'Top_1_SMK',
  'Top_1_SMA_FaseF',
  'Top_1_Prodi_SNBP',
  'Kode_Ringkas_QR',
  'Profile_ID',
  'Synced_At_ISO'
];

function _getOrCreateSheet(ss, sheetName, headers) {
  var sh = ss.getSheetByName(sheetName);
  if (!sh) {
    sh = ss.insertSheet(sheetName);
    sh.appendRow(headers);
    sh.getRange(1, 1, 1, headers.length).setFontWeight('bold');
    sh.setFrozenRows(1);
  } else if (sh.getLastRow() === 0) {
    sh.appendRow(headers);
    sh.getRange(1, 1, 1, headers.length).setFontWeight('bold');
    sh.setFrozenRows(1);
  }
  return sh;
}

function _safeSheetCell(val) {
  var s = val === null || val === undefined ? '' : String(val);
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
    diff |= (sa.charCodeAt(i) || 0) ^ (sb.charCodeAt(i) || 0);
  }
  return diff === 0 && sa.length > 0;
}

function _readSheetObjects(ss, sheetName) {
  var sh = ss.getSheetByName(sheetName);
  if (!sh || sh.getLastRow() < 2) {
    return { headers: SHEET_HEADERS, rows: [] };
  }
  var values = sh.getDataRange().getValues();
  var headers = values[0].map(function (h) { return String(h); });
  var rows = [];
  for (var r = 1; r < values.length; r++) {
    var obj = {};
    for (var c = 0; c < headers.length; c++) {
      obj[headers[c]] = values[r][c];
    }
    rows.push(obj);
  }
  return { headers: headers, rows: rows };
}

function doGet(e) {
  var params = (e && e.parameter) || {};
  var providedKey = params.key || '';
  var expectedKey = PropertiesService.getScriptProperties().getProperty('SCHOOL_ACCESS_KEY') || '';

  if (!_safeEqual(providedKey, expectedKey)) {
    return ContentService
      .createTextOutput(JSON.stringify({
        status: 'unauthorized',
        service: 'EduTalent Dashboard Sekolah Receiver',
        message: 'Kunci akses sekolah (SCHOOL_ACCESS_KEY) tidak valid atau belum diatur di Script Properties.'
      }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var data = _readSheetObjects(ss, 'Hasil_Asesmen');
  return ContentService
    .createTextOutput(JSON.stringify({
      status: 'ok',
      service: 'EduTalent Dashboard Sekolah Receiver',
      developer: 'Rakhmat Dedi Gunawan & Team • Bandar Lampung',
      sheet_name: 'Hasil_Asesmen',
      total: data.rows.length,
      headers: data.headers,
      rows: data.rows,
      generated_at: new Date().toISOString()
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
    var action = payload.action || 'assessment_result';

    if (action === 'review') {
      return ContentService
        .createTextOutput(JSON.stringify({
          status: 'ignored',
          message: 'Evaluasi pengguna dikelola eksklusif di Master Owner.'
        }))
        .setMimeType(ContentService.MimeType.JSON);
    }

    var aSheet = _getOrCreateSheet(ss, 'Hasil_Asesmen', SHEET_HEADERS);
    var d = payload.data || {};
    var row = [
      _safeSheetCell(d.Tanggal || ''),
      _safeSheetCell(d.Waktu || ''),
      _safeSheetCell(d.Nama_Peserta || ''),
      _safeSheetCell(d.Jenjang_Kelas || ''),
      _safeSheetCell(d.Asal_Sekolah || ''),
      _safeSheetCell(d.NIS_NISN || ''),
      _safeSheetCell(d.Mode_Tes || ''),
      _safeSheetCell(d.Status_Validitas || ''),
      _safeSheetCell(d.Tingkat_Keyakinan || ''),
      _safeSheetCell(d.Kode_RIASEC || ''),
      _safeSheetCell(d.R_Pct),
      _safeSheetCell(d.I_Pct),
      _safeSheetCell(d.A_Pct),
      _safeSheetCell(d.S_Pct),
      _safeSheetCell(d.E_Pct),
      _safeSheetCell(d.C_Pct),
      _safeSheetCell(d.SMA_Pct),
      _safeSheetCell(d.SMK_Pct),
      _safeSheetCell(d.Top_1_Profesi || ''),
      _safeSheetCell(d.Skor_Top_1),
      _safeSheetCell(d.Top_2_Profesi || ''),
      _safeSheetCell(d.Top_3_Profesi || ''),
      _safeSheetCell(d.Jalur_Utama || ''),
      _safeSheetCell(d.Top_1_SMK || ''),
      _safeSheetCell(d.Top_1_SMA_FaseF || ''),
      _safeSheetCell(d.Top_1_Prodi_SNBP || ''),
      _safeSheetCell(d.Kode_Ringkas_QR || ''),
      _safeSheetCell(payload.profile_id || ''),
      _safeSheetCell(new Date().toISOString())
    ];
    aSheet.appendRow(row);

    return ContentService
      .createTextOutput(JSON.stringify({ status: 'ok', sheet: 'Hasil_Asesmen' }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ status: 'error', message: String(err) }))
      .setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}
