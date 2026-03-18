# 🧠 Model Details

---

## 📌 Overview

!!! info
    Model yang digunakan dalam penelitian ini adalah **Random Forest Classifier**, yaitu algoritma machine learning berbasis ensemble yang menggabungkan banyak decision tree untuk meningkatkan akurasi dan stabilitas prediksi.

---

## 🎯 Tujuan Penggunaan Model

<div class="grid cards" markdown>

- 🎯 **Klasifikasi Risiko**  
  Mengklasifikasikan apakah seseorang berisiko diabetes atau tidak

- 📊 **Analisis Pola Data**  
  Menemukan hubungan antara fitur kesehatan dan risiko diabetes

- 🧠 **Pendukung Keputusan**  
  Menjadi alat bantu dalam analisis kesehatan berbasis data

</div>

---

## ⚙️ Cara Kerja Random Forest

!!! info
    Random Forest bekerja dengan menggabungkan banyak decision tree dan menggunakan voting untuk menentukan hasil akhir.

<div class="grid cards" markdown>

- 🌳 **Multiple Decision Trees**  
  Model membangun banyak pohon keputusan dari subset data

- 🔄 **Random Sampling**  
  Data dan fitur dipilih secara acak untuk tiap tree

- 🗳️ **Voting System**  
  Setiap tree memberikan prediksi, lalu diambil hasil mayoritas

</div>

---

## 🔍 Ilustrasi Sederhana

!!! tip
    Random Forest dapat dianalogikan sebagai tim ahli yang memberikan keputusan bersama.

- Setiap tree = 1 "ahli"  
- Banyak tree = banyak perspektif  
- Hasil akhir = voting mayoritas  

---

## ⚙️ Konfigurasi Model

!!! note
    Model dilatih menggunakan parameter berikut:

```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
```
---

## 🧪 Proses Training

<div class="grid cards" markdown>

- 📥 Input: Data training

- 🌳 Model membangun banyak decision tree

- 🔄 Setiap tree dilatih dengan subset data

- 🗳️ Output ditentukan berdasarkan voting

</div>

---

## 📊 Karakteristik Model

!!! info
    Random Forest memiliki karakteristik sebagai berikut:

<div class="grid cards" markdown>

- 📈 High Accuracy
Memberikan performa tinggi dalam klasifikasi

- 🛡️ Robust
Tidak mudah terpengaruh oleh noise

- 🔄 Non-Linear Capability
Mampu menangkap hubungan kompleks antar fitur

</div>

---

## ✅ Kelebihan Model
<div class="grid cards" markdown>

- 🛡️ Tidak mudah overfitting

- 📊 Cocok untuk dataset dengan banyak fitur

- 📈 Performa stabil

- 🔄 Dapat menangani data non-linear

</div>

---

## ⚠️ Kekurangan Model
<div class="grid cards" markdown>

- 🧠 Sulit diinterpretasikan

- ⏱️ Membutuhkan waktu lebih lama untuk training

- 📦 Ukuran model relatif besar

</div>

---

## 🎯 Alasan Pemilihan Model

!!! success
    Random Forest dipilih karena memiliki keseimbangan antara akurasi dan stabilitas.

<div class="grid cards" markdown>

- 📈 Akurasi tinggi pada data medis

- 🛡️ Stabil terhadap data yang noisy

- 🔄 Mampu menangani hubungan kompleks

</div>

---

## 🔍 Peran Model dalam Sistem

!!! note
    Model digunakan sebagai inti dari sistem prediksi.

<div class="grid cards" markdown>

- 💻 Digunakan pada CLI

- 🌐 Digunakan pada Web App

- 📊 Digunakan untuk analisis data

---

</div>

---

## 🗒️ Kesimpulan

!!! important
    Random Forest Classifier merupakan model yang efektif untuk prediksi risiko diabetes karena mampu menangani kompleksitas data kesehatan dan memberikan hasil yang akurat serta stabil.

!!! tip
    Model ini dapat dikembangkan lebih lanjut dengan teknik Explainable AI seperti SHAP untuk meningkatkan interpretabilitas 🚀