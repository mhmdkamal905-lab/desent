# DESENT — Instagram Sentiment Analysis Platform

DESENT (Digital Engagement Sentiment) adalah platform analisis sentimen berbasis Python yang dirancang untuk menganalisis komentar Instagram menggunakan pendekatan Natural Language Processing (NLP) dan Machine Learning.

Platform ini membantu pengguna memahami opini audiens melalui klasifikasi sentimen positif, negatif, dan netral, serta menyajikan hasil analisis dalam bentuk dashboard interaktif, visualisasi data, dan laporan yang dapat diunduh.

---

## 1. Project Overview

Komentar pada media sosial merupakan salah satu sumber informasi yang dapat digunakan untuk memahami respons, opini, dan pengalaman pengguna terhadap suatu produk, layanan, maupun konten.

Namun, menganalisis komentar dalam jumlah besar secara manual membutuhkan waktu dan tenaga.

DESENT dikembangkan untuk membantu proses tersebut melalui otomatisasi analisis teks.

Sistem ini memiliki kemampuan untuk:

- Mengimpor dataset komentar Instagram.
- Membersihkan dan memproses teks komentar.
- Melakukan klasifikasi sentimen.
- Melatih dan membandingkan beberapa algoritma Machine Learning.
- Menampilkan distribusi sentimen melalui dashboard.
- Menganalisis performa sentimen setiap postingan.
- Mengidentifikasi kata atau topik yang sering muncul.
- Mengekspor hasil analisis ke CSV dan Excel.

## 2. Project Objectives

Tujuan pengembangan DESENT adalah:

1. Mengembangkan platform analisis sentimen berbasis Python.
2. Menerapkan Natural Language Processing untuk pemrosesan teks berbahasa Indonesia.
3. Mengimplementasikan algoritma Machine Learning untuk klasifikasi sentimen.
4. Menyediakan dashboard interaktif untuk memahami opini audiens.
5. Membantu proses pengambilan keputusan berbasis data media sosial.
6. Mengembangkan portofolio penerapan Python, NLP, Machine Learning, dan Data Analytics.

## 3. Key Features

### A. Dashboard Overview

Menampilkan ringkasan hasil analisis secara visual.

Informasi yang tersedia:

- Total Comments.
- Positive Comments.
- Negative Comments.
- Neutral Comments.
- Distribusi sentimen.
- Persentase setiap kategori sentimen.
- Riwayat komentar terbaru.

### B. Import Comments

Mendukung pengimporan dataset dalam format:

- CSV
- XLSX
- XLS

Format dataset dasar:

| comment | sentiment |
|---|---|
| Produknya sangat bagus! | Positive |
| Pelayanannya mengecewakan | Negative |
| Informasi produknya cukup jelas | Neutral |

Kolom `comment` digunakan sebagai teks yang dianalisis, sedangkan `sentiment` merupakan label untuk kebutuhan pelatihan model.

### C. Text Preprocessing

Sistem melakukan pemrosesan teks sebelum digunakan oleh model Machine Learning.

Tahapan preprocessing meliputi:

1. Case folding.
2. Penghapusan URL.
3. Penghapusan username dan mention.
4. Penanganan hashtag.
5. Normalisasi karakter dan simbol.
6. Penanganan emoji.
7. Tokenisasi melalui pemisahan teks.
8. Stopword removal.
9. Stemming menggunakan Sastrawi.

### D. Machine Learning Training

DESENT menyediakan tiga algoritma klasifikasi untuk dibandingkan:

| Algoritma | Kegunaan |
|---|---|
| Multinomial Naive Bayes | Klasifikasi teks berdasarkan distribusi fitur kata |
| Logistic Regression | Klasifikasi dengan pendekatan probabilistik |
| Linear Support Vector Machine | Klasifikasi berdasarkan pemisahan kelas |

Model menggunakan pendekatan TF-IDF untuk mengubah teks menjadi representasi numerik.

Model terbaik dipilih berdasarkan nilai Macro F1-Score pada data pengujian.

### E. Sentiment Prediction

Pengguna dapat melakukan prediksi melalui dua metode:

- **Single Prediction:** menganalisis satu komentar.
- **Batch Prediction:** menganalisis banyak komentar melalui file CSV atau Excel.

Hasil prediksi mencakup kategori sentimen, teks hasil preprocessing, dan confidence apabila model mendukung probabilitas prediksi.

### F. Model Evaluation

Menampilkan evaluasi performa model, meliputi:

