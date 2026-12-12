<?php

function parse_md_158($content) {
    $questions = [];
    $current_module = "";
    $current_dimension = "";
    
    $lines = explode("\n", $content);
    foreach ($lines as $line) {
        $line = trim($line);
        if (!$line) continue;
        
        if (strpos($line, '## ') === 0) {
            if (strpos($line, 'KARAKTER') !== false) $current_module = 'Karakter';
            elseif (strpos($line, 'MINAT') !== false) $current_module = 'Minat (RIASEC)';
            elseif (strpos($line, 'NILAI KERJA') !== false) $current_module = 'Nilai Kerja';
            elseif (strpos($line, 'PREFERENSI LINGKUNGAN') !== false) $current_module = 'Preferensi Lingkungan';
            continue;
        }
            
        if (strpos($line, '### ') === 0) {
            if (preg_match('/### \d+\.\s*(?:\[\w+\]\s*)?([^\(\n]+)/', $line, $matches)) {
                $current_dimension = trim($matches[1]);
            }
            continue;
        }
            
        if (preg_match('/(\d+)\.\s*(?:\(Reflektif\)\s*)?(.*)/', $line, $matches)) {
            $qid = (int)$matches[1];
            $text = trim($matches[2]);
            $tipe = (strpos($line, '(Reflektif)') !== false) ? "Reflektif" : "Positif";
            
            $questions[] = [
                "id" => $qid,
                "modul" => $current_module,
                "dimensi" => $current_dimension,
                "soal" => $text,
                "tipe" => $tipe
            ];
        }
    }
    return $questions;
}

function parse_md_18($content) {
    $questions = [];
    $current_module = "";
    
    $lines = explode("\n", $content);
    foreach ($lines as $line) {
        $line = trim($line);
        if (!$line) continue;
        
        if (strpos($line, '-- Modul ') === 0) {
            if (strpos($line, 'Minat') !== false) $current_module = 'Minat (RIASEC)';
            elseif (strpos($line, 'Nilai Kerja') !== false) $current_module = 'Nilai Kerja';
            elseif (strpos($line, 'Preferensi Lingkungan') !== false) $current_module = 'Preferensi Lingkungan';
            continue;
        }
            
        if (preg_match('/(\d+)\.\s*\[Dimensi:\s*([^\]]+)\]\s*"([^"]+)"/', $line, $matches)) {
            $dim = trim($matches[2]);
            $text = trim($matches[3]);
            
            $questions[] = [
                "modul" => $current_module,
                "dimensi" => $dim,
                "soal" => $text,
                "tipe" => "Reflektif"
            ];
        }
    }
    return $questions;
}

$path_158 = 'c:\\Users\\Administrator\\OneDrive\\Documents\\Pengembangan Sistem AI\\Assement Mandiri Karakter\\ShiroPathEdu\\Shiro_Asesmen v1\\Shiro_Asesmen\\dokumen\\instrumen\\Item_Bank_Lengkap_158Q.md';
$path_18 = 'c:\\Users\\Administrator\\OneDrive\\Documents\\Pengembangan Sistem AI\\Assement Mandiri Karakter\\ShiroPathEdu\\Shiro_Asesmen v1\\Shiro_Asesmen\\dokumen\\instrumen\\Item_Bank_Tambahan Pertenyaan Reflektif .md';
$path_out = 'c:\\Users\\Administrator\\OneDrive\\Documents\\Pengembangan Sistem AI\\Assement Mandiri Karakter\\ShiroPathEdu\\Shiro_Asesmen v1\\Shiro_Asesmen\\dokumen\\Gemini\\ShiroAsesmen_QuestionBank_176.json';

$content_158 = file_get_contents($path_158);
$content_18 = file_get_contents($path_18);

$q158 = parse_md_158($content_158);
$q18 = parse_md_18($content_18);

$final_questions = $q158;
$start_id = 159;
foreach ($q18 as $q) {
    $q['id'] = $start_id++;
    $final_questions[] = $q;
}

file_put_contents($path_out, json_encode($final_questions, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
echo "Successfully merged " . count($final_questions) . " questions.\n";
