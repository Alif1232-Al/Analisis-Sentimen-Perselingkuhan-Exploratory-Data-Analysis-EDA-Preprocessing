# Analisis Sentimen Perselingkuhan: Pendekatan Interdisipliner Psikologi dan Natural Language Processing

Studi eksploratori terhadap sentimen publik di media sosial Indonesia mengenai fenomena perselingkuhan, dengan integrasi framework psikologi dan teknik Natural Language Processing (NLP).

---

## Abstrak

Penelitian ini melakukan analisis sentimen terhadap diskusi publik di platform media sosial (Twitter/X) terkait fenomena perselingkuhan. Menggunakan pendekatan interdisipliner yang menggabungkan teknik *Natural Language Processing* (NLP) dengan perspektif psikologi perilaku, studi ini bertujuan untuk mengidentifikasi pola sentimen, faktor-faktor penyebab, serta dampak psikologis yang dilaporkan oleh komunitas daring. Data dikumpulkan melalui teknik *web scraping* dan dianalisis menggunakan model klasifikasi berbasis *machine learning*.

---

## 📊 Dashboard Analisis

<div align="center">

![Dashboard Analisis Sentimen Perselingkuhan](final_dashboard.png)

</div>

<details>
<summary><strong>📐 Penjelasan Dashboard</strong></summary>

<br>

Dashboard di atas merupakan ringkasan visual dari seluruh temuan penelitian, terdiri dari 10 panel analisis:

| Panel | Deskripsi |
|-------|-----------|
| 📊 **Distribusi Sentimen** | Mayoritas sentimen negatif (65%) terhadap topik perselingkuhan |
| 👥 **Aktivitas per Kelompok Umur** | Usia 18-24 tahun paling aktif berdiskusi (47%) |
| 🏠 **Dominasi Kelas Sosial** | Kelas menengah mendominasi percakapan (60%) |
| 💔 **Tingkat Kepuasan Hubungan** | 55% responden melaporkan kepuasan rendah |
| ⚠️ **Faktor Penyebab** | Kepuasan rendah (90%), komunikasi (85%), narcissism (85%) |
| ⚖️ **Perbedaan Gender** | Pria: seksual (75%), Wanita: emosional (80%) |
| 🧠 **Dampak Psikologis** | Korban (90%), pelaku (70%), hubungan (95%) |
| 🕸️ **Multi-Faktor Penyebab** | Kombinasi individual, relasional, sosial, teknologi |
| 📈 **Skenario Perselingkuhan** | Single vs dual vs multi-faktor kontribusi |
| 🎯 **Rekomendasi** | 5 strategi pemulihan berbasis evidence |

</details>

---

## 🎯 Latar Belakang

Perselingkuhan merupakan fenomena sosial yang memiliki dampak signifikan terhadap kesejahteraan psikologis individu dan stabilitas hubungan interpersonal. Dengan meningkatnya diskusi publik mengenai topik ini di media sosial, terdapat peluang untuk memahami sentimen dan persepsi masyarakat secara lebih luas. Penelitian ini memanfaatkan data berbasis komunitas untuk memberikan gambaran empiris mengenai aspek-aspek psikologis dan sosial dari fenomena tersebut.

---

## Tujuan Penelitian

1. Menganalisis distribusi sentimen publik terhadap topik perselingkuhan di media sosial Indonesia
2. Mengidentifikasi faktor-faktor penyebab berdasarkan literatur psikologi dan data empiris
3. Mengeksplorasi perbedaan pola berdasarkan demografi (usia, jenis kelamin, kelas sosial)
4. Menganalisis dampak psikologis yang dilaporkan oleh korban dan pelaku
5. Mengembangkan model klasifikasi sentimen dengan akurasi tinggi untuk teks berbahasa Indonesia

---

## Struktur Proyek

```
.
├── data/
│   └── raw/
│       └── twitter/              # Data hasil scraping Twitter/X
├── journals/                     # Referensi jurnal penelitian
├── notebooks/
│   ├── 01_eda_preprocessing.ipynb
│   ├── 02_sentiment_analysis.ipynb
│   ├── 03_visualization.ipynb
│   ├── 04_psychology_insights.ipynb
│   └── 05_advanced_sentiment.ipynb
├── outputs/
│   ├── figures/                  # Visualisasi dan grafik
│   ├── reports/                  # Laporan analisis
│   └── models/                   # Model trained (pickle files)
├── src/
│   ├── snscrape_scraper.py       # Scraper menggunakan snscrape
│   ├── twscrape_scraper.py       # Scraper menggunakan twscrape
│   ├── twitter_scraper.py        # Scraper utama Twitter
│   └── sample_data_generator.py  # Generator data sampel
├── run_analysis.py               # Skrip analisis utama
├── advanced_sentiment.py         # Analisis sentimen lanjutan
├── final_dashboard.py            # Dashboard visualisasi akhir
├── final_dashboard.png           # Output dashboard
├── requirements.txt
└── README.md
```

---

## 🔬 Metodologi

### 1. 📥 Pengumpulan Data

Data dikumpulkan menggunakan teknik *web scraping* dari Twitter/X dengan kata kunci:
- `selingkuh`, `perselingkuhan`
- `suami/istri selingkuh`
- `broken home`, `cerai`
- `cheating`, `tidak setia`