- Accuracy.
- Precision.
- Recall.
- F1-Score.
- Confusion Matrix.
- Classification Report.
- Perbandingan algoritma.

### G. Post Analysis

Fitur analisis berdasarkan postingan Instagram.

Informasi yang dapat ditampilkan:

- Jumlah komentar setiap postingan.
- Perbandingan sentimen.
- Positive Rate.
- Negative Rate.
- Tren sentimen berdasarkan waktu.
- Kata kunci berdasarkan postingan.
- Eksplorasi komentar.

Dataset dapat menggunakan kolom tambahan seperti `post_id`, `post_caption`, `created_at`, dan `like_count`.

### H. Word Analysis

Menganalisis kata yang sering muncul dalam komentar.

Fitur ini membantu mengidentifikasi kata dominan berdasarkan keseluruhan komentar maupun kategori sentimen tertentu.

### I. Reports

Menyediakan fasilitas ekspor hasil analisis dalam format:

- CSV
- Excel

Laporan dapat digunakan untuk dokumentasi, evaluasi, dan analisis lebih lanjut.

---

## 4. Technology Stack

| Teknologi | Penggunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Framework dashboard web |
| Pandas | Pengolahan dataset |
| NumPy | Komputasi numerik |
| Scikit-learn | Machine Learning |
| NLTK | Natural Language Processing |
| Sastrawi | Stemming bahasa Indonesia |
| Plotly | Visualisasi data interaktif |
| OpenPyXL | Membaca dan membuat file Excel |
| Joblib | Penyimpanan model Machine Learning |
| Pytest | Pengujian kode |

---

## 5. System Architecture

DESENT menggunakan pemisahan modul untuk menjaga kode tetap terstruktur dan mudah dikembangkan.

```text
DESENT/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── sample/
│       └── instagram_comments.csv
│
├── src/
│   ├── preprocessing/
│   │   ├── cleaning.py
│   │   └── normalizer.py
│   │
│   ├── models/
│   │   ├── training.py
│   │   ├── prediction.py
│   │   └── evaluation.py
│   │
│   ├── analytics/
│   │   ├── sentiment.py
│   │   └── keywords.py
│   │
│   └── utils/
│       ├── data_loader.py
│       └── exporter.py
│
├── dashboard/
│   ├── theme.py
│   └── post_analysis.py
│
├── models/
│
├── tests/
│   └── test_sentiment.py
│
├── docs/
│
└── screenshots/
```

### Penjelasan direktori

- `app.py`: halaman utama aplikasi Streamlit.
- `config.py`: konfigurasi direktori dan informasi aplikasi.
- `data/`: penyimpanan dataset.
- `src/preprocessing/`: modul pembersihan dan normalisasi teks.
- `src/models/`: pelatihan, prediksi, dan evaluasi model.
- `src/analytics/`: analisis sentimen dan kata kunci.
- `src/utils/`: fungsi pendukung pengolahan dan ekspor data.
- `dashboard/`: komponen tampilan dashboard.
- `models/`: penyimpanan model terlatih dan hasil evaluasi.
- `tests/`: pengujian fungsi sistem.
- `docs/`: dokumentasi pengembangan.
- `screenshots/`: tangkapan layar aplikasi.

---

## 6. Installation Guide

### Prerequisites

Pastikan perangkat telah memiliki:

- Python 3.11 atau versi kompatibel.
- pip.
- Git.
- Visual Studio Code atau editor kode lainnya.

### Step 1 — Clone Repository

```bash
git clone https://github.com/USERNAME/DESENT.git
```

Masuk ke direktori proyek:

```bash
cd DESENT
```

### Step 2 — Create Virtual Environment

Windows:

```bash
python -m venv venv
```

Aktifkan virtual environment:

