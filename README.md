# Analisis Universiti Awam

Laman latihan Unit Audit Dalam (UAD), KPT untuk menganalisis laporan pengauditan universiti awam dengan **Gemini Skill V10**. 11 slaid statik: aliran kerja beranimasi, demo tangkapan skrin langkah demi langkah, contoh sebenar UPNM dan tanggungjawab juruaudit. Slaid Pemantauan (status 20 UA, cara lapor kemajuan) dibuang buat sementara pada 16 Dis 2026; boleh dipulihkan daripada sejarah git (commit 024f973).

**Laman:** https://akmal4244.github.io/AnalisisUniversiti/#1 (alamat lama akmal4244.github.io/V2CustomGeminiAUD dialihkan ke sini)

## Video tutorial

Empat video pendek (BM, sari kata, data rekaan): https://akmal4244.github.io/AnalisisUniversiti/video.html

1. Pasang Skill V10
2. Muat naik laporan audit
3. Empat langkah analisis
4. Semak dan masukkan ke AuditMe

## Kenapa Skill, bukan Gem

- Google memindahkan Gem kepada Skill; di akaun peribadi Gem kini baca sahaja.
- Skill = satu pakej (arahan + fail panduan). Pemilik kemas kini sekali; semua pengguna yang memasang terus dapat versi terkini.
- Pengguna hanya taip `MULA` dan `TERUSKAN`; tiada prompt panjang.

## Mulakan analisis (V10)

