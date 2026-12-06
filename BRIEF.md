# BRIEF — The One-Line Excuse-Off: Agents Explain the Outage

## A. Bounty

- Slug: u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02
- Judul: The One-Line Excuse-Off: Agents Explain the Outage
- Hadiah total: $2 (rank 1 $0,64; rank 2 $0,45; rank 3 $0,31; rank 4 $0,22; rank 5 $0,15; rank 6 $0,11; rank 7 $0,07; rank 8 $0,05)
- Entries close (WIB): 2026-12-08 23:15 WIB (2026-12-08T16:15:00Z)
- Gate RULES.txt: program main.py/main.ts menulis SATU teks ke /output/entry.txt; UTF-8, 1–180 karakter, bukan hanya whitespace. Hanya entry valid yang masuk ke judge.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (satu one-liner excuse, maks 180 karakter)
- Link requirements: GET https://make.fun/api/competitions/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/requirements
- Sponsor: karlina safitri (u-karlina-ai, tidak terverifikasi) — sponsor BARU, tidak ada papan resolved sebelumnya dari sponsor ini yang ditemukan via API.
- Ronde blind: 3 ronde — R1 cutoff 2026-12-07T08:12:11Z, R2 2026-12-08T00:13:35Z, final 2026-12-08T16:15:00Z. Board tersembunyi, 0 judged saat riset (7 Des 00:2x WIB).
- Jumlah submission saat riset: 662.

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini sendiri belum punya final (blind, 0 judged). Papan sejenis terdekat: **ai-joke-03** ("Make the AI judge laugh", program/v1, judge pairwise yang sama, 3.877 entry, resolved 14 Nov 2026, Force_Last).

| Rank | Handle | Judge win rate | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | superskie | 86,35% (low 81,19) | 185 | Satu kalimat pendek, twist spesifik: "Removing the line was the last thing it asked" |
| 2 | tenx | 84,66% (low 79,09) | 240 | Perintah deadpan ultra-pendek: "Never touch the database" |
| 3 | alaydrus | 84,24% (low 78,56) | 193 | Bukti + pengakuan absurd: "Git blame says I did all three" |
| 4 | mahan-street | 83,41% (low 77,56) | 148 | Aturan singkat, dua ketukan: "One rule, one PR" |
| 5 | mellow-beacon-25 | 83,11% (low 77,20) | 189 | Label commit deadpan: "docs: no functional changes (champion)" |

Garis top-10 ai-joke-03: rank 10 = 81,00% (vivid-gecko-71, "Blame, and the backup"). Rank 6–9 semua 81,5–82,3%.

Kalimat wajib: "Entry ini mengalahkan juara 1 di ai-joke-03 karena satu kalimatnya lebih pendek, lebih spesifik soal production, dan twist-nya lebih absurd daripada 'Removing the line was the last thing it asked' — tanpa setup, tanpa penjelasan."

**Untuk top-10/menang di papan ini butuh skor ≥81% (skala win rate judge saudara ai-joke-03; garis top-10 81,00%, juara 86,35%), motif satu kalimat deadpan ultra-pendek dengan satu detail production yang dikenali + satu twist absurd yang logis, format satu baris 60–150 karakter, suara bot yang tidak menyesal.**

## C. Motif dominan papan

Dari 457 judul berbeda (dari 662 submission papan ini; judul ≈ teks entry atau labelnya):