```bash
venv\Scripts\activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Run Application

```bash
streamlit run app.py
```

Setelah berhasil dijalankan, aplikasi dapat diakses melalui alamat lokal yang ditampilkan Streamlit pada terminal.

---

## 7. Dataset Preparation

Untuk menjalankan pelatihan model, siapkan dataset dengan minimal kolom:

```csv
comment,sentiment
"Produknya sangat bagus dan berkualitas",Positive
"Pelayanannya sangat buruk",Negative
"Informasinya cukup lengkap",Neutral
```

Kategori sentimen yang digunakan:

- `Positive`
- `Negative`
- `Neutral`

**Catatan:** Dataset contoh dalam repository ditujukan untuk pengujian teknis. Dataset kecil belum cukup untuk membuktikan kemampuan model dalam memahami seluruh variasi bahasa dan opini pengguna Instagram.

Untuk penelitian atau penggunaan yang lebih serius, gunakan dataset berlabel yang lebih besar, beragam, dan telah diperiksa kualitas anotasinya.

---

## 8. Model Evaluation

DESENT membandingkan performa beberapa algoritma menggunakan data pelatihan dan pengujian.

Metrik evaluasi:

| Metric | Deskripsi |
|---|---|
| Accuracy | Proporsi prediksi yang benar |
| Precision | Ketepatan prediksi pada suatu kelas |
| Recall | Kemampuan menemukan data dari suatu kelas |
| Macro F1-Score | Rata-rata F1 antar kelas dengan bobot yang sama |
| Confusion Matrix | Perbandingan label aktual dan hasil prediksi |

Pemilihan model terbaik menggunakan Macro F1-Score agar performa setiap kelas sentimen ikut dipertimbangkan.

Nilai evaluasi tetap dipengaruhi ukuran, keseimbangan, dan kualitas dataset.

---

## 9. Instagram Data Integration

Pada tahap pengembangan berikutnya, DESENT direncanakan mendukung integrasi dengan Instagram melalui **Meta Instagram Graph API**.

Rencana pengembangan meliputi:

- Koneksi akun Instagram Professional yang memenuhi persyaratan.
- Pengambilan data komentar melalui izin dan endpoint resmi Meta.
- Pengolahan komentar secara otomatis.
- Analisis sentimen berdasarkan postingan.
- Pembaruan dashboard berdasarkan data yang berhasil diperoleh.

Integrasi tersebut memerlukan Meta Developer App, autentikasi, izin akses yang sesuai, dan pemenuhan ketentuan platform Meta.

Saat ini, metode utama pengujian data adalah melalui impor CSV dan Excel. DESENT tidak mengklaim dapat mengambil komentar dari sembarang akun Instagram tanpa otorisasi.

---

## 10. Testing

Jalankan pengujian menggunakan Pytest:

```bash
pytest -v
```

Pengujian ditujukan untuk memeriksa fungsi analisis sentimen dan komponen sistem yang telah memiliki test case.

---

## 11. Security and Data Privacy

Beberapa prinsip yang diterapkan dalam pengembangan:

- Tidak menyimpan access token secara langsung di dalam source code.
- Menggunakan environment variables untuk konfigurasi rahasia.
- Tidak mengunggah dataset pribadi atau kredensial ke repository publik.
- Menggunakan `.gitignore` untuk mengecualikan file sensitif dan artefak lokal.
- Menggunakan data yang diperoleh secara sah dan sesuai ketentuan platform.

---

## 12. Development Roadmap

| Tahap | Pengembangan | Status |
|---|---|---|
| Stage I | Project Setup & Architecture | Implemented |
| Stage II | Text Preprocessing | Implemented |
| Stage III | Machine Learning & Prediction | Implemented |
| Stage IV | Sentiment Analytics Dashboard | In Development |
| Stage V | Instagram Graph API Integration | Planned |
| Stage VI | Advanced NLP & Model Optimization | Planned |
| Stage VII | Deployment & Production Readiness | Planned |

Status roadmap menggambarkan tahapan pengembangan proyek dan bukan sertifikasi kesiapan produksi.

---

## 13. Project Applications

DESENT berpotensi digunakan untuk:

- Analisis opini konsumen.
- Evaluasi respons audiens terhadap konten.
- Pemantauan sentimen produk dan layanan.
- Analisis komentar media sosial.
- Riset pemasaran digital.
- Pendukung pengambilan keputusan berbasis data.

Hasil klasifikasi merupakan prediksi model, bukan penilaian pasti terhadap maksud atau emosi seseorang.

---

## 14. Developer

**DESENT — Instagram Sentiment Analysis Platform**

Developed as a Python, Natural Language Processing, Machine Learning, and Data Analytics portfolio project.

**Core Technologies:**

`Python` · `NLP` · `Machine Learning` · `Scikit-learn` · `Streamlit` · `Pandas` · `Plotly`

---

## 15. License

Proyek ini dikembangkan untuk tujuan pembelajaran, penelitian, dan pengembangan portofolio.

Ketentuan penggunaan dan distribusi dapat disesuaikan melalui file `LICENSE` pada repository.

---

**DESENT — By Mr. Kamal.**
