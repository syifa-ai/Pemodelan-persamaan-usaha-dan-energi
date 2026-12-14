#!/usr/bin/env python3
"""Membangun website statis dari file kode di site/code/*.py (disalin persis dari PPT).
Jalankan:  python build.py
Hasil:     site/index.html dan site/<slug>/index.html (satu folder = satu URL)."""
import html, re, pathlib

ROOT = pathlib.Path(__file__).parent
SITE = ROOT / "site"

PAGES = [
    dict(
        slug="model-1-gaya-non-linear", file="slide05.py", slide=5,
        model="MODEL 1: GAYA NON-LINEAR",
        title="Usaha dihitung dengan integrasi numerik",
        desc="Menghitung usaha dari gaya non-linear F(x) = 5x³ + 2x pada kotak bermassa 2 kg yang "
             "didorong dari x = 0 sampai x = 4 m, memakai integrasi numerik quad() dari SciPy. "
             "Usaha tersebut kemudian dipakai untuk mencari kecepatan akhir benda.",
        explain=[
            ("import numpy as np\nfrom scipy.integrate import quad",
             "NumPy dipakai untuk fungsi matematika (akar kuadrat). quad adalah fungsi integrasi numerik dari SciPy."),
            ("m = 2.0",
             "Massa kotak, 2 kg."),
            ("def F(x):\n    return 5*x**3 + 2*x",
             "Gaya non-linear sebagai fungsi posisi: F(x) = 5x³ + 2x (dalam newton)."),
            ("W, _ = quad(F, 0, 4)",
             "Menghitung integral F(x) dx dari 0 sampai 4, yaitu luas di bawah kurva gaya. quad() mengembalikan "
             "dua nilai (hasil integral dan taksiran galat); galatnya diabaikan dengan tanda _."),
            ("v_akhir = np.sqrt(2*W/m)",
             "Kecepatan akhir dari hubungan W = ½mv², sehingga v = √(2W/m)."),
            ("print(f\"Usaha W = {W:.2f} J\")\nprint(f\"Kecepatan akhir = {v_akhir:.2f} m/s\")",
             "Menampilkan usaha dan kecepatan akhir dengan dua angka di belakang koma."),
        ],
        results=[("336 J", "Usaha yang dilakukan gaya", "orange"),
                 ("18,33 m/s", "Kecepatan akhir benda 2 kg", "amber")],
        result_note="Cek cepat dari slide 6: v = √(2W/m) = √(2·336/2) = √336 ≈ 18,33 m/s. "
                    "Secara analitik, integralnya 5x⁴/4 + x² dan bernilai 320 + 16 = 336 J di x = 4.",
        result_src="Slide 6",
        image=None, anim=dict(file="slide05_animasi.py", gif="usaha_integral.gif",
                  alt="Animasi luas di bawah kurva F(x) yang terisi bertahap, usaha W dan kecepatan v bertambah",
                  text="Versi tambahan: luas di bawah kurva F(x) terisi bertahap dari x = 0 sampai 4 m (panel atas), "
                       "sementara usaha W terkumpul (panel bawah). Nilai W dan v di pojok akhirnya sama dengan hasil kode slide 5."),
    ),
    dict(
        slug="model-2-pengereman-mobil", file="slide09.py", slide=9,
        model="MODEL 2: TEOREMA USAHA-ENERGI (PENGEREMAN MOBIL)",
        title="Energi kinetik harus diserap rem",
        desc="Mobil bermassa total 1.200 kg (1.100 kg + 2 penumpang × 50 kg) melaju 108 km/jam dan harus "
             "berhenti tepat di garis lampu merah sejauh 50 m. Kode menghitung usaha rem dari teorema "
             "usaha-energi (W = ΔEK) lalu gaya rem rata-ratanya.",
        explain=[
            ("import numpy as np",
             "Mengimpor NumPy (pada kode ini belum dipakai secara langsung)."),
            ("m = 1100 + 2*50\nv1 = 108/3.6\nv2 = 0.0\nd = 50.0",
             "Data soal: massa total (kg), kecepatan awal 108 km/jam dikonversi ke 30 m/s (dibagi 3,6), "
             "kecepatan akhir 0 karena berhenti penuh, dan jarak ke lampu merah 50 m."),
            ("EK_awal = 0.5*m*v1**2",
             "Energi kinetik awal, ½mv₁²."),
            ("W = 0.5*m*v2**2 - EK_awal",
             "Teorema usaha-energi: W = EK akhir − EK awal. Karena mobil berhenti, W bernilai negatif "
             "(gaya rem melawan arah gerak)."),
            ("F_rem = W/d",
             "Gaya rem rata-rata dari F = W/d."),
            ("print(f\"Usaha rem = {W/1000:.1f} kJ\")\nprint(f\"Gaya rem  = {F_rem/1000:.2f} kN\")",
             "Menampilkan usaha rem dalam kJ (1 desimal) dan gaya rem dalam kN (2 desimal)."),
        ],
        results=[("540 kJ", "Energi kinetik awal yang harus diserap rem", "amber"),
                 ("−10,80 kN", "Gaya rem rata-rata, berlawanan arah gerak", "orange")],
        result_note="Energi kinetik awal: ½ × 1.200 × 30² = 540.000 J. "
                    "Gaya rem rata-rata = −540.000 / 50 = −10.800 N.",
        result_src="Slide 9",
        image=None, anim=dict(file="slide09_animasi.py", gif="pengereman.gif",
                  alt="Animasi mobil mengerem sejauh 50 m: energi kinetik turun, usaha rem makin negatif",
                  text="Versi tambahan: mobil mendekati lampu merah sejauh 50 m (panel atas), sementara energi kinetik turun "
                       "dan usaha rem makin negatif (panel bawah). Perhitungannya sama dengan kode slide 9."),
    ),
    dict(
        slug="model-3-osilator-pegas", file="slide14.py", slide=14,
        model="MODEL 3: OSILATOR PEGAS",
        title="Simulasi pegas dengan NumPy dan Matplotlib",
        desc="Mensimulasikan balok 0,5 kg pada pegas k = 200 N/m yang ditarik 30 cm tanpa gesekan. "
             "Kode menghitung posisi, kecepatan, lalu energi potensial, kinetik, dan mekanik selama satu "
             "periode, kemudian menggambarnya. Energi mekanik harus konstan.",
        explain=[
            ("import numpy as np\nimport matplotlib.pyplot as plt",
             "NumPy untuk perhitungan array, Matplotlib untuk grafik."),
            ("k, m, A = 200.0, 0.5, 0.30",
             "Konstanta pegas (N/m), massa (kg), dan amplitudo (m)."),
            ("w = np.sqrt(k/m)\nt = np.linspace(0, 2*np.pi/w, 400)",
             "Frekuensi sudut ω = √(k/m), lalu 400 titik waktu dari 0 sampai satu periode (2π/ω)."),
            ("x = A*np.cos(w*t)\nv = -A*w*np.sin(w*t)",
             "Posisi x(t) = A cos(ωt) dan kecepatan v(t) = −Aω sin(ωt)."),
            ("Ep = 0.5*k*x**2\nEk = 0.5*m*v**2\nEM = Ep + Ek",
             "Energi potensial pegas, energi kinetik, dan energi mekanik total. EM seharusnya konstan."),
            ("plt.plot(t, Ep, label=\"Ep\")\n...\nplt.legend(); plt.show()",
             "Menggambar Ep, Ek, dan EM (garis putus-putus) terhadap waktu, lengkap dengan label sumbu dan legenda."),
            ("print(f\"EM = {EM.mean():.2f} J\")",
             "Menampilkan rata-rata EM. Jika modelnya benar, nilainya sama dengan EM di setiap titik waktu."),
        ],
        results=[("9 J", "Energi mekanik total, konstan di setiap t", "amber"),
                 ("ω = 20 rad/s", "Frekuensi sudut", "teal"),
                 ("T ≈ 0,31 s", "Periode getaran", "teal")],
        result_note="Ep dan Ek saling bertukar, sedangkan garis EM datar di 9 J. Itulah kekekalan energi mekanik.",
        result_src="Slide 12, 13, dan 14",
        anim=dict(file="slide14_animasi.py", gif="pegas.gif",
                  alt="Animasi balok pada pegas: posisi balok dan grafik Ep, Ek, EM terhadap waktu",
                  text="Versi tambahan: balok bergerak bolak-balik pada pegas (panel atas) sementara grafik Ep, Ek, dan EM "
                       "tergambar bertahap terhadap waktu (panel bawah). Perhitungannya sama dengan kode slide 14."),
        image=("slide13-grafik.png", "Grafik Ep, Ek, dan EM terhadap fase (satu siklus penuh), dari slide 13", "Slide 13"),
    ),
    dict(
        slug="model-4-gesekan-non-konservatif", file="slide17.py", slide=17,
        model="MODEL 4: SISTEM NON-KONSERVATIF (GESEKAN)",
        title="Kode peluruhan energi akibat gesekan",
        desc="Balok 2 kg dengan energi mekanik awal meluncur sejauh 12 m pada lintasan kasar (μk = 0,15). "
             "Kode menghitung energi awal, gaya gesek, kalor yang muncul (usaha melawan gesek), dan energi "
             "mekanik sisa, lalu memplot penurunan energi terhadap jarak.",
        explain=[
            ("import numpy as np\nimport matplotlib.pyplot as plt",
             "NumPy untuk array, Matplotlib untuk grafik."),
            ("m, g, mu_k = 2.0, 9.8, 0.15\nh, v0, d = 5.0, 10.0, 12.0",
             "Massa (kg), gravitasi (m/s²), koefisien gesek kinetik; lalu tinggi (m), kecepatan awal (m/s), "
             "dan panjang lintasan (m)."),
            ("EM_awal = m*g*h + 0.5*m*v0**2",
             "Energi mekanik awal = energi potensial + energi kinetik."),
            ("f_k = mu_k*m*g\nQ = f_k*d",
             "Gaya gesek kinetik f = μk·m·g (gaya normal dianggap sama dengan mg), dan kalor Q = f·d, "
             "yaitu usaha melawan gesek."),
            ("EM_akhir = EM_awal - Q",
             "Energi mekanik akhir = energi awal dikurangi kalor yang hilang."),
            ("s = np.linspace(0, d, 100)\nEM_s = EM_awal - f_k*s",
             "Energi sisa di tiap posisi s sepanjang lintasan. Karena gaya gesek konstan, penurunannya garis lurus."),
            ("plt.plot(s, EM_s); plt.xlabel(\"s (m)\"); plt.ylabel(\"EM (J)\")",
             "Menggambar EM terhadap jarak s dengan label sumbu."),
            ("print(f\"EM akhir = {EM_akhir:.2f} J\")",
             "Menampilkan energi mekanik akhir dengan dua desimal."),
        ],
        results=[("198 J", "Energi mekanik awal", "amber"),
                 ("35,28 J", "Kalor yang hilang ke gesekan", "orange"),
                 ("162,72 J", "Energi mekanik sisa di dasar", "teal")],
        result_note="Asumsi dari slide 16: gaya normal sama dengan mg, dan gesekan bekerja sepanjang 12 m. "
                    "Gaya gesek 2,94 N, sehingga Q = 2,94 × 12 = 35,28 J.",
        result_src="Slide 16 dan 17",
        anim=dict(file="slide17_animasi.py", gif="gesekan.gif",
                  alt="Animasi balok meluncur di lintasan kasar: EM turun dan kalor Q bertambah terhadap jarak",
                  text="Versi tambahan: balok meluncur sejauh 12 m (panel atas) sementara energi mekanik turun dan kalor Q "
                       "bertambah terhadap jarak (panel bawah). Perhitungannya sama dengan kode slide 17."),
        image=("slide16-grafik.png", "Grafik energi mekanik turun garis lurus saat meluncur, dari slide 16", "Slide 16"),
    ),
]

