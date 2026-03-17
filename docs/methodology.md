# ⚙️ Methodology

---

## 🔄 Research Pipeline

!!! info
    Proses penelitian dirancang secara sistematis untuk menghasilkan model yang optimal dan dapat diandalkan.

<div class="grid cards" markdown>

- 📥 **Data Collection**  
  Menggunakan dataset Pima Indians Diabetes dari Kaggle.

- 📊 **EDA (Exploration)**  
  Analisis distribusi dan pola data.

- 🧹 **Data Cleaning**  
  Validasi kualitas data sebelum modeling.

- 🎯 **Feature Selection**  
  Menentukan fitur yang digunakan.

- 🔀 **Data Splitting**  
  Membagi data training dan testing.

- 🧠 **Model Training**  
  Menggunakan Random Forest.

- 📈 **Evaluation**  
  Mengukur performa model.

</div>

---

## 📊 Exploratory Data Analysis (EDA)

!!! tip
    Tahap ini bertujuan untuk memahami karakteristik data sebelum digunakan dalam model.

![EDA](images/eda.png)

---

### 🔍 Insight dari Visualisasi

<div class="grid cards" markdown>

- 🧪 **Glucose**  
  Distribusi mendekati normal dan menjadi indikator utama diabetes.

- ⚖️ **BMI**  
  Memiliki korelasi kuat terhadap risiko diabetes.

- 💉 **Insulin**  
  Terdapat banyak outlier yang perlu diperhatikan.

- 👤 **Age**  
  Risiko meningkat seiring bertambahnya usia.

</div>

---

!!! success "Fitur Paling Berpengaruh"
    - Glucose  
    - BMI  
    - Insulin  
    - Age  

---

## 🧹 Data Cleaning

!!! note
    Tidak ditemukan missing value dalam dataset, sehingga data dapat langsung digunakan.

!!! tip
    Dataset sudah dalam kondisi baik dan siap untuk tahap modeling.

---

## 🎯 Feature Selection

!!! info
    Semua fitur digunakan karena memiliki kontribusi terhadap prediksi.

### 📌 Fitur Input

<div class="grid cards" markdown>

- Pregnancies  
- Glucose  
- BloodPressure  
- SkinThickness  
- Insulin  
- BMI  
- DiabetesPedigreeFunction  
- Age  

</div>

---

### 🎯 Target

```text
Outcome (0 = Non-Diabetes, 1 = Diabetes)
```

---

## 🔀 Train-Test Split

!!! note
    Dataset dibagi untuk menghindari overfitting dan memastikan model dapat diuji secara objektif.

<div class="grid cards" markdown>

- 🧠 **Training Data**  
  Digunakan untuk melatih model  
  **(80% dari total dataset)**

- 🧪 **Testing Data**  
  Digunakan untuk evaluasi performa  
  **(20% dari total dataset)**

</div>

---

## 🧠 Model Training

!!! important
    Model utama yang digunakan adalah **Random Forest Classifier**.

---

### 🤖 Konfigurasi Model

```python
RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
```

---

### 💡 Alasan Pemilihan Model

!!! tip
    Random Forest dipilih karena memiliki keunggulan berikut:

<div class="grid cards" markdown>

- 🛡️ **Robust terhadap Noise**  
  Tidak mudah terpengaruh oleh data yang tidak sempurna

- 🔄 **Menangani Non-Linear Data**  
  Mampu menangkap pola kompleks dalam dataset

- 📈 **Akurasi Tinggi**  
  Memberikan performa yang baik pada klasifikasi medis

</div>

---

## 📈 Evaluation (Overview)

!!! note
    Model dievaluasi menggunakan beberapa metode untuk memastikan performa yang optimal.

<div class="grid cards" markdown>

- 📊 **Confusion Matrix**  
  Mengevaluasi hasil klasifikasi benar dan salah

- 📈 **ROC Curve**  
  Mengukur kemampuan model dalam membedakan kelas

- 🎯 **Accuracy Score**  
  Menilai tingkat ketepatan model

</div>

---

## 🧾 Kesimpulan

!!! success
    Tahapan methodology memastikan bahwa:

- ✔️ Data dipahami dengan baik melalui proses EDA  
- ✔️ Tidak terdapat masalah kualitas data  
- ✔️ Model dilatih dengan pendekatan yang tepat  

---

!!! tip
    Model telah melalui seluruh tahapan pipeline dan siap digunakan untuk memprediksi risiko diabetes secara efektif 🚀