1. Kali pertama: buka [Skill V10 `analisis-universiti-v10`](https://gemini.google.com/customize/skills/d/1R3oHF-3iB8xXr3PUe7Jr9VMD3mmcAL9g?usp=sharing) dengan akaun @mohe.gov.my → **Add skill** → **Add**.
2. Gemini → Skills → `analisis-universiti-v10` → **Use now**. Model **Carbon + High**; jika ralat berulang, lambat atau kuota habis, **Neon + High** atau **Auto**.
3. Tukar PDF laporan satu universiti kepada teks dengan [Penukar PDF](https://akmal4244.github.io/AnalisisUniversiti/penukar.html) (dalam pelayar sahaja), muat naik fail `.txt`, taip `MULA`.
4. Taip `TERUSKAN` selepas setiap jawapan: Langkah 1 tajuk → Langkah 2 satu tajuk setiap jawapan (Jadual D0 liputan para + Jadual D) → Langkah 3 isu berulang → Langkah 4 ringkasan kategori, fokus pengurusan, rumusan dan Semakan Automatik.
5. Jika keluar ralat: tekan ikon **ulang** di bawah jawapan, kemudian **Try again** jika menu keluar. Jika format jadual tidak keluar: taip `ULANG TAJUK [n]`.
6. Juruaudit semak: bilangan tajuk, Jadual D0 (tiada para tertinggal), sekurang-kurangnya 3 rujukan m/s dengan laporan asal, semua ✅. Tulis pembetulan terus kepada skill jika ada isu tertinggal.
7. Taip `AUDITME`, salin jawapan itu dan tampal dalam AuditMe > Analisis Universiti > Masukkan Analisis. Menyalin seluruh sembang (Ctrl+A, Ctrl+C) juga diterima.

Skill V10 dimiliki akaun akmal4244@gmail.com (dikongsi melalui pautan, lihat sahaja); analisis dijalankan dalam akaun MyGovUC. Arahan penuh: [downloads/Arahan_Skill_V10.txt](downloads/Arahan_Skill_V10.txt).

## Versi arahan

- **V10.2 (29 Dis 2026, semasa):** jawapan `AUDITME` menyatakan bilangan isu setiap tajuk dan jumlah isu, supaya AuditMe dapat mengesan isu yang tertinggal semasa disalin. Kaedah kategori dan rubrik risiko dimasukkan terus dalam arahan; skor wajib bagi setiap isu.
- V10 asal: [downloads/Arahan_Skill_V10.0_asal.txt](downloads/Arahan_Skill_V10.0_asal.txt).

## Ujian V10.2 (29 Dis 2026, data rekaan)

- Auto, akaun MOHE dan akaun biasa: lengkap hingga `AUDITME`; AuditMe membaca 7 daripada 7 isu.
- Carbon High dan Neon High, akaun MOHE: gagal pada hari ujian, termasuk soalan biasa tanpa Skill (masalah perkhidmatan).
- Skor boleh berbeza antara sembang; tahap keseluruhan turut berubah. Juruaudit mesti menyemak.

## Ujian sebenar (16 Dis 2026, UPNM, 4 laporan, 211 halaman)

- PDF terus: ralat atau format skill diabaikan. Teks `.txt` dari penukar: format dipatuhi.
- Hasil: 45 isu (PSTRAT 10, KPTCAP 11, TABUNG 11, KEWPAP 13); 8 isu berulang; K1 23, K2 4, K3 1, K4 14, K5 3; Tinggi 6, Sederhana 28, Rendah 11 → SEDERHANA (6/45 = 13.3%). Disemak silang dengan analisis V7 dan laporan asal; satu isu tertinggal (RM4,800, para 3.3.2) dibetulkan oleh juruaudit, mendorong peraturan V9 "kelemahan berbeza sifat = ID berasingan".

## Logik (ringkas)

- Kategori K1–K7 (sifat dahulu K7 → K2 → K5 → K6, kemudian punca K4 / K3 / K1). Skor = Kemungkinan x Impak; Rendah 1–4, Sederhana 5–8, Tinggi 9–12, Kritikal 13–16.
- Keseluruhan: SEPARA → KRITIKAL → TINGGI (≥ 33.3%) → SEDERHANA (10%–33.3% atau isu berulang merentas tahun) → RENDAH.
- Fokus pengurusan: skor tertinggi → K7/K2 → isu berulang → nilai RM terbesar.

## Semakan dan penerbitan

```sh
python tests/check_site.py
python -m http.server 8765 --bind 127.0.0.1 --directory .
```

Workflow `.github/workflows/pages.yml` menjalankan semakan kemudian menerbitkan hanya HTML, penukar, aset demo dan fail muat turun V10. Push ke main mencetuskan GitHub Pages.

Jangan terbitkan laporan audit sebenar, maklumat akses, token atau kata laluan. Hasil skill ialah draf bantuan AI untuk semakan juruaudit.

## Kemas kini status analisis UA (DIGANTUNG sejak 16 Dis 2026)

> Slaid 12–13 dan jalur status di slaid 1 telah dibuang. `tools/jana_status.py` dan `/kemas-kini-status-ua` tidak boleh dijalankan sehingga slaid dipulihkan daripada commit 024f973. Maklumat di bawah untuk rujukan semasa pemulihan.

Data status disimpan dalam `data/status-ua.json` (kedudukan, status setiap UA dan log). Slaid 12 dijana semula daripada data ini:

```sh
python tools/jana_status.py
python tests/check_site.py
```

Jangan sunting kandungan antara penanda `STATUS-UA:MULA` dan `STATUS-UA:TAMAT` dalam `index.html` secara manual. Mekanisme pelaporan oleh pasukan seksyen diterangkan dalam slaid 13; Penyelaras menjalankan `/kemas-kini-status-ua` dalam Claude Code. Fail `data/` dan `tools/` tidak diterbitkan ke GitHub Pages.

### Status langsung daripada AuditMe

Halaman depan (slaid 1) memaparkan jalur ringkas status 20 UA; jubin seksyen membuka slaid 12 dengan tapisan seksyen tersebut. Apabila laman dibuka, skrip memanggil API awam AuditMe `api/status-ua-awam.php` (status sahaja: kod UA, status, tindakan; tiada penemuan, risiko atau pautan dokumen) mengikut turutan dalam `API` di `tools/jana_status.py`:

1. `https://auditme.akmalmarvis.com/api/status-ua-awam.php` (production, selepas modul Analisis UA dideploy);
2. `https://uad.tail2fdc6c.ts.net/auditme/api/status-ua-awam.php` (AuditMe lokal melalui Tailscale Funnel, hanya apabila PC hidup).

Jika kedua-duanya gagal, data statik daripada `data/status-ua.json` kekal dipaparkan. Data langsung ditanda "Langsung dari AuditMe". Pegawai menghantar output Gem V7 melalui AuditMe (menu Analisis Risiko > Analisis UA); sistem menyemak secara automatik dan menaikkan status apabila lulus.

## Kredit

Sistem Dibangunkan Sepenuhnya Oleh Akmal Marvis ©2026. Reka bentuk dan aset dikekalkan daripada laman asal CustomGeminiAUD.
