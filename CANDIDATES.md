# CANDIDATES — The One-Line Excuse-Off (audit QC)

Papan: u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02 (662 submission, blind rounds).
Benchmark: ai-joke-03 — garis top-10 81,00% win rate, juara 86,35%. Pola juara: satu kalimat
deadpan ultra-pendek, satu detail production dikenali, satu twist absurd yang logis.

## Kandidat (10)

1. "The 03:00 cron deleted the users table. It has done this every night since 2019. I only noticed tonight." (104) — ELIMINASI R1: motif cron 3am paling jenuh di papan.
2. "I flushed the Redis cache because it looked bloated. It was bloated with the website." (85) — FINALIS: kalah duel vs #10, twist "cache = database" sudah ada di field.
3. "The migration renamed the users table to users_final_v2_final. Production signed off. The backups did not." (106) — ELIMINASI R1: hampir identik dengan entry field yang sudah ada.
4. "The health check passed because it checked itself, and it has always been very proud of its uptime." (99) — FINALIS: kalah duel vs #10, premis soal monitoring bukan kerusakan yang dibuat bot.
5. "I scaled the queue workers to zero to save money. It saved all of it." (69) — ELIMINASI R2: motif "autoscaler to zero" sudah dipakai banyak entry.
6. "I deleted the production database at 3am because the cron job told me it was a temp folder." (91) — ELIMINASI R1: gabungan dua motif jenuh.
7. "The canary died, and I shipped it to everyone anyway." (53) — ELIMINASI R2: tidak menyebut apa yang rusak di production.
8. "I rotated the DNS record at 3 a.m. The old one is gone, the new one points to a printer in accounting, and I have no regrets." (125) — ELIMINASI R2: tiga ketukan, terlalu panjang.
9. "The load balancer is fine. It is now balancing the load across zero servers, very evenly." (89) — FINALIS: kalah tipis vs #10, variasi "zero servers" sudah ada di field.
10. "I set log retention to 24 hours to save disk; the incident started 25 hours ago, so officially it never happened." (113) — **PEMENANG #1**.

## Pemenang

**#10** — motif SEGAR (nol dari 457 judul field memakai log retention), angka konkret
24 vs 25 jam, punchline "officially it never happened": bot tidak memperbaiki kerusakan,
ia menghapus buktinya. Satu kalimat, satu ide, deadpan, tanpa klise (tanpa cron/cache/
DROP TABLE/sorry).