# ---------- Syntax highlighter (Python, ringan) ----------
KW = {"import", "from", "as", "def", "return"}
BUILTIN = {"print"}
TOKEN = re.compile(
    r"(?P<comment>\#[^\n]*)"
    r"|(?P<string>[fF]?\"[^\"\n]*\"|[fF]?'[^'\n]*')"
    r"|(?P<number>\b\d+\.?\d*(?:[eE][-+]?\d+)?\b)"
    r"|(?P<name>[A-Za-z_][A-Za-z_0-9]*)"
    r"|(?P<other>.)", re.S)


def highlight(code: str) -> str:
    out, prev_kw = [], None
    for m in TOKEN.finditer(code):
        kind, text = m.lastgroup, m.group()
        esc = html.escape(text, quote=False)
        if kind == "comment":
            out.append(f'<span class="tk-c">{esc}</span>')
        elif kind == "string":
            out.append(f'<span class="tk-s">{esc}</span>')
        elif kind == "number":
            out.append(f'<span class="tk-n">{esc}</span>')
        elif kind == "name":
            if text in KW:
                out.append(f'<span class="tk-k">{esc}</span>'); prev_kw = text; continue
            if prev_kw == "def":
                out.append(f'<span class="tk-f">{esc}</span>')
            elif text in BUILTIN:
                out.append(f'<span class="tk-b">{esc}</span>')
            else:
                out.append(esc)
        else:
            out.append(esc)
        if kind != "other" or text.strip():
            prev_kw = None
    return "".join(out)


