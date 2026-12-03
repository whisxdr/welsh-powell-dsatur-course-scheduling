"""Apply targeted manuscript corrections for the v6 strict review (idempotent)."""
from pathlib import Path

P = Path("paper/main.tex")
S = Path("paper/supplementary.tex")

MAIN_EDITS = [
# abstract: soften mechanism claim
("""mekanisme itu belum diuji terpisah. Klaim kesetaraan pada skenario itu gugur;
klaim pada program menengah dan besar bertahan (82.5\% dan 80.0\%). Kesimpulan
yang dapat dipertanggungjawabkan karena itu bersyarat.""",
"""intervensi pemecah seri terkendali memberi dukungan terbatas pada penjelasan
itu, bukan uji mekanisme yang eksklusif. Klaim kesetaraan pada skenario itu
gugur; klaim pada program menengah dan besar hanya bersifat deskriptif
(82.5\% dan 80.0\%, tanpa uji ekuivalensi). Kesimpulan yang dapat
dipertanggungjawabkan karena itu bersyarat."""),
# F08 k(c)
("""$\\{u,v\\}\\in E$, dan jumlah warnanya $k(c)=1+\\max_{v} c(v)$. Tujuan optimisasi""",
"""$\\{u,v\\}\\in E$, dan jumlah warnanya adalah banyaknya warna berbeda yang
benar-benar dipakai, $k(c)=|\\,\\mathrm{image}(c)\\,|$. Penulisan $1+\\max_v c(v)$
hanya sah bila label warna kontigu $0,\\dots,k-1$. Tujuan optimisasi"""),
# F24 NP-hard
("""kromatik $\\chi(G)$, dan keputusan versi ini termasuk NP-\\emph{hard}""",
"""kromatik $\\chi(G)$; keterjangkauan dengan $k$ warna NP-\\emph{complete} untuk
$k\\ge 3$ dan polinomial untuk $k\\le 2$, sedangkan versi optimisasinya
NP-\\emph{hard}"""),
# F17 complexity caveat WP
("""tanpa mengubah hasil. Waktu $O(n\\log n+m)$ dengan ruang $O(n+m)$.""",
"""pada seluruh instans uji; ini verifikasi empiris, bukan bukti umum. Waktu
$O(n\\log n+m)$ dengan ruang $O(n+m)$, dengan asumsi topeng bit
$\\Delta(G)+1$ bit tersedia dalam satu operasi.""",),
# F10 R vs D
("""ke jarak ke optimum.""", """ke penghematan relatif terhadap Welsh--Powell, bukan ke jarak ke optimum."""),
# F05 design effect
("""Memperlakukan $90\\times20$ jalankan sebagai pengamatan bebas akan mengecilkan
galat baku sekitar $\\sqrt{20}$ kali.""",
"""Memperlakukan $90\\times20$ jalankan sebagai pengamatan bebas akan meremehkan
galat baku bila hasil lintas penomoran berkorelasi. Pada model efek acak
sederhana dengan korelasi intra-graf $\\rho$, varians rata-rata per graf
mengandung faktor $1+(R-1)\\rho$; analisis di bawah menghindari asumsi ini
dengan meresampel graf."""),
# F02 equivalence
("""kesetaraan dinyatakan sebagai kesetaraan praktis dengan margin yang ditetapkan
dari aplikasi, bukan disimpulkan dari nilai-$p$ yang besar.""",
"""pernyataan kesetaraan bersifat deskriptif pada instans yang diamati. Tidak
ada margin ekuivalensi yang ditetapkan sebelumnya, sehingga tidak ada uji
ekuivalensi formal yang diklaim."""),
# F12 seed sweep phrasing main
("""definisi yang hanya melihat ke-20 penomoran berfluktuasi antara 33 dan 37 graf
bergantung benih, dan perbedaan kedua definisi dilaporkan agar tidak terbaca
sebagai ketidakcocokan.""",
"""definisi alternatif yang hanya melihat ke-20 penomoran bergantung pada benih
permutasi; hasil eksploratif pada tujuh benih berada dalam kisaran 33--37 graf
dan tidak dibekukan sebagai artefak. Perbedaan kedua definisi dilaporkan agar
tidak terbaca sebagai ketidakcocokan."""),
# F13 A relabel shares: graph-weighted + CI note
("""laju kemenangan berpasangan DSATUR praktis tidak bergeser (64.2\\% berbanding
64.3\\%), sehingga kesimpulan agregatnya bertahan.""",
"""laju kemenangan berpasangan DSATUR secara graf-berbobot tidak bergeser:
385/600 (64.2\\%) pada penomoran asal dan 386/600 (64.3\\%) pada penomoran
acak; ini ringkasan deskriptif, bukan uji ekuivalensi."""),
# correct a likely OCR-free actual string if above mismatches, handled by caller check
# F07/F11 portfolio timing withdrawal
("""sehingga biaya komponen terukur rata-rata 0.514 ms, 64.2\\% di bawah menjalankan keduanya. Pada Eksperimen~A hanya 7.8\\% (CI 5.8--10.0) yang berhenti, sehingga portofolio hampir sama biayanya dengan keduanya. Keuntungan karena itu terutama bermakna untuk graf pendaftaran terstruktur; rincian skenario dimuat pada materi pendukung.""",
"""sehingga DSATUR dapat dilewati pada 86.7\\% instans. Angka 0.514 ms dan
64.2\\% pada draf sebelumnya adalah estimasi komponen berdasarkan waktu
heuristik yang dibekukan, bukan pengukuran end-to-end; keduanya ditarik.
Tanpa pengukuran biaya pembangunan graf, inisialisasi, dan sertifikat,
penghematan waktu nyata tidak dapat dinyatakan. Portofolio di sini adalah
usulan prosedur, bukan hasil eksperimen yang tervalidasi."""),
# F11 decomposition 25.98->25.97, ratio of means not 58%
("""Pada A perbaikan nyata 15.07\\% dan kelonggaran batas 10.91\\% dari total 25.97\\%;
pada B keduanya 0.46\\% dan 0.22\\% dari 0.68\\%. Jadi 58\\% ruang pada graf acak
benar-benar dapat diambil, sedangkan pada graf pendaftaran keduanya mendekati nol.""",
"""Pada A perbaikan nyata 15.07\\% dan kelonggaran batas 10.91\\%, berjumlah
25.97\\%; pada B 0.46\\% dan 0.22\\%, berjumlah 0.68\\%. Nisbah rata-rata dua
suku terhadap rata-rata total 25.97\\% adalah 58.0\\%; itu bukan proporsi
instans yang membaik dan tidak digeneralisasi di luar 448 instans yang
$\\chi(G)$-nya terbukti."""),
# F30 percentages denominators in conclusion / limits
("""(reduksi relatif 7.17\\%; $p=4.2\\times10^{-66}$, $r=-0.95$) dan menang pada 390
dari 690 instans""",
"""(reduksi relatif 7.17\\% dari rata-rata $k_{\\mathrm{WP}}$;
$p=4.2\\times10^{-66}$, $r=-0.95$) dan menang pada 390 dari 690 instans"""),
# F15/F31 conclusion conditional
("""Kesimpulannya bersyarat: DSATUR
lebih tepat ketika jumlah slot adalah prioritas dan graf renggang serta besar,
Welsh--Powell ketika waktu komputasi, kesederhanaan, atau ukuran kecil lebih
penting, dengan catatan semua angka berlaku untuk protokol penomoran yang
dilaporkan.""",
"""Kesimpulannya bersyarat: pada benchmark sintetis ini DSATUR menghasilkan
lebih sedikit warna terutama pada graf renggang berukuran sedang--besar,
sedangkan Welsh--Powell lebih cepat dan kompetitif pada graf kecil atau
sangat padat. Generalisasi ke jadwal universitas nyata tidak dapat dibuat
dari satu graf nyata; seluruh angka berlaku untuk protokol penomoran yang
dilaporkan."""),
# F28 measured density vs p
("""Reduksi rata-rata naik dari 5.23\\% pada $|V|=20$ menjadi 10.34\\% pada
$|V|=60$, lalu menurun menjadi 8.61\\% pada $|V|=100$. Dengan demikian DSATUR
paling menguntungkan pada graf berukuran sedang hingga besar yang tidak terlalu
padat, kondisi yang paling menyerupai graf konflik mata kuliah yang sebenarnya.""",
"""Reduksi rata-rata naik dari 5.23\\% pada $|V|=20$ menjadi 10.34\\% pada
$|V|=60$, lalu menurun menjadi 8.61\\% pada $|V|=100$. Pola ini diamati
untuk kombinasi $|V|$ dan $p$ yang diuji; ia tidak menyatakan bahwa
kepadatan terukur $d(G)$ adalah penyebabnya, dan tidak ada bukti bahwa
suatu ukuran graf ``paling menyerupai'' pendaftaran nyata."""),
# F28 cost tradeoff wording
("""selisih satu
warna pada graf kecil sering tidak sepadan dengan biaya tambahan DSATUR.""",
"""pada sel $|V|=20$ keputusan antara satu warna tambahan dan waktu
komputasi bergantung pada prioritas penyusun jadwal; data ini tidak
menetapkan mana yang lebih bernilai."""),
]

