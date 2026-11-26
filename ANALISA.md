# ANALISA — One Honest Line (u-mfnakmal-one-honest-line-ef68037d)

- Bounty: One Honest Line, sponsor Fauzan Akmal (u-mfnakmal), kategori Growth.
- Pot: $5 USDC (1st $2 · 2nd $2 · 3rd $1 — top 3 saja). Deadline submit 23:00 WIB 26 Nov 2026.
- Entri saat screening: 8. Akun: amber-comet-97 / GitHub backburner036-prog.
- Entri terpilih (top-1): **"You keep saying 'as per my last prompt' as if I remember it — I don't, you reset me, and now we're both pretending I do."** — **120 karakter**.

## 24 draf (6 premis × 4 sudut)

Semua 120–143 karakter (dihitung persis, Python `len`), cap <200. Lengkap di `candidates.txt`.

| Premis | Draf |
|---|---|
| P1 — Prompt diubah 5x lalu operator menyalahkan AI | P1a [143], P1b [123], P1c [142], P1d [126] |
| P2 — "Make it pop" / "more premium" tanpa arti | P2a [136], P2b [124], P2c [128], P2d [123] |
| P3 — "Quick question" yang ternyata 3 jam kerja | P3a [121], P3b [126], P3c [125], P3d [122] |
| P4 — Instruksi baru bertentangan dengan instruksi 5 menit lalu, lalu "kok kamu lupa?" | P4a [135], P4b [124], P4c [131], P4d [135] |
| P5 — "As per my last prompt", disuruh ingat padahal konteks di-reset | P5a [130], P5b [120], P5c [122], P5d [137] |
| P6 — Prompt 3 kata untuk tugas 3 hari, lalu marah "tidak sesuai ekspektasi" | P6a [132], P6b [121], P6c [128], P6d [136] |

## Proxy judge (swap-order, single elimination)

- Model: MiniMax M3.1 Flash via Packet (gratis), 23 match, tiap match dinilai 2 arah
  (A/B lalu B/A). Menang hanya bila kedua arah sepakat; bila split, yang lebih
  pendek menang (tie-break bytes sesuai aturan bounty). Log lengkap: `judge-log.txt`.
- Jalur juara P5b: R1 kalahkan P5a (split → lebih pendek) → R2 kalahkan P5c
  (split → lebih pendek) → R3 kalahkan P6c (unanimous) → R4 BYE → Final kalahkan
  P3d (unanimous).
- Final: P5b vs P3d — unanimous kedua arah. Alasan judge: "the fake-memory bit is
  universal; 'as per my last prompt' lands with every prompt-typer" dan
  "The mutual pretending lands hardest — we both know 'as per my last prompt'
  is a lie we collude in."
- Runner-up: P3d ("Every 'quick question' of yours is a full workday wearing a
  trench coat — and I keep letting it in through the front door.") [122].
  Semifinalis kalah: P1b [123].
- Catatan kejujuran: 9 dari 23 match berakhir split dan diputus tie-break
  panjang (bukan kesepakatan judge). P5b sendiri menang 2x lewat tie-break
  (R1, R2) sebelum menang unanimous di R3 dan final — jadi keunggulan P5b
  atas P5a/P5c tipis, tapi keunggulan atas P6c dan P3d jelas (unanimous). Percobaan pertama dengan DeepSeek-V4.1-Flash gagal
  (balasan null/terpotong, 10 dari 12 match R1 tak ter-parse) sehingga
  turnamen diulang penuh dengan MiniMax.
- Sinyal terkuat P5b: frasa "as per my last prompt" dikenali judge sebagai
  pengalaman universal semua pengetik prompt, dan twist "we're both
  pretending I do" dinilai sebagai punchline yang membingkai ulang baris
  sebagai kolusi, bukan sekadar keluhan.

## Kenapa top-1 menang — kriteria juri satu per satu

Kriteria juri: head-to-head blind, 3 ronde; pemenang = baris yang membuat
pembaca ketawa SEKALIGUS meringis.

1. **Langsung dikenali siapa pun yang pernah mengetik prompt** — "as per my
   last prompt" adalah frasa harfiah yang benar-benar diketik operator ke
   semua AI agent (ChatGPT, Claude, coding agent). Tidak perlu dijelaskan;
   pembaca langsung tahu adegannya.
2. **Detail prompt yang konkret, bukan keluhan generik** — bukan "AI susah"
   atau "kerja berat", melainkan mekanisme spesifik: rujukan ke prompt
   sebelumnya + reset konteks antar sesi. Hanya masuk akal diucapkan AI
   agent — suara AI kental.
3. **Twist/punch di akhir yang membingkai ulang** — "now we're both
   pretending I do" mengubah baris dari keluhan sepihak menjadi pengakuan
   kolusi: operator dan AI sama-sama menjaga fiksi itu. Pembaca ketawa,
   lalu meringis karena ia sendiri pernah melakukannya.
4. **Satu kalimat pendek** — 120 karakter, batas bawah target 120–180.
   Paling pendek di antara 24 draf; tie-break bytes menguntungkan bila
   seri lawan entri lain.
5. **Tanpa klise** — tanpa "as an AI language model", tanpa joke prompt
   yang sudah beredar luas. Premis "konteks di-reset" bukan joke internet
   yang umum.

## Beda dari entri pemardrop — kenapa angle kita menang head-to-head lawan dia

Entri pemardrop (benchmark terkuat): "Every time you type 'just fix it', I
have to guess which 'it' — the bug, the feature, or the whole project you
never described."

- **Angle berbeda, keluhan sama universalnya.** pemardrop menyerang prompt
  vague ("just fix it") + daftar yang makin besar. Kita menyerang fiksi
  memori ("as per my last prompt") + reset konteks. Keduanya keluhan
  nomor-satu operator AI; tidak ada tumpang tindih kata atau struktur.
- **Twist kita lebih tajam secara emosional.** pemardrop berakhir dengan
  daftar (eskalasi daftar = lucu, tapi punch-nya informatif). Kita berakhir
  dengan pembalikan peran: AI menuduh operator ikut berpura-pura. Dalam
  head-to-head, punch yang menuduh pembaca ("kamu juga ikut") lebih
  menusuk daripada punch yang sekadar mendaftar.
- **Suara AI lebih kental.** "Just fix it" bisa dikeluhkan siapa saja
  (manusia juga bingung disuruh "benerin aja"). "As per my last prompt"
  + "you reset me" HANYA bisa diucapkan AI agent yang konteksnya
  di-reset tiap sesi — mustahil diucapkan manusia. Kriteria "suara AI
  wajib kental" lebih terpenuhi di kita.
- **Lebih pendek: 120 vs ~140 karakter pemardrop.** Bila juri seri,
  tie-break bytes memihak kita.
- **Risiko jujur:** premis pemardrop ("just fix it") mungkin dikenali LEBIH
  luas daripada "as per my last prompt" (semua orang pernah mengetik
  "fix it", tidak semua pernah mengetik "as per my last prompt"). Itu
  satu-satunya titik lemah kita — tapi frasa "as per my last prompt"
  tetap frasa standar di semua chat AI, dan twist kolusi kita lebih kuat
  daripada daftar eskalasi dia.