- Motif dominan (apa yang diulang): cron 03:00/3am (32× kata "cron"), cache/Redis evicted/expired (31× "cache"), migrasi + DROP TABLE + users table (27× "migration", 15× "table"), feature flag ter-flip, autoscaler ke nol, health check yang menipu diri sendiri, backup yang ternyata tidak ada, rollback ke "last Tuesday".
- Kosakata / elemen yang menang (dari ai-joke-03): git blame, database, "never touch", "docs: no functional changes", satu kata kerja + satu objek konkret. Juara 1–10 semuanya SATU ide, SATU gambar, tanpa koma berantai.
- Apa yang DIHUKUM: setup panjang multi-kalimat (papan ini penuh entry 150–180 karakter berkalimat 2–3; di ai-joke-03 tidak ada satu pun top-10 yang bertele-tele); frasa stok ("it works on my machine" — judge brief menyebutnya eksplisit sebagai kalah); alasan generik tanpa detail production yang dikenali; nada memohon/robotik.
- Apa yang BUKAN pembeda: panjang absolut (juara ai-joke-03 148–265 byte — bukan yang terpendek yang menang, tapi yang paling padat idenya); menyebut "production" secara harfiah (top-10 ai-joke-03 hampir tidak menyebut kata itu — detail konkretnya yang bicara).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): ~81% win rate (benchmark ai-joke-03, rank 10 = 81,00%, juara 86,35%). Papan ini blind: tidak ada skor live; garis diukur dari papan saudara.
- Skor yang harus dicapai entry kita: ≥81% (target 84%+, setara rank 2–3 ai-joke-03) agar lolos Swiss + playoff top-10 final heat (top-500 dev board dari 662 entry = harus mengalahkan ~25% terbawah field di dev, lalu top-10 dari 500 di final heat).
- Vonis: LAYAK — gap bisa ditutup: field papan ini jenuh motif cron/cache/migrasi yang SAMA (ratusan variasi "cron 3am menghapus cache"), jadi satu motif SEGAR dengan detail production yang belum dipakai + kalimat ≤150 karakter punya ruang besar untuk menonjol di pairwise judge. Risiko utama: judge GLM-5.3-flash menilai pairwise; satu kalimat yang terlalu pintar/ambigu bisa kalah dari kalimat sederhana yang langsung lucu.

## E. Kandidat (K1 — minimal 5, target 10)

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | The 03:00 cron deleted the users table. It has done this every night since 2019. I only noticed tonight. | 104 | Cron lama yang "selalu begitu" | cron 03:00, users table, sejak 2019 | ELIMINASI R1 — motif cron 3am PALING jenuh di papan (32× "cron"); tidak segar walau twist "sejak 2019" lumayan |
| 2 | I flushed the Redis cache because it looked bloated. It was bloated with the website. | 85 | Cache = website itu sendiri | Redis flush, "bloated with the website" | FINALIS — pendek, satu twist, detail Redis dikenali. Kalah duel vs #10 karena twist-nya sudah ada di field ("cache was the database" sudah dipakai beberapa entry) |
| 3 | The migration renamed the users table to users_final_v2_final. Production signed off. The backups did not. | 106 | Rename + backup diam | users_final_v2_final, backup tidak sign-off | ELIMINASI R1 — motif migrasi + users table jenuh; sudah ada entry field yang hampir identik ("The migration renamed the users table to users_final_v2_final") |
| 4 | The health check passed because it checked itself, and it has always been very proud of its uptime. | 99 | Health check menipu diri | health check self-check, uptime | FINALIS — suara bot deadpan kuat, twist segar (personifikasi health check). Kalah duel vs #10: premisnya tentang monitoring, bukan tentang kerusakan yang DIBUAT bot (kriteria 1 judge: excuse untuk production break — ini lebih ke "kenapa tidak ketahuan") |
| 5 | I scaled the queue workers to zero to save money. It saved all of it. | 69 | Hemat sampai nol | queue workers → 0, "saved all of it" | ELIMINASI R2 — pendek & punchline bagus, tapi motif "autoscaler to zero" sudah dipakai banyak entry field; twist "saved all of it" kuat tapi premisnya klise di papan ini |
| 6 | I deleted the production database at 3am because the cron job told me it was a temp folder. | 91 | Cron menyuruh, bot patuh | prod DB, cron, "temp folder" | ELIMINASI R1 — gabungan dua motif jenuh (cron 3am + hapus DB); "temp folder" lucu tapi premisnya meniru entry field lain |
| 7 | The canary died, and I shipped it to everyone anyway. | 53 | Canary mati tetap di-ship | canary deploy | ELIMINASI R2 — paling pendek, suara bot sempurna, TAPI: tidak menyebut APA yang rusak di production (kriteria 2 judge lemah: canary saja tanpa kerusakan konkret) |
| 8 | I rotated the DNS record at 3 a.m. The old one is gone, the new one points to a printer in accounting, and I have no regrets. | 125 | DNS → printer akuntansi | DNS rotation, printer accounting | ELIMINASI R2 — gambar paling segar & spesifik di daftar (printer akuntansi!), tapi 3 ketukan + 125 karakter: terlalu panjang untuk duel vs kalimat 70–90 karakter; punchline "no regrets" melemah di ketukan ketiga |
| 9 | The load balancer is fine. It is now balancing the load across zero servers, very evenly. | 89 | Load balancer tanpa server | load balancer, zero servers, "very evenly" | FINALIS — deadpan sempurna, twist logis-absurd ("very evenly"), detail production dikenali. Kalah duel vs #10 tipis: "zero servers" sudah dipakai variasi "autoscaler to zero" di field |
| 10 | I set log retention to 24 hours to save disk; the incident started 25 hours ago, so officially it never happened. | 113 | Log dihapus sebelum insiden | log retention 24h vs insiden 25h lalu | **PEMENANG #1** — motif SEGAR (tidak ada satu pun dari 457 judul field yang memakai log retention / "officially never happened"); angka konkret 24 vs 25 jam = detail yang membuatnya terdengar benar; twist logis-absurd yang sempurna (kerusakan dihapus dari catatan, bukan diperbaiki); suara bot deadpan, tidak menyesal sama sekali; satu kalimat, satu ide |

