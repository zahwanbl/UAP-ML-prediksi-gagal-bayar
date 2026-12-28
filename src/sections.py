from html import escape

GITHUB = "https://github.com/zahwanbl/UAP-ML-Prediksi-Gagal-Bayar"
DATASET = "https://www.kaggle.com/datasets/nikhil1e9/loan-default"

CHECK = ('<svg viewBox="0 0 20 20" fill="currentColor"><path d="M10 1.5l2.2 1.4 2.6-.2 1.2 2.3 2.3 1.2-.2 2.6L19.5 10l-1.4 '
         '2.2.2 2.6-2.3 1.2-1.2 2.3-2.6-.2L10 18.5l-2.2-1.4-2.6.2-1.2-2.3-2.3-1.2.2-2.6L.5 10l1.4-2.2-.2-2.6 '
         '2.3-1.2 1.2-2.3 2.6.2L10 1.5zm-1.2 11.6l5-5-1.2-1.2-3.8 3.8-1.8-1.8-1.2 1.2 3 3z"/></svg>')


def bersih(s):
    return "\n".join(l.strip() for l in s.splitlines() if l.strip())


def angka(v, n=3):
    return "-" if v is None else f"{v:.{n}f}"


def terbaik(metrik):
    ada = {k: v for k, v in metrik.items() if isinstance(v, dict) and v.get("f1") is not None}
    return max(ada, key=lambda k: ada[k]["f1"]) if len(ada) == 2 else None


def hero(metrik):
    nama = terbaik(metrik)
    chip_b, chip_s = ("MLP & TabNet", "dua model dibandingkan")
    if nama:
        chip_b, chip_s = (nama, f"F1 tertinggi {metrik[nama]['f1']:.3f}")
    return bersih(f"""
    <div class="hero-band"><div class="wrap">
      <div class="nav">
        <div class="brand">RiskLens</div>
        <div class="nav-actions">
          <a class="btn btn-light btn-sm" href="#model" target="_self">Perbandingan Model</a>
          <a class="btn btn-dark btn-sm" href="#prediksi" target="_self">Coba Prediksi</a>
        </div>
      </div>
      <div class="hero">
        <div>
          <div class="eyebrow">Prediksi risiko kredit</div>
          <h1>Isi data nasabah.<br>Lihat <em>risikonya.</em><br>Pahami <em>alasannya.</em></h1>
          <p class="lead">RiskLens memperkirakan peluang nasabah gagal bayar dari 16 data pinjaman. Dilatih dari
          255 ribu data nasabah dan dibandingkan lewat dua model deep learning.</p>
          <div class="hero-actions">
            <a class="btn btn-dark" href="#prediksi" target="_self">Coba Prediksi</a>
            <a class="btn btn-light" href="#cara-kerja" target="_self">Lihat Cara Kerja</a>
          </div>
        </div>
        <div class="tiles">
          <div class="tile leaf-a"></div>
          <div class="tile b"><div class="t-top"><div class="t-big">255.347</div><div class="t-small">data nasabah<br>18 kolom</div></div></div>
          <div class="tile c"></div>
          <div class="tile b"></div>
          <div class="tile center">
            <svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="38" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="9"/>
            <circle cx="50" cy="50" r="38" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-dasharray="238.8" stroke-dashoffset="170" transform="rotate(-90 50 50)"/>
            <text x="50" y="55" text-anchor="middle" fill="#fff" font-family="Montserrat,sans-serif" font-weight="700" font-size="19">29%</text></svg>
          </div>
          <div class="tile leaf-b c"></div>
          <div class="tile"><div class="chip"><div class="dot">AI</div><div><b>{escape(chip_b)}</b><span>{escape(chip_s)}</span></div></div></div>
          <div class="tile b"></div>
          <div class="tile c"><div class="t-top"><div class="t-big">16 fitur</div><div class="t-small">profil dan<br>detail pinjaman</div></div></div>
        </div>
      </div>
    </div></div>
    """)