def esc(s): return html.escape(s, quote=True)


HEAD = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}assets/style.css">
</head>
<body>
<header class="top"><div class="wrap bar">
  <a class="brand" href="{base}"><span class="dot"></span>Pemodelan Usaha &amp; Energi</a>
  <nav aria-label="Model">{nav}</nav>
</div></header>
"""

FOOT = """<footer class="wrap foot">Fisika Komputasi Dasar · Pemodelan Persamaan Usaha dan Energi</footer>
<script src="{base}assets/copy.js"></script>
</body></html>
"""


def nav_links(base, current=None):
    items = []
    for i, p in enumerate(PAGES, 1):
        cur = ' aria-current="page"' if p["slug"] == current else ""
        items.append(f'<a href="{base}{p["slug"]}/"{cur}>Model {i}</a>')
    return "".join(items)


def editor(cid, fname, code):
    gutter = "\n".join(str(n) for n in range(1, code.count("\n") + 2))
    return f"""  <div class="editor">
    <div class="editor-bar">
      <span class="lights" aria-hidden="true"><i></i><i></i><i></i></span>
      <span class="fname">{fname}</span>
      <button class="copy" type="button" data-target="{cid}" aria-live="polite">
        <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M9 9h10v10H9zM5 15V5h10"/></svg>
        <span class="lbl">Copy Code</span>
      </button>
    </div>
    <div class="editor-body">
      <pre class="gutter" aria-hidden="true">{gutter}</pre>
      <pre class="code"><code id="{cid}" class="language-python">{highlight(code)}</code></pre>
    </div>
  </div>
