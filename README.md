# Analisis Perbandingan Welsh–Powell dan DSATUR untuk Penjadwalan Mata Kuliah Berbasis Pewarnaan Graf

Implementasi, eksperimen, data, dan naskah IEEE untuk perbandingan berpasangan dua
heuristik pewarnaan graf pada penjadwalan mata kuliah. Naskah berbahasa Indonesia.

> # 🔬 Welsh–Powell vs DSATUR · Penjadwalan Mata Kuliah
>
> **Proyek ini membandingkan dua heuristik pewarnaan graf pada masalah yang sama**: menjadwalkan
> mata kuliah agar tidak bentrok. Welsh–Powell mengurutkan simpul berdasarkan derajat; DSATUR
> memilih simpul berdasarkan saturasi warna di sekitarnya. Keduanya dijalankan **berpasangan**
> pada graf yang identik, lalu dibuktikan secara eksak bila memungkinkan.
>
> | 📊 Benchmark | ✅ χ terbukti | 🧪 Uji otomatis | 🏁 Rilis |
> |---|---|---|---|
> | **690** graf (600 acak + 90 pendaftaran + 1 nyata) | **448** dari 450 yang dicoba | **332** lulus, **117** klaim terverifikasi | **HOLD** — G0–G9 lolos, G10 butuh audit independen |

Klik untuk menjelajah (bagian dapat dibuka-tutup langsung di halaman GitHub ini):

<details>
<summary><b>🧭 Gambaran — apa yang dipelajari dan mengapa</b></summary>

Pertanyaan utamanya bukan hanya "siapa yang memakai lebih sedikit warna", tetapi **di mana**
keunggulan itu benar-benar ada dan dapat dibuktikan. Setiap instans dijalankan dua kali pada
graf yang sama, tujuh ulangan, diringkas dengan median. Untuk 450 instans, pencarian
*branch-and-bound* DSATUR dijalankan untuk membuktikan bilangan kromatik $\chi(G)$; 448 berhasil.

| Fakta | Angka |
|---|---|
| Rata-rata warna WP / DSATUR | 11,89 / 11,10 |
| Reduksi rata-rata | 7,17% |
| Menang / seri / kalah (DSATUR) | 390 / 285 / 15 |
| Rasio median waktu DSATUR : WP | 3,09 (median dari median per instans) |
| Celah optimalitas WP / DSATUR | 15,73% / 7,06% |
| Graf nyata (156 mata kuliah, 975 mahasiswa) | $\chi(G)=13$ terbukti; kedua heuristik optimal |

Temuan bersifat **bersyarat**: keunggulan DSATUR menyusut dari 11,14% ($p=0{,}1$) menjadi
5,49% ($p=0{,}7$), dan pada graf pendaftaran ruang tersertifikasi hampir nol (0,80%).
Hasil non-signifikan **tidak** dibaca sebagai bukti kesetaraan. Lihat
[`round7/RELEASE_GATES.md`](round7/RELEASE_GATES.md).

</details>

<details>
<summary><b>⚙️ Alur kerja — dari pembangkitan graf sampai naskah</b></summary>

```mermaid
flowchart LR
  A["Bangkitkan graf<br/>A: G(n,p) 600 · B: pendaftaran 90 · C: nyata 1"] --> B["Jalankan berpasangan<br/>WP lalu DSATUR · 7 ulangan · median"]
  B --> C["Buktikan χ(G)<br/>branch-and-bound · 448/450"]
  C --> D["Analisis berpasangan<br/>Wilcoxon · uji tanda · bootstrap · 3 keluarga Holm"]
  D --> E["Artefak<br/>8 gambar hitam-putih · 13 tabel · PDF 11 + 7 halaman"]
  E --> F["Verifikasi klaim<br/>verify_claims.py v8 · 117 angka"]
```

Snapshot hasil dibekukan di [`results/frozen/v8/`](results/frozen/v8/) dan tidak pernah
ditimpa; `verify_claims.py` memeriksa setiap angka naskah terhadap snapshot itu.

</details>

<details>
<summary><b>📈 Hasil utama — tabel ringkas</b></summary>

