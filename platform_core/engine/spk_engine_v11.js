(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.SpkEngineV11 = factory();
  }
}(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  var DEFAULT_GROUP_WEIGHTS = {
    riasec: 0.42,
    trait: 0.28,
    work_values: 0.15,
    environment: 0.15
  };

  var DEFAULT_GROUP_METRICS = {
    riasec: 'hybrid_prox_centered',
    trait: 'hybrid_prox_centered',
    work_values: 'formal_saw',
    environment: 'symmetric_prox',
    academic_pref: 'symmetric_prox'
  };

  function clamp(minVal, maxVal, x) {
    if (x < minVal) return minVal;
    if (x > maxVal) return maxVal;
    return x;
  }

  function clamp01(x) {
    return clamp(0, 1, x);
  }

  function round2(x) {
    return Math.round((x + 1e-12) * 100) / 100;
  }

  function round4(x) {
    return Math.round((x + 1e-12) * 10000) / 10000;
  }

  function isStudentPathway(pathwayType) {
    var pt = String(pathwayType || 'smp_to_smasmk').toLowerCase();
    return pt === 'smp_to_smasmk' || pt === 'sma_to_kuliah' || pt === 'semua_jenjang';
  }

  function getQuestionText(q, audienceWording) {
    if (!q) return '';
    if (audienceWording && q.wording && q.wording[audienceWording]) {
      return q.wording[audienceWording];
    }
    return q.soal || '';
  }

  /**
   * Select & sequence questions with Deterministic Interleaved Sequencing:
   * rounds across all active dimensions and alternates Positif/Reflektif
   * so no two consecutive items share the same dimension_key (eliminates false-positive LONGSTRING).
   */
  function selectQuestionsForMode(allQuestions, mode, pathwayType) {
    var m = (mode || 'standar').toLowerCase();
    var includeAcad = isStudentPathway(pathwayType);

    var filtered = allQuestions.filter(function (q) {
      var isAcad = (q.group === 'academic_pref');
      if (isAcad && (!includeAcad || m === 'simulasi' || m === 'trial')) {
        return false;
      }
      if (m === 'simulasi' || m === 'trial') return !!q.tier_simulasi;
      if (m === 'cepat') return !!q.tier_cepat;
      if (m === 'standar') return !!q.tier_standar;
      return q.tier_lengkap !== false;
    });

    // Bucket by dimension_key and alternate Positif/Reflektif within each dimension
    var buckets = {};
    var dimOrder = [];
    var sorted = filtered.slice().sort(function (a, b) { return a.id - b.id; });

    for (var i = 0; i < sorted.length; i++) {
      var q = sorted[i];
      if (!buckets[q.dimension_key]) {
        buckets[q.dimension_key] = { pos: [], ref: [] };
        dimOrder.push(q.dimension_key);
      }
      if (q.tipe === 'Reflektif') buckets[q.dimension_key].ref.push(q);
      else buckets[q.dimension_key].pos.push(q);
    }

    var mixedByDim = {};
    var maxLen = 0;
    for (var d = 0; d < dimOrder.length; d++) {
      var dk = dimOrder[d];
      var b = buckets[dk];
      var arr = [];
      var pi = 0, ri = 0;
      while (pi < b.pos.length || ri < b.ref.length) {
        if (pi < b.pos.length) arr.push(b.pos[pi++]);
        if (ri < b.ref.length) arr.push(b.ref[ri++]);
      }
      mixedByDim[dk] = arr;
      if (arr.length > maxLen) maxLen = arr.length;
    }

    var interleaved = [];
    for (var pass = 0; pass < maxLen; pass++) {
      for (var di = 0; di < dimOrder.length; di++) {
        var list = mixedByDim[dimOrder[di]];
        if (pass < list.length) {
          interleaved.push(list[pass]);
        }
      }
    }
    return interleaved;
  }

  function scoreResponses(questions, rawAnswersMap, dimensionsSsoT) {
    var sums = {};
    var counts = {};
    var answers = rawAnswersMap || {};
    var hasAcadQuestions = false;

    for (var i = 0; i < questions.length; i++) {
      var q = questions[i];
      if (q.group === 'academic_pref') hasAcadQuestions = true;
      var rawVal = answers[q.id] !== undefined ? answers[q.id] : answers[String(q.id)];
      if (rawVal === undefined || rawVal === null) continue;
      var num = Number(rawVal);
      if (!(num >= 1 && num <= 5)) continue;

      var eff = (q.tipe === 'Reflektif') ? (6 - num) : num;
      var norm = (eff - 1) / 4.0;
      var dk = q.dimension_key;
      sums[dk] = (sums[dk] || 0) + norm;
      counts[dk] = (counts[dk] || 0) + 1;
    }

    var vectors = {};
    var byDim = {};
    var coreTotal = 0;
    var coreMeasured = 0;
    var groups = dimensionsSsoT.groups || [];

    for (var g = 0; g < groups.length; g++) {
      var grp = groups[g];
      var dims = grp.dimensions || [];
      var arr = [];
      for (var d = 0; d < dims.length; d++) {
        var dim = dims[d];
        coreTotal++;
        var c = counts[dim.key] || 0;
        if (c > 0) {
          var val = sums[dim.key] / c;
          arr.push(val);
          byDim[dim.key] = val;
          coreMeasured++;
        } else {
          arr.push(null);
          byDim[dim.key] = null;
        }
      }
      vectors[grp.key] = arr;
    }

    var acadTotal = 0;
    var acadMeasured = 0;
    var acadGrp = dimensionsSsoT.academic_group;
    if (acadGrp && Array.isArray(acadGrp.dimensions)) {
      var aArr = [];
      for (var ad = 0; ad < acadGrp.dimensions.length; ad++) {
        var adim = acadGrp.dimensions[ad];
        acadTotal++;
        var ac = counts[adim.key] || 0;
        if (ac > 0) {
          var aval = sums[adim.key] / ac;
          aArr.push(aval);
          byDim[adim.key] = aval;
          acadMeasured++;
        } else {
          aArr.push(null);
          byDim[adim.key] = null;
        }
      }
      vectors[acadGrp.key] = aArr;
    }

    var includeAcadCount = hasAcadQuestions || acadMeasured > 0;
    var totalDims = coreTotal + (includeAcadCount ? acadTotal : 0);
    var measuredDims = coreMeasured + (includeAcadCount ? acadMeasured : 0);

    return {
      vectors: vectors,
      byDimension: byDim,
      counts: counts,
      measuredCoreDims: coreMeasured,
      totalCoreDims: coreTotal,
      measuredAcadDims: acadMeasured,
      measuredDims: measuredDims,
      totalDims: totalDims,
      coverageRatio: totalDims > 0 ? round4(measuredDims / totalDims) : 0
    };
  }

  function evaluateValidity(questions, rawAnswersMap, timingsMs) {
    var answers = rawAnswersMap || {};
    var timings = timingsMs || {};
    var rawSeq = [];
    var timeSeq = [];
    var pairBuckets = {};

    for (var i = 0; i < questions.length; i++) {
      var q = questions[i];
      var rawVal = answers[q.id] !== undefined ? answers[q.id] : answers[String(q.id)];
      if (rawVal === undefined || rawVal === null) continue;
      var num = Number(rawVal);
      if (!(num >= 1 && num <= 5)) continue;

      rawSeq.push(num);

      var tMs = timings[q.id] !== undefined ? timings[q.id] : timings[String(q.id)];
      if (tMs !== undefined && tMs !== null && Number(tMs) > 0) {
        timeSeq.push(Number(tMs));
      }

      var eff = (q.tipe === 'Reflektif') ? (6 - num) : num;
      var norm = (eff - 1) / 4.0;
      if (!pairBuckets[q.dimension_key]) {
        pairBuckets[q.dimension_key] = { pos: [], ref: [] };
      }
      if (q.tipe === 'Reflektif') {
        pairBuckets[q.dimension_key].ref.push(norm);
      } else {
        pairBuckets[q.dimension_key].pos.push(norm);
      }
    }

    var n = rawSeq.length;
    if (n === 0) {
      return {
        status: 'RENDAH',
        flags: ['TIDAK_ADA_JAWABAN'],
        metrics: { answered: 0, avg_seconds_per_item: null, max_longstring: 0, irv: 0, inconsistent_pairs: 0, total_paired_dims: 0 },
        message: 'Belum ada jawaban yang tersimpan untuk dievaluasi.'
      };
    }

    var flags = [];

    var avgSec = null;
    var minTimingRequired = Math.min(n, Math.max(5, Math.floor(n * 0.5)));
    if (timeSeq.length >= minTimingRequired && timeSeq.length > 0) {
      var tSum = 0;
      for (var ti = 0; ti < timeSeq.length; ti++) tSum += timeSeq[ti];
      avgSec = round2((tSum / timeSeq.length) / 1000.0);
      if (avgSec < 1.5) {
        flags.push('SPEEDING');
      }
    }

    var maxRun = 1;
    var curRun = 1;
    for (var j = 1; j < n; j++) {
      if (rawSeq[j] === rawSeq[j - 1]) {
        curRun++;
        if (curRun > maxRun) maxRun = curRun;
      } else {
        curRun = 1;
      }
    }
    var longstringLimit = Math.min(12, Math.ceil(0.55 * n));
    if (n >= 8 && maxRun >= longstringLimit) {
      flags.push('LONGSTRING');
    }

    var mean = 0;
    for (var m = 0; m < n; m++) mean += rawSeq[m];
    mean /= n;
    var sqDiff = 0;
    for (var k = 0; k < n; k++) {
      var d = rawSeq[k] - mean;
      sqDiff += d * d;
    }
    var irv = round4(Math.sqrt(sqDiff / n));
    if (n >= 10 && irv < 0.35) {
      flags.push('LOW_VARIANCE');
    }

    var pairedDims = 0;
    var inconsistentPairs = 0;
    var bucketKeys = Object.keys(pairBuckets);
    for (var b = 0; b < bucketKeys.length; b++) {
      var bk = pairBuckets[bucketKeys[b]];
      if (bk.pos.length > 0 && bk.ref.length > 0) {
        pairedDims++;
        var pAvg = bk.pos.reduce(function (acc, v) { return acc + v; }, 0) / bk.pos.length;
        var rAvg = bk.ref.reduce(function (acc, v) { return acc + v; }, 0) / bk.ref.length;
        if (Math.abs(pAvg - rAvg) >= 0.50 - 1e-9) {
          inconsistentPairs++;
        }
      }
    }
    var inconsRate = pairedDims > 0 ? round4(inconsistentPairs / pairedDims) : 0;
    if (pairedDims >= 4 && inconsRate >= 0.45) {
      flags.push('INCONSISTENT_PAIRING');
    }

    var status = 'VALID';
    var message = 'Pola jawaban konsisten dan wajar untuk dianalisis sebagai pendukung keputusan.';
    if (flags.length >= 2 || (flags.indexOf('LOW_VARIANCE') !== -1 && flags.indexOf('LONGSTRING') !== -1)) {
      status = 'RENDAH';
      message = 'Terdeteksi pola pengisian kurang reflektif (misalnya jawaban seragam beruntun, terlalu cepat, atau berlawanan antar-butir). Pertimbangkan mengulang agar pemetaan lebih akurat.';
    } else if (flags.length === 1) {
      status = 'PERINGATAN';
      message = 'Sebagian pola jawaban menunjukkan indikasi tergesa-gesa atau kurang variatif (' + flags[0] + '). Gunakan hasil ini bersama diskusi guru BK/orang tua.';
    }

    return {
      status: status,
      flags: flags,
      metrics: {
        answered: n,
        avg_seconds_per_item: avgSec,
        max_longstring: maxRun,
        irv: irv,
        inconsistent_pairs: inconsistentPairs,
        total_paired_dims: pairedDims,
        inconsistency_rate: inconsRate
      },
      message: message
    };
  }

  /**
   * Compute group fit (SPK v11.1):
   * - formal_saw: 1 - 1.15 * sum(w_i * |u_i - t_i|)
   * - symmetric_prox: 1 - 1.25 * sqrt(sum(w_i * (u_i - t_i)^2))
   * - hybrid_prox_centered (or hybrid_prox_cosine):
   *     prox = 1 - 1.35 * RMSE, shape = Centered Pearson (with flat-profile guard <0.04 -> 0.35),
   *     score = 0.55 * prox + 0.45 * shape
   */
  function computeContinuousGroupFit(userArr, targetArr, mode, dimWeights) {
    if (!Array.isArray(userArr) || !Array.isArray(targetArr) || userArr.length === 0) {
      return null;
    }

    var validIndices = [];
    var rawW = [];
    var wSum = 0;
    var len = Math.min(userArr.length, targetArr.length);

    for (var i = 0; i < len; i++) {
      var u = userArr[i];
      var t = targetArr[i];
      if (u !== null && u !== undefined && t !== null && t !== undefined) {
        var w = (dimWeights && dimWeights[i] !== undefined) ? Number(dimWeights[i]) : 1.0;
        if (w > 0) {
          validIndices.push(i);
          rawW.push(w);
          wSum += w;
        }
      }
    }

    if (validIndices.length === 0 || wSum <= 0) {
      return null;
    }

    if (mode === 'formal_saw') {
      var absSum = 0;
      for (var si = 0; si < validIndices.length; si++) {
        var idxS = validIndices[si];
        var nwS = rawW[si] / wSum;
        absSum += nwS * Math.abs(userArr[idxS] - targetArr[idxS]);
      }
      var sawClamped = clamp01(1.0 - (1.15 * absSum));
      return { score: sawClamped, prox: sawClamped, cosine: null, dims_used: validIndices.length };
    }

    var sqErr = 0;
    var uBar = 0;
    var tBar = 0;
    for (var j = 0; j < validIndices.length; j++) {
      var idx = validIndices[j];
      var nw = rawW[j] / wSum;
      var uVal = userArr[idx];
      var tVal = targetArr[idx];
      var diff = uVal - tVal;
      sqErr += nw * diff * diff;
      uBar += nw * uVal;
      tBar += nw * tVal;
    }
    var rmse = Math.sqrt(sqErr);

    if (mode === 'symmetric_prox') {
      var symProx = clamp01(1.0 - (1.25 * rmse));
      return { score: symProx, prox: symProx, cosine: null, dims_used: validIndices.length };
    }

    // hybrid_prox_centered (Centered Pearson Shape + Calibrated RMSE Proximity)
    var prox = clamp01(1.0 - (1.35 * rmse));
    var cov = 0;
    var varU = 0;
    var varT = 0;
    for (var c = 0; c < validIndices.length; c++) {
      var cIdx = validIndices[c];
      var wNorm = rawW[c] / wSum;
      var du = userArr[cIdx] - uBar;
      var dt = targetArr[cIdx] - tBar;
      cov += wNorm * du * dt;
      varU += wNorm * du * du;
      varT += wNorm * dt * dt;
    }
    var sdU = Math.sqrt(varU);
    var sdT = Math.sqrt(varT);
    var shape;
    if (sdU < 0.04) {
      shape = 0.35; // flat undifferentiated respondent guard
    } else if (sdT < 0.04) {
      shape = 0.50;
    } else {
      var pearson = clamp(-1.0, 1.0, cov / (sdU * sdT));
      shape = clamp01((pearson + 1.0) / 2.0);
    }

    var hybrid = clamp01((0.55 * prox) + (0.45 * shape));
    return { score: hybrid, prox: prox, cosine: shape, dims_used: validIndices.length };
  }

  function rankTargets(userVectors, targets, dimensionsSsoT, groupWeightsOverride, includeAcademic) {
    var groupsMeta = (dimensionsSsoT && dimensionsSsoT.groups) ? dimensionsSsoT.groups : [];
    var weightsCfg = {};
    var metricsCfg = {};
    var dimLabelsByGroup = {};

    if (groupsMeta.length > 0) {
      for (var g = 0; g < groupsMeta.length; g++) {
        var gm = groupsMeta[g];
        weightsCfg[gm.key] = (groupWeightsOverride && groupWeightsOverride[gm.key] !== undefined)
          ? groupWeightsOverride[gm.key]
          : gm.default_weight;
        metricsCfg[gm.key] = gm.metric || DEFAULT_GROUP_METRICS[gm.key] || 'symmetric_prox';
        dimLabelsByGroup[gm.key] = gm.dimensions || [];
      }
    } else {
      weightsCfg = Object.assign({}, DEFAULT_GROUP_WEIGHTS, groupWeightsOverride || {});
      metricsCfg = Object.assign({}, DEFAULT_GROUP_METRICS);
    }

    if (includeAcademic && dimensionsSsoT && dimensionsSsoT.academic_group) {
      var ag = dimensionsSsoT.academic_group;
      var aW = Number(ag.pathway_weight || 0.22);
      var coreScale = 1.0 - aW;
      Object.keys(weightsCfg).forEach(function (k) {
        weightsCfg[k] = Number(weightsCfg[k]) * coreScale;
      });
      weightsCfg[ag.key] = aW;
      metricsCfg[ag.key] = ag.metric || 'symmetric_prox';
      dimLabelsByGroup[ag.key] = ag.dimensions || [];
    }

    var groupKeys = Object.keys(weightsCfg);
    var ranked = [];

    for (var i = 0; i < targets.length; i++) {
      var tgt = targets[i];
      var groupResults = {};
      var activeWeightSum = 0;

      for (var k = 0; k < groupKeys.length; k++) {
        var gk = groupKeys[k];
        var w = Number(weightsCfg[gk] || 0);
        if (w <= 0) continue;
        var fit = computeContinuousGroupFit(userVectors[gk], tgt[gk], metricsCfg[gk], null);
        if (fit !== null) {
          groupResults[gk] = fit;
          activeWeightSum += w;
        }
      }

      var finalUnit = 0;
      var weightsUsed = {};
      var breakdown = {};
      var activeKeys = Object.keys(groupResults);
      if (activeWeightSum > 0) {
        for (var ak = 0; ak < activeKeys.length; ak++) {
          var agk = activeKeys[ak];
          var normW = Number(weightsCfg[agk]) / activeWeightSum;
          weightsUsed[agk] = round4(normW);
          finalUnit += normW * groupResults[agk].score;
          breakdown[agk] = {
            score_pct: round2(groupResults[agk].score * 100),
            prox_pct: round2(groupResults[agk].prox * 100),
            cosine_pct: groupResults[agk].cosine !== null ? round2(groupResults[agk].cosine * 100) : null,
            weight_applied: round4(normW)
          };
        }
      }

      var dimAlignments = [];
      for (var gki = 0; gki < groupKeys.length; gki++) {
        var gkName = groupKeys[gki];
        var uVec = userVectors[gkName];
        var tVec = tgt[gkName];
        var dimsList = dimLabelsByGroup[gkName] || [];
        if (!uVec || !tVec) continue;
        for (var di = 0; di < Math.min(uVec.length, tVec.length); di++) {
          if (uVec[di] === null || uVec[di] === undefined || tVec[di] === null || tVec[di] === undefined) continue;
          var meta = dimsList[di] || { label: gkName + '_' + di, student_label: gkName + '_' + di };
          var proxDim = 1.0 - Math.abs(uVec[di] - tVec[di]);
          var priority = (0.65 * proxDim) + (0.35 * ((uVec[di] + tVec[di]) / 2.0));
          dimAlignments.push({
            group: gkName,
            key: meta.key || (gkName + '_' + di),
            label: meta.student_label || meta.label,
            user_pct: round2(uVec[di] * 100),
            target_pct: round2(tVec[di] * 100),
            fit_pct: round2(proxDim * 100),
            is_true_strength: (uVec[di] >= 0.60 - 1e-9 && tVec[di] >= 0.60 - 1e-9),
            priority: priority
          });
        }
      }

      // Prioritize true strengths (user>=60% & target>=60%) so 50%==50% never ranks above real strengths
      var trueStrengths = dimAlignments.filter(function (a) { return a.is_true_strength; })
        .sort(function (a, b) {
          if (b.priority !== a.priority) return b.priority - a.priority;
          return b.fit_pct - a.fit_pct;
        });
      var strengths = trueStrengths.slice(0, 3);
      if (strengths.length < 3) {
        var fallback = dimAlignments.filter(function (a) { return !a.is_true_strength; })
          .sort(function (a, b) {
            if (b.fit_pct !== a.fit_pct) return b.fit_pct - a.fit_pct;
            return b.target_pct - a.target_pct;
          });
        strengths = strengths.concat(fallback.slice(0, 3 - strengths.length));
      }

      var gaps = dimAlignments.slice().sort(function (a, b) {
        if (a.fit_pct !== b.fit_pct) return a.fit_pct - b.fit_pct;
        return b.target_pct - a.target_pct;
      }).slice(0, 2);

      ranked.push({
        id: tgt.id,
        name: tgt.name,
        domain: tgt.domain || tgt.bidang || tgt.rumpun || null,
        score: round2(finalUnit * 100),
        breakdown: breakdown,
        weights_used: weightsUsed,
        top_strengths: strengths,
        growth_notes: gaps,
        source: tgt
      });
    }

    ranked.sort(function (a, b) {
      if (b.score !== a.score) return b.score - a.score;
      return String(a.id).localeCompare(String(b.id));
    });

    return ranked;
  }

  function recommendSmaVsSmk(scoringResult, rankedProfessions, pathwaysSsoT, profileConfig, dimensionsSsoT) {
    var vectors = scoringResult.vectors;
    var hasAcad = !!(vectors.academic_pref && vectors.academic_pref.some(function (v) { return v !== null; }));

    var smkAll = rankTargets(vectors, (pathwaysSsoT && pathwaysSsoT.smk_concentrations) || [], dimensionsSsoT, null, hasAcad);
    var smaAll = rankTargets(vectors, (pathwaysSsoT && pathwaysSsoT.sma_fase_f_clusters) || [], dimensionsSsoT, null, hasAcad);
    var maMakAll = rankTargets(vectors, (pathwaysSsoT && pathwaysSsoT.ma_mak_pathways) || [], dimensionsSsoT, null, hasAcad);
    var prodiAll = rankTargets(vectors, (pathwaysSsoT && pathwaysSsoT.prodi_snbp_catalog) || [], dimensionsSsoT, null, hasAcad);

    var rScore = vectors.riasec && vectors.riasec[0] !== null ? vectors.riasec[0] : 0.5;
    var iScore = vectors.riasec && vectors.riasec[1] !== null ? vectors.riasec[1] : 0.5;
    var envTeknis = vectors.environment && vectors.environment[0] !== null ? vectors.environment[0] : 0.5;
    var openness = vectors.trait && vectors.trait[0] !== null ? vectors.trait[0] : 0.5;

    var topSmk = smkAll.length > 0 ? smkAll[0].score : 50;
    var topSma = smaAll.length > 0 ? smaAll[0].score : 50;
    var clusterRatio = (topSmk + topSma > 0) ? (topSmk / (topSmk + topSma)) : 0.5;
    var vokasiPref = (hasAcad && vectors.academic_pref[0] !== null) ? vectors.academic_pref[0] : 0.50;
    var appliedNum = (rScore + envTeknis) / 2.0;
    var conceptNum = (iScore + openness) / 2.0;
    var appliedRatio = (appliedNum + conceptNum > 0) ? (appliedNum / (appliedNum + conceptNum)) : 0.5;

    var smkUnit = (0.50 * clusterRatio) + (0.35 * vokasiPref) + (0.15 * appliedRatio);
    var smkPct = Math.max(20, Math.min(80, Math.round(smkUnit * 100)));
    var smaPct = 100 - smkPct;

    var trackLabel;
    var trackRationale;
    if (smkPct >= 55) {
      trackLabel = 'Kecenderungan Lebih Kuat ke Jalur Vokasi Praktik (SMK / MAK)';
      trackRationale = 'Keselarasan tertinggi ada pada konsentrasi keahlian terapan (termasuk orientasi belajar berbasis proyek/bengkel/lab). Lulusan SMK/MAK tetap memiliki peluang melanjutkan ke D4/S1.';
    } else if (smaPct >= 55) {
      trackLabel = 'Kecenderungan Lebih Kuat ke Jalur Akademik Konseptual (SMA Fase F / MA)';
      trackRationale = 'Kekuatan analitis, konseptual, serta kesesuaian dengan rumpun keilmuan akademik memberi kecocokan lebih tinggi pada pemilihan Mata Pelajaran Pilihan Fase F SMA/MA menuju perguruan tinggi.';
    } else {
      trackLabel = 'Seimbang — Terbuka Kuat di Kedua Jalur (SMA/MA maupun SMK/MAK)';
      trackRationale = 'Skor kecocokan klaster SMA/MA dan SMK Anda berimbang. Anda dapat memilih berdasarkan preferensi porsi praktik langsung vs pendalaman konsep teori serta kesiapan studi lanjut.';
    }

    var partnerSchoolIds = (profileConfig && Array.isArray(profileConfig.school_majors)) ? profileConfig.school_majors : [];
    var partnerSchoolRanked = [];
    if (partnerSchoolIds.length > 0) {
      partnerSchoolRanked = smkAll.filter(function (item) {
        return partnerSchoolIds.indexOf(item.id) !== -1;
      });
    }

    var nationalAlternativeNotice = null;
    if (partnerSchoolRanked.length > 0 && smkAll.length > 0) {
      var bestPartner = partnerSchoolRanked[0];
      var bestNational = smkAll[0];
      if (partnerSchoolIds.indexOf(bestNational.id) === -1 && (bestNational.score - bestPartner.score) >= 2.0) {
        nationalAlternativeNotice = 'Catatan Transparansi Psikometrik: Di luar jurusan sekolah mitra, minat dominan Anda juga memiliki kecocokan tinggi dengan konsentrasi nasional "' + bestNational.name + '" (' + bestNational.score + '%) atau jalur SMA "' + (smaAll[0] ? smaAll[0].name : '-') + '".';
      }
    }

    return {
      smk_tendency_pct: smkPct,
      sma_tendency_pct: smaPct,
      track_label: trackLabel,
      track_rationale: trackRationale,
      smk_national_ranked: smkAll,
      sma_fase_f_ranked: smaAll,
      ma_mak_ranked: maMakAll,
      prodi_snbp_ranked: prodiAll,
      partner_school_majors_ranked: partnerSchoolRanked,
      national_alternative_notice: nationalAlternativeNotice
    };
  }

  function runFullAssessment(allQuestions, rawAnswersMap, timingsMs, professions, pathwaysSsoT, dimensionsSsoT, profileConfig, mode) {
    var pathwayType = (profileConfig && profileConfig.target_pathway_type) ? profileConfig.target_pathway_type : 'smp_to_smasmk';
    var sessionQuestions = selectQuestionsForMode(allQuestions, mode, pathwayType);
    var scoring = scoreResponses(sessionQuestions, rawAnswersMap, dimensionsSsoT);
    var validity = evaluateValidity(sessionQuestions, rawAnswersMap, timingsMs);
    var groupWeights = (profileConfig && profileConfig.spk_weights) ? profileConfig.spk_weights : null;
    var rankedProfessions = rankTargets(scoring.vectors, professions, dimensionsSsoT, groupWeights, false);
    var jalurPendidikan = recommendSmaVsSmk(scoring, rankedProfessions, pathwaysSsoT, profileConfig, dimensionsSsoT);

    var riasecGroup = (dimensionsSsoT.groups || []).filter(function (g) { return g.key === 'riasec'; })[0];
    var riasecRanked = [];
    if (riasecGroup && scoring.vectors.riasec) {
      for (var i = 0; i < riasecGroup.dimensions.length; i++) {
        var dm = riasecGroup.dimensions[i];
        var v = scoring.vectors.riasec[i];
        if (v !== null && v !== undefined) {
          riasecRanked.push({
            code: dm.code,
            key: dm.key,
            label: dm.label,
            student_label: dm.student_label,
            score_pct: round2(v * 100),
            summary: dm.summary,
            strengths: dm.strengths,
            tips: dm.tips
          });
        }
      }
      riasecRanked.sort(function (a, b) {
        if (b.score_pct !== a.score_pct) return b.score_pct - a.score_pct;
        return a.code.localeCompare(b.code);
      });
    }

    var mLow = (mode || 'standar').toLowerCase();
    var confidence = 'Tinggi';
    if (validity.status === 'RENDAH' || scoring.coverageRatio < 0.70 || mLow === 'simulasi' || mLow === 'trial') {
      confidence = (validity.status === 'VALID' && (mLow === 'simulasi' || mLow === 'trial')) ? 'Rendah (Simulasi 1 Butir/Dimensi)' : 'Rendah';
    } else if (validity.status === 'PERINGATAN' || scoring.coverageRatio < 1.0 || mLow === 'cepat') {
      confidence = 'Sedang';
    }

    return {
      engine_version: 'v11.1.0',
      mode: mode || 'standar',
      total_questions: sessionQuestions.length,
      scoring: scoring,
      validity: validity,
      confidence_level: confidence,
      riasec_ranked: riasecRanked,
      top_professions: rankedProfessions.slice(0, 10),
      all_professions_ranked: rankedProfessions,
      jalur_pendidikan: jalurPendidikan
    };
  }

  return {
    DEFAULT_GROUP_WEIGHTS: DEFAULT_GROUP_WEIGHTS,
    DEFAULT_GROUP_METRICS: DEFAULT_GROUP_METRICS,
    getQuestionText: getQuestionText,
    selectQuestionsForMode: selectQuestionsForMode,
    scoreResponses: scoreResponses,
    evaluateValidity: evaluateValidity,
    computeContinuousGroupFit: computeContinuousGroupFit,
    rankTargets: rankTargets,
    recommendSmaVsSmk: recommendSmaVsSmk,
    runFullAssessment: runFullAssessment
  };
}));