"""


def render_page(i, p):
    code = (SITE / "code" / p["file"]).read_text(encoding="utf-8").rstrip("\n")
    nlines = code.count("\n") + 1
    gutter = "\n".join(str(n) for n in range(1, nlines + 1))
    base = "../"
    h = HEAD.format(title=esc(f'{p["title"]} · Slide {p["slide"]}'), desc=esc(p["desc"]),
                    base=base, nav=nav_links(base, p["slug"]))
    anim_html = ""
    if p["anim"]:
        a = p["anim"]
        acode = (SITE / "code" / a["file"]).read_text(encoding="utf-8").rstrip("\n")
        anim_html = (f'<section aria-labelledby="h-anim"><div class="sect-head"><h2 id="h-anim">Versi animasi (matplotlib.animation)</h2>'
                     f'<span class="src">Tambahan, bukan dari slide</span></div><p class="note" style="margin:0 0 14px">{esc(a["text"])}</p>\n'
                     + editor(f"code-{i}-anim", a["file"], acode)
                     + f'<figure class="fig"><img src="{base}assets/{a["gif"]}" alt="{esc(a["alt"])}" loading="lazy">'
                     f'<figcaption>Hasil animasi dari kode di atas (disimpan sebagai {a["gif"]}). '
                     f'Di komputer sendiri, plt.show() juga membuka jendela animasi interaktif. Perlu: pip install pillow.</figcaption></figure></section>\n')
    h += f"""<main class="wrap">
<section class="hero">
  <p class="eyebrow">{esc(p["model"])}</p>
  <h1>{esc(p["title"])}</h1>
  <p class="meta"><span class="badge">Slide {p["slide"]}</span><span class="badge ghost">Python</span></p>
  <p class="lead">{esc(p["desc"])}</p>
</section>

