# 🌫️ Bölüm 6: Bulanık Mantık (Fuzzy Logic)

> **🎯 Sınav Kapsamı ve Ağırlık Notu:** Sınav bilgilendirme notunda açıkça **`"bulanık mantık dökümanda anlattığı kadar"`** ve **`"dökümanlardaki başlıklara dikkat edin"`** uyarısı yer almaktadır!
> Bu nedenle bu bölüm, hocanın paylaştığı **`Bulanik_Mantik_Ders_Notlari.docx`** dosyasındaki **TÜM 6 ANA BAŞLIĞI, TABLOLARI, UYARI KUTUSUNU VE AKILLI FAN HIZI ÇÖZÜMLÜ ÖRNEĞİNİ BİREBİR KORURKEN**, sınavda çıkabilecek derin yorum ve hesaplama soruları için her kavramı **parçalı matematiksel formüller, görsel grafikler, 5 durulaştırma yöntemi ve 2 değişkenli tam Mamdani örneği** ile derinleştirir.
>
> **📚 Birincil Kaynaklar:** `Bulanik_Mantik_Ders_Notlari.docx` (Dersin resmi 3 sayfalık dokümanı — tüm başlıklar birebir), Lotfi A. Zadeh (*Fuzzy Sets*, 1965), E. H. Mamdani (1975), Takagi & Sugeno (1985).

---

## 📑 İçindekiler (Ders Dokümanı Başlıklarıyla %100 Birebir)