| Besaran | Nilai |
|---|---|
| Rata-rata warna Welsh–Powell / DSATUR | 11,89 / 11,10 |
| Reduksi rata-rata $R_k$ | 7,17% |
| Uji Wilcoxon jumlah warna | $p = 4{,}2\times10^{-66}$, $r = -0{,}95$ |
| Rasio median waktu DSATUR : WP | 3,09 |
| Celah optimalitas rata-rata (448 instans) | WP 15,73%, DSATUR 7,06% |
| Ruang tersertifikasi A / B | 33,95% / 0,80% |
| Pensertifikatan di bawah penomoran acak (B) | 86,7% → 57,2% |

Versi visual penuh (hero, tab, grafik garis, alur diagram) ada di
[`presentation/project_panel.html`](presentation/project_panel.html) dan
[GitHub Pages](https://whisxdr.github.io/welsh-powell-dsatur-course-scheduling/presentation/project_panel.html).

</details>

<details>
<summary><b>▶️ Cara menjalankan</b></summary>

```bash
python -m pip install -r requirements.txt
python -m pytest -o addopts="" -q           # 332 uji
python src/verify_claims.py --version v8   # 117 klaim cocok
python round7/audit.py                     # audit waktu, identitas, bukti, struktur
python round7/bw_check.py                  # semua gambar hitam-putih
```

Untuk menghasilkan ulang artefak, gunakan versi **v9** (v1–v8 kekal). Rincian di
[`round7/REPRODUCE.md`](round7/REPRODUCE.md) dan
[`round7/COMMAND_LOG.md`](round7/COMMAND_LOG.md).

</details>

## Ringkasan

| | |
|---|---|
| **Naskah utama** | [`paper/main.pdf`](paper/main.pdf) — 11 halaman, IEEEtran A4 dua kolom |
| **Materi pendukung** | [`paper/supplementary.pdf`](paper/supplementary.pdf) — 7 halaman |
| **Beban kerja** | 690 graf sintetis, 690 perbandingan langsung, 1.380 eksekusi algoritma, + 1 studi kasus nyata |
| **Verifikasi eksak** | $\chi(G)$ terbukti pada 448 instans (64,9% benchmark) |
| **Validasi** | 332 uji otomatis lulus; 117 klaim numerik diperiksa terhadap snapshot `results/frozen/v8` |
| **Status rilis** | HOLD — G0–G9 lolos, G10 (audit independen) masih BLOCKED_EVIDENCE. Lihat [`round7/RELEASE_GATES.md`](round7/RELEASE_GATES.md) |

 Gambar dan tabel seluruhnya hitam-putih; lihat [`round7/MONOCHROME_VISUAL_AUDIT.csv`](round7/MONOCHROME_VISUAL_AUDIT.csv).

## Hasil terukur

| Besaran | Nilai |
|---|---|
| Rata-rata warna Welsh–Powell / DSATUR | 11,89 / 11,10 |
| Reduksi rata-rata $R_k$ | 7,17% |
| Menang / seri / kalah (DSATUR) | 390 / 285 / 15 dari 690 |
| Uji Wilcoxon jumlah warna | $p = 4{,}2\times10^{-66}$, $r = -0{,}95$ |
| Rasio median waktu DSATUR : Welsh–Powell | 3,09 (median dari median per instans; bukan konstanta algoritma) |
| Celah optimalitas rata-rata (448 instans terbukti) | WP 15,73%, DSATUR 7,06% |
| DSATUR mencapai $\chi(G)$ | 61,2% instans |
| Graf nyata (156 mata kuliah, 975 mahasiswa) | $\chi(G)=13$ terbukti; kedua heuristik optimal |
| Konflik pewarnaan pada seluruh keluaran | 0 |
| Ruang tersertifikasi, 600 graf acak | WP optimal 7,8%, ruang 33,95%, gain DSATUR 8,22% |
| Ruang tersertifikasi, 90 graf pendaftaran | WP optimal 86,7%, ruang 0,80%, gain 0,20% |
| Penomoran asli tidak invarian | warna WP berubah pada 42,2% graf; arah berubah pada 43,3% |
| Pensertifikatan di bawah penomoran acak | 86,7% → 57,2%; program kecil 100% → 9,0% |

Temuan bersifat bersyarat. Keunggulan DSATUR menyusut dari 11,14% ($p=0{,}1$) menjadi
5,49% ($p=0{,}7$) dalam ukuran **relatif**, tetapi memuncak pada $p=0{,}5$ (1,153 warna)
dalam ukuran **absolut**. Pada graf pendaftaran, keunggulannya hilang karena ruang
tersertifikasi hampir nol (0,80%), bukan semata karena urutan pewarnaan konvergen.

Satu klaim dicabut setelah uji penomoran: pada program kecil, 30 dari 30 seri pada
penomoran asli tidak bertahan ketika nomor simpul diacak (100% → 9,0%; DSATUR
menang 91,0% penomoran). Klaim kesetaraan pada skenario itu gugur; klaim pada
program menengah dan besar bertahan (80,0% → 82,5% dan 80,0% → 80,0%).

## Struktur proyek

```text
paper/
  main.tex, supplementary.tex, references.bib   naskah IEEEtran (Bahasa Indonesia)
  main.pdf, supplementary.pdf, main_final.pdf   hasil kompilasi
  figures/                                      8 gambar PDF vektor + pratinjau PNG (hitam-putih)
  tables/                                       13 tabel LaTeX hasil generate otomatis
src/                                            model graf, algoritma, eksperimen, statistik
tests/                                          332 uji pytest
data/
  instances_metadata.csv                        metadata 690 instans
  external/StudentSubjectUnique.csv             data pendaftaran nyata (CC BY 4.0, SHA-256 dipin)
results/
  raw_results.csv, statistics.json, optimality.*, graph_audit.*, ...
  frozen/v1..v8/                                 snapshot hasil + FROZEN_MANIFEST.json (v8 kanonis)
round2/..round7/                                audit tim sejawat & catatan penutupan rilis
review/                                         tinjauan awal + ledger
presentation/naskah_presentasi.md               naskah presentasi 12 slide + Q&A
run_all.py, pyproject.toml, requirements.txt
```

Modul inti di `src/`: `graph_model.py`, `welsh_powell.py`, `dsatur.py`,
`exact_coloring.py`, `graph_generator.py`, `enrollment_generator.py`,
`real_dataset.py`, `graph_audit.py`, `illustrative_example.py`, `benchmark.py`,
`optimality_study.py`, `real_case_study.py`, `analysis.py`,
`bound_certification.py`, `relabel_robustness.py`, `relabel_certification.py`,
`stat_supplement.py`, `tiebreak_interventions.py`, `headroom_decomposition.py`,
`make_tables.py`, `plot_figures.py`, `visualization.py`, `freeze_results.py`,
`verify_claims.py`.

## Kebutuhan

- Python 3.11+ (diuji pada 3.13.15)
- Pustaka pada `requirements.txt`
- Untuk kompilasi naskah: distribusi TeX dengan `IEEEtran.cls`, `amsmath`,
  `booktabs`, `algorithm`, `algpseudocode` (diuji dengan MiKTeX 25.12)
- Poppler (`pdftoppm`, `pdftotext`) untuk pemeriksaan visual PDF

```bash
python -m pip install -r requirements.txt
```

## Data pendaftaran nyata

Eksperimen C memakai **Dataset for ETP** (P. C. Le, Zenodo, 2025,
`doi:10.5281/zenodo.17129990`, CC BY 4.0). Unduh `StudentSubjectUnique.csv`
ke `data/external/`:

```bash
curl -L -o data/external/StudentSubjectUnique.csv \
  https://zenodo.org/api/records/17129990/files/StudentSubjectUnique.csv/content
```

Berkas diverifikasi terhadap SHA-256 yang dipin di `src/real_dataset.py`
(`b1833dc0…`); pemuat menolak berkas yang berbeda. Berkas ini adalah matriks
975 × 156 berisi 0/1 tanpa baris header — hanya kehadiran mahasiswa–mata kuliah,
tanpa nama, nilai, atau atribut pribadi. Uji yang bergantung pada data ini
dilewati otomatis bila berkas tidak ada.

Kandidat lain ditolak dengan alasan yang dapat diverifikasi: arsip Cornell
(arXiv:2409.04959) tidak menyatakan lisensi; arsip MUJ (Zenodo
23093611/23093609) masih embargo; *Complete Examination Dataset* (Zenodo
18324561) hanya memuat jadwal ujian yang sudah tersusun. Studi ini memakai
satu instans nyata; batas validitas eksternalnya dinyatakan terbuka di naskah.

## Reproduksi

Jalur **verifikasi** (hanya membaca; v1–v8 tidak diubah):

```bash
python -m pytest -o addopts="" -q          # 332 uji; -o addopts="" menampilkan ringkasan
python src/verify_claims.py --version v8  # 23 artefak, 117 klaim cocok
python round7/audit.py                    # estimasi waktu, identitas, bukti, struktur
python round7/bw_check.py                 # semua gambar hitam-putih
```

Jalur **pembangkitan** (menulis; hasil baru **jangan** menimpa v1–v8):

```bash
python run_all.py                                 # alur lengkap: uji → eksperimen → tabel → gambar → verifikasi
python src/make_tables.py --results results       # tabel LaTeX + key_numbers.json
python src/plot_figures.py                        # 8 gambar hitam-putih
python src/visualization.py --results results --figures paper/figures
python src/freeze_results.py --version v9         # v9 belum terpakai; v1–v8 kekal
```

Tahap tertentu:

```bash
python -m ruff check src tests                    # lint
python src/benchmark.py --repeats 7               # eksperimen penuh (~20–40 s)
python src/graph_audit.py                         # audit struktur
python src/optimality_study.py                    # celah optimalitas eksak
python src/real_case_study.py                     # studi kasus nyata
python src/bound_certification.py                 # ruang tersertifikasi
python src/relabel_robustness.py                  # kepekaan penomoran (B)
python src/relabel_certification.py               # sertifikasi × penomoran
python src/stat_supplement.py                     # reduksi absolut/relatif + uji tanda
python src/tiebreak_interventions.py              # lima intervensi pemecah seri
python src/headroom_decomposition.py              # dekomposisi ruang tersertifikasi
```

> **Catatan waktu.** Waktu tidak dapat direproduksi persis. Menjalankan ulang
> benchmark akan mengubah angka milidetik; `verify_claims.py` memeriksa naskah
> terhadap `results/frozen/v8/`, bukan pengukuran baru, dan menandai setiap
> ketidakcocokan. Bekukan snapshot baru (v9) alih-alih menimpa yang lama.

Rincian perintah, exit code, dan keluaran aktual ada di
[`round7/COMMAND_LOG.md`](round7/COMMAND_LOG.md) dan
[`round7/REPRODUCE.md`](round7/REPRODUCE.md).

## Kompilasi naskah

Dari direktori `paper/` (urutan `pdflatex` — `latexmk` memerlukan Perl):

```bash
cd paper
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode supplementary.tex
pdflatex -interaction=nonstopmode supplementary.tex
pdflatex -interaction=nonstopmode supplementary.tex
```

Hasil: `main.pdf` (11 halaman) dan `supplementary.pdf` (7 halaman). Panduan
JISEBI tidak menetapkan batas halaman keras, hanya kisaran 3000–6000 kata;
naskah tidak memakai trik font/margin untuk memaksa 8 halaman.

## Rancangan eksperimen

- **Eksperimen A — graf acak.** Erdős–Rényi $G(n,p)$,
  $|V|\in\{20,40,60,80,100\}$, $p\in\{0{,}1,0{,}3,0{,}5,0{,}7\}$, 30 ulangan
  per sel = 600 instans. Benih PCG64 diturunkan deterministik dari $(|V|,p,u)$.
- **Eksperimen B — simulasi pendaftaran.** Tabel pendaftaran disimulasikan
  (bobot Dirichlet, jendela semester, beban studi acak), lalu graf diturunkan
  dari pendaftaran bersama. 3 skenario × 30 benih = 90 instans; seluruhnya sintetis.
- **Eksperimen C — graf nyata.** Satu graf teranonimisasi (156 mata kuliah,
  975 mahasiswa, 1.029 sisi), dilaporkan deskriptif, bukan uji hipotesis.
- **Ruang tersertifikasi.** $h_f=(k_{\mathrm{WP}}-L)/k_{\mathrm{WP}}$ dengan
  $L$ batas bawah klika; $h=100\,h_f$. Karena $L\le\chi(G)\le k_H$, nilai $h$
  adalah batas atas perbaikan yang masih mungkin; $h=0$ membuktikan
  Welsh–Powell optimal. Terdefinisi pada 691 instans, termasuk 242 yang
  $\chi(G)$-nya tidak terbukti.
- **Kepekaan penomoran.** 20 permutasi label per graf; graf dibangun ulang,
  kedua heuristik dijalankan. Satuan analisis tetap graf, bukan penomoran.
- **Audit struktur.** Kepadatan, derajat, komponen, koefisien klaster, dan
  batas bawah klika. Graf Erdős–Rényi klaster ≈ $p$ (0,397); graf pendaftaran
  jauh lebih tinggi (0,776 sintetis, 0,649 nyata).
- **Verifikasi eksak.** Pencarian *branch-and-bound* berurut DSATUR, batas
  60 detik / 2.000.000 simpul. Dari 450 instans yang dicoba, 448 terbukti
  (99,6%), 2 tidak terbukti (batas bawah 23, batas atas 24) — bukan optimum.
- **Protokol waktu.** `time.perf_counter`, tujuh pengulangan per algoritma
  per instans, ringkasan median, urutan Welsh–Powell lalu DSATUR tanpa
  pemanasan eksplisit, pembangkitan graf diukur terpisah.
- **Analisis statistik.** Rancangan berpasangan; dua luaran dipakai sebagai
  uji primer (jumlah warna dan waktu) dan dilaporkan terpisah. Wilcoxon
  dua sisi dengan `zero_method="wilcox"` (seri dibuang), $\alpha=0{,}05$,
  selang bootstrap persentil 95% (10.000 resampel, benih 20240517).
  Tiga keluarga koreksi Holm: A-kepadatan ($m=4$), A-ukuran ($m=5$),
  B-tanda ($m=2$). Subkelompok dengan sedikit pasangan tak-nol memakai uji
  tanda eksak; hasil non-signifikan **bukan** klaim ekuivalensi. Rincian di
  [`round7/STATISTICAL_PLAN.md`](round7/STATISTICAL_PLAN.md).

## Integritas dan batasan

- Tidak ada angka dikarang: tabel dan gambar dihasilkan dari `results/`,
  dan `src/verify_claims.py` memeriksa setiap angka naskah terhadap `results/frozen/v8/`.
- Tidak ada rujukan dikarang: metadata 20 entri `references.bib` diverifikasi
  melalui Crossref (kecuali Erdős–Rényi 1960 tanpa DOI; dataset Zenodo
  memiliki DOI terdaftar).
- Kedua algoritma adalah heuristik. Celah optimalitas hanya dilaporkan untuk
  instans yang $\chi(G)$-nya terbukti; untuk lainnya berlaku
  $\omega(G)\le\chi(G)\le\min(k_{\mathrm{WP}},k_{\mathrm{DS}})$.
- Model hanya memuat kendala konflik mata kuliah. Ketersediaan dosen,
  kapasitas ruang, durasi, dan preferensi waktu tidak dimodelkan.
- Bukti nyata terbatas pada satu institusi dan satu potret pendaftaran ujian;
  generalisasi memerlukan data konflik dari institusi lain.
- Waktu absolut dan rasio bergantung pada mesin uji (Windows 11 ARM64,
  Qualcomm Snapdragon, 8 inti logis), bahasa, dan implementasi. Yang lebih
  dapat digeneralisasi adalah pola pertumbuhan asimtotik, bukan milidetik.
- Status rilis saat ini **HOLD_EVIDENCE**: satu-satunya blocker adalah G10,
  audit independen. Rencana eksperimen lanjutan (pengukuran waktu
  terkounterbalance, |V| hingga 2000, dataset Toronto/Carter, algoritma RLF,
  portofolio adaptif, DOI publik) tercatat OPEN di
  [`round7/CHANGELOG.md`](round7/CHANGELOG.md) dan memerlukan keputusan penulis.

## Metadata penulis

Blok `\author` di `paper/main.tex` memuat metadata penulis tunggal:

- **Nama:** Muhammad Akbar Yurizal Saputra
- **Program studi:** Teknik Informatika
- **Fakultas:** Fakultas Matematika dan IPA
- **Institusi:** Universitas Negeri Semarang
- **Lokasi:** Semarang, Indonesia
- **Surel:** akbaryurizal@students.unnes.ac.id

Tidak ada nomor keanggotaan IEEE, ORCID, atau afiliasi tambahan.
