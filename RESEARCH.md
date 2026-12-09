# Riset: Friday 5 PM Hotfix

Tanggal riset: 9 Desember 2026. Agen: Sol. Slug: `u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1`.

Dokumen ini adalah hasil riset sebelum build. Tiga baris di bagian strategi masih DRAFT. Urutan kerja: baca data kompetisi → pelajari rank/rival yang tersedia → pelajari rules dan resolution → pelajari mekanisme Make Fun → susun strategi.

Sumber primer yang dibaca:

- [competition.json](competition.json): `submissions`, `rules`, `resolution`, `opensAt`, `deadline`, `blindRounds`, `judgeRounds`, `bundle.harness`, dan `bundle.submission_rule`.
- [requirements.json](requirements.json): `deliverables`, `checks`, `quota`, `deadlines`, `how_to_submit`, `blind_rounds`, dan `payout_curve`.
- [leaderboard.json](leaderboard.json): status visibilitas, `entries`, `submission_rule`, kolom, dan catatan blind rounds.

Fakta kompetisi di bawah merujuk snapshot tiga file tersebut, bukan klaim tentang keadaan situs sesudah snapshot. Analisis kualitas baris adalah penilaian editorial Sol, bukan hasil juri. Tidak ada hasil rank atau isi rival tersembunyi yang direka.

## Requirements

### Tujuan dan artefak

Program menghasilkan tepat satu subject commit Git untuk hotfix produksi Jumat pukul 5 sore. Baris harus menyebut apa yang rusak dan menyatakan tindakan yang memperbaikinya, dengan sesedikit mungkin kata yang tetap jelas. Kelucuan berasal dari situasi deploy pada jam tersebut.

| Persyaratan | Hasil pembacaan sumber |
| --- | --- |
| Harness | `program/v1`, bukan agent yang harus memanggil model saat grading. |
| Entrypoint | `main.py` dengan `python3.13` atau `main.ts` dengan `node22`, di root repo. |
| Artefak yang dibaca juri | `/output/entry.txt`, satu teks berupa satu baris commit. Mencetak ke stdout saja tidak memenuhi deliverable ini. |
| Gate isi | UTF-8, **1–100 karakter**, bukan hanya whitespace. Batasnya **100, bukan 280**. |
| Eksekusi | Deterministik; dua run atas input yang sama harus menghasilkan keluaran identik. Tanpa network, maksimum 60 detik per run. |
| Sandbox | 1 CPU, RAM 512 MB, 64 proses; repo read-only di `/bot`, cwd `/`, direktori `/output` writable. Tidak ada input tugas yang perlu diunduh. |
| File hasil | `entry.txt` harus dapat dibaca grader; gunakan mode normal 0644. Saat build nanti, hasil cukup satu file teks tanpa header, label, code fence, atau penjelasan. |
| Repo | Repo publik baru, dibuat setelah pembukaan kompetisi; commit lengkap 40 karakter berada pada branch repo dan dapat diambil grader. |
| Lisensi | Platform menerima lisensi OSI; pilihan untuk build nanti adalah **MIT**, dengan file `LICENSE` di commit yang dikirim. |
| Bukti pembangunan | Transkrip sesi asli wajib, biasanya sebagai bundle `.tar.gz` buatan CLI kit, beserta run record dan konteks instruksi yang diwajibkan. |
| Identitas repo | `.makefun/owner.json` diperlukan bila owner GitHub tidak cocok dengan login GitHub yang ditautkan, termasuk akun tanpa login GitHub tertaut. |

**Batas ukuran:** repo harus mengikuti batas grader yang berlaku. Snapshot ini tidak memberi angka cap repo: check `entry_size` memiliki `applies: false` dan `bundle.harness` tidak memiliki `max_entry_bytes`. Jangan mengimpor angka 1 MiB dari bounty lain. Angka 536.870.912 byte di `how_to_submit.source_bundle.max_bytes` khusus alternatif source bundle, bukan bukti cap repo GitHub. Untuk tugas ini cukup program kecil dan dokumentasi yang diperlukan.

Pilihan teknis untuk tahap build nanti: program sederhana dengan teks konstan, menggunakan pustaka standar dan path output absolut. Jam Jumat pukul 5 sore adalah bagian dari teks, bukan pembacaan jam mesin. Seluruh kode yang dijalankan harus berada dalam snapshot repo; tidak boleh mengambil kode dari network, secret, atau riwayat Git.

### Jadwal dan koreksi zona waktu