def cara_kerja():
    return bersih("""
    <div class="wrap section"><div class="anchor" id="cara-kerja"></div>
      <div class="section-head"><h2>Empat langkah, <em>hasil jelas</em></h2>
      <p>Tidak perlu paham modelnya. Isi datanya, sisanya dihitung otomatis.</p></div>
      <div class="bento">
        <div class="card span5">
          <div class="mock top"><div class="drop"><b>Isi data nasabah di form</b><span>Usia, pendapatan, pinjaman, skor kredit</span></div></div>
          <div><h3>1. Isi Data Nasabah</h3><p>Masukkan profil nasabah dan detail pinjamannya. Setiap isian punya batas nilai yang mengikuti data latih.</p></div>
        </div>
        <div class="card span7">
          <div><h3>2. Pilih Model</h3><p>Pakai MLP atau TabNet. Keduanya dilatih dari data yang sama, jadi hasilnya bisa dibandingkan langsung.</p></div>
          <div class="mock"><div class="seg"><i class="on">MLP</i><i>TabNet</i></div></div>
        </div>
        <div class="card span7">
          <div class="mock top"><div class="res"><div class="ring-sm"><span>23%</span></div><div><b>Peluang gagal bayar</b><small>Risiko rendah, di bawah ambang model</small></div></div></div>
          <div><h3>3. Lihat Hasil</h3><p>Hasilnya berupa persentase peluang gagal bayar beserta tingkat risikonya: rendah, sedang, atau tinggi.</p></div>
        </div>
        <div class="card span5">
          <div><h3>4. Pahami Alasannya</h3><p>Grafik SHAP menunjukkan faktor mana yang menaikkan atau menurunkan risiko untuk nasabah ini.</p></div>
          <div class="mock"><div class="floaters">
            <div class="fl"><div class="av up">+</div><div><b>Suku bunga</b><small>Menaikkan risiko</small></div><em>+0.08</em></div>
            <div class="fl"><div class="av dn">&minus;</div><div><b>Skor kredit</b><small>Menurunkan risiko</small></div><em>&minus;0.11</em></div>
          </div></div>
        </div>
      </div>
    </div>
    """)


def kenapa():
    bolt = '<svg viewBox="0 0 20 20" fill="#fff"><path d="M11 1L3 11h5l-1 8 8-10h-5l1-8z"/></svg>'
    eye = '<svg viewBox="0 0 20 20" fill="#fff"><path d="M10 4C5 4 1.7 8 1 10c.7 2 4 6 9 6s8.3-4 9-6c-.7-2-4-6-9-6zm0 9.5A3.5 3.5 0 1110 6.5a3.5 3.5 0 010 7z"/></svg>'
    return bersih(f"""
    <div class="wrap section">
      <div class="section-head"><h2>Kenapa <em>RiskLens</em></h2>
      <p>Keputusan kredit perlu cepat, tapi juga perlu alasan yang bisa dijelaskan.</p></div>
      <div class="why">
        <div class="soft warm"><div class="pw"><div class="pill"><span class="ic" style="background:#f08a24">{bolt}</span>Cepat dan Ringkas</div></div>
          <h3>Hasil dalam hitungan detik</h3><p>Satu form, satu tombol. Tidak ada file yang perlu diunggah atau pengaturan yang perlu dipahami dulu.</p></div>
        <div class="soft cool"><div class="pw"><div class="pill"><span class="ic" style="background:#2b8fd8">{eye}</span>Bisa Dijelaskan</div></div>
          <h3>Tidak sekadar angka</h3><p>Setiap prediksi disertai faktor penyebabnya, sehingga keputusan bisa dipertanggungjawabkan.</p></div>
      </div>
      <div class="center-btn"><a class="btn btn-dark" href="#prediksi" target="_self">Mulai Prediksi</a></div>
    </div>
    """)


def judul_prediksi():
    return bersih("""
    <div class="wrap section"><div class="anchor" id="prediksi"></div>
      <div class="section-head"><h2>Coba prediksi <em>nasabah</em></h2>
      <p>Isi data di bawah, pilih model, lalu lihat peluang gagal bayarnya.</p></div>
    </div>
    """)


def tingkat(prob, t):
    if prob >= t:
        return "tinggi", "Tinggi", "var(--risk)"
    if prob >= 0.6 * t:
        return "sedang", "Sedang", "#d99a0b"
    return "rendah", "Rendah", "var(--green)"


def panel_kosong():
    return bersih("""
    <div class="panel"><h3>Hasil <em>prediksi</em></h3><p class="sub">Belum ada data yang diproses.</p>
    <div class="empty-ring"><span>&ndash;</span></div>
    <div class="verdict"><p>Isi form di sebelah kiri lalu tekan <b>Prediksi Risiko</b> untuk melihat hasilnya.</p></div></div>
    """)


def panel_memuat(nama):
    return bersih(f"""
    <div class="panel memuat"><h3>Hasil <em>prediksi</em></h3><p class="sub">Model {escape(nama)} sedang menghitung.</p>
    <div class="spin-ring"><div class="spin-in"><span></span><span></span><span></span></div></div>
    <div class="verdict"><div class="sk sk-badge"></div><div class="sk sk-line"></div><div class="sk sk-line short"></div></div>
    <div class="fac"><div class="sk sk-title"></div>
    <div class="sk-row"><div class="sk sk-nm"></div><div class="sk sk-tr"></div></div>
    <div class="sk-row"><div class="sk sk-nm"></div><div class="sk sk-tr" style="width:70%"></div></div>
    <div class="sk-row"><div class="sk sk-nm"></div><div class="sk sk-tr" style="width:45%"></div></div>
    <div class="sk-row"><div class="sk sk-nm"></div><div class="sk sk-tr" style="width:30%"></div></div></div></div>
    """)


def panel_pesan(teks):
    return bersih(f"""
    <div class="panel"><h3>Hasil <em>prediksi</em></h3><p class="sub">Model belum bisa dipakai.</p>
    <div class="note">{escape(teks)}</div></div>
    """)


