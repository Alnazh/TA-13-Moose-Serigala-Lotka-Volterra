# Simulasi Predator-Prey Moose dan Serigala di Isle Royale

Proyek Tugas Akhir 13 (TA-13) mata kuliah Pemodelan dan Simulasi. Model Lotka-Volterra dipakai untuk mensimulasikan interaksi **moose (mangsa)** dan **serigala (predator)**, lalu hasilnya dibandingkan dengan data asli.

## Fitur Aplikasi

- Slider untuk mengubah parameter α, β, δ, dan γ
- Grafik perbandingan data asli dan simulasi
- Phase portrait beserta titik keseimbangan
- Nilai R² untuk moose dan serigala
- Tabel data

## Dataset

Data diambil dari [National Park Service, Wolf & Moose Populations](https://www.nps.gov/isro/learn/nature/wolf-moose-populations.htm), periode 1980 sampai 2026.

- Data tahun 2021 dan 2025 kosong, sehingga diisi dengan interpolasi linear.
- Simulasi memakai data 1982 sampai 2026. Tahun 1980-1981 tidak dipakai karena penurunan tajam serigala saat itu dipengaruhi penyakit, yang tidak ada dalam model.

## Model

$$\frac{dx}{dt} = \alpha x - \beta xy \qquad \frac{dy}{dt} = \delta xy - \gamma y$$

x adalah jumlah moose (dalam ratusan ekor) dan y adalah jumlah serigala.

## Hasil Tuning

| Parameter | Nilai |
|---|---|
| α | 0,29042 |
| β | 0,01583 |
| δ | 0,01860 |
| γ | 0,19562 |

R² moose 0,649 dan R² serigala 0,332. Model cukup mengikuti pola moose, tetapi masih lemah untuk serigala.

## Struktur File

| File | Isi |
|---|---|
| `app.py` | Aplikasi Streamlit |
| `TA13_Predator_Prey_Moose_Serigala.ipynb` | Notebook analisis dan tuning |
| `isro-WolfMoosePopulationsfrom1980Updatedthru20261.csv` | Dataset |
| `requirements.txt` | Daftar library |

## Cara Menjalankan

```bash
pip install -r requirements.txt
streamlit run app.py
```