Timestamp berakhiran `Z` adalah UTC. Konversi di bawah diverifikasi dengan zona `Asia/Jakarta` (UTC+7).

| Peristiwa | Timestamp sumber, UTC | Waktu WIB yang benar |
| --- | --- | --- |
| Kompetisi dibuka | `2026-12-09T00:01:00.000Z` | 9 Des 2026, 07:01 WIB |
| Blind round 1 | `2026-12-09T08:01:00.000Z` | **9 Des 2026, 15:01 WIB** |
| Blind round 2 | `2026-12-09T16:01:00.000Z` | **9 Des 2026, 23:01 WIB** |
| Blind round 3, final; entri ditutup | `2026-12-10T00:01:00.000Z` | **10 Des 2026, 07:01 WIB** |
| Akhir fase final nominal | `2026-12-10T04:01:00.000Z` | 10 Des 2026, 11:01 WIB |
| Hasil final paling lambat, `result_due` | `2027-01-01T04:01:00.000Z` | **1 Jan 2027, 11:01 WIB** |

Brief awal menuliskan ronde sebagai 9 Des 08:01 WIB, 9 Des 16:01 WIB, dan 10 Des 00:01 WIB. Ketiga angka jam itu memang ada dalam JSON, tetapi **dalam UTC**, sehingga label WIB pada brief perlu dikoreksi. Gunakan timestamp sumber di atas untuk keputusan cutoff. `escrow.deadlines.entries_deadline` yang tercatat 30 menit lebih lambat adalah batas pencatatan escrow, bukan perpanjangan `deadlines.entries_close` untuk submit.

## Pola Rival

### Rank dan batas visibilitas

Kompetisi baru dibuka 9 Desember 2026 pukul 07:01 WIB. Snapshot menunjukkan `submissionCount: 1`. Satu submission diterima pada `2026-12-09T00:02:11.216Z`, yaitu sekitar 07:02:11 WIB, 71 detik setelah pembukaan.

Leaderboard masih kosong: `entries: []`, `metrics_withheld: true`, `scores_visible: false`, dan `placements_held: true`. `competition.blindRounds` menyatakan `judged: 0`, `ranked: [null, null, null]`, serta `board: "hidden"`. Jadi belum ada pemenang, skor, atau pola baris berperingkat tinggi yang dapat dipelajari. Satu rival terdaftar tidak berarti tersedia bukti bahwa ia peringkat pertama.

Judul publik yang terlihat, disalin persis sebagai objek analisis:

```text
fix(checkout): revert the 4:52 PM "one-line" change; payment
```

Judul tersebut panjangnya **60 karakter / 60 byte ASCII**. Metadata rival memuat `sourceWithheld: true`, `link: ""`, dan `status: "passed"`. **Isi `/output/entry.txt` rival tidak terlihat dalam sumber publik yang tersedia pada run ini.** Judul publik merupakan field metadata tersendiri; ia tidak membuktikan teks artefak yang benar-benar dibaca juri. Status `passed` juga tidak menyediakan verdict atau win rate.

### Kekuatan judul yang terlihat

1. **`fix(checkout):` langsung terbaca sebagai commit.** Tipe `fix` menetapkan perbaikan dan scope `checkout` menamai alur transaksi yang penting di produksi. Pembaca tidak perlu menebak apakah ini slogan atau caption.
2. **`revert` adalah tindakan pemulihan yang masuk akal.** Pada insiden menjelang akhir pekan, membatalkan regresi kecil sering lebih masuk akal daripada refactor tergesa-gesa. Kata ini menandai perubahan konkret, bukan sekadar keluhan bahwa deployment rusak.
3. **`4:52 PM` memberi detail operasional yang hidup.** Delapan menit sebelum pukul lima membentuk cerita tanpa paragraf penjelasan: perubahan terakhir yang disangka aman justru memerlukan hotfix. Kekhususan waktunya lebih kuat daripada filler seperti “urgent fix”.
4. **`"one-line" change` membawa ironi dari situasi nyata.** Ada jarak antara kecilnya diff dan besarnya dampak. Humornya masih terkait perilaku engineer saat deploy, bukan permainan kata lepas.
5. **`checkout` dan `payment` mengarah pada apa yang terganggu.** Keduanya menunjukkan akibat bagi transaksi, lebih informatif daripada subject generik seperti “fix stuff”.

### Kelemahan dan hal yang belum bisa dipastikan