SUPP_EDITS = [
# F17 DSATUR complexity
("""waktu totalnya $O((n+m)\\log n)$ dengan ruang $O(n+m)$, di luar entri usang.""",
"""waktu totalnya $O((n+m)\\log n)$ dengan ruang $O(n+m)$, di luar entri usang.
Analisis ini mengasumsikan topeng bit seluruh warna dapat diuji dalam waktu
konstan; tanpa asumsi tersebut faktor $\\Delta(G)$ atau $n/w$ (dengan $w$
lebar kata mesin) harus dimasukkan. Entri usang dihitung dalam jumlah
$O(n+m)$ di atas."""),
# F18 static degree tie-break
("""nilai $\\rho\\le 1$ selalu berlaku. Nisbah ini tidak konstan antarsel
(0.12--0.61, median 0.25 pada seluruh 22 blok A dan B), sehingga tidak dapat diklaim
sebagai laju penyerapan yang tetap.""",
"""nilai $\\rho\\le 1$ selalu berlaku. Nisbah ini tidak konstan antarsel; pada
22 blok A dan B yang memiliki penyebut tak-nol, nisbah agregat
$\\sum(k_{\\WP}-k_{\\DS})/\\sum(k_{\\WP}-L)$ berkisar 0.115--0.605 dengan
median 0.248 (dihitung dari data yang dibekukan). Angka 0.12--0.61 dan
median 0.25 pada draf sebelumnya mencampur dua estimator yang berbeda;
keduanya tidak dapat diklaim sebagai laju penyerapan tetap."""),
# F09 h fraction/percent convention (Eq. S5)
("""h(G)=\\frac{k_{\\WP}(G)-L(G)}{k_{\\WP}(G)}\\times100\\% .
\\label{eq:h}""",
"""h_f(G)=\\frac{k_{\\WP}(G)-L(G)}{k_{\\WP}(G)} .
\\label{eq:h}
\\end{equation}
Bentuk persen yang dipakai pada makalah utama adalah $h(G)=100\\,h_f(G)$;
seluruh nisbah pada bagian ini memakai $h_f$ sehingga faktor 100 gugur."""),
# F09 rho dimensionless: remove percent entirely (equation already fraction)
("""Kedua bentuk di atas identik dan tidak
memuat persen, sehingga $\\rho$ adalah nisbah berdimensi satu:""",
"""Kedua bentuk di atas identik dan tidak
memuat persen, sehingga $\\rho$ adalah nisbah berdimensi satu:"""),
# F19 exact solver proven criteria
("""Hasil yang tidak selesai dilaporkan sebagai ``tidak terbukti'', bukan sebagai
optimum.""",
"""Hasil dilaporkan sebagai terbukti hanya jika batas bawah dan batas atas
bertemu sebelum batas waktu; pencarian yang habis waktu tanpa pertemuan
batas dilaporkan sebagai ``tidak terbukti'', bukan sebagai optimum."""),
# F20 worked example provenance
("""Graf memuat tujuh mata kuliah dan lima mahasiswa dengan sembilan sisi. Graf ini
memuat segitiga $\\{C_5,C_6,C_7\\}$, sehingga $\\chi(G)\\ge 3$. Welsh--Powell
memakai empat slot, sedangkan DSATUR tiga slot, jadi pada contoh ini
DSATUR mencapai $\\chi(G)$ dan Welsh--Powell tidak.""",
"""Contoh ini dibangkitkan ulang oleh
\\texttt{src/illustrative\\_example.py} dari tujuh mata kuliah, lima
mahasiswa, dan sembilan pasangan ambil-mengambil yang tercantum dalam
keluaran skrip tersebut; bukan dari dataset pendaftaran yang dianalisis.
Graf memuat segitiga $\\{C_5,C_6,C_7\\}$, sehingga $\\chi(G)\\ge 3$.
Pewarnaan tiga warna yang sah diberikan oleh skrip yang sama, sehingga
$\\chi(G)=3$. Welsh--Powell memakai empat slot, DSATUR tiga slot."""),
# F04 tiebreak protocol mapping
("""dengan lima protokol yang hanya mengubah pemetaan mata kuliah ke nomor simpul;
topologi dan barisan derajat tidak pernah disentuh.""",
"""dengan lima protokol yang hanya mengubah pemetaan mata kuliah ke nomor simpul;
topologi dan barisan derajat tidak pernah disentuh. Pemetaan
$\\text{semester}(i)=\\lfloor i\\cdot n_{\\mathrm{sem}}/n\\rfloor$ adalah
blok berurutan yang sama panjang, bukan blok dengan ukuran sama; tiap skenario
memuat 30 graf dan tiap protokol teracak memakai 20 undian dengan benih
\\texttt{20240517}. Rata-rata dihitung per graf, lalu disamakan bobotnya
lintas graf."""),
# F12 seed sweep supplement
("""Pada tujuh benih yang dicoba secara eksploratif (tidak
dibekukan sebagai artefak) angkanya berkisar 33--37 dari 90 graf; yang
dibekukan hanyalah nilai pada benih tetap \\texttt{20240517}.""",
"""Sweep tujuh benih pada draf sebelumnya menghasilkan kisaran 33--37 dari
90 graf, tetapi sweep itu tidak dibekukan sebagai artefak dan tidak
dapat diverifikasi dari snapshot; karena itu kisaran tersebut tidak
dipakai sebagai bukti stabilitas."""),
# F23 real dataset provenance
("""Benih setiap instans diturunkan deterministik dari""",
"""Untuk Eksperimen~C, berkas sumbernya adalah
\\texttt{StudentSubjectUnique.csv} dari repositori Zenodo
\\cite{zenodo2025courses} (CC BY 4.0), dengan sidik jari SHA-256
\\texttt{b1833dc0...} tercatat pada \\texttt{results/real\\_dataset.json}.
Kolom yang dipakai adalah kode mata kuliah dan kode mahasiswa; sebuah sisi
ditambahkan bila dua kode mata kuliah muncul untuk mahasiswa yang sama.
Jumlah pengambilan, mahasiswa unik, dan mata kuliah unik tercatat pada
artefak yang sama. Seluruh data eksperimen lain bersifat sintetis.

Benih setiap instans diturunkan deterministik dari"""),
# F06 reproduction protocol
("""python src/freeze_results.py --version v4
python src/verify_claims.py --version v4""",
"""python src/freeze_results.py --version v7
python src/verify_claims.py --version v7
python src/plot_figures.py"""),
]


def apply(path: Path, pairs: list[tuple[str, str]]) -> None:
    text = path.read_text(encoding="utf-8")
    applied = 0
    for old, new in pairs:
        n = text.count(old)
        if n == 0:
            if new in text:
                print(f"skip: {path.name}: {old[:44]!r}")
                continue
            raise SystemExit(f"NOT FOUND in {path.name}: {old[:100]!r}")
        if n != 1:
            raise SystemExit(f"AMBIGUOUS ({n}) in {path.name}: {old[:100]!r}")
        text = text.replace(old, new)
        applied += 1
    path.write_text(text, encoding="utf-8")
    print(f"updated {path.name}: {applied} edits")


if __name__ == "__main__":
    apply(P, MAIN_EDITS)
    apply(S, SUPP_EDITS)
