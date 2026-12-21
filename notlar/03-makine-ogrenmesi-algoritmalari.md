# 🧠 Bölüm 3: Makine Öğrenmesi Algoritmaları ve Derin Öğrenme

> **🎯 Sınav Kapsamı ve Ağırlık Notu:** Sınav notunda **"makine öğrenme algoritmaları kesin 1 tane"** ifadesi açıkça yer almaktadır ve bu bölüm hocanın hem `ML 00 Makine Öğrenmesi Ders Notu` (229 sayfa, Bölüm 5–7) hem de `Makina_Ogrenmesi 2. bunu anlat.pdf` (Doç. Dr. Banu Diri — YTÜ) kaynaklarındaki **tüm algoritmaları, matematiksel türetmeleri, ders içi çözümlü örnekleri ve algoritmalar arası derin karşılaştırmaları** kapsar.
>
> **📚 Birincil Kaynaklar:** `ML 00 Makine Öğrenmesi Ders Notu` (s. 50–218), `Makina_Ogrenmesi 2` (Doç. Dr. Banu Diri — tüm 51 sayfa), Ethem Alpaydın (*Introduction to Machine Learning*), Hastie, Tibshirani & Friedman (*Elements of Statistical Learning*).

---

## 📑 İçindekiler

1. [Makine Öğrenmesi Paradigmaları (Denetimli, Denetimsiz, Yarı-Denetimli, Pekiştirmeli)](#1-makine-öğrenmesi-paradigmaları)
2. [Özellik Seçimi (Filter, Wrapper) ve Özellik Çıkarımı (PCA, LDA)](#2-özellik-seçimi-filter-wrapper-ve-özellik-çıkarımı-pca-lda)
3. [Regresyon Algoritmaları (Doğrusal, Çoklu, Polinom, Ridge/Lasso, Lojistik)](#3-regresyon-algoritmaları)
4. [Karar Ağaçları (ID3, C4.5, CART — Piknik & Tenis Tam Çözümlü Örnekler)](#4-karar-ağaçları-id3-c45-cart)
5. [Rassal Orman (Random Forest — Bagging, Özellik Rastgeleliği, OOB, Monte Carlo)](#5-rassal-orman-random-forest)
6. [K-En Yakın Komşu (KNN) ve Öğrenmeli Vektör Kuantalama (LVQ)](#6-k-en-yakin-komşu-knn-ve-öğrenmeli-vektör-kuantalama-lvq)
7. [Destek Vektör Makineleri (SVM — Maksimum Marjin, Yumuşak Marjin, Kernel Trick)](#7-destek-vektör-makineleri-svm)
8. [Naive Bayes Sınıflandırıcı (Tenis Tam Çözümü + Ders Notu Aritmetik Kontrolü)](#8-naive-bayes-sınıflandırıcı)
9. [Kümeleme Algoritmaları (K-Means, Hiyerarşik, DBSCAN, SOM, Kod Kitabı)](#9-kümeleme-algoritmaları)
10. [Birliktelik Kuralları (Association Rules — Apriori)](#10-birliktelik-kuralları-apriori)
11. [Yapay Sinir Ağları (Perceptron, MLP, Backpropagation) ve Derin Öğrenme (CNN, RNN/LSTM, GAN, Autoencoder)](#11-yapay-sinir-ağları-ve-derin-öğrenme)
12. [Model Değerlendirme, Çapraz Doğrulama (K-Fold CV) ve Bias–Variance Ödünleşimi](#12-model-değerlendirme-çapraz-doğrulama-ve-biasvariance-ödünleşimi)
13. [Algoritmalar Arası Master Karşılaştırma Tablosu](#13-algoritmalar-arası-master-karşılaştırma-tablosu)

---

## 1. Makine Öğrenmesi Paradigmaları

**Tom Mitchell'ın (1997) Klasik Matematiksel Tanımı:** Bir bilgisayar programının, belirli bir **$T$ görevindeki** başarımı **$P$ performans ölçütü** ile değerlendirildiğinde **$E$ deneyimi** arttıkça iyileşiyorsa, program $E$'den öğreniyor demektir.

```mermaid
flowchart TD
    ML["Makine Öğrenmesi (ML)"]
    ML --> S["Denetimli Öğrenme<br/>(Supervised — Etiketli Veri: X → y)"]
    ML --> U["Denetimsiz Öğrenme<br/>(Unsupervised — Etiketsiz Veri: X)"]
    ML --> SS["Yarı-Denetimli<br/>(Semi-Supervised — Az Etiket + Çok Ham Veri)"]
    ML --> RL["Pekiştirmeli Öğrenme<br/>(Reinforcement — Ajan, Ortam, Ödül/Ceza)"]
    S --> S1["Sınıflandırma (Kategorik y)<br/>Karar Ağacı, RF, SVM, KNN, NB, LVQ, Loj.Reg."]
    S --> S2["Regresyon (Sürekli y)<br/>Doğrusal/Polinom Reg., SVR, Regresyon Ağacı"]
    U --> U1["Kümeleme: K-Means, Hiyerarşik, DBSCAN, SOM"]
    U --> U2["Boyut İndirgeme: PCA, t-SNE, Autoencoder"]
    U --> U3["Birliktelik Kuralları: Apriori, FP-Growth"]
```

| Öğrenme Türü | Veri Yapısı | Geri Bildirim | Temel Hedef | Somut Örnek |
| :--- | :--- | :--- | :--- | :--- |
| **Denetimli (Supervised)** | $\{(\mathbf{x}_i, y_i)\}_{i=1}^N$ | Doğrudan gerçek etiket ($y_i$) | Girişten hedefe $f: X \to Y$ haritalama | Spam tespiti, hastalık teşhisi, ev fiyatı tahmini |
| **Denetimsiz (Unsupervised)** | $\{\mathbf{x}_i\}_{i=1}^N$ | Yok (etiket yok) | Gizli yapı, küme, sıkıştırma veya kural keşfi | Müşteri segmentasyonu, renk indirgeme (256→16), sepet analizi |
| **Yarı-Denetimli** | Az etiketli + çok etiketsiz | Kısmi | Etiketleme maliyetini düşürerek yüksek başarı | Radyoloji görüntüleri (1000 uzman etiketli + 100.000 ham MR) |
| **Pekiştirmeli (RL)** | Durum ($s$), Eylem ($a$), Ödül ($r$) | Gecikmeli ödül/ceza sinyali | Kümülatif ödülü maksimize eden politika $\pi^*(s)$ | Satranç/Go (AlphaGo), robotik yürüyüş, otonom sürüş |

---

## 2. Özellik Seçimi (Filter, Wrapper) ve Özellik Çıkarımı (PCA, LDA)

*Doç. Dr. Banu Diri (`Makina_Ogrenmesi 2`, Slayt 18–28)* ders notunun en kritik bölümlerinden biridir. 5000 gen özniteliği olan bir tıbbi dosyada hangi özelliklerin ayırt edici olduğunu gözle seçmek imkânsızdır (**Balık Hali: Salmon vs Sea Bass** örneği — uzunluk yüksek çakışma/hata verirken, parlaklık çok daha temiz ayırır!).

İki temel yaklaşım vardır:
1. **Özellik Seçimi (Feature Selection):** Var olan özelliklerin **en bilgi verici alt kümesini** seçer (orijinal anlam korunur!).
2. **Özellik Çıkarımı (Feature Extraction):** Var olan özelliklerin doğrusal/doğrusal olmayan bileşimlerinden **yeni, daha düşük boyutlu özellik eksenleri** üretir.

### 2.1. Özellik Seçimi Yöntemleri

| Kategori | Çalışma Mantığı | Yöntemler (`Banu Diri Slayt 23–26`) | Avantaj / Dezavantaj |
| :--- | :--- | :--- | :--- |
| **1. Filtreleme (Filter)** | Her özelliği sınıflandırıcıdan **bağımsız** olarak tek tek istatistiksel skorla değerlendirir. | • **Bilgi Kazancı (Information Gain — IG)**<br/>• **Sinyalin Gürültüye Oranı (S2N Ratio):** $S_i = \dfrac{\mu_{i,1} - \mu_{i,2}}{\sigma_{i,1} + \sigma_{i,2}}$ *(Ders slaytında $d_1+d_2$ veya ayrılık ölçütü: sınıflar arası ortalama farkı büyük, sınıf içi yayılım küçük olan seçilir!)*<br/>• Ki-Kare ($\chi^2$), Korelasyon, ANOVA | ✅ Çok hızlı, modele bağlı değil.<br/>❌ Özellikler arası etkileşimleri (sinergiyi) gözden kaçırır. |
| **2. Sarmalayıcı (Wrapper)** *(Duyarlılık Analizi)* | Özellik alt kümeleri oluşturur, her alt kümeyi **gerçek sınıflandırıcıyla** eğitip başarımı ölçer. | • Tam arama: $N$ özellik için $2^N$ eğitim (imkânsız!)<br/>• **İleri Seçim (Forward Selection):** 1 özellikten başlayıp tek tek ekler.<br/>• **Geri Eleme (Backward Elimination):** Tüm özelliklerle başlayıp en az etkiliyi çıkarır. | ✅ Özellik etkileşimlerini yakalar, hedef modele en uyumlu alt kümeyi bulur.<br/>❌ Çok yavaş ve overfitting riski yüksek. |
| **3. Gömülü (Embedded)** | Özellik seçimi doğrudan model eğitimi içinde yapılır. | • **Lasso ($L_1$) Regresyon** (ağırlıkları tam 0 yapar)<br/>• **Karar Ağacı / Rassal Orman** (`feature_importances_`) | ✅ Hız ve etkileşim dengesini sağlar. |

### 2.2. Özellik Çıkarımı: PCA vs LDA (Çok Sık Sorulan Karşılaştırma!)

*Banu Diri Slayt 27–28* üzerinde vurgulanan bu ayrım sınavların klasik yorum sorusudur:

* **Temel Bileşen Analizi (PCA — Principal Component Analysis) [DENETİMSİZ]:**
  * Sınıf etiketlerine **hiç bakmadan**, verinin **en fazla varyans (yayılım)** gösterdiği birbirine dik (ortogonal) eksenleri bulur.
  * **Matematiksel Adımlar:**
    1. Veriyi merkezle ($\tilde{X} = X - \mu$, gerekirse standardize et).
    2. $d \times d$ boyutlu **Kovaryans Matrisini** hesapla: $\Sigma = \frac{1}{N-1}\tilde{X}^T \tilde{X}$.
    3. Kovaryans matrisinin **özdeğerlerini ($\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_d$)** ve karşılık gelen **özvektörlerini ($\mathbf{v}_1, \dots, \mathbf{v}_d$)** bul: $\Sigma \mathbf{v}_i = \lambda_i \mathbf{v}_i$. *(Her özdeğer $\lambda_i$, verinin o özvektör üzerindeki varyansına eşittir!)*
    4. En büyük ilk $k$ özdeğere karşılık gelen özvektörleri seç ve veriyi bu $k$ boyutlu alt uzaya iz düşür: $Z = \tilde{X} W_k$.
  * *Kısıtı:* Eğer maksimum varyans ekseni sınıfları birbirinin içine bindiriyorsa PCA sınıflandırma başarısını **düşürebilir**!

* **Doğrusal Ayırt Etme Analizi (LDA — Linear Discriminant Analysis) [DENETİMLİ]:**
  * Sınıf etiketlerini kullanır. **Sınıflar arası saçılımı ($S_B$)** maksimize ederken, **sınıf içi saçılımı ($S_W$)** minimize eden iz düşüm eksenlerini bulur (Fisher Kriteri):
    $$J(\mathbf{w}) = \frac{\mathbf{w}^T S_B \mathbf{w}}{\mathbf{w}^T S_W \mathbf{w}}$$
  * *Not:* $C$ adet sınıf varsa LDA en fazla $C - 1$ boyut üretebilir (ör. ikili sınıflandırmada en fazla 1 eksen).

*(Görsel karşılaştırma için aşağıdaki Bölüm 6'daki Şekil 7-C'ye bakınız!)*

---

## 3. Regresyon Algoritmaları

### 3.1. Basit ve Çoklu Doğrusal Regresyon (Linear Regression)
Bağımlı sürekli değişken $y$ ile bağımsız değişkenler $\mathbf{x} = (x_1, \dots, x_d)$ arasındaki doğrusal ilişkiyi modeller:

$$\hat{y} = w_0 + w_1 x_1 + w_2 x_2 + \dots + w_d x_d = \mathbf{w}^T \mathbf{x} + b$$

* **Amaç Fonksiyonu — En Küçük Kareler (OLS / MSE Minimizasyonu):**
  $$J(\mathbf{w}) = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2$$
* **Analitik Çözüm (Normal Denklem):** $\mathbf{w}^* = (X^T X)^{-1} X^T \mathbf{y}$ *(veya büyük veri için Gradyan İniş)*.
* **Polinom Regresyon:** Doğrusal olmayan eğrileri $x^2, x^3, \dots, x^m$ terimleri ekleyerek yine doğrusal katsayılarla modeller (derece çok büyürse **overfitting** yapar).

### 3.2. Düzenlileştirme (Regularization): Ridge ($L_2$) vs Lasso ($L_1$) vs ElasticNet
Aşırı öğrenmeyi (yüksek varyans) önlemek için kayıp fonksiyonuna ağırlık cezası eklenir:
* **Ridge ($L_2$):** $J_{\text{Ridge}} = \text{MSE} + \lambda \sum_{j=1}^d w_j^2$ → Ağırlıkları sıfıra yaklaştırır ama tam sıfır yapmaz; çoklu doğrusallıkta (*multicollinearity*) çok etkilidir.
* **Lasso ($L_1$):** $J_{\text{Lasso}} = \text{MSE} + \lambda \sum_{j=1}^d |w_j|$ → Önemsiz özelliklerin ağırlıklarını **tam olarak 0 yapar** (otomatik özellik seçimi!).

### 3.3. Lojistik Regresyon (Logistic Regression)
Adında "regresyon" geçse de bir **ikili (veya softmax ile çoklu) sınıflandırma** algoritmasıdır! Doğrusal çıktıyı **Sigmoid** fonksiyonundan geçirerek $(0, 1)$ aralığında sınıf olasılığına dönüştürür:

$$P(y = 1 \mid \mathbf{x}) = \sigma(\mathbf{w}^T \mathbf{x} + b) = \frac{1}{1 + e^{-(\mathbf{w}^T \mathbf{x} + b)}}$$

* **Kayıp Fonksiyonu — İkili Çapraz Entropi (Binary Cross-Entropy / Log-Loss):**
  $$\mathcal{L} = -\frac{1}{N} \sum_{i=1}^{N} \Big[ y_i \log(\hat{p}_i) + (1 - y_i) \log(1 - \hat{p}_i) \Big]$$
  *(Neden MSE kullanılmaz? Çünkü Sigmoid içine MSE konulursa kayıp yüzeyi dışbükeyliğini (convexity) kaybeder ve yerel minimumlara takılır; Cross-Entropy dışbükeydir ve yanlış ama özgüvenli tahminleri logaritmik olarak ağır cezalandırır!)*

---

## 4. Karar Ağaçları (ID3, C4.5, CART)

**Böl ve Yönet (Divide & Conquer)** stratejisiyle veri uzayını eksenlere paralel dikdörtgensel bölgelere ayırarak insan tarafından kolayca okunabilen `IF-THEN` kuralları üreten denetimli modeldir (**Beyaz Kutu / Açıklanabilir Model**).

* **Yapısı:** **Kök Düğüm (Root Node)** → **İç/Karar Düğümleri (Internal Nodes)** → **Dallar (Branches)** → **Yaprak Düğümler (Leaf Nodes — nihai sınıf/değer)**.

![Karar Ağaçları: Entropi vs Gini Eğrileri ve Tenis Veri Seti Bilgi Kazancı](../assets/images/05_karar_agaci_ve_entropi.png)

### 4.1. Bölünme Kriterleri (Safsızlık Ölçütleri)

1. **Entropi (Shannon Entropy — ID3 & C4.5):** Bir $S$ kümesindeki sınıf düzensizliğini (belirsizliğini) bit cinsinden ölçer:
   $$H(S) = -\sum_{c=1}^{C} p_c \log_2(p_c)$$
   * Tam saf düğüm ($p_1 = 1, p_2 = 0$): $H(S) = 0$ (en istenen durum).
   * İkili sınıfta maksimum belirsizlik ($p_1 = p_2 = 0.5$): $H(S) = 1.0\text{ bit}$.

2. **Bilgi Kazancı (Information Gain — ID3):** $A$ özelliği ile bölündükten sonra entropideki azalma miktarıdır. **En yüksek IG'ye sahip özellik düğüm seçilir:**
   $$\text{IG}(S, A) = H(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} H(S_v)$$

3. **Kazanç Oranı (Gain Ratio — C4.5):** ID3'ün **çok fazla benzersiz değere sahip sütunlara (ör. TC Kimlik No, Tarih)** haksız yere aşırı yüksek Bilgi Kazancı verme kusurunu düzeltmek için IG'yi bölünme bilgisine (*SplitInfo*) böler:
   $$\text{GainRatio}(S, A) = \frac{\text{IG}(S, A)}{\text{SplitInfo}(S, A)}, \qquad \text{SplitInfo}(S, A) = -\sum_{v} \frac{|S_v|}{|S|} \log_2 \frac{|S_v|}{|S|}$$

4. **Gini Safsızlığı (Gini Impurity — CART):** Rastgele seçilen bir örneğin yanlış etiketlenme olasılığıdır. Logaritma gerektirmediği için hesaplaması Entropi'den daha hızlıdır ve CART daima **ikili (binary) bölünme** yapar:
   $$\text{Gini}(S) = 1 - \sum_{c=1}^{C} p_c^2$$

### 4.2. Ders Notu Çözümlü Örnek 1 — Piknik Veri Seti (`Banu Diri Slayt 24–25`)

4 olay (`3 Evet, 1 Hayır`):
| Olay | Hava | Nem | Rüzgâr | Su Sıcaklığı | Pikniğe Gidildi mi? |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | Güneşli | Normal | Güçlü | Ilık | **Evet** |
| 2 | Güneşli | Yüksek | Güçlü | Ilık | **Evet** |
| 3 | Yağmurlu | Yüksek | Güçlü | Ilık | **Hayır** |
| 4 | Güneşli | Yüksek | Güçlü | Soğuk | **Evet** |

* **Kök Entropi:** $H(\text{Piknik}) = -\frac{3}{4}\log_2\frac{3}{4} - \frac{1}{4}\log_2\frac{1}{4} = \mathbf{0.811\text{ bit}}$.
* **Hava için IG:** Güneşli (3/4: 3 Evet, 0 Hayır → $H=0$), Yağmurlu (1/4: 0 Evet, 1 Hayır → $H=0$).
  $$\text{IG}(\text{Piknik}, \text{Hava}) = 0.811 - \left(\frac{3}{4}\cdot 0 + \frac{1}{4}\cdot 0\right) = \mathbf{0.811}$$
* **Nem için IG:** Normal (1/4: 1E, 0H → $H=0$), Yüksek (3/4: 2E, 1H → $H=0.918$).
  $$\text{IG}(\text{Piknik}, \text{Nem}) = 0.811 - \frac{3}{4}(0.918) = 0.811 - 0.6885 = \mathbf{0.1225}$$
* **Rüzgâr için IG:** Tüm günler Güçlü olduğu için bölme hiçbir bilgi üretmez → $\text{IG} = 0.811 - 0.811 = \mathbf{0}$.
* **Su Sıcaklığı için IG:** Ilık (3/4: 2E, 1H → $0.918$), Soğuk (1/4: 1E, 0H → $0$) → $\text{IG} = \mathbf{0.1225}$.
* **Karar:** En yüksek bilgi kazancı (`0.811`) **Hava** özelliğindedir; tek düğümde %100 saf sınıflandırma sağlar!

### 4.3. Ders Notu Çözümlü Örnek 2 — Hava Durumu / Tenis Veri Seti (`ML 00 s. 107–115`)

14 günlük klasik veri setinde **9 Evet, 5 Hayır** vardır:
* **Genel Entropi:** $H(S) = -\frac{9}{14}\log_2\frac{9}{14} - \frac{5}{14}\log_2\frac{5}{14} = \mathbf{0.940\text{ bit}}$.
* **Özelliklerin Bilgi Kazançları:**
  * **Hava Durumu (Outlook):** Güneşli (`5 gün: 2E, 3H → H=0.971`), Bulutlu (`4 gün: 4E, 0H → H=0`), Yağmurlu (`5 gün: 3E, 2H → H=0.971`).
    $$\text{IG}(S, \text{Hava}) = 0.940 - \left(\frac{5}{14}\cdot 0.971 + \frac{4}{14}\cdot 0 + \frac{5}{14}\cdot 0.971\right) = 0.940 - 0.693 = \mathbf{0.246}$$
  * **Nem (Humidity):** $\text{IG} = \mathbf{0.151}$
  * **Rüzgâr (Wind):** $\text{IG} = \mathbf{0.048}$
  * **Sıcaklık (Temp):** $\text{IG} = \mathbf{0.029}$
* **Sonuç:** **Hava Durumu** kök düğüm seçilir. `Bulutlu` dalı tamamen saf (`4/4 Evet`) olduğu için doğrudan **Evet** yaprağı olur; `Güneşli` dalında **Nem**, `Yağmurlu` dalında **Rüzgâr** alt bölünmeyi tamamlar!

### 4.4. Karar Ağaçlarında Aşırı Öğrenme ve Budama (Pruning)
Derinleşen bir ağaç eğitim verisindeki her gürültülü noktaya özel bir yaprak açarak **overfitting (yüksek varyans)** yapar. Bunu önlemek için:
* **Ön Budama (Pre-Pruning):** `max_depth`, `min_samples_split`, `min_samples_leaf` sınırlarıyla büyümeyi erkenden durdurmak.
* **Son Budama (Post-Pruning / Cost-Complexity Pruning):** Ağacı tam büyütüp doğrulama setinde katkısı olmayan dalları geri kesmek.

---

## 5. Rassal Orman (Random Forest)

`ML 00` ders notunda (s. 157–167) son derece geniş anlatılan **Rassal Orman**, tek bir karar ağacının en büyük zaafı olan **yüksek varyans / aşırı öğrenmeyi (overfitting)** ortadan kaldırmak için **"Kalabalıkların Bilgeliği" (Wisdom of the Crowd)** ilkesini kullanan bir **Topluluk Öğrenmesi (Ensemble Learning)** yöntemidir.

### 5.1. Rassal Ormanı Güçlü Kılan İki Rastgelelik Kaynağı

1. **Torbalama (Bagging — Bootstrap Aggregating):**
   * Orijinal $N$ elemanlı veri setinden **yerine koyarak (with replacement)** rastgele $N$ elemanlı farklı alt örneklemler (*bootstrap samples*) çekilir ve her biriyle ayrı bir ağaç eğitilir.
   * Matematiksel sonuç: Her bootstrap örneği orijinal verinin ortalama $1 - (1 - 1/N)^N \approx 1 - e^{-1} \approx \mathbf{\%63.2}$'sini içerir; kalan **~%36.8** ise o ağacın eğitiminde hiç kullanılmaz!
   * **OOB (Out-Of-Bag) Skoru:** Dışarıda kalan bu ~%36.8'lik gözlemler, ekstra bir çapraz doğrulama maliyetine girmeden ağacın kendi doğrulama/test seti olarak kullanılır!

2. **Özellik Rastgeleliği (Feature Randomness — `max_features`):**
   * Sadece Bagging yapılsaydı çok güçlü tek bir özellik tüm ağaçların kökünde aynı şekilde seçilecek ve ağaçlar birbirine aşırı benzeyecekti (yüksek korelasyon $\rho$).
   * Rassal Orman, **her düğüm bölünmesinde** tüm $d$ özellik yerine rastgele seçilen küçük bir alt kümeden (sınıflandırmada tipik $\sqrt{d}$, regresyonda $d/3$) en iyi bölünmeyi arar.
   * **Topluluk Varyans Yasası:** $B$ adet, varyansı $\sigma^2$ ve ikili korelasyonu $\rho$ olan ağacın ortalamasının varyansı:
     $$\text{Var}\!\left(\bar{f}\right) = \rho \sigma^2 + \frac{1 - \rho}{B} \sigma^2$$
     $B \to \infty$ iken ikinci terim sıfırlanır; ancak ilk terim olan $\rho \sigma^2$'yi küçültmenin tek yolu **özellik rastgeleliği ile ağaçlar arası korelasyonu ($\rho$) düşürmektir!**

3. **Nihai Karar:** Sınıflandırmada **Çoğunluk Oylaması (Majority Voting)**, regresyonda **Tahminlerin Ortalaması**.

### 5.2. Ders Notundaki Monte Carlo Simülasyonu (`ML 00 s. 165`)

Kazanma olasılığı %60 olan oyunda üç seçeneğin **beklenen değeri birebir aynıdır ($+\$20$)**, ancak riskleri bambaşkadır:
* **Oyun 3 (Tek Karar Ağacı):** 1 kez \$100 bahis → Kâr etme ihtimali sadece **%60** (ya +\$100 ya -\$100).
* **Oyun 2 (Küçük Orman):** 10 kez \$10 bahis → Kâr ihtimali **~%63**.
* **Oyun 1 (Rassal Orman):** 100 kez \$1 bahis → Kâr ihtimali **~%97!**

![Rassal Orman: Monte Carlo Oyunu ve Korelasyon-Varyans İlişkisi](../assets/images/09_rassal_orman_monte_carlo.png)

> **📌 Önemli Hiperparametreler (`ML 00 s. 162`):** `n_estimators` (ağaç sayısı — arttıkça kararlılık artar, hız düşer), `max_features`, `min_samples_leaf`, `oob_score`, `n_jobs` (paralel çekirdek sayısı), `random_state`. **Avantajı:** Hem sınıflandırma hem regresyon, özellik önemi (`feature_importance`) sunar, ölçekleme gerektirmez, overfitting'e dirençlidir. **Dezavantajı:** Çok sayıda ağaç gerçek zamanlı (düşük gecikmeli) tahminlerde yavaş kalabilir ve tek ağaç kadar kolay yorumlanamaz.

---

## 6. K-En Yakın Komşu (KNN) ve Öğrenmeli Vektör Kuantalama (LVQ)

### 6.1. K-En Yakın Komşu (KNN — K-Nearest Neighbors)
* **Temel Felsefe (*Banu Diri Slayt 38*):** *"Bana arkadaşını söyle, sana kim olduğunu söyleyeyim."*
* **Tembel Öğrenme (Lazy Learning / Instance-Based):** Eğitim aşamasında matematiksel bir model veya parametre öğrenmez ($O(1)$ eğitim); tüm eğitim verisini bellekte saklar. Asıl hesaplama **test/tahmin anında** ($O(N \cdot d)$) yapılır: yeni nokta $\mathbf{x}_q$'nun tüm eğitim noktalarına uzaklığı hesaplanır, en yakın $k$ komşu seçilir:
  $$\hat{y}(\mathbf{x}_q) = \arg\max_{c \in C} \sum_{j=1}^{k} \mathbb{I}(y_j = c)$$
  *(Ağırlıklı KNN'de yakın komşular $w_j = 1 / d(\mathbf{x}_q, \mathbf{x}_j)^2$ ile daha yüksek oy ağırlığı alır; regresyonda $k$ komşunun ortalaması alınır.)*

* **$k$ Hiperparametresinin Derin Etkisi:**
  * **$k$ çok küçük (ör. $k=1$):** Karar sınırı aşırı karmaşık ve girintili çıkıntılı olur; tek bir gürültülü/aykırı noktadan etkilenir (**Düşük Bias, Yüksek Varyans → Overfitting**).
  * **$k$ çok büyük (ör. $k \to N$):** Karar sınırı aşırı düzleşir, yerel örüntüler kaybolur ve model hep çoğunluk sınıfını tahmin eder (**Yüksek Bias, Düşük Varyans → Underfitting**).
  * İkili sınıflandırmada eşitliği (*tie*) önlemek için **$k$ tek sayı** (3, 5, 7...) seçilir ve optimum $k$ çapraz doğrulama ile bulunur.
* **Kritik Gereksinimler:** **Ölçekleme (Normalizasyon/Standardizasyon) ŞARTTIR**; yüksek boyutlarda **Boyut Laneti** nedeniyle performansı çöker (Bölüm 1'deki uzaklık metrikleri seçimi doğrudan KNN'yi belirler!).

### 6.2. Öğrenmeli Vektör Kuantalama (LVQ — Learning Vector Quantization)
*Banu Diri (`Makina_Ogrenmesi 2`, Slayt 39–40)* ders notunda yer alan **denetimli prototip tabanlı** sınıflandırıcıdır. KNN'nin tüm eğitim noktalarını bellekte tutma maliyetini aşmak için her sınıfı yalnızca birkaç **betimleyici vektör (prototype / centroid $\boldsymbol{\mu}_k$)** ile temsil eder:
* **Eğitim Güncelleme Kuralı (Ödüllendirme & Cezalandırma):**
  1. Giriş örneği $\mathbf{x}$'e en yakın betimleyici vektör $\boldsymbol{\mu}_k$ bulunur: $k = \arg\min_j \|\mathbf{x} - \boldsymbol{\mu}_j\|$.
  2. **Doğru sınıfsa (Ödüllendir — yaklaştır):** $\boldsymbol{\mu}_k \leftarrow \boldsymbol{\mu}_k + \eta (\mathbf{x} - \boldsymbol{\mu}_k)$
  3. **Yanlış sınıfsa (Cezalandır — uzaklaştır):** $\boldsymbol{\mu}_k \leftarrow \boldsymbol{\mu}_k - \eta (\mathbf{x} - \boldsymbol{\mu}_k)$
  *(Burada $\eta \in (0,1)$ öğrenme oranıdır.)* Test aşamasında yeni örnek en yakın prototipin sınıfına atanır — KNN'den çok daha hızlıdır!

![KNN k Seçimi, K-Means Voronoi Bölgeleri ve PCA vs LDA Farkı](../assets/images/07_knn_kmeans_pca_lda.png)

---

## 7. Destek Vektör Makineleri (SVM — Support Vector Machines)

SVM'nin temel amacı iki sınıfı birbirinden ayıran herhangi bir doğru/hiperdüzlem bulmak değil, **iki sınıfa da en uzak olan (marjini maksimize eden) optimum hiperdüzlemi** bulmaktır!

![SVM Maksimum Marjin, Destek Vektörleri ve 2D → 3D Kernel Trick](../assets/images/06_svm_marjin_ve_kernel_trick.png)

### 7.1. Matematiksel Optimizasyon Formülasyonu

* **Karar Hiperdüzlemi:** $\mathbf{w}^T \mathbf{x} + b = 0$
* **Sınır Hiperdüzlemleri:** Pozitif sınıf için $\mathbf{w}^T \mathbf{x}_i + b \ge +1$, negatif sınıf için $\mathbf{w}^T \mathbf{x}_i + b \le -1$.
  Birleşik kısıt ($y_i \in \{-1, +1\}$):
  $$y_i (\mathbf{w}^T \mathbf{x}_i + b) \ge 1, \qquad \forall i = 1, \dots, N$$
* **Marjin Genişliği:** İki paralel sınır düzlemi arasındaki geometrik uzaklık tam olarak $\dfrac{2}{\|\mathbf{w}\|_2}$'dir.
* **Sert Marjin (Hard Margin) Optimizasyonu:** $\dfrac{2}{\|\mathbf{w}\|}$'yi maksimize etmek $\dfrac{1}{2}\|\mathbf{w}\|^2$'yi minimize etmeye denktir (dışbükey kuadratik programlama → **tek bir global optimum vardır, yerel minimuma takılmaz!**):
  $$\min_{\mathbf{w}, b} \frac{1}{2} \|\mathbf{w}\|^2 \quad \text{kısıt:} \quad y_i(\mathbf{w}^T \mathbf{x}_i + b) \ge 1$$
* **Destek Vektörleri (Support Vectors):** Hiperdüzleme en yakın, tam sınır üzerinde duran ($y_i(\mathbf{w}^T \mathbf{x}_i + b) = 1$, Lagrange çarpanı $\alpha_i > 0$) kritik veri noktalarıdır. **Sınırdan uzaktaki noktaları silseniz bile karar sınırı değişmez!**

### 7.2. Yumuşak Marjin (Soft Margin) ve $C$ Parametresi
Gerçek verilerde sınıflar gürültü nedeniyle tam ayrılamaz. Her örneğe $\xi_i \ge 0$ gevşeklik (*slack*) değişkeni eklenir:
$$\min_{\mathbf{w}, b, \boldsymbol{\xi}} \frac{1}{2}\|\mathbf{w}\|^2 + C \sum_{i=1}^{N} \xi_i \qquad \text{(Hinge Loss: } \max(0, 1 - y_i f(\mathbf{x}_i)) \text{)}$$
* **$C$ Büyük:** Hata cezası çok ağır → dar marjin, eğitim verisine sıkı uyum (**Overfitting riski**).
* **$C$ Küçük:** Daha geniş marjin, bazı yanlış sınıflamalara tolerans (**Daha iyi genelleme, çok küçükse Underfitting**).

### 7.3. Çekirdek Hilesi (Kernel Trick)
Doğrusal olarak ayrılamayan (ör. iç içe halkalar) veriler, $\phi(\mathbf{x})$ dönüşümü ile daha yüksek boyutlu uzaya taşındığında doğrusal olarak ayrılabilir (*Banu Diri Slayt 31*: 2B'de $(x_1, x_2)$ ayrılamazken 3B'de $(x_1^2, x_2^2, \sqrt{2}x_1 x_2)$ uzayında tek düzlemle ayrılır!). **Kernel Trick**, yüksek boyuta açıkça çıkıp maliyeti patlatmak yerine doğrudan orijinal uzayda iç çarpımı $K(\mathbf{x}, \mathbf{x}') = \phi(\mathbf{x})^T \phi(\mathbf{x}')$ olarak hesaplar:
* **Doğrusal (Linear):** $K(\mathbf{x}, \mathbf{x}') = \mathbf{x}^T \mathbf{x}'$ *(yüksek boyutlu metin sınıflandırmada mükemmel)*.
* **Polinom:** $K(\mathbf{x}, \mathbf{x}') = (\gamma \mathbf{x}^T \mathbf{x}' + r)^d$.
* **RBF (Gauss — En Yaygın):** $K(\mathbf{x}, \mathbf{x}') = \exp(-\gamma \|\mathbf{x} - \mathbf{x}'\|^2)$ *(sonsuz boyutlu uzaya haritalar! $\gamma$ büyüdükçe karar sınırı noktalara daralır → Overfitting)*.

---

## 8. Naive Bayes Sınıflandırıcı

**Bayes Teoremi** üzerine kurulu olasılıksal üretici (*generative*) sınıflandırıcıdır:

$$P(C_k \mid \mathbf{x}) = \frac{P(\mathbf{x} \mid C_k) \, P(C_k)}{P(\mathbf{x})}$$

* **Neden "Saf" (Naive) Denir?** Çünkü belirli bir sınıf verildiğinde tüm özniteliklerin **birbirinden koşullu olarak bağımsız** olduğu varsayılır:
  $$P(x_1, x_2, \dots, x_d \mid C_k) = \prod_{j=1}^{d} P(x_j \mid C_k)$$
* **MAP (Maximum A Posteriori) Karar Kuralı** ($P(\mathbf{x})$ tüm sınıflar için sabit olduğundan payda atılır):
  $$\hat{y} = \arg\max_{C_k} \; P(C_k) \prod_{j=1}^{d} P(x_j \mid C_k)$$
* **Sıfır Frekans Sorunu ve Laplace Düzeltmesi (Smoothing):** Eğitim setinde bir sınıf altında hiç görünmeyen bir kelime/kategori varsa $P(x_j \mid C_k) = 0$ olur ve tüm çarpımı sıfırlar! Çözüm (Laplace / $\alpha = 1$):
  $$P(x_j \mid C_k) = \frac{\text{count}(x_j, C_k) + \alpha}{\text{count}(C_k) + \alpha \cdot V}$$
* **Varyantları:** **Gaussian NB** (sürekli normal dağılımlı veriler), **Multinomial NB** (metin kelime frekansları / spam), **Bernoulli NB** (ikili var/yok öznitelikler).

### Ders Notu Çalışma Örneği — Tenis Oynama (`ML 00 s. 155–156`) & Matematiksel Kontrol Notu

Sorgu günü: **$X = (\text{Hava}=\text{Güneşli},\ \text{Sıcaklık}=\text{Soğuk},\ \text{Nem}=\text{Yüksek},\ \text{Rüzgâr}=\text{Kuvvetli})$**
Önsel olasılıklar (14 gün): $P(\text{Evet}) = 9/14$, $P(\text{Hayır}) = 5/14$.

| Koşullu Olasılık | $C = \text{Evet}$ (9 gün) | $C = \text{Hayır}$ (5 gün) |
| :--- | :---: | :---: |
| $P(\text{Güneşli} \mid C)$ | $2/9$ | $3/5$ |
| $P(\text{Soğuk} \mid C)$ | $3/9$ | $1/5$ |
| $P(\text{Yüksek} \mid C)$ | $3/9$ | $4/5$ |
| $P(\text{Kuvvetli} \mid C)$ | $3/9$ | $3/5$ |

* **Doğru Matematiksel Çarpım:**
  * $P(\text{Evet}) \cdot P(X \mid \text{Evet}) = \frac{9}{14} \cdot \frac{2}{9} \cdot \frac{3}{9} \cdot \frac{3}{9} \cdot \frac{3}{9} = \frac{1}{14} \cdot 2 \cdot \frac{1}{27} = \frac{1}{189} \approx \mathbf{0.00529}$
  * $P(\text{Hayır}) \cdot P(X \mid \text{Hayır}) = \frac{5}{14} \cdot \frac{3}{5} \cdot \frac{1}{5} \cdot \frac{4}{5} \cdot \frac{3}{5} = \frac{36}{1750} \approx \mathbf{0.02057}$
  * Normalize edilmiş sonul olasılıklar: $P(\text{Hayır}\mid X) = \frac{0.02057}{0.02057+0.00529} \approx \mathbf{\%79.5}$, $P(\text{Evet}\mid X) \approx \mathbf{\%20.5} \implies$ **Karar: HAYIR!**

> **⚠️ Ders Notu Aritmetik Kontrol Uyarısı (`ML 00 s. 156`):** PDF'te `1/189` sonucu yazım hatasıyla `0.053` (bir sıfır eksik) ve `3/9 = 1/9` olarak basılmıştır (`1/189 = 0.00529`'dur!). Sınavda hesap makinesiyle/elle çözerken ondalık basamağa mutlaka dikkat edin: `0.02057 > 0.00529` olduğu için doğru sınıf **Hayır**'dır!

---

## 9. Kümeleme Algoritmaları (Denetimsiz Öğrenme)

Etiket bulunmayan verilerde birbirine benzeyen örnekleri aynı grupta, benzemeyenleri farklı gruplarda toplar (müşteri segmentasyonu, görüntüde 256 rengi 16 renge indirme — *Banu Diri Slayt 4, 44–46*).

### 9.1. K-Means (K-Ortalama)
* **Amaç Fonksiyonu (Küme İçi Kareler Toplamı — WCSS / Inertia):**
  $$J = \sum_{k=1}^{K} \sum_{\mathbf{x}_i \in C_k} \|\mathbf{x}_i - \boldsymbol{\mu}_k\|_2^2$$
* **Algoritma Adımları (*Banu Diri Slayt 46–49*):**
  1. $K$ adet başlangıç küme merkezi ($\boldsymbol{\mu}_1, \dots, \boldsymbol{\mu}_K$) rastgele (veya **K-Means++** ile birbirinden uzak) atanır.
  2. **Atama Adımı:** Her veri noktası kendisine en yakın (Öklid) merkezin kümesine atanır (uzay **Voronoi bölgelerine** ayrılır).
  3. **Güncelleme Adımı:** Her kümenin yeni merkezi, o kümedeki noktaların aritmetik ortalaması olarak yeniden hesaplanır: $\boldsymbol{\mu}_k = \frac{1}{|C_k|} \sum_{\mathbf{x}_i \in C_k} \mathbf{x}_i$.
  4. Küme atamaları değişmeyene (veya merkez hareketi $\epsilon$ altına düşene) kadar 2–3 tekrar edilir.
* **K Seçimi:** **Dirsek Yöntemi (Elbow Method — WCSS kırılım noktası)** ve **Silhouette Skoru** ($s \in [-1, +1]$, $+1$'e yakın olması iyi kümelemeyi gösterir).
* **Zaafları:** $K$ önceden verilmelidir; başlangıç noktalarına duyarlıdır (yerel minimum); yalnızca **küresel/dışbükey** kümelerde iyi çalışır; **aykırı değerlere** aşırı duyarlıdır (ortalama kayar).

### 9.2. Hiyerarşik Kümeleme ve DBSCAN
* **Hiyerarşik Kümeleme (Agglomerative):** $K$ önceden gerekmez; her noktayı kendi kümesi olarak başlatır ve en yakın iki kümeyi (Single / Complete / Average / Ward bağlantısı) birleştirerek bir **Dendrogram** ağacı oluşturur.
* **DBSCAN (Yoğunluk Tabanlı):** İki parametre alır ($\varepsilon$ yarıçapı ve `MinPts`). **İç içe hilal/halka gibi keyfi şekilli kümeleri** bulabilir, $K$ istemez ve seyrek noktaları otomatik olarak **gürültü/aykırı değer** etiketler!

### 9.3. Kendi Kendini Düzenleyen Haritalar (SOM — Self-Organizing Maps / Kohonen) & Kod Kitabı
*Banu Diri Slayt 45 & 49*:
* **K-Means vs SOM Farkı:** K-Means'te küme merkezleri birbirinden tamamen bağımsızdır ve her adımda yalnızca **kazanan merkez** güncellenir. **SOM**'da ise nöronlar (merkezler) 1B veya 2B **topolojik bir ızgara** üzerinde komşudur; kazanan nöronla birlikte **komşu nöronlar da** (yakın komşular daha çok, uzaklar daha az olacak şekilde) girdi vektörüne doğru çekilir. Böylece yüksek boyutlu verinin topolojik komşuluk yapısı 2B haritada korunur!
* **Vektör Kuantalama (Kod Kitabı — Codebook):** Küme merkezlerinden oluşturulan bir kod kitabı hem vericiye hem alıcıya konur; görüntünün tüm pikselleri yerine yalnızca en yakın merkezin **indisi** gönderilerek yüksek oranlı **veri sıkıştırma** sağlanır.

---

## 10. Birliktelik Kuralları (Apriori)

Süpermarket sepet analizi, raf düzenleme ve çapraz satış için *"X ürününü alanların %80'i Y ürününü de alıyor"* tarzı $X \Rightarrow Y$ kuralları keşfeder:

1. **Destek (Support):** $X$ ve $Y$'nin tüm sepetlerde birlikte görülme oranı:
   $$\text{Support}(X \Rightarrow Y) = P(X \cup Y) = \frac{\text{X ve Y içeren işlem sayısı}}{\text{Toplam işlem sayısı}}$$
2. **Güven (Confidence):** $X$'i alanların içinde $Y$'yi de alanların koşullu olasılığı:
   $$\text{Confidence}(X \Rightarrow Y) = P(Y \mid X) = \frac{\text{Support}(X \cup Y)}{\text{Support}(X)}$$
3. **Kaldıraç (Lift):** $X$ ve $Y$'nin bağımsız olmalarına kıyasla birlikte alınma gücünü ölçer (**en kritik kalite ölçütüdür!**):
   $$\text{Lift}(X \Rightarrow Y) = \frac{\text{Confidence}(X \Rightarrow Y)}{\text{Support}(Y)} = \frac{P(X \cup Y)}{P(X) \, P(Y)}$$
   * $\text{Lift} > 1$: Pozitif birliktelik (gerçekten birbirini tetikliyor).
   * $\text{Lift} = 1$: Tamamen bağımsız (tesadüf!).
   * $\text{Lift} < 1$: Negatif ilişki (ikame ürünler; biri alınınca diğeri alınmıyor).
* **Apriori İlkesi (Aşağı Doğru Kapalılık):** Bir öğe kümesi sık değilse (destek < eşik), onun **hiçbir üst kümesi** de sık olamaz! Bu budama ilkesi üstel arama uzayını dramatik biçimde küçültür.

---

## 11. Yapay Sinir Ağları ve Derin Öğrenme

### 11.1. Perceptron ve Çok Katmanlı Algılayıcı (MLP)
* **Yapay Nöron Modeli (*Banu Diri Slayt 35*):** Girişler ağırlıklarla çarpılıp eşik (bias) eklenir ve aktivasyon fonksiyonundan geçirilir:
  $$z = \sum_{i=1}^{n} w_i x_i + b, \qquad y = f(z)$$
* **Perceptron Öğrenme Kuralı:** Tahmin $y$ gerçek sınıf $t$'den farklıysa ağırlık güncellenir: $w_{\text{yeni}} = w_{\text{eski}} + \eta (t - y) x$.
* **Tek Katmanlı Perceptron'un Sınırı:** Yalnızca **doğrusal olarak ayrılabilen** problemleri (AND, OR) çözer; **XOR problemini çözemez!** Doğrusal olmayan sınırlar için araya gizli katmanlar eklenerek **Çok Katmanlı Algılayıcı (MLP)** kurulur.

### 11.2. Geri Yayılım (Backpropagation) Algoritması (*Banu Diri Slayt 37–38*)
1. **İleri Yayılım (Forward Pass):** Giriş katmanından gizli katmana ($z_i = f_1(\sum w_{ri} x_r)$) ve çıkış katmanına ($\hat{y}_j = f_2(\sum W_{ij} z_i)$) tahmin hesaplanır; kayıp $E = \frac{1}{2}\sum (t_j - \hat{y}_j)^2$ bulunur.
2. **Geri Yayılım (Backward Pass — Zincir Kuralı):** Çıkış hatası türevler aracılığıyla geriye katman katman taşınır:
   $$\delta_{2j} = (t_j - \hat{y}_j) f_2'(\text{net}_j), \qquad \delta_{1i} = f_1'(\text{net}_i) \sum_{j=1}^{m} W_{ij} \delta_{2j}$$
3. **Ağırlık Güncelleme (Gradyan İniş):**
   $$W_{ij}^{\text{yeni}} = W_{ij}^{\text{eski}} + \eta \, \delta_{2j} z_i, \qquad w_{ri}^{\text{yeni}} = w_{ri}^{\text{eski}} + \eta \, \delta_{1i} x_r$$

![YSA Aktivasyon Fonksiyonları ve Türevleri (Vanishing Gradient)](../assets/images/08_ysa_aktivasyon_ve_backprop.png)

* **Kaybolan Gradyan Sorunu (Vanishing Gradient):** Sigmoid'in türevi en fazla $0.25$'tir. 10 katmanlı bir ağda zincir kuralıyla $(0.25)^{10} \approx 10^{-6}$ olduğundan ilk katmanların ağırlıkları neredeyse hiç güncellenemez! **ReLU** ($f'(z)=1,\ z>0$) bu sorunu çözerek derin öğrenme devrimini mümkün kılmıştır; **Leaky ReLU** ise ReLU'daki "ölü nöron" ($z<0 \implies f'=0$) sorununu giderir.

### 11.3. Temel Derin Öğrenme Mimarileri (`ML 00 Bölüm 7`)

| Mimari | Türkçe | Temel Mekanizma | Başlıca Kullanım Alanı |
| :--- | :--- | :--- | :--- |
| **CNN** | Evrişimli Sinir Ağı | Evrişim filtreleri (Convolution) + Havuzlama (Pooling) ile uzamsal hiyerarşi (kenar→doku→nesne) | Görüntü sınıflandırma, nesne tespiti, tıbbi MR analizi |
| **RNN / LSTM / GRU** | Yinelemeli Sinir Ağı | Gizli durum ($h_t$) ile bellek tutar; LSTM **Unutma / Giriş / Çıkış kapıları** ile uzun vadeli bağımlılığı korur | Zaman serisi, konuşma tanıma, metin işleme |
| **Transformer** | Dönüştürücü | Öz-Dikkat (**Self-Attention**) mekanizması; tüm token'ları paralel işler | Büyük Dil Modelleri (GPT, BERT, Gemini, Claude) |
| **Autoencoder** | Otokodlayıcı | Kodlayıcı (darboğaz) + Kod Çözücü; denetimsiz sıkıştırma | Boyut indirgeme, gürültü temizleme, anomali tespiti |
| **GAN** | Üretici Çekişmeli Ağ | **Üretici (Generator)** vs **Ayırt Edici (Discriminator)** iki ağın sıfır toplamlı oyunu | Gerçekçi görüntü/sentetik veri üretimi, süper çözünürlük |

---

## 12. Model Değerlendirme, Çapraz Doğrulama ve Bias–Variance Ödünleşimi

### 12.1. Genelleme Hatasının Matematiksel Ayrışımı
$$\mathbb{E}\Big[(y - \hat{f}(x))^2\Big] = \underbrace{\text{Bias}\big[\hat{f}(x)\big]^2}_{\text{Yetersiz Öğrenme}} + \underbrace{\text{Var}\big[\hat{f}(x)\big]}_{\text{Aşırı Öğrenme}} + \underbrace{\sigma^2}_{\text{İndirgenemez Gürültü}}$$

* **Underfitting (Yüksek Bias, Düşük Varyans):** Model aşırı basittir; **hem eğitim hem test hatası yüksektir**. *(Çözüm: Daha karmaşık model, yeni özellikler eklemek, düzenlileştirmeyi azaltmak.)*
* **Overfitting (Düşük Bias, Yüksek Varyans):** Model eğitim verisindeki gürültüyü bile ezberlemiştir; **eğitim hatası çok düşük, test hatası çok yüksektir!** *(Çözüm: Daha fazla veri, düzenlileştirme L1/L2/Dropout, budama, Bagging/Random Forest, erken durdurma — Early Stopping, özellik azaltma.)*

![Bias-Variance Ödünleşimi, Karmaşıklık Matrisi ve ROC-AUC](../assets/images/04_bias_variance_ve_overfitting.png)

### 12.2. K-Katlı Çapraz Doğrulama (K-Fold Cross-Validation — `Banu Diri Slayt 41`)
Veri seti eşit boyutlu $K$ parçaya (katmana — tipik $K=5$ veya $K=10$) bölünür. Her turda $1$ parça test, $K-1$ parça eğitim için kullanılır; bu işlem $K$ kez tekrarlanır ve $K$ skorun ortalaması alınır. *(Sınıf dengesizliğinde sınıf oranlarını her katmanda koruyan **Stratified K-Fold** şarttır!)*

### 12.3. Sınıflandırma ve Regresyon Başarım Metrikleri

| Metrik | Formül | Ne Zaman Kritik? |
| :--- | :--- | :--- |
| **Doğruluk (Accuracy)** | $\dfrac{TP + TN}{TP + TN + FP + FN}$ | Yalnızca **dengeli sınıflarda**! %99 sağlam / %1 kanser verisinde herkese "sağlam" diyen aptal model %99 doğruluk alır (**Doğruluk Paradoksu!**). |
| **Kesinlik (Precision)** | $\dfrac{TP}{TP + FP}$ | **Yanlış Pozitif (FP) maliyeti yüksekse** (ör. önemli iş e-postasını spam'a düşürmemek, masum kişiyi suçlamamak). |
| **Duyarlılık (Recall / TPR)** | $\dfrac{TP}{TP + FN}$ | **Yanlış Negatif (FN) maliyeti ölümcülse** (ör. kanser taraması, yangın alarmı, banka dolandırıcılığı kaçırmamak!). |
| **Özgüllük (Specificity / TNR)** | $\dfrac{TN}{TN + FP}$ | Negatif sınıfı doğru yakalama oranı (FPR $= 1 - \text{Specificity}$). |
| **F1-Skoru** | $2 \cdot \dfrac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$ | Precision ve Recall'un **harmonik ortalaması**; dengesiz sınıflarda en dengeli tek özet skordur. |
| **ROC–AUC** | Tüm eşiklerde TPR vs FPR eğrisi altı alan | Eşik değerinden bağımsız sınıf ayrıştırma gücü ($0.5 =$ rastgele, $1.0 =$ kusursuz). |
| **Regresyon Metrikleri** | $\text{MSE} = \frac{1}{N}\sum(y-\hat{y})^2$, $\text{RMSE} = \sqrt{\text{MSE}}$, $\text{MAE} = \frac{1}{N}\sum|y-\hat{y}|$, $R^2 = 1 - \frac{\sum(y-\hat{y})^2}{\sum(y-\bar{y})^2}$ | RMSE büyük hataları ağır cezalandırır; MAE aykırı değerlere daha dirençlidir; $R^2$ açıklanan varyans oranıdır. |

---

## 13. Algoritmalar Arası Master Karşılaştırma Tablosu

| Algoritma | Tür | Ölçekleme Gerekir mi? | Aykırı Değere Direnç | Yorumlanabilirlik | Güçlü Yönü | Zayıf Yönü |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Doğrusal / Lojistik Reg.** | Denetimli | Evet *(reg. ile)* | Düşük | Çok Yüksek | Hızlı, katsayılar net yorumlanır | Doğrusal olmayan ilişkileri kaçırır |
| **Karar Ağacı (ID3/C4.5/CART)** | Denetimli | **Hayır** | Yüksek | **Çok Yüksek** | Doğrudan kural çıkarır, karma veri tipleri | Overfitting eğilimi, veri değişimine hassas |
| **Rassal Orman (RF)** | Denetimli | **Hayır** | Çok Yüksek | Orta | Tablo verisinde üstün başarı, düşük varyans | Büyük bellek, yavaş gerçek zamanlı tahmin |
| **KNN** | Denetimli | **EVET (Şart)** | Düşük ($k$ küçükse) | Orta | Eğitim maliyeti 0, basit | Testte yavaş $O(Nd)$, Boyut Laneti |
| **SVM (RBF / Linear)** | Denetimli | **EVET (Şart)** | Orta/Yüksek | Düşük | Yüksek boyutta güçlü, global optimum | Çok büyük veri setlerinde ($N>10^5$) eğitim yavaş |
| **Naive Bayes** | Denetimli | **Hayır** | Yüksek | Yüksek | Aşırı hızlı, az veride ve metinde çok güçlü | Özellik bağımsızlık varsayımı çoğu zaman ihlal edilir |
| **K-Means** | Denetimsiz | **EVET (Şart)** | Çok Düşük | Yüksek | Hızlı ve ölçeklenebilir | $K$ seçimi, sadece küresel kümeler |
| **YSA / Derin Öğrenme** | Çoğunlukla Denetimli | **EVET (Şart)** | Orta | **Çok Düşük (Kara Kutu)** | Görüntü/ses/metinde rakipsiz | Dev veri + GPU ihtiyacı, açıklanabilirlik zayıf |

---

⬅️ [Bölüm 2: Yapay Zekâya Giriş](02-yapay-zekaya-giris.md) | 🏠 [Ana Sayfa](../README.md) | ➡️ [Bölüm 4: Genetik Algoritmalar (30–40 Puan — Kritik!)](04-genetik-algoritmalar.md)