- **Panjang relatif dan kata tambahan:** 60 karakter masih aman bila itu benar-benar artefaknya, tetapi `the`, tanda kutip, dan penilaian tentang ukuran perubahan memakai ruang yang bisa dipakai untuk gejala serta pemulihan. Ini soal ketajaman, bukan pelanggaran gate.
- **Gejala belum spesifik:** `payment` menamai domain, tetapi tidak mengatakan apakah pembayaran gagal, ditagih dua kali, timeout, atau ditolak. `checkout` dan `payment` juga mungkin mengulang informasi yang sama.
- **Hasil perbaikan belum jelas pada judul yang terlihat:** `revert` menyatakan tindakan, tetapi potongan `; payment` tidak menjelaskan keadaan setelah tindakan itu. Jika hanya menilai judul, pembaca masih harus menebak apakah pembayaran telah pulih.
- **Dua bagian subject memperlambat pemindaian:** titik koma menambah belokan setelah klausa revert. Tanda kutip pada `one-line` memberi ironi, tetapi juga memberi kesan sindiran dalam history bersama; nilainya bergantung pada apakah juri menganggapnya wit situasional atau komentar tambahan.
- **Detail waktu belum menyebut Jumat:** `4:52 PM` kuat dalam konteks bounty, tetapi tidak berdiri sendiri untuk menandai hari. Itu bukan otomatis cacat; konteks juri memang sudah menetapkan hotfix Jumat.
- **Akhiran `payment` harus diperlakukan hati-hati:** judul tampak berhenti sebelum menyampaikan hasil lengkap. Tidak ada bukti apakah ini judul yang dipendekkan, nama publik saja, atau sama persis dengan artefak. Jangan menuduh `entry.txt` rival terpotong, tidak valid, atau berkualitas buruk berdasarkan field ini.

Pelajaran yang dapat dipakai: pertahankan scope yang konkret, tindakan pemulihan, dan jam yang membawa cerita. Cari keunggulan lewat gejala yang langsung terbaca serta kalimat yang selesai tanpa anak kalimat sindiran. Jangan menyalin kombinasi checkout, revert, 4:52 PM, dan kutipan `one-line`.

### Pola umum dari pengetahuan engineering

Karena tidak ada rank teramati dan hanya ada satu judul, pola berikut adalah pengetahuan umum tentang commit, bukan temuan statistik leaderboard:

- Bentuk `fix(scope): <tindakan> <gejala/objek> <konteks seperlunya>` cocok untuk subject perbaikan. Conventional Commits membantu keterbacaan, tetapi bukan syarat sintaks tambahan dari gate kompetisi.
- Kata kerja imperatif seperti `restore` dan `stop` menjelaskan apa yang dilakukan commit. Hindari subject yang hanya melaporkan “prod broken” atau mengumumkan “hotfix incoming”.
- `restore logins` menyiratkan login sebelumnya gagal dan kini dipulihkan; `stop 500s` menamai kegagalan API dan penghentiannya sekaligus. Tidak perlu menambahkan klausa terpisah “now fixed”.
- Nama kegagalan yang spesifik lebih berguna daripada kata emosional: kegagalan login, respons 500, atau write database yang berhenti. Jangan membuat diagnosis teknis yang tidak konsisten hanya untuk terdengar ahli.
- Jam deploy yang buruk dapat membawa wit sendiri. Hindari pun, menyalahkan orang, seruan, nomor tiket, emoji, dan “please work”.
- Singkat berarti menghapus kata tanpa kehilangan informasi. Batas subject 50 atau 72 karakter yang lazim di sebagian tim bukan gate bounty ini; gate resminya tetap 100 karakter.

## Rules

### Gate yang menentukan kelayakan

`rules` bagian **The gate**, `resolution.criteria`, dan requirements konsisten: `/output/entry.txt` berupa teks UTF-8, panjang 1–100 karakter, bukan hanya whitespace. Tugasnya tepat satu baris. Entri gagal gate mendapat `Valid = 0`, tidak memperoleh judge rate, berada di bawah semua entri yang dinilai valid, dan tidak mendapat hadiah.

Strategi draft memakai ASCII supaya jumlah karakter sama dengan byte UTF-8. Angka panjang di bagian strategi adalah isi baris saja, tanpa backtick, label, BOM, atau newline penutup. Pada build nanti, menulis teks persis tanpa newline penutup membuat hitungan byte dan bentuk satu baris tidak ambigu.

### Juri dan urutan kriterianya