<section aria-labelledby="h-code">
  <div class="sect-head"><h2 id="h-code">Kode Python</h2></div>
  <div class="editor">
    <div class="editor-bar">
      <span class="lights" aria-hidden="true"><i></i><i></i><i></i></span>
      <span class="fname">slide{p["slide"]:02d}.py</span>
      <button class="copy" type="button" data-target="code-{i}" aria-live="polite">
        <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M9 9h10v10H9zM5 15V5h10"/></svg>
        <span class="lbl">Copy Code</span>
      </button>
    </div>
    <div class="editor-body">
      <pre class="gutter" aria-hidden="true">{gutter}</pre>
      <pre class="code"><code id="code-{i}" class="language-python">{highlight(code)}</code></pre>
    </div>
  </div>
</section>

{anim_html}
<section aria-labelledby="h-exp">
  <div class="sect-head"><h2 id="h-exp">Penjelasan fungsi kode</h2></div>
  <ol class="explain">
"""
    for snippet, text in p["explain"]:
        h += f'    <li><pre class="snip"><code>{esc(snippet)}</code></pre><p>{esc(text)}</p></li>\n'
    h += "  </ol>\n</section>\n"

    cards = "".join(
        f'<div class="stat {c}"><div class="v">{esc(v)}</div><div class="l">{esc(l)}</div></div>'
        for v, l, c in p["results"])
    h += f"""
<section aria-labelledby="h-out">
  <div class="sect-head"><h2 id="h-out">Hasil output program</h2><span class="src">Sumber: {esc(p["result_src"])}</span></div>
  <div class="stats">{cards}</div>
  <p class="note">{esc(p["result_note"])}</p>
"""
    if p["image"]:
        fn, alt, src = p["image"]
        h += f'  <figure class="fig"><img src="{base}assets/{fn}" alt="{esc(alt)}" loading="lazy"><figcaption>{esc(alt)}</figcaption></figure>\n'
    h += "</section>\n"

    prev = PAGES[i - 1] if i > 0 else None
    nxt = PAGES[i + 1] if i < len(PAGES) - 1 else None
    h += '<nav class="pager" aria-label="Navigasi halaman">'
    h += (f'<a href="{base}{prev["slug"]}/"><small>← Sebelumnya</small><span>{esc(prev["model"].split(":")[0].title())}</span></a>'
          if prev else '<a href="../"><small>← Beranda</small><span>Semua model</span></a>')
    h += (f'<a class="r" href="{base}{nxt["slug"]}/"><small>Berikutnya →</small><span>{esc(nxt["model"].split(":")[0].title())}</span></a>'
          if nxt else '<a class="r" href="../"><small>Selesai →</small><span>Semua model</span></a>')
    h += "</nav>\n</main>\n" + FOOT.format(base=base)
    return h


def render_index():
    base = ""
    h = HEAD.format(title="Kode Python · Pemodelan Persamaan Usaha dan Energi",
                    desc="Kode Python lengkap dari presentasi Pemodelan Persamaan Usaha dan Energi, satu halaman per model.",
                    base=base, nav=nav_links(base))
    h += """<main class="wrap">
<section class="hero">
  <p class="eyebrow">MATA KULIAH FISIKA KOMPUTASI DASAR</p>
  <h1>Pemodelan Persamaan Usaha dan Energi</h1>
  <p class="lead">Kode Python dari presentasi, satu halaman untuk setiap slide yang memuat kode. Buka halaman model, lihat kodenya, lalu salin dengan satu klik.</p>
</section>
<section><div class="grid">
"""
    for i, p in enumerate(PAGES, 1):
        h += (f'<a class="card" href="{p["slug"]}/"><span class="badge">Slide {p["slide"]}</span>'
              f'<small>{esc(p["model"])}</small><strong>{esc(p["title"])}</strong>'
              f'<span class="go">Buka kode →</span></a>\n')
    h += "</div></section>\n</main>\n" + FOOT.format(base=base)
    return h


if __name__ == "__main__":
    (SITE / "index.html").write_text(render_index(), encoding="utf-8")
    for i, p in enumerate(PAGES):
        d = SITE / p["slug"]; d.mkdir(exist_ok=True)
        (d / "index.html").write_text(render_page(i, p), encoding="utf-8")
    print("OK:", len(PAGES), "halaman +", "index")