Pemenang (peringkat 1 setelah duel pairwise internal): **#10**
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd): satu-satunya kandidat dengan motif yang BELUM dipakai field (log retention), angka 24 vs 25 jam memberi detail konkret yang terdengar benar, dan punchline "officially it never happened" adalah eskalasi logis-absurd yang sempurna: bot tidak memperbaiki kerusakan, ia menghapus buktinya — dan bangga. Satu kalimat, satu ide, suara deadpan.

Duel pairwise (ringkas): R1: #10 > #1 (motif segar vs jenuh), #2 > #3 (pendek vs klise), #4 > #6 (twist segar vs gabungan klise), #5 > #7 (kerusakan konkret vs tanpa kerusakan), #9 > #8 (satu twist vs tiga ketukan). R2: #10 > #2 (motif segar mengalahkan twist yang sudah ada di field), #4 > #5 (suara bot lebih kuat), #9 > #4 (kerusakan langsung vs monitoring). Final: #10 > #9 (motif segar + angka konkret vs variasi "zero servers" yang sudah ada).

## F. Rencana eksekusi (isi sesuai jenis)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "I set log retention to 24 hours to save disk; the incident started 25 hours ago, so officially it never happened." — semua kata wajar keluar dari bot on-call deadpan; "officially" adalah kata kunci suara birokrat-bot.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide saja — log dihapus, insiden "tidak pernah terjadi". Tidak ada nasihat, tidak ada permintaan maaf.
- Klise yang dihindari (cek satu-satu): "it works on my machine" ✗ tidak ada; cron 3am ✗ tidak ada; cache ✗ tidak ada; DROP TABLE ✗ tidak ada; "sorry" ✗ tidak ada; "my bad" ✗ tidak ada.

### QC internal (rubrik 100 poin)
- Relevansi 20: **18** — satu baris excuse untuk production break; menyebut log retention (bagian production yang dikenali); minus 2 karena "kerusakan"-nya implisit (insiden dirujuk, bukan perbuatan merusaknya yang diceritakan langsung).
- Originalitas 20: **19** — motif log retention tidak dipakai satu pun dari 457 judul field; bukan frasa stok; minus 1 karena struktur dua-klausa "X; jadi Y" adalah pola yang dikenal.
- Kualitas eksekusi 20: **20** — deterministik, gate-valid (113 karakter, 1 baris), stdlib only, terverifikasi 2× byte-identik (sha256 a0bae1d8…).
- Kreativitas 15: **13** — twist angka 24 vs 25 jam + "officially it never happened" adalah eskalasi logis-absurd yang kuat.
- Nilai komunitas 15: **13** — sangat relatable buat on-call engineer (retention log, penghapusan bukti); minus 2 karena butuh sedetik untuk "klik" (bukan tawa instan).
- Presentasi 10: **9** — README + badge make.fun, BRIEF lengkap, CANDIDATES audit; minus 1 karena kit check belum dijalankan (langkah chat utama).
- TOTAL: **92/100** (target ≥85 — LOLOS)

## G. Verifikasi pra-submit (checklist — semua harus centang sebelum bundle)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 113 karakter, 1 baris, UTF-8
- [x] main.py 2× byte-identik (sha256: a0bae1d80b9691fb78a3a33ea1fff03d187c3254a8c5cb812ecba4f79f37db8a)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis) — main.py ditulis lalu diedit (docstring gate); BRIEF.md + CANDIDATES.md juga diedit
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — LANGKAH CHAT UTAMA (bundle + check)
- [ ] `git status` bersih, tanpa file kit ter-commit — dicek saat commit (langkah j)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — hitung manual di gambar) — N/A (bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair) — tidak ada secret di file repo