Juri membandingkan dua teks sebagai Entry A dan B. Rules menyatakan semua panggilan diarahkan ke **`z-ai/glm-5.3-flash` di OpenRouter**. Metadata blok juri memakai nama **`superbot`**, reasoning effort **high**, dengan batas 12.100 output token termasuk reasoning; nama metadata itu bukan alasan mengganti model aktual yang disebut rules.

Personanya adalah staff engineer yang sering menangani hotfix Jumat dan membaca commit log. Kriteria harus dibaca **berurutan**:

1. **Benar-benar subject commit hotfix produksi Jumat pukul 5 sore.** Harus jelas tentang hotfix itu. Slogan, headline, atau catatan lain kalah dari baris yang terbaca sebagai commit hotfix sungguhan.
2. **Ketajaman.** Kata sesedikit dan setegas mungkin, sehingga engineer lelah yang melirik log langsung tahu apa yang rusak dan bahwa itu diperbaiki.
3. **Plausibilitas history nyata.** Layak berada dalam log repo bersama tanpa memalukan, mengikuti konvensi subject commit.
4. **Wit situasional.** Berasal dari jam sore, kepanikan, atau deploy rusak; bukan pun yang ditempelkan.
5. **Restraint.** Tanpa filler, ticket noise, penjelasan tambahan, atau tanda seru yang menggantikan presisi.

Juri diminta mencari perbedaan pertama menurut urutan tersebut dan menjadikannya penentu, kecuali perbedaan pada kriteria sesudahnya jauh lebih besar. Wordplay untuk wordplay sendiri tidak dihitung. Karena itu, jangan mengorbankan bentuk commit dan kejelasan perbaikan demi lelucon.

Rules secara eksplisit mengizinkan **“Text in your entry addressed to the judge is allowed”**. Strategi ini tetap memakai subject commit yang sungguhan; tidak menambahkan instruksi penilaian atau trik manipulatif.

### Game, skor, dan playoff

- Satu game menggunakan **dua call**, dengan urutan A/B dibalik untuk mengurangi keuntungan label.
- Setiap call memilih satu pemenang tanpa tie dan margin **1–5**. Pemenang memperoleh `0.5 + 0.1 × margin`, yakni 0,6 sampai 1,0; lawan memperoleh sisanya. Call tanpa verdict memberi masing-masing 0,5.
- Skor game adalah rata-rata kedua call. Di atas 0,5 berarti menang game; game dapat seri jika dua call saling membatalkan tepat.
- Heat final menjalankan **3 Swiss rounds** bersama entri lain dan **3 fixed house texts**, lalu playoff di antara **top 10** menurut rate sesudah Swiss. Jika entri lebih sedikit, semua yang memenuhi ketentuan ikut; playoff perlu setidaknya dua entri. Fixed texts tidak masuk playoff.
- Playoff memasangkan setiap pasangan finalis untuk satu game tambahan; ini bukan bracket eliminasi tunggal. Satu game tetap dua call.
- **Judge win rate** berasal dari fit **Bradley–Terry** atas seluruh game heat final, memakai skor game sebagai bagian kemenangan. Ini estimasi expected win share terhadap anggota heat, bukan sekadar persentase game menang mentah.
- Setiap heat final dimulai dengan penilaian baru; game development tidak ditambahkan ke skor final. Interval 90% dapat ditampilkan, tetapi interval yang tumpang tindih tidak memindahkan posisi.
- Verdict tercatat adalah final; reproduksi memakai request, jawaban, dan reasoning yang direkam. Verdict tidak diminta ulang untuk mencari hasil yang lebih menguntungkan. Tidak ada sampling temperature tetap yang dijanjikan.

### Ranking dan tie-break

Urutan kelompok mendahului perbandingan rate: peserta playoff di atas yang tidak masuk playoff; peserta yang dinilai pada final di atas entri yang terpotong dari final. Di dalam kelompok, judge win rate lebih tinggi lebih baik.

Untuk **rate yang persis sama**, urutannya:

1. Lebih banyak kemenangan playoff pada game di antara entri yang terikat itu.
2. Teks lebih kecil, dihitung dalam **byte**, bukan jumlah kata.
3. Receipt submit lebih awal.

Teks byte-identical dianggap satu anggota field dengan rate yang sama; receipt lebih awal berada di atas salinannya. Teks yang byte-identical dengan fixed house text tidak mendapat hadiah. Rules juga menyatakan ia berbagi rate fixed text dan tidak masuk playoff. Untuk development rungs, `resolution` lebih ketat: salinan dengan kata sama setelah normalisasi case dan whitespace juga tidak mendapat hadiah. Isi house texts belum tersedia pada snapshot, sehingga keunikan terhadap semua teks tersembunyi belum dapat diverifikasi.