def panel_hasil(h, labels):
    kunci, teks, warna = tingkat(h.prob, h.threshold)
    persen = h.prob * 100
    putusan = ("Peluang gagal bayarnya melewati ambang model, jadi nasabah ini dikategorikan berisiko."
               if h.prob >= h.threshold else
               "Peluang gagal bayarnya masih di bawah ambang model, jadi nasabah ini cenderung lancar.")
    atas = h.kontribusi[:5]
    maks = max((abs(v) for _, v in atas), default=1) or 1
    baris = ""
    for nama, v in atas:
        arah = "up" if v > 0 else "dn"
        lebar = max(6, abs(v) / maks * 100)
        tanda = "+" if v > 0 else "&minus;"
        baris += (f'<div class="bar-row"><div class="nm">{escape(labels.get(nama, nama))}</div>'
                  f'<div class="tr"><div class="fi {arah}" style="width:{lebar:.0f}%;animation-delay:{0.35 + 0.08 * len(baris.split("bar-row")):.2f}s"></div></div>'
                  f'<div class="vl">{tanda}{abs(v):.3f}</div></div>')
    return bersih(f"""
    <div class="panel"><h3>Hasil <em>prediksi</em></h3><p class="sub">Model {escape(h.model)} &middot; ambang keputusan {h.threshold:.2f}</p>
    <div class="gauge" style="--p:{persen:.1f}%;--c:{warna}">
      <div class="g-in"><b>{persen:.1f}%</b><span>peluang gagal bayar</span></div></div>
    <div class="verdict"><span class="badge {kunci}">Risiko {teks}</span><p>{putusan}</p></div>
    <div class="fac"><h4>Faktor paling <em>berpengaruh</em></h4>{baris}
    <div class="legend"><span><i style="background:var(--risk)"></i>Menaikkan risiko</span><span><i style="background:var(--green)"></i>Menurunkan risiko</span></div></div></div>
    """)


def perbandingan(metrik):
    unggul = terbaik(metrik)
    info = {
        "MLP": ("MLP", "Jaringan saraf feedforward untuk data tabel."),
        "TabNet": ("TabNet", "Deep learning dengan attention yang memilih fitur di tiap langkah."),
    }
    daftar = [("accuracy", "Accuracy"), ("precision", "Precision"), ("recall", "Recall"), ("roc_auc", "ROC-AUC")]
    kartu = ""
    for key, (nama, ket) in info.items():
        m = metrik.get(key, {}) if isinstance(metrik.get(key), dict) else {}
        baris = "".join(f"<li><span>{CHECK}{lab}</span><b>{angka(m.get(k))}</b></li>" for k, lab in daftar)
        kelas = "plan best" if key == unggul else "plan"
        pita = '<div class="ribbon">Terbaik</div>' if key == unggul else ""
        kartu += f"""<div class="{kelas}">{pita}<h3>{nama}</h3><p class="sub">{ket}</p>
        <div class="big">{angka(m.get('f1'))}<small>F1-score</small></div><ul>{baris}</ul>
        <a class="btn btn-dark" href="#prediksi" target="_self">Coba model ini</a></div>"""
    return bersih(f"""
    <div class="wrap section"><div class="anchor" id="model"></div>
      <div class="section-head"><h2>Perbandingan <em>model</em></h2>
      <p>Dua model, data uji yang sama. Lihat mana yang lebih andal.</p></div>
      <div class="plans">{kartu}</div>
      <p class="foot-note">Data gagal bayar tidak seimbang, jadi F1 dan recall lebih diutamakan daripada accuracy.</p>
    </div>
    """)


def tentang_data():
    return bersih(f"""
    <div class="wrap section">
      <div class="section-head"><h2>Tentang <em>data</em></h2>
      <p>Data pinjaman historis dengan hasil yang sudah diketahui, dipakai untuk melatih dan menguji model.</p></div>
      <div class="facts">
        <div class="fact"><div class="k">Sumber</div><div class="v">Kaggle</div><p>Loan Default Prediction Dataset. <a href="{DATASET}" target="_blank">Buka dataset</a></p></div>
        <div class="fact"><div class="k">Ukuran</div><div class="v">255.347 baris</div><p>18 kolom: 16 fitur nasabah, satu kolom ID, dan satu target gagal bayar.</p></div>
        <div class="fact"><div class="k">Pembagian</div><div class="v">70 / 15 / 15</div><p>Data latih, validasi, dan uji, dibagi dengan proporsi kelas yang sama.</p></div>
      </div>
    </div>
    """)


def footer():
    return bersih(f"""
    <div class="footer"><div class="wrap"><b>RiskLens</b> &middot; UAP Praktikum Machine Learning &middot; Siti Zahwa Nabila Putri
    &middot; <a href="{GITHUB}" target="_blank" style="color:inherit">GitHub</a></div></div>
    """)
