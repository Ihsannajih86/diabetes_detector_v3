<div align="center">

# 🩺 HealthCare — Diabetes Decision Support System
### _Clinical Decision Support for Diabetes Mellitus Risk Analysis_

> ⚠️ **Bukan alat diagnosis otomatis** > Sistem ini adalah **Decision Support System (DSS)** untuk membantu **dokter** dalam analisis risiko Diabetes Mellitus.  
> Keputusan medis **tetap berada pada dokter**.

---

### 🚀 Flask API • Machine Learning • Decision Tree • Clinical DSS

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Backend-black?logo=flask)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?logo=scikitlearn)
![Status](https://img.shields.io/badge/Status-Production--Ready-green)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

---

## 🧠 Tentang Proyek

**HealthCare — Diabetes DSS** adalah aplikasi web berbasis **Machine Learning** yang dirancang sebagai **alat bantu analisis klinis** untuk memprediksi **risiko Diabetes Mellitus**.

Sistem ini:
- Ditujukan **khusus untuk dokter**
- Menghasilkan **probabilitas risiko yang terkalibrasi**
- Menggunakan metodologi **sesuai jurnal ilmiah**
- Fokus pada **stabilitas, interpretabilitas, dan anti-bias**

---

## 🎯 Tujuan Sistem

- Membantu dokter dalam **analisis risiko diabetes**
- Memberikan:
  - **Label**: Diabetic / Non-Diabetic  
  - **Probabilitas risiko (calibrated)** - **Interpretasi singkat klinis**
- Bukan sistem diagnosis otomatis

---

## 🧪 Metodologi Machine Learning

### Algoritma Utama
- **Decision Tree Classifier**
- `criterion="entropy"`
- `class_weight="balanced"`

### Validasi & Kalibrasi
- **Stratified 5-Fold Cross Validation**
- **CalibratedClassifierCV**
  - Metode: `sigmoid`
- Probabilitas **bukan confidence palsu**

### Penanganan Imbalance
- Dataset training menggunakan **SMOTE**
- Distribusi kelas dicatat sebelum & sesudah balancing
- Evaluasi fokus pada **recall kelas Diabetic**

---

## 📊 Dataset

Lokasi: `Backend/data/`

| File | Deskripsi |
|---|---|
| `diabetes.csv` | Dataset asli (imbalanced, tidak dimodifikasi) |
| `diabetes_balanced.csv` | Dataset hasil SMOTE (training) |
| `dataset_report.txt` | Laporan distribusi dataset asli |
| `balancing_report.txt` | Laporan hasil balancing |

**Label target:**
- `diabetic = 0` → Non-Diabetic  
- `diabetic = 1` → Diabetic  

⚠️ Tidak ada label terbalik.

---

## 🧬 Fitur Klinis yang Digunakan

| No | Fitur | Deskripsi |
|---|---|---|
| 1 | age | Usia |
| 2 | gender | Jenis kelamin (0/1) |
| 3 | pulse_rate | Denyut nadi |
| 4 | systolic_bp | Tekanan darah sistolik |
| 5 | diastolic_bp | Tekanan darah diastolik |
| 6 | glucose | Kadar glukosa darah |
| 7 | height | Tinggi badan |
| 8 | weight | Berat badan |
| 9 | bmi | Body Mass Index |
|10 | family_diabetes | Riwayat diabetes keluarga |
|11 | hypertensive | Riwayat Hipertensi (Sebelumnya) |
|12 | family_hypertension | Riwayat hipertensi keluarga |
|13 | cardiovascular_disease | Penyakit kardiovaskular |
|14 | stroke | Riwayat stroke |

---

## 🖥️ Arsitektur Sistem



- **Frontend**: HTML5, CSS3, JavaScript (Fetch API)
- **Backend**: Python Flask
- **Model**: Scikit-Learn (Pickle)
- **Data Storage**: CSV (untuk dataset & logs)

---