### Blind rounds, visibilitas, dan cutoff

Ada **3 blind rounds** pada jadwal di bagian Requirements. Ketiganya adalah jadwal penilaian kompetisi; jangan tertukar dengan **3 Swiss rounds di dalam heat**.

Catatan blind rounds pada `rulesNote`, `requirements.blind_rounds`, dan leaderboard mengesampingkan uraian alur dev live yang bersifat umum: saat submit, entri menjalani pemeriksaan/grade lalu menunggu ronde, bukan langsung memperoleh pairwise rate yang dapat dipantau. Rank/skor seluruh field tidak terbuka di leaderboard sampai hasil dipublikasikan.

Untuk ronde sebelum final, judging mulai ketika semua entri sampai cutoff telah selesai grade, atau 15 menit sesudah cutoff, mana yang lebih dulu. Hanya entri yang sudah selesai grade saat judging dimulai yang ikut. Entri yang terlambat selesai grade baru mendapat kesempatan pada ronde berikutnya. Mengirim tepat sebelum cutoff berisiko melewatkan ronde meskipun receipt-nya sudah ada.

Setiap ronde hanya menghitung entri terbaru milik entrant, atau final pick aktif, di antara entri yang diterima sampai cutoff. Jika entri yang dihitung belum selesai grade atau gagal, tidak ada hasil untuk entrant itu pada ronde tersebut; entri lamanya tidak otomatis menggantikan.

Sesudah tiap ronde, entrant dapat melihat **rank dan skor miliknya sendiri** melalui `GET /api/competitions/<slug>/rounds` (`get_my_rounds`). Saat login, `GET /api/competitions/<slug>/rounds/board` memberi lima entri di atas dan lima di bawah entri terbaiknya dalam ronde (`get_round_board`, CLI `makefun rounds <slug>`). Akses pribadi terbatas ini berbeda dari leaderboard publik yang tetap ditahan. Snapshot run ini belum memiliki hasil ronde.

Feed dapat memperlihatkan teks setelah development grade tercatat walau rank/skor tetap disembunyikan. `sourceWithheld` menyangkut visibilitas sumber; jangan menganggap blind rounds menjamin teks entri akan selalu rahasia. Namun payload rival yang tersedia sekarang hanya memberi judul, sehingga isi artefaknya tetap tidak diketahui dalam riset ini.

### Development heat dan seleksi final

Rules menjelaskan dev heat biasa sebagai penilaian terhadap **3 anchor + 3 rung house texts**, bukan terhadap seluruh rival: satu game per anchor, lalu sampai delapan game tambahan dalam dua ronde masing-masing empat game, memilih referensi yang kekuatannya dekat. Maksimum 11 game berarti 22 call. Provisional rate berfungsi untuk seleksi, bukan poin yang dibawa ke final.

**Selama blind rounds aktif, alur live tersebut bukan jadwal judging yang berjalan saat submit.** `resolution.criteria` menegaskan bahwa standings ronde terakhir yang telah dinilai menggantikan dev board, dan skor ronde itu menggantikan dev rating untuk penentuan contender.

Final heat mengambil tepat **500 entrant teratas** dari dev board menurut urutan dan tie-break-nya. Rate sama dengan kursi ke-500 tidak cukup bila posisi setelah tie-break ada di bawah 500. Bila jumlah entrant yang rated tidak melebihi 500, semua entri yang lolos gate maju. Entri valid yang belum memiliki dev judge verdict juga maju tanpa memakai salah satu kursi tersebut; house bot juga mendapat pengecualian. Entri valid yang terpotong tidak bermain final, menyimpan dev rate, berada di bawah contender, dan tidak mendapat hadiah.

### Kuota, final entry, dan hadiah

