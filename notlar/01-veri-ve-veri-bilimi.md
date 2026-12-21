# 📘 Bölüm 1: Veri, Veri Bilimi, Ön İşleme ve Uzaklık Metrikleri

> **🎯 Sınav Kapsamı ve Ağırlık Notu:** Bu bölüm; ders notlarındaki **Veri**, **Veri Bilimi (Data Science)**, **Verilerin Sayısallaştırılması** ve **Uzaklık/Benzerlik Ölçütleri** başlıklarını en derin akademik ve matematiksel boyutuyla kapsar. Sınav notunda belirtildiği üzere *"1 tane belki veri bilimi"* ve yorum ağırlıklı kavramsal/analitik sorular özellikle **ölçekleme-algoritma ilişkisi, eksik/aykırı veri stratejileri, boyut laneti ve uzaklık metriği seçimi** üzerinden sorulmaktadır.
>
> **📚 Birincil Kaynaklar:** `ML 00 Makine Öğrenmesi Ders Notu` (Bölüm 1–3), `Makina_Ogrenmesi 2` (Doç. Dr. Banu Diri — Verilerin Sayısallaştırılması), [Maarten Grootendorst — 9 Distance Measures in Data Science](https://www.maartengrootendorst.com/blog/distances/), CRISP-DM Standardı, Rubin (1976) Eksik Veri Teorisi, Aggarwal, Hinneburg & Keim (2001).

---

## 📑 İçindekiler

1. [Veri (Data) Kavramı ve DIKW Bilgi Hiyerarşisi](#1-veri-data-kavramı-ve-dikw-bilgi-hiyerarşisi)
2. [Veri Türleri ve İstatistiksel Ölçekler (NOIR)](#2-veri-türleri-ve-istatistiksel-ölçekler-noir)
3. [Büyük Veri (Big Data) ve 5V (+7V) Bileşenleri](#3-büyük-veri-big-data-ve-5v-7v-bileşenleri)
4. [Veri Bilimi (Data Science) ve CRISP-DM Yaşam Döngüsü](#4-veri-bilimi-data-science-ve-crisp-dm-yaşam-döngüsü)
5. [Verilerin Sayısallaştırılması (Görüntü, Metin, Video, Ses)](#5-verilerin-sayısallaştırılması-görüntü-metin-video-ses)
6. [Veri Ön İşleme (Data Preprocessing): Derin Teknik Rehber](#6-veri-ön-işleme-data-preprocessing-derin-teknik-rehber)
7. [Veri Biliminde 9 Temel Uzaklık ve Benzerlik Ölçütü (Maarten Grootendorst)](#7-veri-biliminde-9-temel-uzaklık-ve-benzerlik-ölçütü-maarten-grootendorst)
8. [Boyut Laneti (Curse of Dimensionality) ve Mesafe Konsantrasyonu](#8-boyut-laneti-curse-of-dimensionality-ve-mesafe-konsantrasyonu)
9. [İleri Düzey Uzaklık Ölçütleri (Mahalanobis, Canberra, Bray-Curtis, KL-Divergence)](#9-i̇leri-düzey-uzaklık-ölçütleri-mahalanobis-canberra-bray-curtis-kl-divergence)
10. [Özet Karar Matrisi: Hangi Problemde Hangi Metrik?](#10-özet-karar-matrisi-hangi-problemde-hangi-metrik)

---

## 1. Veri (Data) Kavramı ve DIKW Bilgi Hiyerarşisi

**Veri (Data)**, gözlem, ölçüm, deney veya kayıt yoluyla elde edilen, henüz bağlamlandırılmamış, işlenmemiş ham semboller (sayılar, metinler, pikseller, sinyaller) bütünüdür. Makine öğrenmesi ve yapay zekâ sistemlerinin yakıtıdır; ancak ham veri tek başına anlam taşımaz.

Bilgi yönetiminde ve veri biliminde ham verinin karar mekanizmasına dönüşümü **DIKW Piramidi** (*Data – Information – Knowledge – Wisdom*) ile modellenir:

![Veri Bilimi Temelleri: DIKW Piramidi, NOIR Ölçekleri ve IQR Aykırı Değer Analizi](../assets/images/01_dikw_ve_veri_olcekleri.png)

| Katman | Türkçe Karşılık | Temel Soru | Tanım ve Dönüşüm Mekanizması | Somut Tıbbi Örnek |
| :--- | :--- | :--- | :--- | :--- |
| **Data** | Veri | *Ne ölçüldü?* | Ham, bağlamsız sayı veya sembol. | `38.9`, `145`, `18000` |
| **Information** | Enformasyon | *Kim, ne, nerede, ne zaman?* | Veriye bağlam, birim ve yapı kazandırılmış hâli. | Hasta A'nın vücut ısısı `38.9°C`, sistolik tansiyonu `145 mmHg`, lökosit sayısı `18.000/µL`. |
| **Knowledge** | Bilgi | *Nasıl ve neden?* | Enformasyon parçaları arasındaki örüntü, kural ve nedensel ilişki. | Yüksek ateş ($>38^\circ\text{C}$) + lökositoz ($>11.000/\mu\text{L}$) kombinasyonu yüksek olasılıkla bakteriyel enfeksiyona işaret eder. |
| **Wisdom** | Bilgelik | *Ne yapılmalı?* | Bilginin etik, maliyet, risk ve deneyimle birleştirilerek stratejik karara dönüştürülmesi. | Hastanın böbrek fonksiyonu ve alerji geçmişi kontrol edilerek hedefe yönelik geniş spektrumlu antibiyotik protokolünün başlatılması. |

> **💡 Yorum Sorusu İpucu:** *"Veri çokluğu neden otomatik olarak bilgi üretmez?"*
> Çünkü ham veri gürültü, eksik değer, tutarsızlık ve bağlam eksikliği barındırır (**Garbage In, Garbage Out — GIGO**). Veri temizlenmeden, uygun biçimde temsil edilmeden ve istatistiksel/algoritmik olarak modellenmeden DIKW piramidinde yukarı tırmanamaz.

---

## 2. Veri Türleri ve İstatistiksel Ölçekler (NOIR)

### 2.1. Yapısal Biçimine Göre Veri

1. **Yapısal Veri (Structured Data):** Sabit şemaya sahip, satır–sütun (tablo) formatında saklanan verilerdir (SQL ilişkisel veritabanları, CSV, Excel). Makine öğrenmesi modellerine doğrudan beslenmeye en yakın biçimdir.
2. **Yarı-Yapısal Veri (Semi-Structured Data):** Katı tablo şemasına uymasa da hiyerarşik etiket veya anahtar-değer yapısına sahiptir (**JSON, XML, YAML, HTML, sunucu logları**).
3. **Yapısal Olmayan Veri (Unstructured Data):** Önceden tanımlanmış veri modeli yoktur; dünyadaki verinin yaklaşık %80'inden fazlasını oluşturur (**serbest metinler, görüntüler, ses kayıtları, videolar, MR/BT taramaları**). Makine öğrenmesinde kullanılmadan önce **sayısallaştırma (vectorization / embedding)** işlemine tabi tutulur.

### 2.2. İstatistiksel Niteliğine Göre Veri ve NOIR Ölçekleri

S. S. Stevens (1946) tarafından tanımlanan **NOIR ölçekleri**, bir değişkene hangi matematiksel işlemlerin, merkezi eğilim ölçülerinin ve uzaklık metriklerinin uygulanabileceğini belirler:

| Ölçek Türü | Üst Sınıf | Sıralama? | Eşit Aralık? | Mutlak Sıfır? | Geçerli İşlemler & İstatistik | Örnekler | ML Kodlama / Metrik Uyumu |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **Nominal** *(Sınıflama)* | Nitel (Kategorik) | ❌ | ❌ | ❌ | $=, \neq$, Frekans, **Mod** | Kan grubu (`A, B, AB, 0`), Şehir, Renk | One-Hot Encoding; Hamming / Jaccard |
| **Ordinal** *(Sıralama)* | Nitel (Kategorik) | ✅ | ❌ | ❌ | $=, \neq, <, >$, Mod, **Medyan**, Çeyrekler | Eğitim (`İlk < Orta < Lisans`), Likert (`1–5`), Kredi notu | Ordinal Encoding; Spearman korelasyonu |
| **Interval** *(Aralık)* | Nicel (Sayısal) | ✅ | ✅ | ❌ *(Keyfi 0)* | $+, -$, **Aritmetik Ortalama**, Std. Sapma | Sıcaklık (`°C`, `°F`), Takvim yılı, IQ skoru | Standardizasyon; Öklid / Manhattan |
| **Ratio** *(Oran)* | Nicel (Sayısal) | ✅ | ✅ | ✅ *(Gerçek 0)* | $+, -, \times, \div$, **Geometrik Ort.**, Varyasyon Katsayısı | Yaş, Maaş, Boy, Ağırlık, Sıcaklık (`Kelvin`), Hız | Min-Max / Z-Score / Log dönüşüm; tüm normlar |

> **⚠️ Kritik Kavramsal Tuzak (Interval vs Ratio):**
> *20°C hava, 10°C havadan "iki kat daha sıcak" değildir!* Çünkü Celsius ölçeğinde `0°C` ısının mutlak yokluğunu ifade etmez (suyun donma noktasıdır; mutlak sıfır $-273.15^\circ\text{C} = 0\text{ K}$'dir). Buna karşılık `20 kg` kütle, `10 kg` kütlenin tam iki katıdır çünkü kütle **Ratio (Oran)** ölçeğindedir. Benzer şekilde nominal bir değişkene (`İstanbul=1, Ankara=2, İzmir=3`) doğrudan Label Encoding uygulamak, modele yapay bir `"İzmir > Ankara > İstanbul"` ve `"İstanbul + Ankara = İzmir"` ilişkisi dayatarak doğrusal ve mesafe tabanlı modelleri bozar!

### 2.3. Nicel Verilerde Kesikli vs Sürekli Ayrımı

* **Kesikli (Discrete) Veri:** Sayılabilir tam değerler alır; iki değer arasında sonsuz ara değer bulunmaz (ör. bir müşterinin yaptığı işlem sayısı: `0, 1, 2, ...`, sınıftaki öğrenci sayısı).
* **Sürekli (Continuous) Veri:** Belirli bir reel aralıkta sonsuz hassasiyette değer alabilir (ör. sıcaklık `23.471°C`, ağırlık, tepki süresi).

---

## 3. Büyük Veri (Big Data) ve 5V (+7V) Bileşenleri

Geleneksel ilişkisel veritabanlarının ve tek makineli sistemlerin depolama/işleme sınırlarını aşan veri ekosistemini tanımlamak için **5V** (genişletilmiş hâliyle **7V**) çerçevesi kullanılır:

1. **Volume (Hacim):** Terabayt, Petabayt ve Zettabayt ölçeğindeki devasa veri büyüklüğü (IoT sensörleri, sosyal medya, genomik diziler). Dağıtık depolama (HDFS, bulut nesne depolama) gerektirir.
2. **Velocity (Hız):** Verinin üretim, akış ve işlenme hızı. Gerçek zamanlı (real-time / streaming) dolandırıcılık tespiti, otonom araç lidar akışı (Kafka, Flink, Spark Streaming).
3. **Variety (Çeşitlilik):** Yapısal, yarı-yapısal ve yapısal olmayan verilerin bir arada bulunması (tablo + metin + görüntü + sensör + graf).
4. **Veracity (Doğruluk / Güvenilirlik):** Verideki belirsizlik, gürültü, eksiklik, sahte kayıtlar ve kalite düzeyi. *Hacim ne kadar büyük olursa olsun veracity düşükse model çöp üretir.*
5. **Value (Değer):** Veriden anlamlı iş, bilim veya toplumsal fayda çıkarılabilmesi. Diğer 4V maliyet, Value ise getiridir.
6. *(Ek)* **Variability (Değişkenlik):** Veri akışının zamana/mevsime/bağlama göre anlam ve yoğunluk değiştirmesi (**Concept Drift / Data Drift**).
7. *(Ek)* **Visualization (Görselleştirme):** Karmaşık çok boyutlu örüntülerin insan karar vericiler için anlaşılır biçimde sunulması.

---

## 4. Veri Bilimi (Data Science) ve CRISP-DM Yaşam Döngüsü

**Veri Bilimi**, ham veriden eyleme geçirilebilir içgörü ve öngörü modelleri üretmek için üç ana sütunu birleştirir:
1. **Matematik & İstatistik** (olasılık, hipotez testi, lineer cebir, optimizasyon),
2. **Bilgisayar Bilimleri & Mühendislik** (algoritmalar, programlama, dağıtık sistemler, veritabanları),
3. **Alan Uzmanlığı (Domain Knowledge)** (sağlık, finans, üretim, e-ticaret problemini doğru tanımlama).

### 4.1. İlgili Disiplinlerin Net Ayrımı

| Kavram | Temel Odak | Temel Soru | Tipik Çıktı |
| :--- | :--- | :--- | :--- |
| **Veri Mühendisliği (Data Engineering)** | Veri boru hatları (ETL/ELT), depolama, ölçeklenebilir altyapı | *Veriyi güvenilir ve hızlı nasıl taşırız?* | Data Warehouse, Data Lake, Streaming Pipeline |
| **Veri Analitiği (Data Analytics)** | Geçmiş ve mevcut veriyi raporlama, KPI takibi | *Ne oldu ve neden oldu?* | Dashboard, SQL raporu, A/B testi |
| **Veri Madenciliği (Data Mining)** | Büyük veri yığınlarından gizli örüntü, küme ve birliktelik keşfi | *Veride hangi gizli kurallar var?* | Sepet kuralları, müşteri segmentleri, anomaliler |
| **Veri Bilimi (Data Science)** | Uçtan uca problem tanımı, keşif, ML modelleme ve karar optimizasyonu | *Gelecekte ne olacak ve ne yapmalıyız?* | Tahmin/öneri modelleri, bilimsel bulgu, üretim servisi |

### 4.2. CRISP-DM (Cross-Industry Standard Process for Data Mining)

Endüstride ve akademik ders notlarında veri bilimi projelerinin standart döngüsü **CRISP-DM**'in 6 yinelemeli (iteratif) aşamasıdır:

```mermaid
flowchart LR
    A["1. İş Anlama<br/>(Business Understanding)"] <--> B["2. Veri Anlama<br/>(Data Understanding)"]
    B <--> C["3. Veri Hazırlama<br/>(Data Preparation)<br/>~%60-80 Efor"]
    C <--> D["4. Modelleme<br/>(Modeling)"]
    D --> E["5. Değerlendirme<br/>(Evaluation)"]
    E -->|"İş hedefini karşılamıyor"| A
    E -->|"Başarılı"| F["6. Dağıtım & İzleme<br/>(Deployment & Monitoring)"]
    F -.->|"Concept Drift / Yeni Veri"| A
```

1. **İş Anlama (Business Understanding):** Problemin iş hedefi ve başarı ölçütü belirlenir (ör. *"Müşteri kaybını %15 azaltmak"* — bu bir sınıflandırma mı, regresyon mu, kümeleme mi?).
2. **Veri Anlama (Data Understanding):** Veri toplanır, keşifsel veri analizi (**EDA — Exploratory Data Analysis**) yapılır; dağılımlar, korelasyonlar, sınıf dengesizliği, eksik ve aykırı değerler incelenir.
3. **Veri Hazırlama (Data Preparation):** Projelerin **%60–%80 zamanını** alan en kritik aşamadır. Temizleme, eksik veri atama, aykırı değer işleme, özellik mühendisliği (*Feature Engineering*), kodlama ve ölçekleme burada yapılır.
4. **Modelleme (Modeling):** Problem tipine uygun algoritmalar seçilir, hiperparametre optimizasyonu ve çapraz doğrulama (*Cross-Validation*) ile eğitilir.
5. **Değerlendirme (Evaluation):** Model yalnızca teknik metriklerle (F1, AUC, RMSE) değil, iş hedefleri, adalet (fairness), açıklanabilirlik ve hata maliyetleriyle (FP vs FN maliyeti) sınanır.
6. **Dağıtım ve İzleme (Deployment):** Model canlı sisteme (API/batch) alınır ve zamanla veri dağılımının değişmesine (**Data Drift / Concept Drift**) karşı sürekli izlenir.

---

## 5. Verilerin Sayısallaştırılması (Görüntü, Metin, Video, Ses)

*Doç. Dr. Banu Diri (`Makina_Ogrenmesi 2`, Slayt 16–17)* ders notunda vurgulandığı gibi, makine öğrenmesi algoritmaları matematiksel vektörler ve matrisler üzerinde çalışır; dolayısıyla her ham medya türü sayısal bir **özellik vektörüne ($\mathbf{x} \in \mathbb{R}^d$)** dönüştürülmelidir:

| Veri Türü | Sayısallaştırma Mekanizması | Matematiksel Temsil |
| :--- | :--- | :--- |
| **Gri Tonlamalı Resim** | Her piksel `0` (siyah) ile `255` (beyaz) arası ışık yoğunluğu ile kodlanır. | $H \times W$ boyutunda 2B matris (düzleştirilirse $d = H \cdot W$ boyutlu vektör). |
| **Renkli Resim (RGB)** | Her piksel Kırmızı (R), Yeşil (G), Mavi (B) olmak üzere 3 kanalda `0–255` değer alır. | $H \times W \times 3$ boyutunda 3B tensör. |
| **İkili (Binary) Desen** *(Ders Örneği)* | 10 satır × 6 sütunluk `"2"` rakamı görüntüsü 0 ve 1'lerle kodlanır. | $10 \times 6 = 60$ uzunluğunda ikili vektör $\mathbf{x} \in \{0,1\}^{60}$. 10 rakam × 10 font = $100 \times 60$ veri matrisi! |
| **Metin (Text)** | Harf, hece, kelime veya alt-kelime (token) frekansları ya da anlamsal gömme vektörleri. | **Bag-of-Words (BoW)**, **TF-IDF**, **Word2Vec / BERT Embeddings** ($\mathbf{x} \in \mathbb{R}^{768}$). |
| **Hareketli Görüntü (Video)** | Görüntü karelerinin zaman ekseni boyunca sıralanması (FPS). | $T \times H \times W \times 3$ boyutunda 4B tensör. |
| **Ses (Audio)** | Ses dalgasının zamana göre genlik örneklemesi (ör. 16 kHz) ve frekans spektrumu. | 1B zaman serisi, **FFT (Hızlı Fourier Dönüşümü)**, **Spektrogram** veya **MFCC** katsayıları. |

### Metin Sayısallaştırmada TF-IDF Formülü

Salt kelime sayısı (*Bag-of-Words*) uzun belgeleri ve `"ve, bir, ile"` gibi anlamsız kelimeleri şişirir. **TF-IDF** (*Term Frequency – Inverse Document Frequency*), bir kelimenin belirli bir belgedeki önemini tüm derlemdeki nadirliği ile ağırlıklandırır:

$$\text{TF}(t, d) = \frac{f_{t,d}}{\sum_{t' \in d} f_{t',d}}, \qquad \text{IDF}(t, D) = \log \left( \frac{|D|}{1 + |\{d \in D : t \in d\}|} \right)$$

$$\text{TF-IDF}(t, d, D) = \text{TF}(t, d) \times \text{IDF}(t, D)$$

---

## 6. Veri Ön İşleme (Data Preprocessing): Derin Teknik Rehber

### 6.1. Eksik Veri (Missing Data) ve Rubin Mekanizmaları

Donald Rubin (1976) eksik verilerin oluşma biçimini üç mekanizmaya ayırır; **yanlış strateji seçimi modelde ciddi yanlılık (bias) doğurur**:

1. **MCAR (Missing Completely at Random — Tamamen Rastgele Eksik):** Bir değerin eksik olma olasılığı ne gözlenen ne de gözlenmeyen değerlere bağlıdır (ör. anket kâğıdına kahve dökülmesi). *Satır silme yanlılık yaratmaz, yalnızca örneklem gücünü azaltır.*
2. **MAR (Missing at Random — Rastgele Eksik):** Eksiklik, **gözlenen başka bir değişkene** bağlıdır, eksik değerin kendisine değil (ör. genç kullanıcıların gelir alanını daha sık boş bırakması — yaş gözlenmektedir). *Satır silmek yanlılık üretir; gözlenen değişkenleri kullanan KNN/MICE/Regresyon ataması tutarlı sonuç verir.*
3. **MNAR (Missing Not at Random — Rastgele Olmayan Eksik):** Eksiklik bizzat **eksik olan değerin kendisine** bağlıdır (ör. çok yüksek gelirli kişilerin gelirini gizlemesi veya ağır hastaların kontrol randevusuna gelememesi). *Standart atama yöntemleri dahi yanlı kalır; eksikliği gösteren ek bir ikili sütun (`is_missing` bayrağı) eklemek ve alan bilgisiyle modellemek gerekir.*

#### Eksik Veri Doldurma (Imputation) Yöntemleri
* **Silme (Listwise/Pairwise Deletion):** Sadece MCAR durumunda ve kayıp oranı çok düşükse ($<\%5$).
* **Tek Değişkenli Atama:** Normal dağılımda **Ortalama (Mean)**, çarpık/aykırı değerli dağılımda **Medyan (Median)**, kategorik veride **Mod (Mode)**. *Dezavantajı:* Varyansı yapay olarak daraltır ve değişkenler arası korelasyonu bozar.
* **Çok Değişkenli / Model Tabanlı Atama:** **KNN Imputer** (en yakın $k$ komşunun ortalaması) veya **MICE** (*Multivariate Imputation by Chained Equations* — diğer sütunlardan regresyonla yinelemeli tahmin).

### 6.2. Aykırı Değerler (Outliers)

Verinin genel dağılımından belirgin biçimde sapan gözlemlerdir.

1. **IQR (Çeyrekler Arası Aralık) Yöntemi — Dağılımdan Bağımsız (Non-Parametrik):**
   $$\text{IQR} = Q_3 - Q_1, \qquad \text{Alt Sınır} = Q_1 - 1.5 \cdot \text{IQR}, \qquad \text{Üst Sınır} = Q_3 + 1.5 \cdot \text{IQR}$$
   Bu sınırların dışındaki noktalar aykırı değer kabul edilir. Çarpık dağılımlarda Z-skorundan çok daha güvenilirdir.

2. **Z-Skoru Yöntemi — Normal Dağılım Varsayımı:**
   $$z_i = \frac{x_i - \mu}{\sigma}, \qquad |z_i| > 3 \implies \text{Aykırı Değer}$$
   *Tuzak (Maskeleme Etkisi):* Aşırı uç değerler $\mu$ ve $\sigma$'yı şişirerek kendilerini gizleyebilir. Bu yüzden çok kirli verilerde medyan ve MAD (*Median Absolute Deviation*) kullanan **Modifiye Z-Skoru** tercih edilir.

3. **Aykırı Değer Her Zaman Silinmeli midir?**
   **HAYIR!** İki duruma ayrılır:
   * *Ölçüm/Giriş Hatası* (ör. insan yaşı `= 245`): Düzeltilmeli veya çıkarılmalıdır.
   * *Gerçek Nadir Olay* (ör. kredi kartı dolandırıcılığı, nadir tümör, sunucu siber saldırısı): Silinirse modelin asıl hedefi yok edilmiş olur! Bu durumda **Winsorization (kırpma)**, **log dönüşümü** veya aykırı değerlere dirençli modeller (ağaç tabanlı modeller, Huber kaybı) kullanılır.

### 6.3. Özellik Ölçekleme (Feature Scaling)

Özellikler farklı birimlerde olduğunda (ör. `Yaş: 20–60` vs `Maaş: 20.000–200.000 TL`), ölçeği büyük olan değişken uzaklık hesaplamalarını ve gradyan güncellemelerini tamamen domine eder.

| Yöntem | Formül | Çıktı Özelliği | Aykırı Değerlere Direnç | Ne Zaman Kullanılır? |
| :--- | :--- | :--- | :---: | :--- |
| **Min-Max Normalizasyon** | $x' = \dfrac{x - x_{\min}}{x_{\max} - x_{\min}}$ | $[0, 1]$ aralığına sıkıştırır | ❌ Çok hassas | Görüntü pikselleri, YSA girişleri, sınırlı dağılımlar |
| **Z-Skoru Standardizasyon** | $x' = \dfrac{x - \mu}{\sigma}$ | $\mu' = 0,\ \sigma' = 1$ | ⚠️ Orta | PCA, LDA, SVM, Lojistik Regresyon, K-Means, KNN |
| **Robust Scaler** | $x' = \dfrac{x - \text{Medyan}}{\text{IQR}}$ | Medyan = 0, IQR = 1 | ✅ Çok dirençli | Güçlü aykırı değerler içeren çarpık finansal/sensör verileri |

> **🔥 SINAVDA ÇOK SORULAN YORUM:**
> * **Ölçeklemeye DUYARLI algoritmalar:** KNN, K-Means, SVM, PCA, LDA, Yapay Sinir Ağları (Gradyan İniş), L1/L2 Düzenlileştirmeli (Ridge/Lasso) Regresyon.
> * **Ölçeklemeye DUYARSIZ algoritmalar:** Karar Ağaçları (ID3, C4.5, CART), Rassal Orman (Random Forest), Gradient Boosting (XGBoost/LightGBM), Naive Bayes. *(Neden? Çünkü karar ağaçları özellikleri tek tek eşik değerleriyle $x_j \le t$ şeklinde böler; bir sütunu 1000 ile çarpmak sıralamayı ve bilgi kazancını değiştirmez!)*
>
> **🚨 Veri Sızıntısı (Data Leakage) Altın Kuralı:**
> Ölçekleyici (`StandardScaler`) ve eksik veri doldurucu (`SimpleImputer`) **ASLA tüm veri seti üzerinde `fit` edilmez!** Veri önce Eğitim/Test olarak bölünür; $\mu, \sigma, x_{\min}, x_{\max}$ **yalnızca eğitim setinden** öğrenilir (`fit_transform(X_train)`), test setine aynı parametreler uygulanır (`transform(X_test)`). Aksi hâlde test setinin istatistiksel bilgisi eğitime sızar ve model gerçek hayatta olduğundan daha başarılı görünür.

### 6.4. Kategorik Değişken Kodlama (Encoding)

* **One-Hot Encoding:** $k$ kategorili nominal değişkeni $k$ adet ikili (`0/1`) sütuna açar. Doğrusal modellerde tam çoklu doğrusallığı (*Dummy Variable Trap*) önlemek için $k-1$ sütun bırakılabilir. *Sorunu:* Çok yüksek kardinaliteli sütunlarda (ör. 10.000 posta kodu) boyut patlamasına ve seyreklik (sparsity) sorununa yol açar.
* **Label / Ordinal Encoding:** Kategorilere `0, 1, 2, ...` tam sayıları atar. Yalnızca **Ordinal** verilerde veya ağaç tabanlı modellerde kullanılmalıdır.

---

## 7. Veri Biliminde 9 Temel Uzaklık ve Benzerlik Ölçütü (Maarten Grootendorst)

*Kaynak: [Maarten Grootendorst — 9 Distance Measures in Data Science](https://www.maartengrootendorst.com/blog/distances/) ve `ML 00` KNN/Kümeleme bölümleri.*

KNN, K-Means, HDBSCAN, UMAP, öneri sistemleri ve metin madenciliği gibi pek çok denetimli ve denetimsiz algoritmanın kalbinde **iki veri noktası arasındaki uzaklık/benzerlik ölçümü** yatar. Yanlış uzaklık metriği seçimi, doğru algoritmayı bile başarısız kılar.

### 7.1. Matematiksel Metrik Uzay Aksiyomları

Bir $d(x, y)$ fonksiyonunun matematiksel anlamda gerçek bir **uzaklık metriği (metric)** olabilmesi için dört aksiyomu sağlaması gerekir:
1. **Negatif Olmama:** $d(x, y) \ge 0$
2. **Özdeşlik (Sıfır Vektörü):** $d(x, y) = 0 \iff x = y$
3. **Simetri:** $d(x, y) = d(y, x)$
4. **Üçgen Eşitsizliği (Triangle Inequality):** $d(x, z) \le d(x, y) + d(y, z)$ *(iki nokta arasındaki en kısa yol doğrudan çizgidir)*.

*(Not: Kosinüs uzaklığı $1 - \cos(\theta)$ üçgen eşitsizliğini her zaman sağlamadığı için gerçek metrik değil, yarı-metriktir; ancak açısal mesafe $\arccos(\cos\theta)/\pi$ gerçek bir metriktir.)*

![Uzaklık Metriklerinin Geometrisi: Minkowski Birim Çemberleri, Öklid vs Kosinüs ve Boyut Laneti](../assets/images/02_uzaklik_metrikleri_geometrisi.png)

---

### 7.2. Dokuz Temel Ölçütün Derin Analizi

#### 1. Öklid Uzaklığı (Euclidean Distance — $L_2$ Normu)
İki nokta arasındaki kuş uçuşu (düz çizgi) mesafedir; Pisagor teoreminin $n$-boyutlu genellemesidir:

$$d_{\text{Öklid}}(\mathbf{x}, \mathbf{y}) = \sqrt{\sum_{i=1}^{n} (x_i - y_i)^2} = \|\mathbf{x} - \mathbf{y}\|_2$$

* **Sayısal Örnek:** $\mathbf{x} = (1, 2)$, $\mathbf{y} = (4, 6) \implies d = \sqrt{(1-4)^2 + (2-6)^2} = \sqrt{9 + 16} = \mathbf{5}$.
* **Kullanım Alanları:** Düşük boyutlu sürekli sayısal verilerde ve vektör büyüklüğünün (magnitude) önemli olduğu durumlarda (ör. fiziksel koordinatlar, düşük boyutlu KNN, K-Means, HDBSCAN). Sezgiseldir ve uygulanması kolaydır.
* **Dezavantajları (Grootendorst):**
  1. **Ölçek değişmez (scale-invariant) değildir:** Özellik birimleri farklıysa büyük ölçekli öznitelik mesafeyi domine eder; öncesinde mutlaka normalizasyon/standardizasyon şarttır.
  2. **Boyut lanetinden (Curse of Dimensionality) ağır etkilenir:** Boyut arttıkça noktalar arası Öklid uzaklıkları birbirine yaklaşarak ayırt ediciliğini yitirir.
  3. Farkların karesini aldığı için **aykırı değerlere (outliers)** aşırı duyarlıdır.

---

#### 2. Kosinüs Benzerliği ve Uzaklığı (Cosine Similarity)
İki vektör arasındaki **açının kosinüsünü** ölçer; birim uzunluğa normalize edilmiş vektörlerin iç çarpımına eşittir:

$$\text{CosineSim}(\mathbf{x}, \mathbf{y}) = \cos(\theta) = \frac{\mathbf{x} \cdot \mathbf{y}}{\|\mathbf{x}\|_2 \|\mathbf{y}\|_2} = \frac{\sum_{i=1}^{n} x_i y_i}{\sqrt{\sum_{i=1}^{n} x_i^2} \sqrt{\sum_{i=1}^{n} y_i^2}} \in [-1, 1]$$

$$\text{CosineDist}(\mathbf{x}, \mathbf{y}) = 1 - \text{CosineSim}(\mathbf{x}, \mathbf{y})$$

* $\cos(\theta) = +1$: Aynı yön ($\theta = 0^\circ$, tam benzer).
* $\cos(\theta) = 0$: Dik ($\theta = 90^\circ$, ilişkisiz/ortogonal).
* $\cos(\theta) = -1$: Zıt yön ($\theta = 180^\circ$, tam zıt).
* **Sayısal Örnek (Yön vs Büyüklük Farkı):** $\mathbf{A} = (1, 2)$, $\mathbf{B} = (3, 6)$ olsun. $\mathbf{B} = 3\mathbf{A}$ olduğundan $\text{CosineSim}(\mathbf{A}, \mathbf{B}) = \frac{3 + 12}{\sqrt{5}\sqrt{45}} = \frac{15}{15} = \mathbf{1.0}$ (tam benzer!), oysa Öklid uzaklıkları $\sqrt{4+16} = 4.47$'dir.
* **Kullanım Alanları:** Yüksek boyutlu ve seyrek verilerde, özellikle **Doğal Dil İşleme (NLP)**, belge benzerliği (TF-IDF / kelime gömmeleri) ve anlamsal aramada. *Neden?* 500 kelimelik bir spor haberi ile 5000 kelimelik bir spor makalesinin kelime sayıları farklı (büyüklük farklı) olsa da kelime oranları (vektör yönü) aynıdır!
* **Dezavantajları (Grootendorst):** Vektörlerin **büyüklüğünü (magnitude)** tamamen yok sayar. Örneğin bir öneri sisteminde Kullanıcı 1 tüm filmlere düşük ama orantılı (`1, 2, 1`), Kullanıcı 2 yüksek (`4, 8, 4` veya `2.5, 5, 2.5`) puan veriyorsa kosinüs onları özdeş sayar; mutlak değer farkı kritikse yanıltıcıdır.

---

#### 3. Hamming Uzaklığı (Hamming Distance)
Aynı uzunluktaki iki vektör veya dizgede **birbirinden farklı olan konumların (elemanların) sayısıdır**:

$$d_{\text{Hamming}}(\mathbf{x}, \mathbf{y}) = \sum_{i=1}^{n} \mathbb{I}(x_i \neq y_i)$$

* **Sayısal Örnek:**
  * İkili dizgeler: `1011101` ve `1001001` → 3. ve 5. bitler farklı → $d_{\text{Hamming}} = \mathbf{2}$.
  * Metinler: `"karolin"` ve `"kathrin"` → 3., 4., 5. harfler farklı → $d_{\text{Hamming}} = \mathbf{3}$.
* **Kullanım Alanları:** Bilgisayar ağlarında ve haberleşmede **hata algılama ve düzeltme kodları (Hamming kodları)**, DNA dizi karşılaştırması (eşit uzunluklu), ikili/kategorik öznitelikler ve **Genetik Algoritmalarda popülasyon çeşitliliği ölçümü!**
* **Dezavantajları (Grootendorst):**
  1. Yalnızca **birebir eşit uzunluktaki** vektör/dizgelere uygulanabilir (farklı uzunluktaki metinler için *Levenshtein / Edit Distance* gerekir).
  2. Değerlerin **büyüklük farkını** dikkate almaz (`2` ile `3` farkı da `1`, `2` ile `1000` farkı da `1` sayılır); sürekli sayısal veriler için uygun değildir.

---

#### 4. Manhattan Uzaklığı (Taxicab / City Block Distance — $L_1$ Normu)
Izgara (grid) yapısında yalnızca dik açılarla (yatay ve dikey eksenler boyunca, çapraz gitmeden) hareket edildiğinde kat edilen toplam mesafedir:

$$d_{\text{Manhattan}}(\mathbf{x}, \mathbf{y}) = \sum_{i=1}^{n} |x_i - y_i| = \|\mathbf{x} - \mathbf{y}\|_1$$

* **Sayısal Örnek:** $\mathbf{x} = (1, 2)$, $\mathbf{y} = (4, 6) \implies d = |1-4| + |2-6| = 3 + 4 = \mathbf{7}$ *(Öklid 5 idi; Manhattan daima $d_{L_1} \ge d_{L_2}$ verir)*.
* **Kullanım Alanları:** **Kesikli (discrete) veya ikili** öznitelikli veri setleri, yüksek boyutlu veriler (Öklid'e kıyasla mesafe konsantrasyonuna daha dayanıklıdır), ızgara tabanlı şehir/robotik rota planlama, aykırı değer içeren veriler (kare almadığı için uç değerleri Öklid kadar cezalandırmaz).
* **Dezavantajları (Grootendorst):** Yüksek boyutta Öklid kadar sezgisel değildir ve iki nokta arasındaki en kısa geometrik doğruyu vermez; dönme değişmezliği (*rotational invariance*) yoktur (koordinat eksenlerini döndürürseniz Manhattan mesafesi değişir!).

---

#### 5. Chebyshev Uzaklığı (Satranç Tahtası / $L_\infty$ Normu)
İki vektörün herhangi bir koordinat eksenindeki **en büyük mutlak farkıdır**:

$$d_{\text{Chebyshev}}(\mathbf{x}, \mathbf{y}) = \max_{i=1,\dots,n} |x_i - y_i| = \|\mathbf{x} - \mathbf{y}\|_\infty$$

* **Sayısal Örnek:** $\mathbf{x} = (1, 2)$, $\mathbf{y} = (4, 6) \implies d = \max(|1-4|, |2-6|) = \max(3, 4) = \mathbf{4}$.
* **Kullanım Alanları:** Satranç tahtasında **Şah'ın** (8 yöne serbest hareket) bir kareden diğerine gitmesi için gereken en az hamle sayısı; **depo lojistiğinde tavan vinçlerinin (overhead cranes)** $x$ ve $y$ eksenlerinde eşzamanlı hareket ederken hedefe ulaşma süresi (toplam süre en uzun eksen tarafından belirlenir!).
* **Dezavantajları (Grootendorst):** Çok özelleşmiş kullanım alanlarına sahiptir; yalnızca tek bir baskın boyutu gördüğü ve diğer eksenlerdeki farkları yok saydığı için genel amaçlı sınıflandırma/kümeleme metriği olarak önerilmez.

---

#### 6. Minkowski Uzaklığı ($L_p$ Genelleştirilmiş Metrik Ailesi)
Normlu vektör uzayında ($n$-boyutlu reel uzayda) tanımlanan, $p$ parametresiyle diğer metrikleri tek bir çatı altında toplayan parametrik uzaklık ailesidir:

$$d_{\text{Minkowski}}(\mathbf{x}, \mathbf{y}) = \left( \sum_{i=1}^{n} |x_i - y_i|^p \right)^{1/p}$$

* **Normlu Uzayın 3 Şartı (Grootendorst):**
  1. **Sıfır Vektörü:** Sıfır vektörünün uzunluğu 0, diğer tüm vektörlerin uzunluğu pozitiftir.
  2. **Skaler Çarpan (Homojenlik):** Bir vektörü pozitif bir $\alpha$ sayısıyla çarpmak yönünü değiştirmeden uzunluğunu $\alpha$ katına çıkarır: $\|\alpha \mathbf{v}\| = |\alpha|\|\mathbf{v}\|$.
  3. **Üçgen Eşitsizliği:** $p \ge 1$ için $d(x, z) \le d(x, y) + d(y, z)$ sağlanır.
* **Özel Durumlar:**
  * $p = 1 \implies$ **Manhattan Uzaklığı ($L_1$)**
  * $p = 2 \implies$ **Öklid Uzaklığı ($L_2$)**
  * $p \to \infty \implies$ **Chebyshev Uzaklığı ($L_\infty$)**
  * $0 < p < 1 \implies$ **Kesirli (Fractional) Yarı-Metrik** *(Üçgen eşitsizliğini bozar ama yüksek boyutta kontrastı korur!)*
* **Kullanım Alanları & Dezavantajları:** $p$ bir hiperparametre gibi çapraz doğrulama ile taranarak veri setine en uygun geometri bulunabilir; ancak bu arama **hesaplama maliyeti** getirir ve seçilen $p$'ye karşılık gelen metriğin (ölçekleme vb.) dezavantajlarını devralır.

---

#### 7. Jaccard İndeksi (IoU) ve Jaccard Uzaklığı
İki kümenin benzerliğini, **kesişimlerinin büyüklüğünün birleşimlerinin büyüklüğüne oranı** (*Intersection over Union — IoU*) ile ölçer:

$$J(A, B) = \frac{|A \cap B|}{|A \cup B|} = \frac{|A \cap B|}{|A| + |B| - |A \cap B|} \in [0, 1]$$

$$d_{\text{Jaccard}}(A, B) = 1 - J(A, B)$$

* **Sayısal Örnek:** $A = \{\text{yapay, zeka, final, sınav}\}$, $B = \{\text{yapay, zeka, makine, öğrenme, ders}\}$.
  * $|A \cap B| = 2$ (`yapay, zeka`), $|A \cup B| = 7 \implies J(A,B) = 2/7 \approx \mathbf{0.286}$, $d_{\text{Jaccard}} = 5/7 \approx \mathbf{0.714}$.
  * *(Grootendorst örneği: 1 ortak öğe, toplam 5 farklı öğe → $J = 1/5 = 0.2$, Uzaklık $= 0.8$.)*
* **Kullanım Alanları:** İkili (var/yok) veriler, nesne tespiti ve **görüntü segmentasyonunda IoU başarım metriği**, metin kopya/benzerlik tespiti (MinHash), sepet analizi.
* **Dezavantajları (Grootendorst):** Veri/küme boyutundan ciddi biçimde etkilenir; çok büyük kümelerde birleşim hızla büyürken kesişim küçük kalırsa indeks bastırılır. Ayrıca öğe **tekrar sıklığını (frekansını)** dikkate almaz (yalnızca küme üyeliğine bakar).

---

#### 8. Haversine Uzaklığı (Küresel Büyük Çember Mesafesi)
Bir küre yüzeyindeki (ör. Dünya) iki noktanın enlem ($\phi$) ve boylam ($\lambda$) koordinatlarından aralarındaki **en kısa yay (great-circle) uzunluğunu** hesaplar:

$$a = \sin^2\!\left(\frac{\Delta\phi}{2}\right) + \cos(\phi_1)\cos(\phi_2)\sin^2\!\left(\frac{\Delta\lambda}{2}\right)$$

$$d_{\text{Haversine}} = 2 R \cdot \arcsin\!\left(\sqrt{a}\right) = 2 R \cdot \operatorname{atan2}\!\left(\sqrt{a}, \sqrt{1-a}\right)$$

*(Burada $R \approx 6371\text{ km}$ Dünya'nın ortalama yarıçapıdır; açılar **radyan** cinsinden girilir!)*
* **Kullanım Alanları:** Coğrafi bilgi sistemleri (GIS), GPS navigasyon, havacılık uçuş mesafeleri, lojistik/kurye mesafe matrisleri. *Not:* Kısa mesafelerde (birkaç yüz metre) Dünya eğriliği ihmal edilebilir olduğundan Öklid yeterli olabilir; uzun mesafelerde Öklid yerin içinden tünel açtığı için ciddi hata yapar!
* **Dezavantajları (Grootendorst):** Dünya'yı **kusursuz bir küre** varsayar; oysa Dünya kutuplardan basık bir **elipsoiddir (oblate spheroid)** (~%0.5'e varan hata oluşabilir) ve yükseklik/rakım farkını hesaba katmaz. Milimetrik jeodezik doğruluk gerektiğinde elipsoid varsayan **Vincenty Uzaklığı** kullanılır.

---

#### 9. Sørensen–Dice İndeksi (Dice Katsayısı)
Jaccard indeksine çok benzer; iki kümenin kesişimini **2 kat ağırlıklandırarak** örtüşme yüzdesini $[0,1]$ aralığında ölçer:

$$\text{DSC}(A, B) = \frac{2 |A \cap B|}{|A| + |B|} \in [0, 1], \qquad d_{\text{Dice}}(A, B) = 1 - \text{DSC}(A, B)$$

* **Derin Matematiksel Bağlantı:**
  1. Jaccard ile birebir monoton ilişki içindedir: $\text{DSC} = \dfrac{2J}{1 + J}$ ve $J = \dfrac{\text{DSC}}{2 - \text{DSC}}$.
  2. İkili sınıflandırmadaki **F1-Skoru ile birebir özdeştir!** ($|A \cap B| = TP$, $|A| = TP + FP$, $|B| = TP + FN \implies \frac{2TP}{2TP + FP + FN} = F_1$).
* **Kullanım Alanları:** Özellikle **tıbbi görüntü segmentasyonu** (MR/BT tümör maskesi doğruluğu), ekoloji tür örtüşmesi ve metin benzerliği.
* **Dezavantajları (Grootendorst):** Jaccard gibi pozitif sınıfın çok az veya hiç olmadığı küçük kümelerde aşırı duyarlı davranarak çoklu veri ortalamasını bozabilir ve her öğeyi küme boyutunun tersiyle ağırlıklandırır; ayrıca $d_{\text{Dice}}$ **üçgen eşitsizliğini sağlamaz** (gerçek metrik değildir).

---

## 8. Boyut Laneti (Curse of Dimensionality) ve Mesafe Konsantrasyonu

Richard Bellman tarafından literatüre kazandırılan **Boyut Laneti**, özellik sayısı ($d$) arttıkça hacmin üstel olarak büyümesi nedeniyle verinin aşırı seyrekleşmesini (*sparsity*) ve mesafe tabanlı algoritmaların çökmesini ifade eder.

* **Beyer et al. (1999) ve Aggarwal, Hinneburg & Keim (2001)** teoremi şunu matematiksel olarak kanıtlar: Boyut $d \to \infty$ iken bir sorgu noktasına **en yakın noktanın uzaklığı ($D_{\min}$)** ile **en uzak noktanın uzaklığı ($D_{\max}$)** arasındaki göreli fark sıfıra yakınsar:

$$\lim_{d \to \infty} \frac{D_{\max} - D_{\min}}{D_{\min}} \longrightarrow 0$$

* **Bunun Sınavlık Yorumu:**
  * 500 boyutlu bir uzayda tüm veri noktaları birbirine neredeyse **eşit uzaklıktadır**! Bu durumda *"en yakın $k$ komşuyu bul"* diyen KNN veya *"en yakın merkeze ata"* diyen K-Means anlamını yitirir.
  * **Aggarwal et al. Bulgusu:** Yüksek boyutlarda **$L_1$ (Manhattan)** metriği **$L_2$ (Öklid)** metriğinden belirgin biçimde daha iyi kontrast korur; **kesirli normlar ($0 < p < 1$)** ise kontrastı en iyi koruyanlardır (yukarıdaki Şekil 2-C'de simülasyonla gösterilmiştir).
  * **Çözüm Yolları:** Özellik seçimi (*Filter/Wrapper*), Boyut İndirgeme (**PCA, LDA, t-SNE, UMAP**) veya açısal benzerlik (**Kosinüs Benzerliği**).

---

## 9. İleri Düzey Uzaklık Ölçütleri (Mahalanobis, Canberra, Bray-Curtis, KL-Divergence)

Maarten Grootendorst'un makalesinin sonunda özellikle işaret ettiği 4 ileri ölçüt:

1. **Mahalanobis Uzaklığı:** Verinin **kovaryans matrisini ($\Sigma$)** hesaba katar; böylece hem **ölçekten bağımsızdır** hem de **birbiriyle korelasyonlu değişkenlerin çift sayılmasını önler**!
   $$d_M(\mathbf{x}, \mathbf{y}) = \sqrt{(\mathbf{x} - \mathbf{y})^T \Sigma^{-1} (\mathbf{x} - \mathbf{y})}$$
   *Not:* Eğer değişkenler bağımsız ve birim varyanslıysa ($\Sigma = I$), Mahalanobis tam olarak **Öklid uzaklığına** indirgenir! Çok değişkenli aykırı değer tespitinde altın standarttır.
2. **Canberra Uzaklığı:** Manhattan'ın ağırlıklandırılmış hâlidir: $d_C(\mathbf{x}, \mathbf{y}) = \sum_i \frac{|x_i - y_i|}{|x_i| + |y_i|}$. Sıfıra yakın küçük değerlerdeki değişimlere aşırı hassastır; sıralı listeler ve izinsiz giriş (intrusion) tespitinde kullanılır.
3. **Bray-Curtis Uzaklığı:** Ekoloji ve bolluk (abundance) verilerinde kullanılır: $d_{BC} = \frac{\sum |x_i - y_i|}{\sum (x_i + y_i)}$.
4. **Kullback–Leibler (KL) Iraksaklığı (Relative Entropy):** İki **olasılık dağılımı ($P$ ve $Q$)** arasındaki bilgi kaybını ölçer:
   $$D_{\text{KL}}(P \parallel Q) = \sum_{x} P(x) \log \frac{P(x)}{Q(x)}$$
   *Kritik özellik:* **Simetrik değildir** ($D_{\text{KL}}(P \parallel Q) \neq D_{\text{KL}}(Q \parallel P)$) ve üçgen eşitsizliğini sağlamaz; bu nedenle bir uzaklık metriği değil bir **ıraksaklıktır (divergence)**. Derin öğrenmede Cross-Entropy kaybı ve VAE'lerin temelidir.

---

## 10. Özet Karar Matrisi: Hangi Problemde Hangi Metrik?

| Problem / Veri Tipi | En Uygun Metrik | Neden? | Kaçınılması Gereken Tuzak |
| :--- | :--- | :--- | :--- |
| Düşük boyutlu sürekli sayısal veri (ölçeklenmiş) | **Öklid ($L_2$)** | Doğrudan geometrik en kısa yol, sezgisel | Ölçeklemeden kullanmak |
| Yüksek boyutlu seyrek metin (TF-IDF / Embedding) | **Kosinüs Benzerliği** | Belge uzunluğundan bağımsız yön/konu ölçer | Vektör büyüklüğü önemliyse kullanmak |
| Yüksek boyutlu sayısal / kesikli özellikler | **Manhattan ($L_1$)** | Boyut lanetine ve aykırı değerlere $L_2$'den daha dirençli | Eksen döndürmeye duyarlıdır |
| Eşit uzunluklu ikili/kategorik dizge veya hata kontrolü | **Hamming** | Farklı bit/kategori sayısını doğrudan verir | Farklı uzunluktaki dizgelere uygulamak |
| Küme örtüşmesi, nesne tespiti, segmentasyon | **Jaccard (IoU) / Dice** | Kesişim/birleşim ve piksel örtüşmesini doğrudan ölçer | Frekans bilgisini yok sayar |
| GPS enlem–boylam coğrafi mesafe | **Haversine** *(hassas: Vincenty)* | Küresel yüzey eğriliğini hesaba katar | Dereceyi radyana çevirmeyi unutmak |
| 8-yönlü ızgara, satranç şahı, depo tavan vinci | **Chebyshev ($L_\infty$)** | Eşzamanlı eksen hareketinde darboğaz süresini verir | Genel amaçlı sınıflandırmada kullanmak |
| Korelasyonlu ve farklı ölçekli çok değişkenli anomali | **Mahalanobis** | $\Sigma^{-1}$ ile ölçek ve korelasyonu otomatik düzeltir | Tekil (tersi alınamayan) kovaryans matrisi |
| İki olasılık dağılımı arasındaki fark | **KL-Divergence** | Bilgi teorik kaybı ölçer | Simetrik bir mesafe sanmak |

---

⬅️ [Ana Sayfa (README)](../README.md) | ➡️ [Bölüm 2: Yapay Zekâya Giriş](02-yapay-zekaya-giris.md)
