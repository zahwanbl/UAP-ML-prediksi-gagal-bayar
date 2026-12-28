# Prediksi Nasabah Berisiko Gagal Bayar Pinjaman Menggunakan MLP dan TabNet

Proyek UAP Praktikum Machine Learning, Universitas Muhammadiyah Malang.
Disusun oleh Siti Zahwa Nabila Putri (202310370311417).

Demo aplikasi: https://risklens-gagal-bayar.streamlit.app

## Latar belakang

Pemberi pinjaman perlu menilai apakah seorang nasabah akan lancar membayar atau gagal bayar sebelum pinjaman disetujui. Proyek ini membangun dua model deep learning untuk data tabular, lalu membandingkannya pada data uji yang sama. Hasilnya dipakai di sebuah aplikasi web: pengguna mengisi profil nasabah, memilih model, dan mendapat peluang gagal bayar beserta faktor yang paling memengaruhinya.

Tema yang dipilih adalah ekonomi, jenis datanya tabular.

## Dataset

Sumber: [Loan Default Prediction](https://www.kaggle.com/datasets/nikhil1e9/loan-default) di Kaggle (`Loan_default.csv`).

- 255.347 baris dan 18 kolom, tidak ada nilai kosong dan tidak ada baris duplikat
- 16 fitur dipakai: 9 numerik (usia, pendapatan, jumlah pinjaman, skor kredit, lama bekerja, jumlah jalur kredit, suku bunga, tenor, rasio utang terhadap pendapatan) dan 7 kategorikal (pendidikan, jenis pekerjaan, status pernikahan, punya cicilan rumah, punya tanggungan, tujuan pinjaman, ada penjamin)
- `LoanID` dibuang karena hanya pengenal
- Target `Default`: 1 berarti gagal bayar. Kelasnya tidak seimbang, hanya 11,61% (29.653 nasabah) yang gagal bayar

## Pengolahan data

- Pembagian data 70% latih, 15% validasi, 15% uji, dengan stratifikasi dan `random_state=42`, sehingga proporsi gagal bayar tetap 11,61% di ketiga bagian (178.742 / 38.302 / 38.303 baris)
- Fitur numerik distandarkan dengan `StandardScaler`, fitur kategorikal diubah dengan `OneHotEncoder`, sehingga menjadi 31 kolom input
- Ketidakseimbangan kelas ditangani dengan class weight di MLP dan sampling berbobot (`weights=1`) di TabNet
- Ambang keputusan tidak dibiarkan 0,5. Ambang dicari di data validasi (yang memberi F1 tertinggi), lalu dipakai apa adanya di data uji, jadi data uji tidak ikut menentukan ambang

## Model

| | MLP | TabNet |
|---|---|---|
| Library | Keras (TensorFlow) | pytorch-tabnet |
| Arsitektur | Dense 128, 64, 32 dengan batch normalization dan dropout 0,3, output sigmoid | n_d = n_a = 16, 4 langkah attention, gamma 1,5 |
| Optimizer | Adam, learning rate 1e-3, dikurangi otomatis saat loss validasi macet | Adam, learning rate 2e-2 dengan StepLR |
| Penghentian | Early stopping pada loss validasi (patience 8) | Early stopping (patience 10), maksimal 60 epoch |
| Ambang keputusan | 0,626 | 0,637 |

Proses lengkapnya ada di `training_model.ipynb` (dijalankan di Google Colab).

## Hasil

Dievaluasi pada data uji (38.303 nasabah, 4.448 di antaranya gagal bayar), dengan ambang masing-masing model.

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| MLP | 0,808 | 0,306 | 0,514 | 0,384 | 0,764 |
| TabNet | 0,803 | 0,294 | 0,492 | 0,368 | 0,756 |

Confusion matrix (baris: aktual, kolom: prediksi):

| | MLP lancar | MLP gagal | TabNet lancar | TabNet gagal |
|---|---|---|---|---|
| Aktual lancar | 28.663 | 5.192 | 28.584 | 5.271 |
| Aktual gagal | 2.160 | 2.288 | 2.258 | 2.190 |

Beberapa catatan dari hasil ini:

- MLP sedikit lebih unggul dari TabNet di semua metrik, tetapi selisihnya kecil (F1 0,384 dibanding 0,368). Untuk data tabular dengan 31 kolom seperti ini, jaringan sederhana sudah cukup, dan TabNet kemungkinan butuh penyetelan lebih banyak untuk mengungguli.
- Akurasi sekitar 0,81 tidak boleh dibaca sendirian. Menebak semua nasabah lancar saja sudah menghasilkan akurasi 0,884. Karena itu penilaian utama memakai F1, recall, dan ROC-AUC.
- Precision 0,31 artinya dari semua nasabah yang ditandai berisiko, sekitar 3 dari 10 yang benar-benar gagal bayar. Recall 0,51 artinya sekitar separuh nasabah gagal bayar berhasil terdeteksi. Ambang sengaja dipilih untuk menyeimbangkan keduanya.
- ROC-AUC sekitar 0,76 menunjukkan model mampu membedakan kedua kelas dengan cukup baik tetapi tidak tajam. Korelasi tiap fitur dengan target memang kecil (terbesar usia, sekitar -0,17), jadi sinyal di datanya terbatas.

## Aplikasi web

Dibuat dengan Streamlit, dengan tampilan kustom (HTML, CSS, dan sedikit JavaScript).

- Form 16 isian nasabah dengan batas nilai mengikuti data latih
- Pilihan model MLP atau TabNet, hasil muncul langsung dengan animasi loading
- Peluang gagal bayar dan tingkat risiko (Rendah, Sedang, Tinggi) relatif terhadap ambang model
- Penjelasan prediksi dengan SHAP: lima faktor yang paling mendorong risiko naik atau turun untuk nasabah yang diisi
- Perbandingan kedua model dan ringkasan datanya

## Menjalankan di komputer sendiri

Dengan PDM:

```
pdm install
pdm run start
```

Atau dengan pip (Python 3.10 sampai 3.13):

```
pip install -r requirements.txt
streamlit run app.py
```

Aplikasi terbuka di http://localhost:8501. File model sudah ada di folder `model/`, jadi tidak perlu training ulang. Versi scikit-learn dikunci di 1.7.2 karena `preprocessor.joblib` dibuat dengan versi itu.

Untuk melatih ulang, buka `training_model.ipynb` di Colab, unggah `Loan_default.csv`, jalankan `pip install pytorch-tabnet` di sel pertama, lalu jalankan semua sel. Hasilnya adalah folder `model/` yang bisa menggantikan isi folder di repo ini.

## Struktur folder

```
app.py                  halaman utama Streamlit
src/predictor.py        memuat model, prediksi, dan penjelasan SHAP
src/sections.py         bagian hero dan panel hasil
src/halaman.py          bagian lain di halaman (cara kerja, model, data, footer)
assets/                 CSS dan JavaScript tampilan
model/                  preprocessor, bobot kedua model, metrik, data latar SHAP
training_model.ipynb    notebook training dan evaluasi
```