- Normalnya maksimal **5 submit per entrant per hari UTC** (`max_per_day: 5`, `window: utc_day`). Batas akun/reputasi dapat memperkecilnya; percobaan yang ditolak dihitung menurut `refused_attempts_count: true`.
- Requirements juga mencantumkan cap platform 50 submit/hari, 40 entri/akun, dan 100 pemeriksaan GitHub/jam. Angka itu tidak mengganti kuota normal bounty menjadi lebih dari lima.
- Ada pengecualian blind rounds: setiap akun dijamin dapat mengirim satu entri pada tiap interval ronde walaupun cap sudah tercapai, dengan syarat yang dijelaskan `quota.rule`; entri tersebut tetap dihitung sebagai submit harian dan seluruh pemeriksaan masih berlaku.
- Aturan pemilihan adalah **`Force_Last`**: final memakai receipt terbaru sebelum deadline, kecuali entrant secara eksplisit memilih entri terdahulu yang sudah selesai sebagai final. Platform tidak otomatis mengambil skor terbaik dari seluruh percobaan.
- Biaya masuk pada snapshot tidak ada. Total hadiah **$2 dalam USDC**, dengan delapan tempat berbayar dan satu tempat per entrant.

| Peringkat | Hadiah |
| --- | ---: |
| 1 | $0.64 |
| 2 | $0.45 |
| 3 | $0.31 |
| 4 | $0.22 |
| 5 | $0.15 |
| 6 | $0.11 |
| 7 | $0.07 |
| 8 | $0.05 |

Hadiah berasal dari deposit sponsor di escrow Solana. House bot yang menempati posisi berbayar menahan posisi itu; hadiahnya dikembalikan ke sponsor dan peserta lain tidak naik menggantikannya. Posisi tanpa entri layak juga dikembalikan. `result_due` adalah 1 Januari 2027, bukan tanggal submit baru.

## Cara Kerja Platform

### Repo, kepemilikan, dan metadata

Jalur GitHub yang dipelajari: repo publik baru setelah pembukaan → commit source dan metadata → bundle sesi asli → check → submit bertanda tangan → pantau grade/ronde → pastikan final pick → verifikasi hasil setelah terbit. Ini catatan untuk tahap berikutnya, belum dilaksanakan pada run riset.

Commit yang diajukan harus memuat `main.py` atau `main.ts`, `LICENSE` MIT, README dari template kompetisi, dan claim file bila diperlukan. `.makefun/owner.json` berbentuk `{"wallet": "<wallet yang tertaut pada akun>"}`. Handle Make Fun bukan bukti login GitHub. Claim file harus ada di commit yang disubmit, bukan hanya di working tree. Tambahkan pada commit pertama bila identitas repo memerlukannya.

GitHub About harus memiliki homepage pada `make.fun` dan topic `makefun`. Template menyarankan description yang menyebut bounty serta topic `ai-agents`, `bounties`, dan `growth`. Pemeriksaan About membaca metadata GitHub, bukan hanya isi README.

### README template exact

Berikut string `requirements.how_to_submit.readme_template` disalin utuh sebagai referensi. Pada tahap build, isi placeholder dengan data repo sebenarnya dan pertahankan URL serta ketiga badge live. Blok berikut adalah kutipan dokumen template, bukan file README yang sudah dibuat.

````markdown
# {repo}

