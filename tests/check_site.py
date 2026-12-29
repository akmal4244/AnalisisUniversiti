"""Static invariants for the public training site (Skill V10); Python standard library only."""
from collections import Counter
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SKILL_URL = "https://gemini.google.com/customize/skills/d/1R3oHF-3iB8xXr3PUe7Jr9VMD3mmcAL9g?usp=sharing"
CATEGORIES = [
    "Tadbir Urus", "Tiada Mandat", "Kesilapan / Isu Teknikal", "Kecuaian",
    "Pembaziran", "Pemborosan", "Penyelewengan / Ketirisan",
]
DOWNLOADS = ["Markah_Risiko_4x4.pdf", "Arahan_Skill_V10.txt", "Panduan_Analisis_UA_V10.md", "Templat_Analisis_UA_AuditMe.xlsx"]


class Site(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.slides, self.copy_targets, self.urls, self.text = [], [], [], [], []

    def handle_starttag(self, tag, attributes):
        a = dict(attributes)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "section" and a.get("data-slide"):
            self.slides.append(a["data-slide"])
        if a.get("data-copy-target"):
            self.copy_targets.append(a["data-copy-target"])
        for name in ("href", "src"):
            if a.get(name):
                self.urls.append(a[name])

    def handle_data(self, text):
        self.text.append(text)


html = (ROOT / "index.html").read_text(encoding="utf-8")
p = Site()
p.feed(html)
assert p.slides == [str(n) for n in range(1, 12)], p.slides
assert not [k for k, v in Counter(p.ids).items() if v > 1], "Duplicate HTML IDs"
assert set(p.copy_targets) <= set(p.ids), "Missing clipboard target"
assert {"gem-link", "prompt-mula"} <= set(p.copy_targets)

text = unescape(" ".join(p.text))
for name in CATEGORIES:
    assert name in text, f"Category missing: {name}"
kategori_dl = re.search(r'<dl class="category-definitions">(.*?)</dl>', html, re.S).group(1)
assert re.findall(r'<dt><span class="kno">\d</span>(.*?)</dt>', kategori_dl) == CATEGORIES, "Wrong category order"
assert not re.search(r"K[1-7]", re.sub(r"<style.*?</style>|<script.*?</script>", "", html, flags=re.S)), "Kod K1-K7 mengelirukan; guna nama kategori"
for legacy in ("1gVfBexcoz7m6RuwtzZM26kSmME-b7gld", "1trtwrsFdttS8hysOqr8NTfcGOal5ypMb", "/gems/edit/", "gemini.google.com/u/", "?e="):
    assert legacy not in html, f"Legacy or owner-only URL: {legacy}"
assert p.urls.count(SKILL_URL) >= 4, "Slides 1, 3, 4 and 11 must open the shared V10 skill"
assert re.search(r'<pre\b[^>]*id="gem-link"[^>]*>' + re.escape(SKILL_URL) + r'</pre>', html), "Copied skill URL differs"
assert re.search(r'<pre\b[^>]*id="prompt-mula"[^>]*>MULA</pre>', html)
assert "Analisis Universiti Awam" in text and "Buka Skill V10" in text and "Custom Gemini V10" not in text
assert "V8" not in re.sub(r"Gem V7|Skill V8", "", text), "Stale V8 wording"
assert not re.search(r'<details\b[^>]*id="gem-downloads"[^>]*\bopen\b', html), "Optional downloads must start collapsed"
assert not re.search(r"Rendah\s*[:=(]?\s*1\s*[-–]\s*3\b", text), "Wrong Low band"
assert not re.search(r"Sederhana\s*[:=(]?\s*4\s*[-–]\s*8\b", text), "Wrong Moderate band"

# Matriks 4x4: setiap petak = Kemungkinan x Impak dan warnanya ikut julat tahap.
cells = re.findall(r'<span class="r(\d)" style="--d:\d+">(\d+)</span>', html)
assert len(cells) == 16
for j, (kelas, nilai) in enumerate(cells):
    k, i = 4 - j // 4, j % 4 + 1
    assert int(nilai) == k * i, (j, nilai)
    assert int(kelas) == (1 if k * i <= 4 else 2 if k * i <= 8 else 3 if k * i <= 12 else 4), (j, kelas)

for url in p.urls:
    if url.startswith(("http:", "https:", "mailto:", "tel:", "data:")):
        continue
    if url.startswith("#"):
        assert url[1:] in p.ids or url[1:].isdigit(), f"Unknown anchor: {url}"
        continue
    path = url.split("#")[0].split("?")[0]
    assert not path.startswith("/"), f"Project Pages needs relative path: {url}"
    assert (ROOT / path).is_file(), f"Missing local resource: {url}"

# Pemain demo: setiap bingkai ada gambar dan sasaran 4 nombor dalam julat 0–100.
for b in re.findall(r'<div class="bingkai"((?:[^>"]|"[^"]*")*)>', html):
    s = re.search(r'data-sasar="([^"]*)"', b).group(1)
    v = [float(x) for x in s.split(",")]
    assert len(v) == 4 and all(0 <= x <= 100 for x in v) and v[0] + v[2] <= 100.5 and v[1] + v[3] <= 100.5, s
    assert re.search(r'data-cap="[^"]+"', b), "Demo frame needs caption"

for name in DOWNLOADS:
    path = ROOT / "downloads" / name
    assert path.is_file() and path.stat().st_size > 100
    assert f"downloads/{name}" in p.urls, f"Download not linked: {name}"
    if path.suffix == ".pdf":
        assert path.read_bytes().startswith(b"%PDF-"), "Invalid risk PDF"

arahan = (ROOT / "downloads/Arahan_Skill_V10.txt").read_text(encoding="utf-8")
panduan = (ROOT / "downloads/Panduan_Analisis_UA_V10.md").read_text(encoding="utf-8")
for category in CATEGORIES:
    assert category in arahan, f"Arahan: missing {category}"
    assert category in panduan, f"Panduan: missing {category}"
assert arahan.count("LANGKAH ") >= 4 and "daripada 4" in arahan and "daripada 5" not in arahan, "Four guided steps"
for must in ("Rujukan", "PU[n]-[KOD]-[NN]", "TERUSKAN", "MULA", "Semakan Automatik", "SEPARA — belum lengkap",
             "Kemungkinan x Impak", "Jadual D0", "Penukar PDF UAD", "FORMAT WAJIB", "AUDITME", "Syor Audit (ringkas)", "PEMPROSESAN BERPERINGKAT"):
    assert must in arahan, f"Arahan V10 missing: {must}"
assert "1–4 Rendah | 5–8 Sederhana | 9–12 Tinggi | 13–16 Kritikal" in arahan
sections = {int(n): body for n, body in re.findall(r'<section\b[^>]*data-slide="(\d+)"[^>]*>(.*?)</section>', html, re.S)}
sections = {n: re.sub(r'<[^>]+>', '', body) for n, body in sections.items()}  # banding teks tanpa tag (tajuk ada <em>)
assert "Kenapa Skill, bukan Gem?" in sections[2]
assert "Aliran analisis langkah demi langkah" in sections[3]
assert not re.search(r"Skill V[1-9]\b|Custom Gemini V", re.sub(r"<style.*?</style>", "", html, flags=re.S)), "Nama atau versi lama"
assert "STATUS-UA" not in html and 'href="#12"' not in html, "Slaid Pemantauan telah dibuang"
assert 'href="penukar.html"' in html and (ROOT / "penukar.html").is_file()
assert "Masukkan hasil ke dalam AuditMe" in sections[10] and "TKUAD" in sections[10]
assert not re.search(r"\bSLAID\b|\bJSON\b", text), "Slaid dan JSON digugurkan dalam V10"
assert "Tanggungjawab juruaudit" in sections[9]
assert "sedia dimasukkan ke sistem AuditMe" in sections[1]
readme = (ROOT / "README.md").read_text(encoding="utf-8")
assert SKILL_URL in readme

workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
assert "path: _site" in workflow and "include-hidden-files: true" not in workflow
for name in DOWNLOADS + ["penukar.html", "video.html", "assets/demo", "assets/video"]:
    assert name in workflow, f"Omitted from deployment: {name}"

video = (ROOT / "video.html").read_text(encoding="utf-8")
assert p.urls.count("video.html") >= 2 and {f"video.html#{n}" for n in range(1, 5)} <= set(p.urls), "Video tutorial links"
for fail in set(re.findall(r'assets/[a-z]+/[a-z0-9-]+\.(?:mp4|webp)', video)):
    assert (ROOT / fail).is_file(), f"Missing video resource: {fail}"
assert len(set(re.findall(r'assets/video/[a-z0-9-]+\.mp4', video))) == 4 and SKILL_URL in video
assert "Jumlah isu: [N] isu" in arahan, "V10.2 count line"
used = set(re.findall(r'assets/demo/([a-z0-9-]+\.webp)', html))
assert used == {f.name for f in (ROOT / "assets/demo").glob("*.webp")}, "Unused demo screenshots"

print(f"PASS: {len(p.slides)} slides; {len(p.ids)} unique IDs; {len(p.copy_targets)} clipboard controls")
print("PASS: V10 skill link, MULA prompt, K1–K7 order, risk bands and 4x4 matrix")
print("PASS: demo frames, downloads, penukar PDF and allowlisted Pages artifact")
