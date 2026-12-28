from html import escape

from src.sections import DATASET, GITHUB, angka, bersih, terbaik

ASTERISK = ('<svg class="ast" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1v18M2.2 5.5l15.6 9M2.2 14.5l15.6-9" '
            'stroke="currentColor" stroke-width="2.4" stroke-linecap="round" fill="none"/></svg>')
PANAH = '<svg class="arr" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 3.5L13.5 8 9 12.5" stroke="currentColor" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def aksen(teks):
    k = escape(teks).split(" ")
    if len(k) < 3:
        return " ".join(k)
    return " ".join(k[:-2]) + " <em>" + " ".join(k[-2:]) + "</em>"


def judul(teks, tunda=0.0):
    """Judul yang muncul per baris. Tiap elemen di dalam teks dipisah dengan |."""
    baris = "".join(
        f'<span class="ln"><span style="--d:{tunda + i * 0.12:.2f}s">{b}</span></span>'
        for i, b in enumerate(teks.split("|"))
    )
    return f'<div class="phn-h rv" role="heading" aria-level="2">{baris}</div>'


def label(teks):
    return f'<div class="phn-label rv">{ASTERISK}<span data-scramble="{escape(teks)}">{escape(teks)}</span></div>'


def nav_tetap():
    return bersih(f"""
    <div class="phn-nav" id="atas">
      <a class="phn-logo" href="#atas" target="_self">{ASTERISK}risklens</a>
      <div class="phn-links">
        <a href="#cara-kerja" target="_self">Cara Kerja</a>
        <a href="#prediksi" target="_self">Prediksi</a>
        <a href="#model" target="_self">Model</a>
        <a href="#data" target="_self">Data</a>
      </div>
      <a class="phn-btn mini" href="#prediksi" target="_self">Coba Prediksi</a>
    </div>
    """)


def statistik(metrik):
    nama = terbaik(metrik)
    f1 = metrik[nama]["f1"] if nama else None
    f1_html = (f'<b data-count="{f1:.3f}" data-dec="3">0</b>' if f1 is not None else "<b>-</b>")
    ket = f"F1-score tertinggi ({nama})" if nama else "F1-score tertinggi"
    return bersih(f"""
    <section class="phn phn-stats" data-theme="light"><div class="phn-wrap">
      <div class="stats">
        <div class="stat rv" style="--d:0s"><b data-count="255347" data-dec="0">0</b><span>baris data nasabah dari Kaggle</span></div>
        <div class="stat rv" style="--d:.1s"><b data-count="16" data-dec="0">0</b><span>fitur profil dan pinjaman</span></div>
        <div class="stat rv" style="--d:.2s"><b data-count="2" data-dec="0">0</b><span>model deep learning dibandingkan</span></div>
        <div class="stat rv" style="--d:.3s">{f1_html}<span>{escape(ket)}</span></div>
      </div>
    </div></section>
    """)


LANGKAH = [
    ("Isi data", "Masukkan profil nasabah dan detail pinjamannya.",
     ["16 isian: usia, pendapatan, jumlah pinjaman, skor kredit, dan lainnya",
      "Setiap isian punya batas nilai yang mengikuti data latih"]),
    ("Pilih model", "Pakai MLP atau TabNet, dilatih dari data yang sama.",
     ["Keduanya diuji pada data uji yang sama",
      "Hasilnya bisa dibandingkan langsung di bagian Model"]),
    ("Lihat hasil", "Hasilnya berupa persentase peluang gagal bayar.",
     ["Tingkat risiko ditentukan dari ambang keputusan tiap model",
      "Rendah, sedang, atau tinggi"]),
    ("Pahami alasan", "Grafik SHAP menunjukkan faktor penyebabnya.",
     ["Faktor yang menaikkan risiko ditandai merah",
      "Faktor yang menurunkan risiko ditandai hijau"]),
]