1. [Ders Akış Planı ve Konu Çerçevesi](#1-ders-akış-planı-ve-konu-çerçevesi)
2. [Bulanık Mantık Nedir? (Klasik vs Bulanık & Bulanık Mantık ≠ Olasılık)](#2-bulanık-mantık-nedir)
3. [Bulanık Kümeler ve Üyelik Fonksiyonları (Üçgen, Yamuk, Gauss + Matematiksel Formüller)](#3-bulanık-kümeler-ve-üyelik-fonksiyonları)
4. [Bulanık Küme İşlemleri ve Kural Tabanı (VE, VEYA, DEĞİL & EĞER–İSE)](#4-bulanık-küme-i̇şlemleri-ve-kural-tabanı)
5. [Bulanık Çıkarım Sisteminin (FIS) Yapısı (4 Aşama, Mamdani vs Sugeno, Durulaştırma)](#5-bulanık-çıkarım-sisteminin-fis-yapısı)
6. [Uygulama Örnekleri ve Kullanım Alanları (Hocanın 26°C Fan Örneği + 2 Girişli Mamdani Klima Örneği)](#6-uygulama-örnekleri-ve-kullanım-alanları)

---

## 1. Ders Akış Planı ve Konu Çerçevesi

Hocanın dokümanında sınav kazanım haritası 5 temel modülde özetlenmiştir:

| Konu Başlığı *(Ders Dokümanı)* | Kazanım ve İçerik Odağı |
| :--- | :--- |
| **Giriş ve Temel Kavramlar** | Klasik (Aristo) mantık ile bulanık mantık farkı, **Lotfi A. Zadeh (1965)** ve temel tarihçe, **Bulanık Mantık ≠ Olasılık**. |
| **Bulanık Kümeler ve Üyelik Fonksiyonları** | Üyelik derecesi $\mu(x)$, dilsel değişkenler; **Üçgen, Yamuk ve Gauss** fonksiyonları. |
| **Bulanık Küme İşlemleri ve Kurallar** | **VE (min)**, **VEYA (max)**, **DEĞİL ($1-\mu$)** operatörleri; **EĞER–İSE (IF–THEN)** kural tabanı. |
| **Bulanık Çıkarım Sistemleri (FIS)** | **Bulanıklaştırma → Kural Değerlendirme → Birleştirme → Durulaştırma** (**Mamdani & Sugeno**). |
| **Uygulama Örneği ve Genel Tekrar** | Adım adım **klima/fan hızı kontrol problemi** çözümü ve günlük hayat uygulamaları. |

---

## 2. Bulanık Mantık Nedir?

Klasik (**Aristo / Boolean**) mantığında önermeler yalnızca iki keskin doğruluk değeri alır: **Doğru (`1`)** veya **Yanlış (`0`)** (*Üçüncü Hâlin İmkânsızlığı İlkesi*). Ancak gerçek dünyada *"hava sıcak"*, *"araba hızlı"*, *"kişi uzun boylu"*, *"trafik yoğun"* gibi kavramlar bıçak gibi keskin sınırlarla ayrılmaz. Örneğin klasik mantıkta `Sıcaklık ≥ 25°C` sıcaksa `24.9°C` aniden "soğuk/sıcak değil (0)" sayılır — bu gerçek dünyadaki sürekli geçişi bozar.

**1965 yılında Azerbaycan asıllı Prof. Lotfi A. Zadeh** (*UC Berkeley*) tarafından yayımlanan *"Fuzzy Sets"* makalesiyle temelleri atılan **Bulanık Mantık (Fuzzy Logic)**, insan düşüncesindeki bu dilsel belirsizliği ve $[0, 1]$ aralığındaki ara dereceleri matematiksel olarak modelleyen yaklaşımdır.

### 2.1. Klasik Mantık vs Bulanık Mantık Karşılaştırma Tablosu *(Ders Dokümanı)*

| Özellik | Klasik (Kesin / Crisp) Mantık | Bulanık (Fuzzy) Mantık |
| :--- | :--- | :--- |
| **Doğruluk Değerleri** | Sadece `0` veya `1` (İkili sistem: $\{0, 1\}$) | `0` ile `1` arasında sonsuz ara değer ($[0, 1]$; örn. `0.25`, `0.78`) |
| **Sınır Yapısı** | Keskin ve net sınırlar (Sıcak / Soğuk) | Esnek ve geçişken sınırlar (Ilık, Az Sıcak, Çok Sıcak) |
| **Matematiksel Model** | Tam ve kesin diferansiyel/cebirsel denklemler gerektirir | Dilsel kurallar (**EĞER–İSE**) ile doğrusal olmayan karmaşık sistemleri çözer |
| **Örnek İfade** | Sıcaklık $\ge 25^\circ\text{C}$ ise sıcaktır (`1`), değilse değildir (`0`). | `24°C` sıcaklık **`0.7`** derece `'Sıcak'`, **`0.3`** derece `'Ilık'`tır. |
| **Klasik Küme Yasası** | $A \cap \bar{A} = \emptyset$ ve $A \cup \bar{A} = U$ | $A \cap \bar{A}$ boş küme **olmak zorunda değildir!** (Bir nokta hem `0.4` Ilık hem `0.6` Sıcak olabilir!) |

### 2.2. 🚨 Önemli Not: Bulanık Mantık ≠ Olasılık *(Sınavda Kesin Yorum Sorusu!)*

Ders dokümanında özel vurgu kutusuyla ayrılan en kritik kavramsal ayrım:
* **Olasılık (Probability):** **Henüz gerçekleşmemiş (veya bilinmeyen) rastlantısal bir olayın gerçekleşip gerçekleşmeyeceğine** dair *rastlantısal belirsizliği* ölçer. Olay gerçekleştiğinde belirsizlik ortadan kalkar (ya 0 ya 1 olur).
  * *Örnek:* *"Yarın yağmur yağma olasılığı %70."* (Yarın ya yağacak ya yağmayacak.)
* **Bulanık Mantık (Fuzzy Logic):** **Gerçekleşmiş, kesin ölçülmüş bir durumun** dilsel bir kümeye **ne derece ait olduğunu** (*kavramsal/sınır belirsizliğini — vagueness*) ölçer!
  * *Örnek:* *"Bu içecek 0.70 derece 'Sıcak' kümesine aittir."* (İçeceğin sıcaklığını termometreyle `62°C` olarak kesin bilsek bile belirsizlik bitmez; bu sayı hâlâ 0.70 derece Sıcak, 0.30 derece Ilıktır!)
  * *Klasik Zadeh Şişe Örneği:* Çölde iki şişe var:
    * **Şişe A:** İçilebilir olma **üyelik derecesi `0.9`** (yani çok hafif bulanık/tuzlu ama içilebilir, zehirlemez).
    * **Şişe B:** İçilebilir olma **olasılığı `0.9`** (yani %90 saf su, ama **%10 ihtimalle ölümcül siyanür!**).
    * Hayatta kalmak için **Şişe A**'yı seçersiniz! İşte olasılık ile bulanıklık arasındaki somut fark budur!

---

## 3. Bulanık Kümeler ve Üyelik Fonksiyonları

### 3.1. Temel Tanımlar
* **Dilsel Değişken (Linguistic Variable):** Değerleri sayılar yerine günlük dildeki kelimeler/tümceler olan değişkendir.
  * *Örnek:* **`Sıcaklık`** bir dilsel değişkendir; **`{Soğuk, Ilık, Sıcak}`** bu değişkenin **dilsel değerleri (terim kümesi)**dir.
* **Üyelik Derecesi $\mu_A(x)$:** Evrensel kümedeki ($X$) bir $x$ elemanının $A$ bulanık kümesine ait olma derecesidir: $\mu_A : X \to [0, 1]$.
  * $\mu_A(x) = 0 \implies$ kümeye hiç ait değil.
  * $\mu_A(x) = 1 \implies$ kümeye tam ait.
  * $0 < \mu_A(x) < 1 \implies$ kısmi üyelik (geçiş bölgesi).
* **Bulanık Kümenin Matematiksel Gösterimi:** $\tilde{A} = \big\{ \big(x,\; \mu_{\tilde{A}}(x)\big) \mid x \in X \big\}$.
* **İleri Yapısal Özellikler:**
  * **Destek (Support):** Üyeliği sıfırdan büyük elemanlar: $\operatorname{Supp}(\tilde{A}) = \{x \in X \mid \mu_{\tilde{A}}(x) > 0\}$.
  * **Çekirdek (Core):** Tam üyeli ($1$) elemanlar: $\operatorname{Core}(\tilde{A}) = \{x \in X \mid \mu_{\tilde{A}}(x) = 1\}$.
  * **$\alpha$-Kesim ($\alpha$-Cut):** Üyelik derecesi en az $\alpha$ olan klasik küme: $A_\alpha = \{x \in X \mid \mu_{\tilde{A}}(x) \ge \alpha\}$.

### 3.2. En Yaygın 3 Üyelik Fonksiyonu *(Ders Dokümanı + Tam Parçalı Denklemler)*

![Bulanık Mantık: Üyelik Fonksiyonları ve 26°C Akıllı Fan Hızı Çözümü](../assets/images/14_bulanik_mantik_uyelik_ve_mamdani.png)

#### 1. Üçgen (Triangular) Üyelik Fonksiyonu — $\text{trimf}(x; a, b, c)$
Üç parametre $(a < b < c)$ ile tanımlanır: $a$ ve $c$ taban uçları ($\mu=0$), $b$ tek tepe noktasıdır ($\mu=1$). **En basit, gömülü sistemlerde (mikrodenetleyicilerde) hesaplama hızı en yüksek fonksiyondur:**

$$\mu_{\text{üçgen}}(x; a, b, c) = \max\!\left( \min\!\left( \frac{x - a}{b - a},\; \frac{c - x}{c - b} \right),\; 0 \right) = \begin{cases} 0, & x \le a \text{ veya } x \ge c \\ \dfrac{x - a}{b - a}, & a < x \le b \\ \dfrac{c - x}{c - b}, & b < x < c \end{cases}$$

#### 2. Yamuk (Trapezoidal) Üyelik Fonksiyonu — $\text{trapmf}(x; a, b, c, d)$
Dört parametre $(a \le b \le c \le d)$ ile tanımlanır. Üçgenden farkı, tepe noktasının tek bir nokta değil $[b, c]$ **düz aralığı boyunca sabit `1` (çekirdek)** kalmasıdır (ör. *"20°C ile 23°C arası tamamen ideal oda sıcaklığıdır"*):

$$\mu_{\text{yamuk}}(x; a, b, c, d) = \max\!\left( \min\!\left( \frac{x - a}{b - a},\; 1,\; \frac{d - x}{d - c} \right),\; 0 \right)$$

*(Not: $b = c$ seçilirse Yamuk fonksiyonu tam olarak Üçgen fonksiyonuna indirgenir! Ayrıca sol/sağ omuz fonksiyonları $a=b$ veya $c=d$ ile oluşturulur.)*

#### 3. Gauss (Gaussian) Üyelik Fonksiyonu — $\text{gaussmf}(x; c, \sigma)$
İki parametre ile tanımlanır: merkez/ortalama ($c$) ve yayılım/standart sapma ($\sigma$). Her noktada **sonsuz kez türevlenebilir**, köşesiz ve yumuşak geçişli olduğu için **akademik çalışmalar, hassas kontrol ve ANFIS (Nöro-Bulanık) sistemlerinde** tercih edilir:

$$\mu_{\text{gauss}}(x; c, \sigma) = \exp\!\left( -\frac{(x - c)^2}{2\sigma^2} \right)$$

*(Ek Bilgi — Sigmoid & Genelleştirilmiş Çan: Açık uçlu tek yönlü sınırlar için $\text{sigmf}(x; a, c) = \frac{1}{1 + e^{-a(x-c)}}$ kullanılır.)*

---

## 4. Bulanık Küme İşlemleri ve Kural Tabanı

### 4.1. Temel Zadeh Mantıksal Operatörleri
$A$ ve $B$ iki bulanık küme, $\mu_A(x)$ ve $\mu_B(x)$ üyelik dereceleri olmak üzere:

| İşlem | Mantık Operatörü | Standart Zadeh Formülü | Alternatif (Cebirsel) Formül | Sayısal Örnek ($\mu_A=0.7,\ \mu_B=0.4$) |
| :--- | :---: | :--- | :--- | :---: |
| **Kesişim** | **VE (AND)** | $\mu_{A \cap B}(x) = \min\big(\mu_A(x),\; \mu_B(x)\big)$ | Cebirsel Çarpım: $\mu_A \cdot \mu_B$ | $\min(0.7, 0.4) = \mathbf{0.4}$ *(çarpım: $0.28$)* |
| **Birleşim** | **VEYA (OR)** | $\mu_{A \cup B}(x) = \max\big(\mu_A(x),\; \mu_B(x)\big)$ | Olasılıksal Toplam: $\mu_A + \mu_B - \mu_A\mu_B$ | $\max(0.7, 0.4) = \mathbf{0.7}$ *(top.: $0.82$)* |
| **Tümleyen** | **DEĞİL (NOT)** | $\mu_{\bar{A}}(x) = 1 - \mu_A(x)$ | Sugeno tümleyeni | $1 - 0.7 = \mathbf{0.3}$ |

* **Dilsel Niteleyiciler (Linguistic Hedges — Derin Not):**
  * **Yoğunlaştırma (*"Çok Sıcak"*):** $\mu_{\text{Çok } A}(x) = \big[\mu_A(x)\big]^2$ *(0.7 → 0.49; üyelik daralır/keskinleşir)*.
  * **Seyreltme (*"Biraz / Nispeten Sıcak"*):** $\mu_{\text{Biraz } A}(x) = \sqrt{\mu_A(x)}$ *(0.7 → 0.837; üyelik genişler)*.

### 4.2. Bulanık Kurallar (EĞER – İSE / IF – THEN)
Uzman deneyimi sisteme dilsel kurallar hâlinde aktarılır:
* **Genel Yapı:** `EĞER [Öncül / Koşul] İSE [Sonuç / Eylem]`
* **Ders Dokümanı Örnekleri:**
  * *Örnek Kural 1:* `EĞER Hava Sıcak VE Nem Yüksek İSE Klima Gücünü Yüksek Yap.`
  * *Örnek Kural 2:* `EĞER Hava Ilık VE Nem Düşük İSE Klima Gücünü Düşük Yap.`
* **Kural Patlaması (Rule Explosion) Uyarısı:** $n$ giriş değişkeni ve her birinde $m$ üyelik fonksiyonu varsa tam kural tablosu $m^n$ kural içerir (ör. 2 giriş × 3 küme = $3^2 = 9$ kural; ancak 6 giriş × 5 küme = $5^6 = 15.625$ kural → **boyut laneti**!).

---

## 5. Bulanık Çıkarım Sisteminin (FIS) Yapısı

Bir **Bulanık Çıkarım Sistemi (Fuzzy Inference System — FIS)** veya bulanık kontrolör, kesin (crisp) sayısal girdiyi alıp kesin sayısal çıktı üreten **4 temel aşamadan** oluşur:

```mermaid
flowchart LR
    In(["Kesin Giriş<br/>(Sensör: 26°C)"]) --> F["1. Bulanıklaştırma<br/>(Fuzzification)<br/>μ_Ilık=0.4, μ_Sıcak=0.6"]
    F --> IE["2. Çıkarım Motoru<br/>(Rule Evaluation)<br/>EĞER-İSE & min/max"]
    KB[("Kural Tabanı &<br/>Üyelik Fonksiyonları")] <--> IE
    IE --> Agg["3. Birleştirme<br/>(Aggregation)<br/>Aktif çıkış kümelerini birleştir"]
    Agg --> Def["4. Durulaştırma<br/>(Defuzzification)<br/>Centroid / Ağırlıklı Ort."]
    Def --> Out(["Kesin Çıkış<br/>(Fan Hızı = %74)"])
```

| Aşama | İşlem Adı *(Ders Dokümanı)* | Ne Yapar? |
| :---: | :--- | :--- |
| **1. Adım** | **Bulanıklaştırma (Fuzzification)** | Sensörden gelen kesin sayısal veriyi (örn. `26°C` veya `28°C`), giriş üyelik fonksiyonları yardımıyla $[0,1]$ aralığında bulanık dilsel derecelere dönüştürür. |
| **2. Adım** | **Kural Tabanı & Çıkarım Motoru** | Bulanık girişleri EĞER–İSE kurallarıyla eşleştirir; `min`/`max` operatörleriyle her kuralın **tetiklenme derecesini ($\alpha_i$)** hesaplar ve çıkış kümesini bu seviyeden kırpar (*implication/clipping*). |
| **3. Adım** | **Birleştirme (Aggregation)** | Aktif olan tüm kurallardan elde edilen kırpılmış bulanık çıkış kümelerini (genellikle `max` operatörüyle) **tek bir birleşik çıkış bulanık kümesinde** toplar. |
| **4. Adım** | **Durulaştırma (Defuzzification)** | Birleştirilmiş bulanık çıkış kümesini, motor, vana veya aktüatörlerin doğrudan uygulayabileceği **tek bir kesin sayıya** (örn. `Fan Hızı = %74`) dönüştürür. |

### 5.1. Mamdani vs Takagi–Sugeno–Kang (TSK) Çıkarım Yöntemleri

| Karşılaştırma Boyutu | **Mamdani Çıkarımı (1975)** | **Sugeno / TSK Çıkarımı (1985)** |
| :--- | :--- | :--- |
| **Kural Sonucu (THEN)** | **Bulanık bir kümedir** (örn. `İSE Fan = Yüksek`). | **Sabit bir sayı (0. derece)** veya **doğrusal matematiksel denklemdir (1. derece):** $z_i = p_i x + q_i y + r_i$. |
| **Durulaştırma** | **Zorunludur!** Birleştirilmiş alan üzerinde integral/Centroid hesaplar. | **Geleneksel durulaştırma gerekmez!** Doğrudan ağırlıklı ortalama alır: $z^* = \dfrac{\sum \alpha_i z_i}{\sum \alpha_i}$. |
| **Hesaplama Hızı** | Daha yavaş (alan kırpma + integral maliyeti). | **Çok hızlı** (saf cebirsel çarpma–toplama). |
| **Yorumlanabilirlik** | **Çok yüksek** (insan diline en yakın). | Daha düşük (sonuç kısmında cebirsel katsayılar vardır). |
| **İdeal Kullanım** | Uzman karar destek sistemleri, insan-merkezli kontrol. | Gerçek zamanlı kontrol mühendisliği, optimizasyon, **ANFIS** (sinir ağı + bulanık hibrit). |

### 5.2. Durulaştırma (Defuzzification) Yöntemleri

Ders dokümanının odaklandığı **Ağırlık Merkezi (Centroid)** ve akademik literatürdeki diğer 4 temel yöntem:

1. **Ağırlık Merkezi / Alan Merkezi (Centroid — COA / COG) [EN YAYGIN]:** Çıkış bulanık alanının geometrik ağırlık merkezini bulur; tüm aktif kuralların etkisini pürüzsüz biçimde yansıtır:
   * *Ayrık (Ders Dokümanı Formülü):*
     $$z^* = \frac{\sum_{i} z_i \cdot \mu(z_i)}{\sum_{i} \mu(z_i)}$$
   * *Sürekli (İntegral Formülü):*
     $$z^* = \frac{\int z \cdot \mu(z)\, dz}{\int \mu(z)\, dz}$$
2. **Alan İki Eşit Parça (Bisector of Area — BOA):** Çıkış alanını sol ve sağda iki eşit alana bölen dikey $z_{\text{BOA}}$ çizgisini bulur: $\int_{-\infty}^{z_{\text{BOA}}} \mu(z)\,dz = \int_{z_{\text{BOA}}}^{\infty} \mu(z)\,dz$.
3. **Maksimumların Ortalaması (Mean of Maximum — MOM):** Çıkış eğrisinin en yüksek üyelik değerine ($\mu^*$) ulaştığı noktaların aritmetik ortalamasıdır. Hesabı hızlıdır ama diğer aktif kuralların şeklini yok saydığı için ani sıçramalar yaratabilir.
4. **En Küçük Maksimum (Smallest of Maximum — SOM):** $\mu^*$ tepesine ulaşan en küçük $z$ değeri (temkinli/düşük çıkış).
5. **En Büyük Maksimum (Largest of Maximum — LOM):** $\mu^*$ tepesine ulaşan en büyük $z$ değeri (agresif/yüksek çıkış).

---

## 6. Uygulama Örnekleri ve Kullanım Alanları

### 🏆 Çözümlü Örnek 1: Akıllı Fan Hızı Kontrolü *(Ders Dokümanı Birebir Örneği!)*

* **Problem Girişi:** Oda sıcaklığı **$T = 26^\circ\text{C}$**.
* **Adım 1 — Bulanıklaştırma (Fuzzification):**
  $26^\circ\text{C}$ sıcaklığı üyelik fonksiyonlarına sokulduğunda:
  * `'Ilık'` kümesine üyelik derecesi: $\mu_{\text{Ilık}}(26) = \mathbf{0.4}$
  * `'Sıcak'` kümesine üyelik derecesi: $\mu_{\text{Sıcak}}(26) = \mathbf{0.6}$
  * *(Soğuk kümesi için $\mu_{\text{Soğuk}}(26) = 0$.)*
* **Adım 2 — Kural Değerlendirme (Inference):**
  * **Kural 1:** `EĞER Hava Ilık İSE Fan = Orta` → Tetiklenme derecesi $\alpha_1 = \mathbf{0.4}$
  * **Kural 2:** `EĞER Hava Sıcak İSE Fan = Hızlı` → Tetiklenme derecesi $\alpha_2 = \mathbf{0.6}$
* **Adım 3 & 4 — Birleştirme ve Durulaştırma (Ağırlıklı Ortalama / Tekil Centroid):**
  Çıkış merkez değerleri `'Orta' = %50` ve `'Hızlı' = %90` kabul edilirse:
  $$z^* = \frac{\sum \alpha_i \cdot z_i}{\sum \alpha_i} = \frac{(0.4 \times 50) + (0.6 \times 90)}{0.4 + 0.6} = \frac{20 + 54}{1.0} = \mathbf{\%74}$$
* **Sonuç:** Klasik mantıkta fan ya aniden %50'de kalır ya da %90'a sıçrarken, bulanık kontrolör sıcaklıktaki kademeli artışa uygun olarak motoru pürüzsüz biçimde **%74 hızında** çalıştırır!

---

### 🏆 Çözümlü Örnek 2 (İleri Sınav Senaryosu): 2 Girişli (`VE` / `VEYA`) Akıllı Klima Kontrolü

Sınavda **iki girişli (Sıcaklık + Nem)** bir kural tabanı verilirse tüm adımlar şöyle yürütülür:
* **Verilen Girişler:** Sıcaklık $T = 27^\circ\text{C}$ (`Ilık = 0.3`, `Sıcak = 0.7`) ve Nem $H = \%70$ (`Normal = 0.4`, `Yüksek = 0.6`).
* **Kurallar ve `VE (min)` Tetiklenme Hesabı:**
  * **K1:** `EĞER Sıcak (0.7) VE Nem Yüksek (0.6) İSE Klima = Yüksek (%90)`
    $$\alpha_1 = \min(0.7,\; 0.6) = \mathbf{0.6}$$
  * **K2:** `EĞER Sıcak (0.7) VE Nem Normal (0.4) İSE Klima = Orta (%60)`
    $$\alpha_2 = \min(0.7,\; 0.4) = \mathbf{0.4}$$
  * **K3:** `EĞER Ilık (0.3) VE Nem Yüksek (0.6) İSE Klima = Orta (%60)`
    $$\alpha_3 = \min(0.3,\; 0.6) = \mathbf{0.3}$$
  * **K4:** `EĞER Ilık (0.3) VE Nem Normal (0.4) İSE Klima = Düşük (%25)`
    $$\alpha_4 = \min(0.3,\; 0.4) = \mathbf{0.3}$$
* **Aynı Çıkışı Veren Kuralların Birleştirilmesi (`VEYA / max`):**
  * **K2** ve **K3** ikisi de `'Orta'` sonucunu tetiklediği için birleştirilir:
    $$\mu_{\text{Orta}} = \max(\alpha_2,\; \alpha_3) = \max(0.4,\; 0.3) = \mathbf{0.4}$$
  * Aktif çıkışlar: `Yüksek (%90) → 0.6`, `Orta (%60) → 0.4`, `Düşük (%25) → 0.3`.
* **Durulaştırma (Ağırlıklı Ortalama):**
  $$z^* = \frac{(0.6 \times 90) + (0.4 \times 60) + (0.3 \times 25)}{0.6 + 0.4 + 0.3} = \frac{54 + 24 + 7.5}{1.3} = \frac{85.5}{1.3} \approx \mathbf{\%65.77}$$

---

### 6.3. Günlük Hayat ve Mühendislik Uygulamaları *(Ders Dokümanı)*

* **Beyaz Eşyalar:** Çamaşır miktarına, kumaş türüne ve kirlilik derecesine (optik sensörle) göre su seviyesi, sıcaklık, deterjan ve sıkma devrini otomatik ayarlayan bulanık mantıklı çamaşır/bulaşık makineleri.
* **Otomotiv:** Yol eğimi, gaz pedalı hızı ve sürüş tarzına göre vites geçişlerini sarsıntısız düzenleyen otomatik şanzımanlar ve tekerlek kilitlenmesini önleyen **ABS fren sistemleri** *(ayrıca Japonya Sendai Metrosu otomatik tren kontrolü!)*.
* **İklimlendirme ve Robotik:** Enerji tasarruflu inverter akıllı klimalar, otonom araçların ve mobil robotların engel kaçınma / hız ayarlama algoritmaları.
* **Tıp ve Finans:** Hastalık risk skorlaması, kredi risk değerlendirme, sigorta fiyatlama ve borsa karar destek sistemleri.

---

⬅️ [Bölüm 5: Uzman Sistemler](05-uzman-sistemler.md) | 🏠 [Ana Sayfa](../README.md) | ➡️ [Bölüm 7: Sınav Stratejisi ve Yorum Soruları Bankası](07-sinav-stratejisi-ve-yorum-sorulari.md)
