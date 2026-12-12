Kamu adalah Database Administrator dan Ahli Psikometri untuk sistem ShiroAsesmen. 

Sebelumnya, kita memiliki 158 Bank Soal. Sekarang, kita melakukan ekspansi (pembaruan) database menjadi TOTAL 176 SOAL dengan menambahkan 18 "Item Reflektif" (pertanyaan berskala negatif/terbalik) ke dalam 3 modul yang sebelumnya belum memilikinya.

TUGAS 1: UPDATE DATABASE (SEEDER)
Tolong buatkan script SQL / Database Seeder untuk memasukkan 18 soal reflektif baru ini ke dalam tabel `questions`. Pastikan parameter `Tipe_Soal` disetel menjadi "Reflektif" atau "Negatif" agar sistem bisa mengenali bobot terbaliknya.

Berikut adalah data 18 soal baru yang harus dimasukkan:

-- Modul Minat (RIASEC) --
1. [Dimensi: Realistic] "Saya cenderung menghindari pekerjaan kasar atau aktivitas yang mengharuskan saya banyak menggunakan tenaga fisik."
2. [Dimensi: Investigative] "Saya merasa cepat bosan jika harus membaca teori, menganalisis data rumit, atau memecahkan teka-teki ilmiah."
3. [Dimensi: Artistic] "Saya kurang tertarik pada aktivitas yang menuntut saya untuk berimajinasi atau menciptakan ide-ide seni yang unik."
4. [Dimensi: Social] "Mendengarkan keluh kesah atau melayani masalah orang lain sering kali membuat saya merasa cepat lelah."
5. [Dimensi: Enterprising] "Saya merasa tidak nyaman jika ditunjuk sebagai pemimpin atau harus membujuk orang lain demi mencapai target."
6. [Dimensi: Conventional] "Saya sangat tidak suka pekerjaan yang berulang-ulang, menuntut ketelitian tinggi, dan berurusan dengan pengarsipan/data."

-- Modul Nilai Kerja (Work Values) --
7. [Dimensi: Pencapaian/Prestasi] "Bagi saya, mencapai target atau prestasi yang luar biasa tidak terlalu penting asalkan pekerjaan saya selesai."
8. [Dimensi: Kemandirian] "Saya merasa kesulitan jika harus mengambil inisiatif sendiri tanpa ada instruksi atau arahan yang jelas dari atasan."
9. [Dimensi: Pengakuan/Kompensasi] "Gaji yang besar dan status sosial tidak menjadi prioritas utama saya saat memilih sebuah pekerjaan."
10. [Dimensi: Kontribusi Sosial] "Saya bekerja murni untuk kemajuan diri sendiri dan tidak terlalu memikirkan apakah pekerjaan saya berdampak bagi masyarakat."
11. [Dimensi: Stabilitas & Keamanan] "Saya tidak masalah mengambil pekerjaan dengan risiko tinggi dan tanpa jaminan masa depan yang pasti."
12. [Dimensi: Kenyamanan Lingkungan] "Saya siap bekerja di lingkungan dengan fasilitas yang kurang memadai asalkan pekerjaannya cocok dengan saya."

-- Modul Preferensi Lingkungan --
13. [Dimensi: Suka Struktur] "Saya merasa sangat terkekang dan bosan jika harus bekerja mengikuti prosedur, aturan, atau jadwal yang sangat kaku."
14. [Dimensi: Suka Individu] "Saya merasa kesulitan dan kurang termotivasi jika harus menyelesaikan sebuah proyek besar tanpa bantuan orang lain."
15. [Dimensi: Suka Stabil] "Saya merasa jenuh bekerja di lingkungan yang ritmenya selalu sama dan jarang ada tantangan baru."
16. [Dimensi: Suka Tekanan Rendah] "Saya justru merasa kurang bersemangat jika tidak ada tuntutan target kerja atau tenggat waktu (deadline) yang ketat."
17. [Dimensi: Suka Santai] "Menurut saya, suasana kerja yang terlalu santai dan tidak memiliki aturan seragam akan menurunkan profesionalisme saya."
18. [Dimensi: Suka Lapangan] "Bekerja berpindah-pindah tempat atau berada di luar ruangan sangat menguras energi saya; saya lebih suka diam di ruangan."

TUGAS 2: UPDATE LOGIKA ALGORITMA (CONSISTENCY CHECKER)
Karena sekarang SELURUH MODUL sudah memiliki "Item Reflektif", perbarui fungsi algoritma `StratifiedRandomAssessment` dan `ConsistencyChecker` dengan aturan berikut:
1. Saat sistem mengambil raw data 40 soal uji coba (yang porsinya dibagi rata dari 4 modul), PASTIKAN setiap modul menyertakan minimal 1 atau 2 Item Reflektif yang berpasangan dengan dimensi positifnya.
2. Aktifkan fitur `Consistency Checker` secara global. Jika seorang siswa terdeteksi menjawab "Sangat Sesuai" (Skor 5) pada pertanyaan positif di sebuah dimensi, namun juga menjawab "Sangat Sesuai" (Skor 5) pada pertanyaan reflektif di dimensi yang sama, tandai (flag) sesi tes tersebut sebagai "High Error Rate / Asal Menjawab".

Tolong berikan revisi kodenya.