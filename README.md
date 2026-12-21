# 🎓 Yapay Zekâ Final Sınavı — Kapsamlı Akademik Bilgi Notu ve Görsel Çalışma Rehberi

> **Ders kaynakları, akademik literatür, matematiksel türetmeler, adım adım çözümlü problemler, 14 özel üretim yüksek çözünürlüklü grafik/diyagram ve 22 derin "vize tarzı" yorum sorusuyla eksiksiz final hazırlık deposu.**

---

## 🎯 Sınav Stratejisi ve Konu Ağırlık Haritası

Ders içi sınav bilgilendirmesine göre sınav **ezber değil; mekanizmaları kavrama, kıyaslama ve senaryo çözümleme ("vizedeki gibi yorum soruları")** odaklı olacaktır:

| Öncelik | Sınav Konusu | Beklenen Ağırlık / Not | İlgili Çalışma Modülü |
| :---: | :--- | :--- | :--- |
| 🔥 **#1 KRİTİK** | **Genetik Algoritmalar (GA)** | **30–40 Puan KESİN!** *(Operatörler, tasarım, erken yakınsama, adım adım hesap)* | [📘 Bölüm 4: Genetik Algoritmalar](notlar/04-genetik-algoritmalar.md) |
| 🔥 **#2 KRİTİK** | **Makine Öğrenmesi Algoritmaları** | **KESİN 1 Soru** *(Algoritma çalışma mantığı, özellik seçimi/çıkarımı, overfitting, metrikler)* | [📘 Bölüm 3: Makine Öğrenmesi Algoritmaları](notlar/03-makine-ogrenmesi-algoritmalari.md) |
| ⭐ **#3 YÜKSEK** | **Veri, Veri Bilimi ve Uzaklık Metrikleri** | **Muhtemelen 1 Soru** *(Ön işleme, ölçekleme, 9 uzaklık metriği, boyut laneti)* | [📘 Bölüm 1: Veri ve Veri Bilimi](notlar/01-veri-ve-veri-bilimi.md) |
| ⭐ **#4 ÖNEMLİ** | **Bulanık Mantık (Fuzzy Logic)** | **Ders dokümanında anlattığı kadar** *(Tüm 6 başlık + 26°C fan örneği + Mamdani/Sugeno)* | [📘 Bölüm 6: Bulanık Mantık](notlar/06-bulanik-mantik.md) |
| 📌 **#5 TEMEL** | **Uzman Sistemler** | Mimari, İleri/Geri Zincirleme, MYCIN CF, Bilgi Edinme Darboğazı | [📘 Bölüm 5: Uzman Sistemler](notlar/05-uzman-sistemler.md) |
| 📌 **#6 TEMEL** | **Yapay Zekâya Giriş** | Türler (ANI/AGI/ASI & 4 işlevsel tür), Turing vs Çin Odası, AI Kışları, Etik/XAI | [📘 Bölüm 2: Yapay Zekâya Giriş](notlar/02-yapay-zekaya-giris.md) |
| 🏆 **FİNAL** | **Sınav Stratejisi & Yorum Soruları** | Başlık kontrol listesi + **22 derin yorum sorusu ve tam cevap anahtarı** | [🎯 Bölüm 7: Sınav Stratejisi & Soru Bankası](notlar/07-sinav-stratejisi-ve-yorum-sorulari.md) |

---

## 🗺️ Ders Kaynakları ↔ Modül Eşleştirme Tablosu

Bu bilgi notu, ders kapsamında işlenen **tüm birincil kaynakların başlıkları ve örnekleri birebir korunarak** akademik literatürle derinleştirilmiştir:

