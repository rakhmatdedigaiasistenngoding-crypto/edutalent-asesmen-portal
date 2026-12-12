<?php

use App\Models\Question;
use Illuminate\Support\Facades\DB;

require __DIR__ . '/vendor/autoload.php';
$app = require_once __DIR__ . '/bootstrap/app.php';
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();

echo "=== AUDIT BANK SOAL SHIROASESMEN ===\n";

$totalQuestions = Question::count();
echo "Total Soal: $totalQuestions\n";

$modules = Question::select('module', DB::raw('count(*) as total'))
    ->groupBy('module')
    ->get();

foreach ($modules as $m) {
    $reflective = Question::where('module', $m->module)->where('is_reflective', true)->count();
    $positive = Question::where('module', $m->module)->where('is_reflective', false)->count();
    echo "- Modul [{$m->module}]: Total {$m->total} (Positif: $positive, Reflektif: $reflective)\n";
}

echo "\n=== DETAIL PER SUB-DIMENSI ===\n";
$subDims = Question::select('module', 'sub_dimension', DB::raw('count(*) as total'))
    ->groupBy('module', 'sub_dimension')
    ->get();

foreach ($subDims as $sd) {
    $ref = Question::where('module', $sd->module)
        ->where('sub_dimension', $sd->sub_dimension)
        ->where('is_reflective', true)
        ->count();
    echo "  [{$sd->module}] {$sd->sub_dimension}: $sd->total soal (Reflektif: $ref)\n";
}

echo "\n=== PENGECEKAN ID GANDA/ERROR ===\n";
$duplicates = DB::table('questions')
    ->select('text', DB::raw('count(*) as count'))
    ->groupBy('text')
    ->having('count', '>', 1)
    ->get();

if ($duplicates->count() > 0) {
    echo "DITEMUKAN DATA DUPLIKAT:\n";
    foreach ($duplicates as $d) {
        echo "- \"{$d->text}\" ({$d->count} kali)\n";
    }
} else {
    echo "Tidak ada duplikat berdasarkan teks soal.\n";
}
