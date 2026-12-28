import re
import time
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from src import predictor as pr
from src import sections as sc
from src import halaman as hl

st.set_page_config(page_title="RiskLens - Prediksi Gagal Bayar", page_icon=str(Path(__file__).parent / "assets" / "ikon.png"), layout="wide", initial_sidebar_state="collapsed")

aset = Path(__file__).parent / "assets"
css = (aset / "style.css").read_text(encoding="utf-8") + "\n" + (aset / "halaman.css").read_text(encoding="utf-8")
impor = re.findall(r"@import url\([^)]*\);", css)
for i in impor:
    css = css.replace(i, "")
css = "\n".join(impor) + "\n" + css
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def tampil(html):
    st.markdown(html, unsafe_allow_html=True)


@st.cache_resource
def _prep():
    return pr.muat_preprocessor()


@st.cache_resource
def _model(nama):
    return pr.muat_model(nama)


@st.cache_resource
def _latar():
    return pr.muat_latar()


PENDIDIKAN = {"High School": "SMA", "Bachelor's": "Sarjana (S1)", "Master's": "Magister (S2)", "PhD": "Doktor (S3)"}
PEKERJAAN = {"Full-time": "Penuh waktu", "Part-time": "Paruh waktu", "Self-employed": "Wiraswasta", "Unemployed": "Tidak bekerja"}
NIKAH = {"Single": "Belum menikah", "Married": "Menikah", "Divorced": "Cerai"}
YATIDAK = {"Yes": "Ya", "No": "Tidak"}
TUJUAN = {"Home": "Rumah", "Auto": "Kendaraan", "Education": "Pendidikan", "Business": "Usaha", "Other": "Lainnya"}

metrik = pr.baca_metrik()
tersedia = pr.model_tersedia()

tampil(hl.nav_tetap())
tampil(sc.hero(metrik))
tampil(hl.statistik(metrik))
tampil(hl.cara_kerja())
tampil(hl.judul_prediksi())

with st.container(key="pred"):
    kiri, kanan = st.columns([1.35, 1], gap="large")

    with kiri:
        with st.form("form_nasabah", border=False):
            st.markdown('<p class="form-title">Data <em>nasabah</em></p><p class="form-sub">Rentang nilai mengikuti data latih.</p>',
                        unsafe_allow_html=True)
            a, b = st.columns(2)
            umur = a.number_input("Usia", 18, 69, 35)
            pendapatan = b.number_input("Pendapatan tahunan", 15000, 150000, 70000, step=1000)
            pinjaman = a.number_input("Jumlah pinjaman", 5000, 250000, 120000, step=1000)
            skor = b.number_input("Skor kredit", 300, 850, 650)
            lama_kerja = a.number_input("Lama bekerja (bulan)", 0, 119, 48)
            jalur = b.number_input("Jumlah jalur kredit", 1, 4, 2)
            bunga = a.number_input("Suku bunga (%)", 2.0, 25.0, 12.0, step=0.25)
            tenor = b.selectbox("Tenor (bulan)", [12, 24, 36, 48, 60], index=2)
            dti = a.number_input("Rasio utang terhadap pendapatan", 0.10, 0.90, 0.40, step=0.01)
            tujuan = b.selectbox("Tujuan pinjaman", list(TUJUAN), format_func=TUJUAN.get)
            pend = a.selectbox("Pendidikan", list(PENDIDIKAN), index=1, format_func=PENDIDIKAN.get)
            kerja = b.selectbox("Jenis pekerjaan", list(PEKERJAAN), format_func=PEKERJAAN.get)
            nikah = a.selectbox("Status pernikahan", list(NIKAH), index=1, format_func=NIKAH.get)
            kpr = b.selectbox("Punya cicilan rumah", list(YATIDAK), index=1, format_func=YATIDAK.get)
            tanggungan = a.selectbox("Punya tanggungan", list(YATIDAK), index=1, format_func=YATIDAK.get)
            penjamin = b.selectbox("Ada penjamin", list(YATIDAK), index=1, format_func=YATIDAK.get)
            st.markdown('<p class="form-sub" style="margin-top:14px">Model yang dipakai</p>', unsafe_allow_html=True)
            pilih = st.segmented_control("Model", ["MLP", "TabNet"], default="MLP", label_visibility="collapsed")
            kirim = st.form_submit_button("Prediksi Risiko")

    with kanan:
        slot = st.empty()

    if kirim:
        nama = pilih or "MLP"
        if not tersedia.get(nama):
            st.session_state["hasil"] = ("pesan", f"File model {nama} belum ada di folder model/. "
                                                  "Simpan hasil training dulu, lalu muat ulang halaman ini.")
        else:
            baris = {
                "Age": umur, "Income": pendapatan, "LoanAmount": pinjaman, "CreditScore": skor,
                "MonthsEmployed": lama_kerja, "NumCreditLines": jalur, "InterestRate": bunga,
                "LoanTerm": tenor, "DTIRatio": dti, "Education": pend, "EmploymentType": kerja,
                "MaritalStatus": nikah, "HasMortgage": kpr, "HasDependents": tanggungan,
                "LoanPurpose": tujuan, "HasCoSigner": penjamin,
            }
            mulai = time.time()
            slot.markdown(sc.panel_memuat(nama), unsafe_allow_html=True)
            components.html(
                "<script>const d=window.parent.document;const t=d.querySelector('.st-key-pred');"
                "if(t){const r=t.querySelector('.memuat');(r||t).scrollIntoView({behavior:'smooth',block:'center'});}</script>",
                height=0)
            try:
                hasil = pr.prediksi(nama, baris, _prep(), _model(nama), _latar())
                st.session_state["hasil"] = ("ok", hasil)
            except Exception as e:
                st.session_state["hasil"] = ("pesan", f"Prediksi gagal diproses: {e}")
            # model yang sudah termuat menghitung hampir seketika, jadi loading ditahan sebentar agar terlihat
            sisa = 1.4 - (time.time() - mulai)
            if sisa > 0:
                time.sleep(sisa)

    status = st.session_state.get("hasil")
    if status is None:
        slot.markdown(sc.panel_kosong(), unsafe_allow_html=True)
    elif status[0] == "ok":
        slot.markdown(sc.panel_hasil(status[1], pr.LABELS), unsafe_allow_html=True)
    else:
        slot.markdown(sc.panel_pesan(status[1]), unsafe_allow_html=True)

tampil(hl.perbandingan(metrik))
tampil(hl.tentang_data())
tampil(hl.footer())

components.html("<script>" + (aset / "anim.js").read_text(encoding="utf-8") + "</script>", height=0)