def cara_kerja():
    baris = ""
    for i, (kata, ringkas, poin) in enumerate(LANGKAH):
        li = "".join(f"<li>{ASTERISK}<span>{escape(p)}</span></li>" for p in poin)
        baris += (f'<div class="wl-row{" on" if i == 0 else ""}"><div class="wl-word"><i>0{i + 1}</i><b>{escape(kata)}</b></div>'
                  f'<div class="wl-body"><div><p>{escape(ringkas)}</p><ul>{li}</ul></div></div></div>')
    return bersih(f"""
    <section class="phn phn-dark phn-steps" id="cara-kerja" data-theme="dark"><div class="phn-wrap">
      {label("CARA KERJA")}
      {judul("Empat langkah,|hasil yang <em>jelas.</em>")}
      <div class="wl rv">{baris}</div>
    </div></section>
    """)


def judul_prediksi():
    return bersih(f"""
    <section class="phn phn-white phn-pred-head" id="prediksi" data-theme="light"><div class="phn-wrap">
      {label("PREDIKSI")}
      {judul("Coba prediksi|<em>nasabah.</em>")}
      <p class="phn-lead rv">Isi data di bawah, pilih model, lalu lihat peluang gagal bayarnya.</p>
    </div></section>
    """)


def perbandingan(metrik):
    unggul = terbaik(metrik)
    info = {
        "MLP": ("#KERAS  #FEEDFORWARD", "Jaringan saraf feedforward untuk data tabel."),
        "TabNet": ("#PYTORCH  #ATTENTION", "Deep learning dengan attention yang memilih fitur di tiap langkah."),
    }
    daftar = [("accuracy", "Accuracy"), ("precision", "Precision"), ("recall", "Recall"), ("roc_auc", "ROC-AUC")]
    kartu = ""
    for i, (key, (tag, ket)) in enumerate(info.items()):
        m = metrik.get(key, {}) if isinstance(metrik.get(key), dict) else {}
        f1 = m.get("f1")
        besar = f'<b data-count="{f1:.3f}" data-dec="3">0</b>' if f1 is not None else "<b>-</b>"
        batang = ""
        for k, lab in daftar:
            v = m.get(k)
            lebar = 0 if v is None else max(0, min(1, v)) * 100
            batang += (f'<div class="mrow"><span>{lab}</span><div class="mbar"><i style="--w:{lebar:.1f}%"></i></div>'
                       f'<em>{angka(v)}</em></div>')
        pita = '<span class="best">Terbaik</span>' if key == unggul else ""
        kartu += f"""<article class="case rv" style="--d:{i * 0.12:.2f}s">
          <div class="case-top"><span class="case-name">{key}</span><span class="tags">{tag}</span></div>
          <div class="case-vis"><div class="case-f1">{besar}<small>F1-score</small></div>{pita}</div>
          <p class="case-desc">{ket}</p>
          <div class="mets">{batang}</div>
          <a class="phn-btn dark" href="#prediksi" target="_self">Coba model ini{PANAH}</a>
        </article>"""
    return bersih(f"""
    <section class="phn phn-white phn-models" id="model" data-theme="light"><div class="phn-wrap">
      {label("MODEL")}
      <div class="head-row">{judul("Dua model,|satu <em>data uji.</em>")}
        <a class="phn-link rv" href="#prediksi" target="_self">Coba prediksi{PANAH}</a></div>
      <div class="cases">{kartu}</div>
      <p class="phn-note rv">Data gagal bayar tidak seimbang, jadi F1 dan recall lebih diutamakan daripada accuracy.</p>
    </div></section>
    """)


FITUR_ANGKA = ["Usia", "Pendapatan", "Jumlah pinjaman", "Skor kredit", "Lama bekerja", "Jalur kredit",
               "Suku bunga", "Tenor", "Rasio utang"]
