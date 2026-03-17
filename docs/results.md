# 📈 Results & Evaluation

---

## 🎯 Confusion Matrix

!!! info
    Confusion Matrix digunakan untuk mengevaluasi performa model dalam klasifikasi data diabetes.

![Confusion Matrix](images/confusion_matrix.png)

---

### 📊 Hasil Klasifikasi

<div class="grid cards" markdown>

- ✅ **True Positive (48)**  
  Model berhasil mendeteksi pasien diabetes dengan benar

- ✅ **True Negative (88)**  
  Model berhasil mendeteksi pasien non-diabetes

- ⚠️ **False Positive (11)**  
  Pasien sehat diprediksi sebagai diabetes

- ⚠️ **False Negative (7)**  
  Pasien diabetes tidak terdeteksi

</div>

---

### 🔍 Analisis Model

!!! tip
    Model menunjukkan performa yang cukup baik berdasarkan distribusi hasil klasifikasi.

<div class="grid cards" markdown>

- ✔️ Prediksi benar (TP & TN) mendominasi  
- ✔️ Kesalahan relatif kecil  
- ✔️ Model cukup seimbang dalam klasifikasi  

</div>

---

!!! warning
    False Negative harus diminimalkan karena:
    
    - Pasien diabetes tidak terdeteksi  
    - Dapat berdampak serius terhadap kesehatan  

---

## 📊 ROC Curve

!!! info
    ROC Curve digunakan untuk mengukur kemampuan model dalam membedakan antara kelas diabetes dan non-diabetes.

![ROC](images/roc.png)

---

### 🔍 Analisis Kurva

<div class="grid cards" markdown>

- 📈 Kurva mendekati pojok kiri atas  
- 🎯 Sensitivitas tinggi  
- 🔻 False Positive Rate rendah  

</div>

---

### 📊 Interpretasi

!!! tip
    Semakin dekat kurva ke kiri atas, maka performa model semakin baik.

---

## 🔥 Feature Importance

!!! info
    Feature Importance menunjukkan seberapa besar kontribusi masing-masing fitur terhadap prediksi model.

![Feature Importance](images/feature_importance.png)

---

### 🧠 Fitur Paling Berpengaruh

<div class="grid cards" markdown>

- 🥇 **Insulin**  
  Faktor paling dominan dalam prediksi

- 🥈 **Glucose**  
  Indikator utama diabetes

- 🥉 **BMI & SkinThickness**  
  Faktor pendukung risiko

</div>

---

### 🔍 Insight

!!! note
    Faktor biologis memiliki pengaruh besar terhadap hasil prediksi, terutama:

- Kadar gula darah (Glucose)  
- Kadar insulin  
- Indeks massa tubuh (BMI)  

---

## 📊 Ringkasan Performa Model

!!! success
    Berdasarkan seluruh evaluasi:

<div class="grid cards" markdown>

- ✔️ Model mampu mengklasifikasikan dengan baik  
- ✔️ Pola data berhasil dipelajari  
- ✔️ Performa cukup stabil  

</div>

---

## 📌 Kesimpulan

!!! important
    Model Random Forest berhasil memberikan hasil yang efektif dalam prediksi risiko diabetes.

<div class="grid cards" markdown>

- 🎯 Klasifikasi risiko diabetes berjalan baik  
- 🔍 Fitur penting berhasil diidentifikasi  
- 📊 Memberikan insight dari data kesehatan  

</div>

---

## 🚀 Future Work

!!! note
    Pengembangan selanjutnya dapat dilakukan untuk meningkatkan performa sistem.

<div class="grid cards" markdown>

- 📈 Menggunakan dataset lebih besar  
- 🧠 Mengimplementasikan Deep Learning  
- ☁️ Deploy ke cloud  
- 📊 Menambahkan Explainable AI (SHAP / LIME)  

</div>

---

## 🧾 Catatan

!!! warning
    Model ini hanya digunakan untuk:

- Penelitian  
- Edukasi  

Tidak digunakan untuk diagnosis medis tanpa pengawasan tenaga ahli.