| Birincil Kaynak | Kapsadığı Temel İçerik | Entegre Edildiği Modül(ler) |
| :--- | :--- | :--- |
| **`BU İLK YZM3217_lecture13.pdf`** *(41 Slayt)* | Genetik Algoritmalar, kodlama, seçim, çaprazlama, mutasyon ve `f(x)=(a+c+e)-(b+d+f)` 6-genli çözümlü örnek | [Bölüm 4](notlar/04-genetik-algoritmalar.md) |
| **`ML 00 Makine Öğrenmesi Ders Notu.pdf`** *(229 Sayfa)* | Veri, Veri Bilimi, Ön İşleme, YZ, ML, Karar Ağaçları (Tenis), KNN, SVM, Naive Bayes *(aritmetik kontrol notuyla!)*, Rassal Orman *(Monte Carlo oyunu!)*, Derin Öğrenme, GA | [Bölüm 1](notlar/01-veri-ve-veri-bilimi.md), [Bölüm 2](notlar/02-yapay-zekaya-giris.md), [Bölüm 3](notlar/03-makine-ogrenmesi-algoritmalari.md), [Bölüm 4](notlar/04-genetik-algoritmalar.md) |
| **`Makina_Ogrenmesi 2. bunu anlat.pdf`** *(Doç. Dr. Banu Diri — YTÜ)* | Günlük uygulamalar, Sayısallaştırma (60-bit `"2"` örneği), Özellik Seçimi (IG/Piknik, S2N, Wrapper), PCA vs LDA, SVM/Kernel, YSA/Backprop, KNN, LVQ, K-Fold CV, K-Means, SOM, Kod Kitabı, ALVIN | [Bölüm 1](notlar/01-veri-ve-veri-bilimi.md), [Bölüm 2](notlar/02-yapay-zekaya-giris.md), [Bölüm 3](notlar/03-makine-ogrenmesi-algoritmalari.md) |
| **`7-YapayZeka ilk.pdf`** *(68 Slayt)* | YZ tanımı, tarihçe, YZ türleri, ilkeler, alt dallar, dünya/Türkiye uygulamaları, araçlar, avantaj/dezavantaj, gelecek | [Bölüm 2](notlar/02-yapay-zekaya-giris.md), [Bölüm 5](notlar/05-uzman-sistemler.md) |
| **[Maarten Grootendorst — 9 Distance Measures in Data Science](https://www.maartengrootendorst.com/blog/distances/)** | Öklid, Kosinüs, Hamming, Manhattan, Chebyshev, Minkowski, Jaccard, Haversine, Sørensen-Dice + kullanım alanları, dezavantajları ve ileri 4 metrik | [Bölüm 1](notlar/01-veri-ve-veri-bilimi.md) |
| **`Bulanik_Mantik_Ders_Notlari.docx`** *(WPS Ders Notu)* | 6 resmi başlık: Klasik vs Bulanık, **Bulanık ≠ Olasılık**, 3 Üyelik Fonksiyonu, Küme İşlemleri, 4 Aşama FIS, Mamdani/Sugeno/Centroid ve **26°C Akıllı Fan (%74)** örneği | [Bölüm 6](notlar/06-bulanik-mantik.md) |

---

## 📊 Görsel ve Grafik Kataloğu (`assets/images/`)

Tüm grafikler Python (`matplotlib`, `numpy`, `scipy`) kullanılarak gerçek matematiksel simülasyonlarla [`scripts/generate_charts.py`](scripts/generate_charts.py) üzerinden üretilmiştir:

| # | Grafik Dosyası | Anlattığı Konsept |
| :-: | :--- | :--- |
| 01 | [`01_dikw_ve_veri_olcekleri.png`](assets/images/01_dikw_ve_veri_olcekleri.png) | DIKW Bilgi Piramidi, NOIR Ölçekleri ve IQR Aykırı Değer Analizi |
| 02 | [`02_uzaklik_metrikleri_geometrisi.png`](assets/images/02_uzaklik_metrikleri_geometrisi.png) | Minkowski Birim Çemberleri ($p=0.5,1,2,\infty$), Öklid vs Kosinüs, Boyut Laneti Simülasyonu |
| 03 | [`03_yapay_zeka_tarihce_ve_hiyerarsi.png`](assets/images/03_yapay_zeka_tarihce_ve_hiyerarsi.png) | AI ⊃ ML ⊃ DL ⊃ GenAI Hiyerarşisi ve 1950–2026 AI Kışları Zaman Çizelgesi |
| 04 | [`04_bias_variance_ve_overfitting.png`](assets/images/04_bias_variance_ve_overfitting.png) | Bias–Variance Ödünleşimi, Karmaşıklık Matrisi ve ROC–AUC Eğrileri |
| 05 | [`05_karar_agaci_ve_entropi.png`](assets/images/05_karar_agaci_ve_entropi.png) | Entropi vs Gini Eğrileri ve Ders Notu Tenis Veri Seti Bilgi Kazancı |
| 06 | [`06_svm_marjin_ve_kernel_trick.png`](assets/images/06_svm_marjin_ve_kernel_trick.png) | SVM Maksimum Marjin ($2/\|\mathbf{w}\|$), Destek Vektörleri ve 2B→3B Çekirdek Hilesi |
| 07 | [`07_knn_kmeans_pca_lda.png`](assets/images/07_knn_kmeans_pca_lda.png) | KNN ($k=1$ vs $k=5$), K-Means Voronoi Bölgeleri ve PCA vs LDA Ekseni |
| 08 | [`08_ysa_aktivasyon_ve_backprop.png`](assets/images/08_ysa_aktivasyon_ve_backprop.png) | Sigmoid, Tanh, ReLU, Leaky ReLU ve Türevleri (Vanishing Gradient) |
| 09 | [`09_rassal_orman_monte_carlo.png`](assets/images/09_rassal_orman_monte_carlo.png) | Ders Notundaki 100×\$1 Monte Carlo Oyunu ve Korelasyon–Varyans Yasası |
| 10 | [`10_ga_evrim_ve_operatorler.png`](assets/images/10_ga_evrim_ve_operatorler.png) | Rulet Tekerleği, Tek/İki Noktalı Çaprazlama ve Bit Çevirme Mutasyonu |
| 11 | [`11_ga_yakinsama_ve_erken_yakinsama.png`](assets/images/11_ga_yakinsama_ve_erken_yakinsama.png) | Gerçek GA Simülasyonu: Dengeli Evrim vs Erken Yakınsama vs Aşırı Mutasyon |
| 12 | [`12_ga_ornek_problem_cozumu.png`](assets/images/12_ga_ornek_problem_cozumu.png) | YZM3217 Slayt 36–41 `f(x)=(a+c+e)-(b+d+f)` Nesil 0 → Nesil 1 Evrimi |
| 13 | [`13_uzman_sistem_zincirleme_ve_cf.png`](assets/images/13_uzman_sistem_zincirleme_ve_cf.png) | 6 Bileşenli Uzman Sistem Mimarisi ve MYCIN CF Birleştirme Eğrileri |
| 14 | [`14_bulanik_mantik_uyelik_ve_mamdani.png`](assets/images/14_bulanik_mantik_uyelik_ve_mamdani.png) | Klasik vs Bulanık Üyelik Fonksiyonları ve 26°C Akıllı Fan Hızı Kontrolü (%74) |

---

### 🖼️ Öne Çıkan Görsel Önizlemeleri

| Genetik Algoritma Yakınsama Dinamiği | Uzaklık Metrikleri ve Boyut Laneti |
| :---: | :---: |
| ![GA Dinamikleri](assets/images/11_ga_yakinsama_ve_erken_yakinsama.png) | ![Uzaklık Metrikleri](assets/images/02_uzaklik_metrikleri_geometrisi.png) |

| SVM Marjin & Kernel Trick | Bulanık Mantık 26°C Fan Kontrolü |
| :---: | :---: |
| ![SVM](assets/images/06_svm_marjin_ve_kernel_trick.png) | ![Bulanık Mantık](assets/images/14_bulanik_mantik_uyelik_ve_mamdani.png) |

---

## 📁 Depo Yapısı ve Yeniden Üretilebilirlik

```text
yapay_zeka_final/
├── README.md                                        # Ana navigasyon ve sınav haritası
├── assets/
│   └── images/                                      # 14 yüksek çözünürlüklü özel grafik ve diyagram
├── notlar/
│   ├── 01-veri-ve-veri-bilimi.md                    # Veri, DIKW, NOIR, CRISP-DM, Ön İşleme, 9+4 Uzaklık Metriği
│   ├── 02-yapay-zekaya-giris.md                     # YZ Tarihçe, AI Kışları, Türler, Turing/Çin Odası, PEAS, Etik
│   ├── 03-makine-ogrenmesi-algoritmalari.md         # Tüm ML & DL Algoritmaları + Ders Çözümleri + Metrikler
│   ├── 04-genetik-algoritmalar.md                   # (30-40 Puan!) Şema Teoremi, Tüm Operatörler + 4 Tam Çözümlü Örnek
│   ├── 05-uzman-sistemler.md                        # Mimari, İleri/Geri Zincirleme, Rete, MYCIN CF, Karşılaştırma
│   ├── 06-bulanik-mantik.md                         # Ders Dokümanı 6 Başlık + Mamdani/Sugeno + 26°C & Klima Çözümleri
│   └── 07-sinav-stratejisi-ve-yorum-sorulari.md     # Başlık Kontrol Listesi + 22 Derin Yorum Sorusu & Cevap Anahtarı
└── scripts/
    └── generate_charts.py                           # Tüm 14 grafiği yeniden üreten Python betiği
```

Grafikleri yerel olarak yeniden üretmek için:
```bash
pip install matplotlib numpy scipy
python scripts/generate_charts.py
```

---

> ✨ **Çalışma Önerisi:** Önce [**Bölüm 4 (Genetik Algoritmalar)**](notlar/04-genetik-algoritmalar.md) ve [**Bölüm 3 (Makine Öğrenmesi)**](notlar/03-makine-ogrenmesi-algoritmalari.md) modüllerini tam sindirin; ardından [**Bölüm 1**](notlar/01-veri-ve-veri-bilimi.md), [**Bölüm 6**](notlar/06-bulanik-mantik.md), [**Bölüm 5**](notlar/05-uzman-sistemler.md) ve [**Bölüm 2**](notlar/02-yapay-zekaya-giris.md) ile tüm başlıkları kapatıp en son [**Bölüm 7 (22 Yorum Sorusu)**](notlar/07-sinav-stratejisi-ve-yorum-sorulari.md) ile kendinizi sınayın! Başarılar! 🚀