FITUR_KATEGORI = ["Pendidikan", "Jenis pekerjaan", "Status pernikahan", "Cicilan rumah", "Tanggungan",
                  "Tujuan pinjaman", "Penjamin"]


def tentang_data():
    def poin(lst):
        return "<ul>" + "".join(f"<li>{ASTERISK}<span>{escape(p)}</span></li>" for p in lst) + "</ul>"

    tab = [
        ("sumber", "Sumber", "Data pinjaman historis dari Kaggle",
         "Loan Default Prediction Dataset berisi data pinjaman dengan hasil yang sudah diketahui, dipakai untuk melatih dan menguji model.",
         poin(["Setiap baris adalah satu nasabah", "Target: gagal bayar atau lancar", "Satu kolom ID dibuang sebelum training"]),
         f'<a class="phn-btn tint" href="{DATASET}" target="_blank">Buka dataset{PANAH}</a>'),
        ("ukuran", "Ukuran", "255.347 baris, 18 kolom",
         "Jumlahnya jauh di atas syarat minimum 50.000 baris dan 12 kolom.",
         poin(["16 fitur nasabah", "1 kolom ID", "1 kolom target (Default)"]), ""),
        ("bagi", "Pembagian", "70% latih, 15% validasi, 15% uji",
         "Pembagian memakai stratifikasi, jadi proporsi gagal bayar sama di setiap bagian.",
         poin(["Ambang keputusan dicari di data validasi", "Data uji hanya dipakai untuk evaluasi akhir"]), ""),
        ("fitur", "Fitur", "9 fitur angka dan 7 fitur kategori",
         "Fitur angka distandarkan, fitur kategori diubah dengan one-hot encoding.",
         poin(["Angka: " + ", ".join(FITUR_ANGKA), "Kategori: " + ", ".join(FITUR_KATEGORI)]), ""),
    ]
    pil = "".join(f'<button class="tb-pill{" on" if i == 0 else ""}" data-k="{k}" type="button">{escape(n)}</button>'
                  for i, (k, n, *_r) in enumerate(tab))
    panel = ""
    for i, (k, n, jd, par, li, tombol) in enumerate(tab):
        panel += (f'<div class="tb-pane{" on" if i == 0 else ""}" data-k="{k}"><div><div class="tb-h">{aksen(jd)}</div><p>{escape(par)}</p></div>'
                  f'<div>{li}{tombol}</div></div>')
    return bersih(f"""
    <section class="phn phn-white phn-data" id="data" data-theme="light"><div class="phn-wrap">
      {label("DATA")}
      {judul("Tentang data|yang <em>dipakai.</em>")}
      <div class="tabs rv"><div class="tb-pills">{pil}</div><div class="tb-panes">{panel}</div></div>
    </div></section>
    """)


def footer():
    sel = "".join(f'<div class="cell">{n}</div>' for n in ["Keras", "PyTorch TabNet", "SHAP", "Streamlit"])
    return bersih(f"""
    <div class="phn phn-dark phn-foot" data-theme="dark" role="contentinfo"><div class="phn-wrap">
      {label("SIAP MENCOBA")}
      {judul("Coba prediksi|<em>sekarang.</em>")}
      <div class="foot-act rv"><a class="phn-btn light" href="#prediksi" target="_self">Coba prediksi{PANAH}</a>
        <a class="phn-btn ghost" href="{GITHUB}" target="_blank">Lihat kode di GitHub{PANAH}</a></div>
      <div class="foot-grid rv">
        <div class="foot-nav"><a href="#cara-kerja" target="_self">Cara Kerja</a><a href="#prediksi" target="_self">Prediksi</a>
          <a href="#model" target="_self">Model</a><a href="#data" target="_self">Data</a></div>
        <div class="cells">{sel}</div>
      </div>
      <div class="foot-bot"><span>RiskLens &copy; 2026</span><span>UAP Praktikum Machine Learning</span><span>Siti Zahwa Nabila Putri</span></div>
    </div></div>
    """)