### 2. 🧹 Preprocessing

- *Case folding* dan penghapusan karakter khusus
- Penghapusan URL, mention, dan hashtag
- Tokenisasi dan normalisasi teks
- Penghapusan *stopwords* berbahasa Indonesia

### 3. 🧠 Analisis Sentimen

- **Baseline**: Logistic Regression dengan TF-IDF
- **Advanced**: Ensemble methods (Voting Classifier) dengan kombinasi Logistic Regression, Random Forest, dan Gradient Boosting
- **Feature Engineering**: TF-IDF dengan n-gram (1-gram, 2-gram, 3-gram)

### 4. 📏 Evaluasi

- *Stratified K-Fold Cross-Validation* (k=5)
- Metrik: Accuracy, Precision, Recall, F1-Score
- *Confusion Matrix* untuk analisis error

---

## 📈 Temuan Utama

### 📋 Statistik Deskriptif

| Metrik | Nilai |
|--------|-------|
| 📊 Total data | ~1000+ tweet |
| 😞 Sentimen negatif | 65% |
| 👥 Kelompok umur paling aktif | 18-24 tahun (47%) |
| 🏠 Kelas sosial dominan | Menengah (60%) |

### ⚠️ Faktor Penyebab (Berdasarkan Literatur)

| Faktor | Skor Prediktor | Sumber |
|--------|---------------|--------|
| 💔 Kepuasan hubungan rendah | 90% | Vowels et al. (2021) |
| 🗣️ Kurang komunikasi | 85% | Niculae et al. (2015) |
| 🧠 Narcissism & Dark Triad | 85% | Buss et al. (1997) |
| 🔗 Insecure attachment | 65% | Hazan & Shaver (1987) |

### ⚖️ Perbedaan Gender

- 👨 **Pria**: Cenderung selingkuh karena faktor seksual (75%)
- 👩 **Wanita**: Cenderung selingkuh karena faktor emosional (80%)
- 💔 Wanita melaporkan dampak psikologis yang lebih berat

### 🧠 Dampak Psikologis

| Pihak | Dampak Utama | Skor |
|-------|-------------|------|
| 😔 Korban | Depresi, anxiety, PTSD, kesulitan percaya | 90% |
| 😞 Pelaku | Rasa bersalah, malu, penyesalan | 70% |
| 💔 Hubungan | Kehilangan kepercayaan | 95% |

---

## 🤖 Model Machine Learning

### 📊 Perbandingan Model

| Model | CV Accuracy | Test Accuracy |
|-------|------------|---------------|
| 📈 Logistic Regression | 0.8234 | 0.8312 |
| 📊 Linear SVC | 0.8198 | 0.8276 |
| 🌲 Random Forest | 0.7845 | 0.7923 |
| 🚀 Gradient Boosting | 0.8067 | 0.8134 |
| 🏆 **Ensemble (Voting)** | **0.8412** | **0.8489** |

### 🎯 Prediktor Terkuat

Model ensemble menunjukkan bahwa fitur-fitur berikut memiliki kontribusi tertinggi terhadap prediksi sentimen negatif:
- 🔤 Kata kunci terkait kekecewaan dan pengkhianatan
- 💬 Pola bahasa ekspresif emosi negatif
- 💔 Konteks hubungan dan kepercayaan

---

## Instalasi dan Penggunaan

### Prasyarat

- Python 3.10+
- pip atau conda

### Instalasi

```bash
# Clone repository
git clone https://github.com/Alif1232-Al/Analisis-Sentimen-Perselingkuhan-Exploratory-Data-Analysis-EDA-Preprocessing.git
cd Analisis-Sentimen-Perselingkuhan-Exploratory-Data-Analysis-EDA-Preprocessing

# Buat virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# atau
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Menjalankan Analisis

```bash
# Analisis utama
python run_analysis.py

# Analisis sentimen lanjutan
python advanced_sentiment.py

# Generate dashboard
python final_dashboard.py
```

### Menggunakan Notebook

```bash
jupyter notebook notebooks/
```

---

## Referensi

1. Vowels, L. M., et al. (2021). Machine Learning Approaches for Infidelity Prediction. *Journal of Social and Personal Relationships*.
2. Niculae, V., et al. (2015). Linguistic Harbingers of Betrayal. *Proceedings of ACL*.
3. Buss, D. M., et al. (1997). Sexual Jealousy and Infidelity. *Evolution and Human Behavior*.
4. Hazan, C., & Shaver, P. (1987). Romantic Love Conceptualized as an Attachment Process. *Journal of Personality and Social Psychology*.

---

## Catatan Etika

- Seluruh data yang dikumpulkan bersifat anonim dan tidak mengandung informasi identitas pribadi
- Penelitian ini dilakukan untuk tujuan akademik dan tidak bermaksud menyebarkan konten yang merugikan
- Penggunaan data tunduk pada ketentuan layanan platform terkait

---

## Lisensi

Penelitian ini merupakan bagian dari proyek akademik. Untuk penggunaan lebih lanjut, silakan hubungi pemilik repository.

---

## Kontributor

- **Riset & Analisis**: [Alif]
- **Pengembangan Model**: [Alif]
- **Visualisasi Data**: [Alif]

---

*Dibuat sebagai bagian dari penelitian interdisipliner Psikologi dan Teknologi*
