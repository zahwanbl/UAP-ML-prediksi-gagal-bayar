import json
import os
from dataclasses import dataclass
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

MODEL_DIR = Path(os.environ.get("MODEL_DIR", Path(__file__).resolve().parent.parent / "model"))

FEATURES = [
    "Age", "Income", "LoanAmount", "CreditScore", "MonthsEmployed",
    "NumCreditLines", "InterestRate", "LoanTerm", "DTIRatio", "Education",
    "EmploymentType", "MaritalStatus", "HasMortgage", "HasDependents",
    "LoanPurpose", "HasCoSigner",
]

LABELS = {
    "Age": "Usia",
    "Income": "Pendapatan",
    "LoanAmount": "Jumlah pinjaman",
    "CreditScore": "Skor kredit",
    "MonthsEmployed": "Lama bekerja",
    "NumCreditLines": "Jalur kredit",
    "InterestRate": "Suku bunga",
    "LoanTerm": "Tenor",
    "DTIRatio": "Rasio utang",
    "Education": "Pendidikan",
    "EmploymentType": "Jenis pekerjaan",
    "MaritalStatus": "Status pernikahan",
    "HasMortgage": "Cicilan rumah",
    "HasDependents": "Tanggungan",
    "LoanPurpose": "Tujuan pinjaman",
    "HasCoSigner": "Penjamin",
}

FILES = {"MLP": "mlp.keras", "TabNet": "tabnet.zip"}


@dataclass
class Hasil:
    model: str
    prob: float
    threshold: float
    kontribusi: list  # [(nama fitur, nilai shap)], sudah diurutkan


def baca_metrik():
    p = MODEL_DIR / "metrics.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {}


def model_tersedia():
    ada_prep = (MODEL_DIR / "preprocessor.joblib").exists()
    return {nama: ada_prep and (MODEL_DIR / f).exists() for nama, f in FILES.items()}


def muat_preprocessor():
    return joblib.load(MODEL_DIR / "preprocessor.joblib")


def _mlp_numpy(path):
    """Baca bobot MLP langsung dari berkas .keras, supaya tidak tergantung versi Keras."""
    import io
    import zipfile

    import h5py

    with zipfile.ZipFile(path) as z:
        h5 = h5py.File(io.BytesIO(z.read("model.weights.h5")), "r")
    g = h5["layers"]

    def ambil(nama_layer):
        return [g[nama_layer]["vars"][str(i)][()] for i in range(len(g[nama_layer]["vars"]))]

    d1, d2, d3, d4 = (ambil(n) for n in ("dense", "dense_1", "dense_2", "dense_3"))
    b1, b2 = ambil("batch_normalization"), ambil("batch_normalization_1")

    def bn(x, v):
        gamma, beta, mean, var = v
        return (x - mean) / np.sqrt(var + 1e-3) * gamma + beta

    def fn(x):
        x = np.asarray(x, dtype=np.float32)
        x = bn(np.maximum(x @ d1[0] + d1[1], 0), b1)
        x = bn(np.maximum(x @ d2[0] + d2[1], 0), b2)
        x = np.maximum(x @ d3[0] + d3[1], 0)
        z = x @ d4[0] + d4[1]
        return (1 / (1 + np.exp(-z))).ravel()

    return fn


def muat_model(nama):
    path = MODEL_DIR / FILES[nama]
    if nama == "MLP":
        return _mlp_numpy(path)
    from pytorch_tabnet.tab_model import TabNetClassifier
    clf = TabNetClassifier()
    clf.load_model(str(path))
    return lambda x: clf.predict_proba(x.astype(np.float32))[:, 1]


def _ke_fitur_asal(nama_kolom):
    """Gabungkan kolom hasil one-hot kembali ke nama fitur aslinya."""
    nama = nama_kolom.split("__", 1)[-1]
    for f in FEATURES:
        if nama == f or nama.startswith(f + "_"):
            return f
    return nama


def prediksi(nama, baris, prep, fn, latar):
    import shap

    df = pd.DataFrame([baris], columns=FEATURES)
    x = prep.transform(df)
    x = x.toarray() if hasattr(x, "toarray") else np.asarray(x)
    x = x.astype(np.float32)
    prob = float(fn(x)[0])

    ringkas = shap.kmeans(latar, 10)
    pen = shap.KernelExplainer(fn, ringkas)
    nilai = np.asarray(pen.shap_values(x, nsamples=150, silent=True)).reshape(-1)

    kolom = prep.get_feature_names_out()
    per_fitur = {}
    for k, v in zip(kolom, nilai):
        f = _ke_fitur_asal(k)
        per_fitur[f] = per_fitur.get(f, 0.0) + float(v)
    urut = sorted(per_fitur.items(), key=lambda t: abs(t[1]), reverse=True)

    metrik = baca_metrik()
    t = float(metrik.get("threshold", {}).get(nama, 0.5))
    return Hasil(nama, prob, t, urut)


def muat_latar():
    p = MODEL_DIR / "background.npy"
    return np.load(p).astype(np.float32)