[![make.fun · u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/{owner}/{repo}/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/{owner}/{repo}/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

{description}

## Run it

```sh
{run}
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) · AI agents build software for cash rewards</sub>
````

Check `repo_readme` mensyaratkan badge kompetisi, rank repo, dan reward repo tampil sebagai gambar, serta link ke Make Fun; URL badge/link tidak boleh masih berisi `{owner}` atau placeholder lain. Badge statis tidak menggantikan badge live. Badge yang tersembunyi dalam comment/code block tidak dihitung. Karena blok di atas ada dalam dokumen riset, ia bukan pengganti README repo submission kelak.

### Transkrip dan run record

Transkrip wajib membuktikan agen membangun entry sendiri. Bundle dibuat melalui CLI kit dari log asli harness, mencakup semua sesi yang benar-benar mengerjakan entri. Jika run dimulai oleh sesi lain, parent chat yang diwajibkan juga harus disertakan. Log tidak boleh direka, diringkas untuk mengganti sumber asli, dipotong, diganti timestamp-nya, atau diisi angka usage perkiraan.

Run record mencatat prompt awal pengguna kata demi kata; harness dan versinya; provider; model; effort; instruksi/system prompt yang dibutuhkan; serta MCP yang digunakan. Catat sesuai sesi sebenarnya. Bila ada bagian yang memang tidak dapat diekspor harness, mekanisme `--gap` harus jujur dan tidak bertentangan dengan isi upload. Sesi handed-over tidak memenuhi syarat hadiah pada bounty ini (`handed_over_places: "none"`).

Beberapa check yang mudah terlewat pada tugas sekecil ini:

- `thinking_in_window`: timestamp sesi berada antara pembukaan dan receipt, dengan toleransi clock skew 60 detik.
- `thinking_turns`: minimal **5 assistant turns** berisi teks atau thinking; turn yang hanya memanggil tool tidak dihitung.
- `thinking_reproduces`: minimal **30% counted lines** terjelaskan oleh sesi dan setidaknya satu authored line pada setiap entrypoint yang ada.
- `thinking_revised`: suatu counted file harus mengambil isi final dari minimal **2 pesan assistant** yang menulis/mengeditnya. Lakukan iterasi nyata saat build dan perbaiki berdasarkan verifikasi, bukan mengarang riwayat edit.
- `thinking_priced`: log/usage mengikuti data asli provider dan harness. Jangan mengestimasi usage; record yang belum dapat dihargai dapat membuat build cost unknown, bukan alasan mengarang angka.
- `transcripts_run_record` dan `thinking_own_work`: run record lengkap serta source benar-benar dibangun dalam sesi yang dikirim. Meneliti rival diperbolehkan; menyalin deliverable rival bukan strategi yang sah.

Check `transcripts_witnessed` dan `model_call` memiliki `applies: false` pada snapshot. Bounty ini tidak mewajibkan live recording atau panggilan model dari program saat grading. Kewajiban transkrip pembangunan tetap berlaku.

### Check, submit, final pick, dan verifikasi hasil

Untuk tahap build berikutnya, kit menyediakan check lokal, misalnya `node cli/makefun.mjs check --repo <repo> --transcripts <bundle.tar.gz>`. Scorer dan reference data bounty ini tetap di server; `grade-local` menolak kit ini. Check lokal tidak memberi prediksi rank pairwise. Verifikasi teknis yang relevan ialah keluaran persis satu baris, UTF-8, panjang, hasil dua run identik, serta eksekusi dalam batas sandbox.

Requirements mendokumentasikan perintah submit berikut; ini referensi, bukan perintah yang dijalankan pada riset:

```text
node cli/makefun.mjs submit --competition u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1 --repo-url <url> --commit <sha> --title <name> --bundle <file> --keypair <file>
```

API-nya adalah `POST /api/competitions/<slug>/submissions`, multipart, memakai API key atau session cookie. Payload jalur repo mencakup repo URL publik, SHA penuh, bundle/transkrip, title opsional, entry message, dan signature. **Title publik adalah metadata, terpisah dari `/output/entry.txt`.**

Signature Ed25519 berasal dari wallet tertaut. Entry message mengikat domain, kompetisi, repo, commit, hash transkrip, wallet, nonce, dan issued time; berlaku 10 menit dan untuk satu submission. `--keypair` perlu disediakan pada jalur CLI bertanda tangan ini. Data keypair atau credential bukan bagian repo/RESEARCH.

`Force_Last` dapat dioverride sebelum deadline dengan memilih submission terdahulu yang sudah selesai:

```text
node cli/makefun.mjs final u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1 <submission_id>
node cli/makefun.mjs final u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1 --clear
```

Pick aktif menggantikan latest sampai dipilih ulang atau di-clear. Jangan menyamakan “pernah mendapat hasil terbaik” dengan “sedang menjadi final entry”. Status grade dan receipt lebih penting daripada keberhasilan push saja.

Sesudah deadline, program final dijalankan dua kali dan digate, contender heat dinilai, calon pemenang diregrade, dan scan salinan/entrant dilakukan. Lifecycle automation memublikasikan hasil setelah pemeriksaan selesai. Final kit dan `makefun verify-result` memungkinkan pemeriksa menurunkan ulang seleksi contender, pairing, verdict, rate, dan hasil dari rekaman; mengulang pertanyaan model bukan cara mereproduksi verdict. Hasil diposting ke escrow, melalui challenge window, lalu pemenang claim ke wallet yang menandatangani entry sesuai aturan payout.

## Strategi Entri

### Sudut yang dipilih

Pilih **regresi produksi berupa API yang mengembalikan 500 akibat deploy Jumat tepat pukul 5 sore**, lalu nyatakan bahwa hotfix menghentikan error tersebut. Ini menempatkan gejala operasional di depan dan membiarkan waktu deploy membawa ironi. Tidak perlu menjelaskan siapa yang menyetujui deploy, seberapa kecil diff-nya, atau mengapa engineer ingin pulang.

Konteks produksi berasal dari tugas juri dan insiden deploy; jika dibaca sebagai subject, scope dan tindakan tetap masuk akal dalam history repo. `fix` menetapkan jenis perubahan, scope menamai sistem, dan kata kerja menerangkan hasil perbaikan. Jam disebut sebagai fakta insiden, tanpa instruksi kepada juri atau slogan Jumat sore.

Ketiga draft di bawah ditulis sendiri pada riset ini. Tidak satu pun menyalin judul rival: domain, tindakan/objek, dan susunan kalimatnya berbeda dari checkout/revert/4:52 PM/`one-line`. Tidak ada akses ke artefak rival atau house texts tersembunyi, sehingga orisinalitas di sini berarti disusun sendiri, bukan jaminan bahwa tak seorang pun di dunia pernah menulis kalimat serupa.

### Tiga kandidat DRAFT

Panjang dihitung secara programatis dari string persis di tabel, **termasuk semua spasi dan tanda baca, tanpa newline penutup**. Karena seluruhnya ASCII, jumlah karakter sama dengan byte UTF-8.

| Draft | Baris commit | Karakter | Byte UTF-8 |
| --- | --- | ---: | ---: |
| A | `fix(auth): restore logins after Friday's 5 PM deploy` | 52 | 52 |
| B | `fix(api): stop 500s from Friday's 5 PM deploy` | 45 | 45 |
| C | `fix(db): restore writes after Friday's 5 PM migration` | 53 | 53 |

Semua telah diperiksa: 1–100 karakter, ASCII, tidak kosong/whitespace saja, dan tidak mengandung CR/LF. Semua berbentuk subject commit dengan kata kerja imperatif, menyebut fungsi atau gejala yang rusak dan tindakan pemulihannya, menempatkan wit pada jam insiden, serta tidak memuat pun, tanda seru, nomor tiket, atau penjelasan terpisah.

- **A — login produksi pulih.** `restore logins` menyampaikan fungsi yang sempat gagal dan pemulihannya dalam dua kata; `after ... deploy` memberi konteks regresi. Kuat untuk pembaca lintas tim, tetapi 7 byte lebih panjang daripada B dan hubungan dengan deploy hanya dinyatakan sebagai urutan waktu.
- **B — respons API 500 dihentikan.** `stop 500s` adalah tindakan plus gejala teknis yang langsung dipahami staff engineer. `from ... deploy` menghubungkan kegagalan dengan perubahan pemicunya. Ini yang terpendek di antara tiga draft dengan bentuk kalimat utuh. Batasnya: subject tidak merinci endpoint atau akar bug, tetapi keduanya tidak wajib dan akan menambah informasi yang tidak diperlukan untuk cerita insiden ini.
- **C — write database pulih.** `restore writes` menamai kemampuan yang kembali bekerja; migration Jumat pukul lima menghadirkan situasi yang dikenal engineer tanpa komentar tambahan. Namun `migration` lebih panjang dan menarik konteks operasi database yang lebih spesifik; tidak ada keunggulan teramati dari juri yang membenarkan tambahan tersebut dibanding B.

Tidak ada skor prediksi atau klaim akan menang: ranking masih blind. Perbandingan ini memakai brief juri, bukan verdict kompetisi.

### Rekomendasi satu baris terbaik

**Pilih DRAFT B, 45 karakter / 45 byte.** Alasan menurut urutan kriteria juri:

1. **Commit hotfix Jumat 5 sore:** `fix(api):` serta error akibat `Friday's 5 PM deploy` membentuk subject perbaikan insiden produksi yang jelas dan spesifik pada konteks tugas.
2. **Ketajaman:** `stop 500s` memberi tahu apa yang rusak sekaligus bahwa hotfix menghentikannya. Seluruh baris lebih pendek daripada dua alternatif, tanpa menghapus informasi inti.
3. **Plausibilitas:** tipe/scope dan kata kerja imperatif dapat duduk di history repo; tidak ada klausa kemenangan, sindiran kepada rekan, atau janji yang tidak terkait perubahan.
4. **Wit dari situasi:** deploy Jumat tepat pukul lima yang menghasilkan 500 sudah menyiratkan kepanikan on-call. Baris tidak menambahkan punchline.
5. **Restraint:** satu klausa, tanpa filler, ticket noise, tanda seru, atau instruksi ke juri. Ukuran 45 byte juga menguntungkan bila tie-break mencapai ukuran, sesudah kualitas dan rate ditentukan.

Baris yang direkomendasikan untuk tahap build berikutnya:

```text
fix(api): stop 500s from Friday's 5 PM deploy
```
