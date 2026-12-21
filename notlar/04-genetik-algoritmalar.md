# 🧬 Bölüm 4: Genetik Algoritmalar (Genetic Algorithms — GA)

> **🚨 SINAV KRİTİK UYARISI (30–40 PUAN GARANTİ!):**
> Sınav bilgilendirme notunda açıkça **`"30-40 puanlık genetik algoritma kesin"`** ve **`"yorum soruları tarzında olacak, ne oluyor nasıl işliyor iyi öğrenin"`** ifadeleri yer almaktadır!
> Bu bölüm, tek başına sınavın üçte birinden fazlasını belirlediği için **hem teorik/matematiksel derinlik (Holland Şema Teoremi, Yapı Taşı Hipotezi, Keşif–Sömürü, Erken Yakınsama)** hem **tüm operatörlerin ayrıntılı karşılaştırması** hem de **4 adet sıfırdan adım adım çözümlü sayısal problem** (hocanın `YZM3217_lecture13.pdf` slaydı dâhil!) içerecek şekilde en kapsamlı bölüm olarak hazırlanmıştır.
>
> **📚 Birincil Kaynaklar:** `BU İLK YZM3217_lecture13.pdf` (41 slayt — tüm başlıklar ve Slayt 36–41 çözümlü örneği), `ML 00 Makine Öğrenmesi Ders Notu` (Bölüm 8, s. 219–229), John Holland (*Adaptation in Natural and Artificial Systems*, 1975), David E. Goldberg (*Genetic Algorithms in Search, Optimization, and Machine Learning*, 1989).

---

## 📑 İçindekiler

1. [Genetik Algoritma Nedir? Biyolojik İlham ve Geleneksel Yöntemlerden Farkı](#1-genetik-algoritma-nedir-biyolojik-i̇lham-ve-geleneksel-yöntemlerden-farkı)
2. [Temel Kavramlar Sözlüğü (Genotip vs Fenotip Dâhil)](#2-temel-kavramlar-sözlüğü)
3. [Genetik Algoritma Yaşam Döngüsü ve Akış Diyagramı](#3-genetik-algoritma-yaşam-döngüsü-ve-akış-diyagramı)
4. [Kodlama (Representation) Yöntemleri — Hangi Problemde Hangisi?](#4-kodlama-representation-yöntemleri)
5. [Uygunluk Fonksiyonu (Fitness Function) Tasarımı ve Kısıt Yönetimi](#5-uygunluk-fonksiyonu-tasarımı-ve-kısıt-yönetimi)
6. [Seçim (Selection) Yöntemleri — Derin Analiz ve Seçim Baskısı](#6-seçim-selection-yöntemleri)
7. [Çaprazlama (Crossover / Recombination) Operatörleri](#7-çaprazlama-crossover-operatörleri)
8. [Mutasyon (Mutation) Operatörleri](#8-mutasyon-mutation-operatörleri)
9. [Durdurma (Sonlandırma) Kriterleri](#9-durdurma-sonlandırma-kriterleri)
10. [Derin Matematiksel Teori: Holland'ın Şema Teoremi ve Yapı Taşı Hipotezi](#10-derin-matematiksel-teori-hollandın-şema-teoremi-ve-yapı-taşı-hipotezi)
11. [Keşif vs Sömürü, Hiperparametreler ve Erken Yakınsama (Premature Convergence)](#11-keşif-vs-sömürü-hiperparametreler-ve-erken-yakınsama)
12. [Adım Adım 4 Tam Çözümlü Sınav Problemi (Ders Slaydı + $x^2$ + Sırt Çantası + TSP)](#12-adım-adım-4-tam-çözümlü-sınav-problemi)
13. [Genetik Algoritmaların Avantajları, Dezavantajları ve Uygulama Alanları](#13-avantajları-dezavantajları-ve-uygulama-alanları)

---

## 1. Genetik Algoritma Nedir? Biyolojik İlham ve Geleneksel Yöntemlerden Farkı

**Genetik Algoritmalar (GA)**, 1970'lerde **John Holland** tarafından geliştirilen, Charles Darwin'in **Doğal Seçilim (*"En uyumlu olanın hayatta kalması — Survival of the Fittest"*)** ve genetik evrim ilkelerinden esinlenen **popülasyon tabanlı, stokastik (olasılıksal), sezgisel (meta-heuristic) bir arama ve optimizasyon algoritmasıdır.**

### Neden Türev / Gradyan İniş Yerine Genetik Algoritma Kullanılır?

| Özellik | Klasik / Gradyan Tabanlı Optimizasyon | Genetik Algoritmalar (GA) |
| :--- | :--- | :--- |
| **Arama Birimi** | **Tek bir noktadan** hareket eder. | **Bir çözüm popülasyonundan** (paralel çoklu nokta) hareket eder! |
| **Türev / Süreklilik Şartı** | Fonksiyonun sürekli ve **türevlenebilir** olması şarttır. | **Türev gerektirmez!** Sadece uygunluk (fitness) değerini bilmesi yeterlidir (kara kutu fonksiyonlar). |
| **Çok Tepeli (Multimodal) Uzay** | İlk karşılaştığı **yerel optimuma (local optimum)** saplanır. | Popülasyon çeşitliliği + mutasyon sayesinde **yerel optimumlardan kaçıp global optimuma** ulaşabilir. |
| **Çalışma Uzayı** | Gerçek sayı parametreleri üzerinde doğrudan çalışır. | Parametrelerin **kodlanmış biçimi (kromozom)** üzerinde çalışır (kesikli, kombinatoryal, permütasyon). |
| **Geçiş Kuralı** | Deterministiktir. | **Olasılıksaldır (stokastik)** — ama kör/rastgele arama değildir; seçilimle yönlendirilir! |
| **Garanti** | Dışbükey problemlerde kesin optimum garanti. | Global optimumu **%100 garanti etmez**, ancak NP-Zor problemlerde makul sürede **optimuma çok yakın** çözümler bulur. |

---

## 2. Temel Kavramlar Sözlüğü

Ders slaytlarında (`YZM3217_lecture13` & `ML 00 Bölüm 8`) geçen biyoloji ↔ optimizasyon eşleştirmesi:

| Biyolojik Terim | GA Karşılığı | Somut Örnek |
| :--- | :--- | :--- |
| **Gen (Gene)** | Çözümün tek bir karar değişkeni veya bit pozisyonu | `10110` kromozomundaki 3. bit (`1`) veya TSP'deki tek bir şehir |
| **Alel (Allele)** | Bir genin alabileceği olası değer | İkili kodlamada `{0, 1}`; onluk kodlamada `{0..9}` |
| **Lokus (Locus)** | Bir genin kromozom üzerindeki konum indeksi | 1. pozisyon, 2. pozisyon, ..., $L$. pozisyon |
| **Kromozom / Birey** | Problemin **tam bir aday çözümü** | `x = 908123` veya `[İstanbul → Ankara → İzmir → Antalya]` |
| **Popülasyon (Population)** | Belirli bir nesildeki tüm aday çözümler kümesi | $N = 50$ kromozomluk havuz |
| **Genotip (Genotype)** | Çözümün kodlanmış içsel gösterimi | 5-bitlik ikili dizge `10110` |
| **Fenotip (Phenotype)** | Genotipin gerçek problem uzayındaki çözülmüş (decode) anlamı | `10110₂ = 22` sayısı veya bu sayıya karşılık gelen kanat profili |
| **Uygunluk (Fitness)** | Bir bireyin çözüm kalitesini ölçen sayısal skor $f(x)$ | $f(22) = 22^2 = 484$ veya turun ters uzunluğu $1/\text{Mesafe}$ |
| **Nesil (Generation)** | Seçim + Çaprazlama + Mutasyon sonrası oluşan yeni popülasyon | Nesil $t = 0, 1, 2, \dots, T$ |

---

## 3. Genetik Algoritma Yaşam Döngüsü ve Akış Diyagramı

```mermaid
flowchart TD
    Start(["1. Başlangıç Popülasyonu Oluştur<br/>(N adet rastgele geçerli kromozom — t = 0)"]) --> Eval["2. Uygunluk Değerlendirmesi<br/>(Her birey için f(xᵢ) hesapla)"]
    Eval --> Stop{"3. Durdurma Kriteri<br/>Sağlandı mı?"}
    Stop -->|"EVET"| End(["🏆 En İyi Çözümü (Kromozomu) Döndür"])
    Stop -->|"HAYIR"| Elit["(Opsiyonel) Elitizm:<br/>En iyi E bireyi doğrudan koru"]
    Elit --> Sel["4. Seçim (Selection)<br/>Rulet / Turnuva / Sıra ile ebeveynleri seç"]
    Sel --> Cross["5. Çaprazlama (Crossover, p_c ≈ 0.7–0.9)<br/>Ebeveyn genlerini birleştirip çocuk üret"]
    Cross --> Mut["6. Mutasyon (Mutation, p_m ≈ 0.001–0.05)<br/>Küçük olasılıkla gen değiştir (çeşitlilik)"]
    Mut --> Rep["7. Yeni Nesli Oluştur (t ← t + 1)<br/>(Eski popülasyonla değiştir / elitleri ekle)"]
    Rep --> Eval
```

### Sözde Kod (Pseudocode)
```text
t ← 0
P(0) ← Rastgele_Populasyon_Olustur(N)
Degerlendir(P(0))

WHILE NOT Durdurma_Kriteri_Saglandi(P(t), t):
    P_yeni ← Elitleri_Kopyala(P(t), E)
    WHILE |P_yeni| < N:
        ebeveyn1, ebeveyn2 ← Secim(P(t))           // Rulet, Turnuva, Rank
        IF rand() < p_c:
            cocuk1, cocuk2 ← Caprazla(ebeveyn1, ebeveyn2)
        ELSE:
            cocuk1, cocuk2 ← ebeveyn1, ebeveyn2
        cocuk1 ← Mutasyon(cocuk1, p_m)
        cocuk2 ← Mutasyon(cocuk2, p_m)
        P_yeni.ekle(cocuk1, cocuk2)
    P(t+1) ← P_yeni[0:N]
    Degerlendir(P(t+1))
    t ← t + 1

RETURN En_Iyi_Birey(P(t))
```

---

## 4. Kodlama (Representation) Yöntemleri

Problemi genetik algoritmaya **nasıl kodladığınız**, başarının yarısıdır! (`YZM3217_lecture13` & `ML 00 s. 222`):

| Kodlama Türü | Kromozom Örneği | Kullanıldığı Problemler | Derin Teknik Not & Dikkat Edilecek Tuzak |
| :--- | :--- | :--- | :--- |
| **1. İkili (Binary) Kodlama** | `1 0 1 1 0 1 0 1` | 0/1 Sırt Çantası, özellik seçimi, klasik fonksiyon optimizasyonu | En yaygın ve Şema Teorisi'ne en uygun yapıdır. **Hamming Uçurumu (Hamming Cliff) Tuzağı:** `7 = 0111` ile `8 = 1000` sayısal olarak komşudur ama ikili kodda **4 bit birden** değişmelidir! **Gray Kodu** komşu sayıların yalnızca 1 bit farklı olmasını sağlayarak bu sorunu çözer! |
| **2. Permütasyon (Sıralama) Kodlama** | `[3, 1, 5, 2, 4]` | **Gezgin Satıcı (TSP)**, iş çizelgeleme (Job-Shop), araç rotalama | Her eleman kromozomda **tam olarak bir kez** görünmelidir! Standart tek-noktalı çaprazlama tekrarlı/eksik şehir üreterek **geçersiz çözüm** yaratır → özel operatörler (**PMX, OX**) şarttır! |
| **3. Değer / Gerçek Sayı (Value / Real)** | `[2.45, -1.08, 7.92]` veya `908123` | Sürekli mühendislik optimizasyonu, YSA ağırlıkları, PID/Bulanık parametre ayarı | İkili kodlamadaki çözünürlük/uzunluk sorununu aşar. Aritmetik/BLX-α çaprazlama ve Gauss mutasyonu kullanılır. |
| **4. Ağaç (Tree) Kodlama** | `(+ (* x 3) (sin y))` | **Genetik Programlama (GP)**, sembolik regresyon, otomatik program üretimi | Sabit uzunluklu değildir; çaprazlama rastgele iki alt ağacın takası ile yapılır. |

### Sürekli Aralığı İkili Kodlamaya Çevirme Formülü (Sınavda Çok İşe Yarar!)
$x \in [a, b]$ aralığını $\epsilon$ hassasiyetle kodlamak için gereken bit sayısı $L$:

$$2^L - 1 \ge \frac{b - a}{\epsilon} \implies L = \left\lceil \log_2\!\left(\frac{b - a}{\epsilon} + 1\right) \right\rceil$$

$L$-bitlik bir ikili dizgenin onluk değeri $D$ ise gerçek sayıya (fenotipe) dönüşümü:

$$x = a + D \cdot \frac{b - a}{2^L - 1}$$

---

## 5. Uygunluk Fonksiyonu Tasarımı ve Kısıt Yönetimi

**Uygunluk fonksiyonu (Fitness Function)**, problemin amacını GA'nın anlayacağı tek bir skaler kalite skoruna çevirir; evrimin "doğa"sıdır.

### 5.1. Minimizasyon → Maksimizasyon ve Negatif Fitness Dönüşümü
Klasik Rulet Tekerleği seçiminde tüm uygunluk değerleri **pozitif ve büyüdükçe daha iyi** olmalıdır:
* **Minimizasyon ($g(x)$ küçültülecekse, ör. TSP mesafesi):**
  $$f(x) = \frac{1}{1 + g(x)} \qquad \text{veya} \qquad f(x) = C_{\max} - g(x)$$
* **Negatif değer alan fonksiyonlar (ör. hocanın `f(x) = -11` örneği):**
  Rulet tekerleği negatif dilim çizemez! Çözüm: **Kaydırma (Shifting)** $f'(x) = f(x) - f_{\min} + \epsilon$ ya da negatif değerlerden hiç etkilenmeyen **Turnuva / Sıra (Rank) Seçimi** kullanmak!

### 5.2. Kısıtlı Optimizasyonda 3 Strateji (Örn. Sırt Çantası Ağırlık Limiti)
1. **Ceza Fonksiyonu (Penalty Method — En Yaygın):** Kısıtı ihlal eden kromozomu tamamen silmek yerine uygunluğundan ceza düşülür:
   $$f_{\text{ceza}}(x) = f(x) - \lambda \cdot \max(0, \text{Ağırlık}(x) - W_{\max})$$
   *(Neden direkt silmiyoruz? Çünkü geçersiz ama yüksek potansiyelli bir birey başka bir bireyle çaprazlandığında mükemmel geçerli bir çocuk üretebilir — "köprü bireyler"!)*
2. **Onarım Algoritması (Repair):** Kısıtı aşan kromozomdaki en düşük değerli öğeler ağırlık limitin altına inene kadar çıkarılır.
3. **Özel Kodlama:** Çözümün doğası gereği kısıtı ihlal etmesini imkânsız kılan kodlama (ör. TSP'de permütasyon).

---

## 6. Seçim (Selection) Yöntemleri

Seçim operatörü, hangi bireylerin ebeveyn olarak üreyeceğini belirler ve **Seçim Baskısını (Selection Pressure)** yönetir:
* **Çok yüksek seçim baskısı:** Sadece en iyi 1–2 birey sürekli seçilir → çeşitlilik hızla ölür → **Erken Yakınsama!**
* **Çok düşük seçim baskısı:** Herkes neredeyse eşit seçilir → arama **rastgele aramaya** dönüşür, yakınsama çok yavaşlar!

![Genetik Algoritma Operatörleri: Rulet Tekerleği, Tek/İki Noktalı Çaprazlama ve Mutasyon](../assets/images/10_ga_evrim_ve_operatorler.png)

| Seçim Yöntemi | Çalışma Mekanizması & Formül | Güçlü Yönleri | Kritik Zayıflıkları |
| :--- | :--- | :--- | :--- |
| **1. Rulet Tekerleği (Roulette Wheel)** | Her bireyin seçilme olasılığı uygunluğuyla orantılıdır:<br/>$P_i = \dfrac{f_i}{\sum_{j=1}^N f_j}$<br/>Kümülatif olasılık $C_i$ hesaplanır, $r \sim U(0,1)$ çekilir. | Kavramsal olarak çok sade ve doğrudan Darwin'i yansıtır. | 1) **Negatif fitness'ta çalışmaz!**<br/>2) **Süper Birey Tuzağı:** Bir birey %90 dilim alırsa tek başına tüm popülasyonu ele geçirir (**erken yakınsama**).<br/>3) Geç nesillerde tüm bireyler benzer skorluysa (`98, 99, 100`) dilimler eşitlenir, seçim baskısı kaybolur! |
| **2. Stokastik Evrensel Örnekleme (SUS)** | Rulette $N$ kez rastgele çevirmek yerine eşit aralıklı $N$ ibreyi **tek dönüşte** kullanır. | Rulet tekerleğindeki örnekleme varyansını ve şanssızlık sapmasını sıfıra yaklaştırır. | Yine pozitif fitness ve ölçekleme gerektirir. |
| **3. Turnuva Seçimi (Tournament)** | Popülasyondan rastgele $k$ birey çekilir (tipik $k=2$ veya $k=3$), aralarındaki **en iyi** seçilir. | ✅ **Negatif fitness'ta sorunsuz çalışır!**<br/>✅ Toplam fitness gerekmez (paralel çalışır).<br/>✅ $k$ parametresiyle seçim baskısı hassasça ayarlanır ($k$ büyüdükçe baskı artar). | $k$ çok büyük seçilirse çeşitlilik hızlı düşer. |
| **4. Sıra Tabanlı Seçim (Rank Selection)** | Bireyler en kötüden (`rank=1`) en iyiye (`rank=N`) sıralanır; olasılık ham fitness'a değil **sıra numarasına** göre verilir: $P_i = \frac{r_i}{\sum r_j}$. | ✅ Süper bireyin popülasyonu domine etmesini önler.<br/>✅ Negatif fitness'ta ve birbirine çok yakın fitness'larda sabit seçim baskısı sağlar. | Tüm popülasyonu sıralamak $O(N \log N)$ maliyeti getirir; çok iyi bir bireyin gerçek üstünlüğünü fazla törpüleyebilir. |
| **5. Elitizm (Elitism)** | Her neslin en iyi $E$ bireyi (genellikle $E=1$ veya $2$, %1–%5) **çaprazlama ve mutasyona uğratılmadan** doğrudan sonraki nesle kopyalanır. | ✅ Şimdiye dek bulunan **en iyi çözümün çaprazlama/mutasyon yüzünden kaybedilmesini kesin olarak engeller!** (En iyi fitness eğrisi monoton artar.) | Elit oranı çok yüksek seçilirse (%30–%50) popülasyon erken kilitlenir. |

---

## 7. Çaprazlama (Crossover) Operatörleri

Çaprazlama, iki ebeveynin iyi genetik özelliklerini (**yapı taşlarını**) birleştirerek her ikisinden de daha üstün çocuklar üretmeyi hedefler. Tipik olasılığı **$p_c \in [0.6, 0.95]$** (çoğunlukla `0.8`) yüksektir.

### 7.1. İkili ve Değer Kodlama İçin Çaprazlama
1. **Tek Noktalı (Single-Point) Çaprazlama:** Rastgele bir $k$ kesim noktası seçilir; kuyruk kısımları takas edilir.
   * `P1 = 1011 | 0010`, `P2 = 0100 | 1101` → `C1 = 1011 1101`, `C2 = 0100 0010`.
   * *Konumsal Yanlılık (Positional Bias):* Kromozomun en başındaki ve en sonundaki genler tek kesimde daima ayrılır.
2. **İki Noktalı (Two-Point) Çaprazlama:** İki kesim noktası arasındaki orta blok takas edilir. Konumsal yanlılığı azaltır.
   * `P1 = 10 | 1100 | 10`, `P2 = 01 | 0011 | 01` → `C1 = 10 0011 10`, `C2 = 01 1100 01`.
3. **Tekdüze (Uniform) Çaprazlama:** Her gen pozisyonu için rastgele bir ikili maske (`0/1`) atılır (yazı-tura). Maske `1` ise P1'den, `0` ise P2'den alınır. Konumsal yanlılığı tamamen kaldırır ama uzun yapı taşlarını daha çok böler.
4. **Aritmetik (Arithmetic) Çaprazlama *(Gerçek Sayılar İçin)*:** $\alpha \in [0, 1]$ katsayısıyla dışbükey doğrusal birleşim:
   $$C_1 = \alpha P_1 + (1 - \alpha) P_2, \qquad C_2 = (1 - \alpha) P_1 + \alpha P_2$$

### 7.2. Permütasyon Kodlama İçin Özel Çaprazlama (TSP — Sınavda Fark Yaratır!)
Standart tek noktalı çaprazlama `P1 = [1 2 3 | 4 5]` ve `P2 = [5 4 1 | 2 3]` üzerinde uygulanırsa `C1 = [1 2 3 2 3]` gibi **geçersiz** (2 ve 3 iki kez, 4 ve 5 hiç yok!) bir rota üretir! Bu yüzden özel permütasyon çaprazlamaları kullanılır:
* **Sıralı Çaprazlama (OX — Order Crossover):**
  1. P1'den iki kesim noktası arasındaki orta dilim doğrudan C1'e kopyalanır.
  2. İkinci kesim noktasından başlayarak P2 dairesel taranır; C1'de **henüz bulunmayan** şehirler sırasıyla boş yerlere doldurulur!
  * *Örnek:* `P1 = [1, 2 | 3, 4, 5 | 6, 7]`, `P2 = [5, 4 | 6, 7, 2 | 1, 3]`
  * Orta dilim kopyalanır: `C1 = [_, _, 3, 4, 5, _, _]`
  * P2'nin 2. kesimden sonraki sırası: `1, 3(var), 5(var), 4(var), 6, 7, 2` → Kalan sırayla yerleştirilir: **`C1 = [7, 2, 3, 4, 5, 1, 6]`** (Geçerli permütasyon!).
* **Kısmi Eşlemeli Çaprazlama (PMX — Partially Mapped Crossover):** İki kesim noktası arasındaki elemanlar arasında birebir eşleme haritası kurarak çakışan şehirleri eşlenikleriyle değiştirir.

---

## 8. Mutasyon (Mutation) Operatörleri

Mutasyon, genetik çeşitliliği koruyan ve popülasyondan tamamen silinmiş bir gen değerini geri kazandırabilen **tek keşif (exploration) mekanizmasıdır**. Tipik olasılığı düşüktür: **$p_m \in [0.001, 0.05]$** (pratikte sıklıkla **$p_m \approx 1/L$**, yani kromozom başına ortalama 1 gen!).

* **Bit Çevirme (Bit-Flip) — İkili Kodlama:** Seçilen bit terslenir (`0 → 1`, `1 → 0`).
* **Takas (Swap) — Permütasyon:** Rastgele iki konumun yerleri değiştirilir (`[1, 2, 3, 4, 5]` → `[1, 4, 3, 2, 5]`).
* **Ters Çevirme (Inversion) — Permütasyon:** İki indeks arasındaki alt dizi ters çevrilir (`[1, |2, 3, 4|, 5]` → `[1, 4, 3, 2, 5]`). TSP'de çaprazlaşan kenarları açtığı için çok etkilidir!
* **Karıştırma (Scramble) — Permütasyon:** Seçilen alt aralıktaki elemanlar rastgele karıştırılır.
* **Gauss (Gaussian) Mutasyonu — Gerçek Sayı:** Gene küçük sıfır ortalamalı normal gürültü eklenir: $x_i' = x_i + \mathcal{N}(0, \sigma^2)$.

> **💡 Kritik Yorum Sorusu:** *"Mutasyon oranı $p_m = 0$ yapılırsa ne olur? $p_m = 0.5$ yapılırsa ne olur?"*
> * **$p_m = 0$:** Başlangıç popülasyonunda 4. pozisyondaki tüm bireyler `0` ise, hiçbir çaprazlama işlemi oraya `1` getiremez! Arama uzayının bir kısmı kalıcı olarak erişilemez olur ve algoritma **yerel optimuma (erken yakınsamaya)** kilitlenir.
> * **$p_m = 0.5$:** Çaprazlama ile biriktirilen tüm iyi yapı taşları her nesilde tahrip edilir; GA evrimsel belleğini kaybedip **kör rastgele aramaya (Random Search)** dönüşür ve hiç yakınsayamaz!

---

## 9. Durdurma (Sonlandırma) Kriterleri

`YZM3217_lecture13` & `ML 00` ders notlarında belirtilen 5 temel sonlandırma koşulu:
1. **Maksimum Nesil Sayısına Ulaşma** (ör. $T = 500$ nesil).
2. **Hedef / Yeterli Uygunluk Değerine Erişme** (ör. hata $< 0.001$).
3. **Yakınsama / Durgunluk (Stagnation):** Ardışık $K$ nesil boyunca (ör. son 50 nesil) en iyi uygunlukta anlamlı bir iyileşme olmaması.
4. **Zaman veya Hesaplama Bütçesinin Dolması** (ör. maksimum 60 saniye veya 100.000 fitness değerlendirmesi).
5. **Popülasyon Çeşitliliğinin Sıfırlanması** (tüm bireylerin birbirinin kopyası hâline gelmesi).

---

## 10. Derin Matematiksel Teori: Holland'ın Şema Teoremi ve Yapı Taşı Hipotezi

*"Genetik Algoritmalar neden ve nasıl çalışır?"* sorusunun akademik cevabı **John Holland'ın Şema Teoremi (1975)** ve **David Goldberg'ün Yapı Taşı Hipotezi (1989)**'dir!

### 10.1. Şema (Schema) Nedir?
Bir şema $H$, `{0, 1, *}` alfabesinden oluşan bir **benzerlik şablonudur** (`*` = "fark etmez / joker").
* Örneğin $H = \texttt{1*0**}$ şeması `10000`, `11011`, `10010` gibi 1. biti `1` ve 3. biti `0` olan tüm kromozomları temsil eder.
* **Derece (Order — $o(H)$):** Şemadaki sabit (joker olmayan) pozisyon sayısı. `1*0**` için $o(H) = 2$.
* **Tanımlayıcı Uzunluk (Defining Length — $\delta(H)$):** İlk ve son sabit pozisyon arasındaki uzaklık. `1*0**` için konumlar 1 ve 3 → $\delta(H) = 3 - 1 = 2$. *(Örn. `1***0` için $o=2$ ama $\delta = 5 - 1 = 4$, dolayısıyla çaprazlamada bölünme riski çok daha yüksektir!)*

### 10.2. Holland'ın Şema Teoremi (Temel GA Teoremi)
$t$. nesilde popülasyonda $H$ şemasına uyan birey sayısı $m(H, t)$, bu şemanın ortalama uygunluğu $f(H)$ ve tüm popülasyonun ortalama uygunluğu $\bar{f}$ olsun. Rulet seçimi, tek noktalı çaprazlama ($p_c$) ve bit mutasyonu ($p_m$) altında sonraki nesilde beklenen kopya sayısı:

$$\mathbb{E}\big[m(H, t+1)\big] \;\ge\; m(H, t) \cdot \frac{f(H)}{\bar{f}} \cdot \left[ 1 - p_c \frac{\delta(H)}{L - 1} - o(H)\, p_m \right]$$

* **Üç Çarpanın Anlamı:**
  1. $\dfrac{f(H)}{\bar{f}}$: Ortalamanın üzerinde uygunluğa sahip şemalar **üstel olarak büyür**, altındakiler elenir!
  2. $1 - p_c \dfrac{\delta(H)}{L-1}$: **Tanımlayıcı uzunluğu ($\delta$) kısa** olan şemaların çaprazlama ile bölünme olasılığı düşüktür (hayatta kalır).
  3. $- o(H) p_m$: **Derecesi ($o$) düşük** olan şemaların mutasyonla bozulma olasılığı düşüktür.

### 10.3. Yapı Taşı Hipotezi (Building Block Hypothesis — Goldberg)
Şema Teoremi'nin doğrudan sonucu şudur: **Kısa ($\delta$ küçük), düşük dereceli ($o$ küçük) ve ortalamanın üstünde uygunluğa sahip şemalara "Yapı Taşları" (Building Blocks)** denir. GA, farklı kromozomlardaki bu küçük iyi Lego parçalarını örtük paralellik (*implicit parallelism*) ile eşzamanlı keşfeder ve çaprazlama yoluyla birleştirerek daha büyük, global optimuma yakın çözümler inşa eder!

---

## 11. Keşif vs Sömürü, Hiperparametreler ve Erken Yakınsama

Her sezgisel algoritmada iki zıt kuvvet arasında hassas bir denge vardır:
* **Keşif (Exploration):** Arama uzayının hiç ziyaret edilmemiş yeni bölgelerini araştırmak → **Mutasyon**, büyük popülasyon, düşük seçim baskısı, yüksek bozucu çaprazlama (Uniform).
* **Sömürü (Exploitation):** Şimdiye dek bulunan iyi çözümlerin çevresini derinlemesine iyileştirmek → **Seçim**, **Elitizm**, yüksek seçim baskısı, koruyucu çaprazlama.

![Genetik Algoritma Dinamikleri: Çok Tepeli Yüzey, Yakınsama ve Çeşitlilik](../assets/images/11_ga_yakinsama_ve_erken_yakinsama.png)

### Erken Yakınsama (Premature Convergence) Nedir ve Nasıl Önlenir?
* **Tanım:** Algoritma henüz global optimumu bulamadan, vasat ama başlangıçta diğerlerinden daha iyi görünen bir **yerel optimum (süper birey)** hızla popülasyonun tamamına yayılır; genetik çeşitlilik sıfıra çöker (`std(x) → 0`) ve evrim kilitlenir (Şekil 11-B/C kırmızı kesikli eğri!).
* **Önleme Reçetesi (Sınavda Yorum Sorusu Cevabı!):**
  1. Rulet yerine **Sıra (Rank)** veya düşük $k$'lı ($k=2$) **Turnuva Seçimi** kullanarak seçim baskısını frenlemek.
  2. **Popülasyon boyutunu ($N$)** artırmak.
  3. **Uyarlanabilir (Adaptive) Mutasyon:** Çeşitlilik düştükçe $p_m$'yi geçici olarak yükseltmek.
  4. **Paylaşım / Nişleme (Fitness Sharing / Crowding):** Birbirine çok benzeyen bireylerin uygunluğunu paylaşmaya zorlayarak farklı tepelerde alt popülasyonlar yaşatmak.
  5. **Ada Modeli (Island Model):** Birden fazla bağımsız popülasyonu paralel evrimleştirip belirli nesillerde göç (*migration*) yaptırmak.

---

## 12. Adım Adım 4 Tam Çözümlü Sınav Problemi

### 🏆 Problem 1: Hocanın `YZM3217_lecture13.pdf` (Slayt 36–41) 6-Genli Örneği

* **Problem Tanımı:** Kromozomlar 6 onluk genden (`abcdef`, her gen $\in \{0..9\}$) oluşur. Amaç uygunluk fonksiyonunu **maksimize** etmektir:
  $$f(x) = (a + c + e) - (b + d + f)$$
  *(Teorik Global Maksimum: $x^* = 909090 \implies f(x^*) = (9+9+9)-(0+0+0) = +27$.)*

* **Adım 1 — Başlangıç Popülasyonu (Nesil 0) ve Uygunluk Hesabı:**

| Birey | Kromozom (`abcdef`) | Hesaplama: $(a+c+e)-(b+d+f)$ | Uygunluk $f(x)$ | Sıralama |
| :---: | :---: | :--- | :---: | :---: |
| $x_1$ | `435216` | $(4+5+1) - (3+2+6) = 10 - 11$ | **$-1$** | 3. |
| $x_2$ | `173965` | $(1+3+6) - (7+9+5) = 10 - 21$ | **$-11$** | 4. *(Elenir)* |
| $x_3$ | `248012` | $(2+8+1) - (4+0+2) = 11 - 6$ | **$+5$** | 2. |
| $x_4$ | `908123` | $(9+8+2) - (0+1+3) = 19 - 4$ | **$+15$** | **1. (En İyi)** |

*Toplam Uygunluk (Nesil 0) $= -1 - 11 + 5 + 15 = \mathbf{+8}$, Ortalama $= \mathbf{+2.0}$.*

* **Adım 2 — Seçim (Sıralama / En İyi 3 Korunur):** $x_4 (+15),\ x_3 (+5),\ x_1 (-1)$ seçilir; en kötü $x_2 (-11)$ elenir.
* **Adım 3 — Çaprazlama Operasyonları:**
  * **Çift 1 (Tek Noktalı Çaprazlama — Ortadan, 3. gen sonrası: $x_4$ ve $x_3$):**
    * $x_4 = \texttt{908 | 123}$ ve $x_3 = \texttt{248 | 012}$
    * $\implies O_1 = \mathbf{908012}$, $O_2 = \mathbf{248123}$
  * **Çift 2 (İki Noktalı Çaprazlama — Ortadaki 2 gen [3. ve 4. gen]: $x_3$ ve $x_1$):**
    *(Not: Slayt 38 metninde sıralamaya atıfla yazım karışıklığı olsa da Slayt 40'taki şekil birebir $x_3$ ve $x_1$'i çaprazlamaktadır.)*
    * $x_3 = \texttt{24 | 80 | 12}$ ve $x_1 = \texttt{43 | 52 | 16}$
    * $\implies O_3 = \mathbf{245212}$, $O_4 = \mathbf{438016}$

* **Adım 4 — Yeni Popülasyon (Nesil 1) Değerlendirmesi:**

| Yeni Birey | Kromozom | Hesaplama: $(a+c+e)-(b+d+f)$ | Yeni Uygunluk $f(O)$ |
| :---: | :---: | :--- | :---: |
| $O_1$ | `908012` | $(9+8+1) - (0+0+2) = 18 - 2$ | **$+16$** *(Yeni Rekor!)* |
| $O_2$ | `248123` | $(2+8+2) - (4+1+3) = 12 - 8$ | **$+4$** |
| $O_3$ | `245212` | $(2+5+1) - (4+2+2) = 8 - 8$ | **$0$** |
| $O_4$ | `438016` | $(4+8+1) - (3+0+6) = 13 - 9$ | **$+4$** |

* **Evrimsel Sonuç:** Sadece **1 nesilde** toplam uygunluk **`+8`'den `+24`'e (3 katına!)**, ortalama **`+2.0`'dan `+6.0`'a**, en iyi birey **`+15`'ten `+16`'ya** yükselmiş ve tüm negatif bireyler elenmiştir!

![YZM3217 Ders Slaydı Örneği: Nesil 0'dan Nesil 1'e Uygunluk Artışı](../assets/images/12_ga_ornek_problem_cozumu.png)

---

### 🏆 Problem 2: Klasik İkili Kodlama — $f(x) = x^2$ Maksimizasyonu ($x \in [0, 31]$)

*(Sınavlarda elle hesaplama sorusu olarak en sık sorulan klasik Goldberg problemidir!)*
* **Kodlama:** $[0, 31]$ tam sayıları için $2^5 = 32 \implies L = 5\text{ bit}$.
* **Başlangıç Popülasyonu (Nesil 0) ve Rulet Tekerleği Hesabı:**

| Birey | İkili (Genotip) | Onluk $x$ (Fenotip) | $f(x) = x^2$ | Seçilme Olasılığı $P_i = f_i / \sum f$ | Beklenen Kopya ($N \cdot P_i$) | Kümülatif $C_i$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `01101` | $13$ | $169$ | $169 / 1170 = \mathbf{0.1444}$ | $0.58$ | $0.1444$ |
| 2 | `11000` | $24$ | $576$ | $576 / 1170 = \mathbf{0.4923}$ | $1.97$ | $0.6368$ |
| 3 | `01000` | $8$ | $64$ | $64 / 1170 = \mathbf{0.0547}$ | $0.22$ | $0.6915$ |
| 4 | `10011` | $19$ | $361$ | $361 / 1170 = \mathbf{0.3085}$ | $1.23$ | $1.0000$ |
| **Toplam** | — | — | **$1170$** | **$1.0000$** | **$4.00$** | *(Ort: $292.5$)* |

* **Rulet Seçimi:** Rastgele sayılar $r = \{0.10,\ 0.45,\ 0.60,\ 0.85\}$ gelsin:
  * $0.10 \in [0, 0.1444] \to$ **Birey 1 (`01101`)**
  * $0.45 \in (0.1444, 0.6368] \to$ **Birey 2 (`11000`)**
  * $0.60 \in (0.1444, 0.6368] \to$ **Birey 2 (`11000`)** *(En iyi birey 2 kez seçildi!)*
  * $0.85 \in (0.6915, 1.0000] \to$ **Birey 4 (`10011`)** *(En kötü Birey 3 elendi!)*
* **Tek Noktalı Çaprazlama:**
  * Çift 1 (`0110|1` × `1100|0`, kesim = 4): → `01100` ($x=12,\ f=144$) ve `11001` ($x=25,\ f=625$!).
  * Çift 2 (`11|000` × `10|011`, kesim = 2): → `11011` ($x=27,\ f=729$!) ve `10000` ($x=16,\ f=256$).
* **Bit Mutasyonu:** `11011`'in 3. biti (`0 → 1`) mutasyona uğrasın → **`11111`** ($x=31,\ f=961$ — **GLOBAL OPTİMUM!**).
* **Sonuç:** Popülasyon toplamı `1170`'ten `144 + 625 + 961 + 256 = 1986`'ya (ortalama `292.5 → 496.5`) sıçradı!

---

### 🏆 Problem 3: 0/1 Sırt Çantası (Knapsack) Problemi — Kısıt & Ceza Fonksiyonu

* **Veri:** Maksimum kapasite $W_{\max} = 10\text{ kg}$. 4 eşya:
  * Eşya 1: $(w_1=4, v_1=10)$, Eşya 2: $(w_2=5, v_2=12)$, Eşya 3: $(w_3=3, v_3=7)$, Eşya 4: $(w_4=2, v_4=6)$.
* **Kodlama:** 4-bit ikili kromozom (`1` = çantaya al, `0` = alma).
* **Ceza Fonksiyonlu Uygunluk:** $f(x) = \sum v_i x_i - 5 \cdot \max\big(0,\ \sum w_i x_i - 10\big)$ (aşım başına 5 puan ceza).
  * `1011` → Ağırlık $= 4+3+2 = 9 \le 10$ (geçerli!), Değer $= 10+7+6 = \mathbf{23}$.
  * `1110` → Ağırlık $= 4+5+3 = 12 > 10$ (2 kg aşım!), Değer $= 29$, Ceza $= 5 \times 2 = 10 \implies f = 29 - 10 = \mathbf{19}$.
  * `0111` → Ağırlık $= 5+3+2 = 10 \le 10$ (tam kapasite!), Değer $= 12+7+6 = \mathbf{25}$ *(Optimum!)*.
* **Sınav Yorumu:** `1110` gibi kısıtı hafif aşan bireye doğrudan `0` vermek yerine kademeli ceza vermek, çaprazlama sırasında `1110` ile `0001` gibi bireylerin birleşip `0111` optimumunu üretmesini mümkün kılar!

---

### 🏆 Problem 4: Gezgin Satıcı Problemi (TSP) — Permütasyon Kodlama Tasarımı

* **Problem:** 5 şehir (`A, B, C, D, E`) her birinden tam bir kez geçip başlangıca dönen **en kısa turu** bulmak.
* **Doğru GA Tasarımı (Sınavda Tasarım Sorusu Gelirse!):**
  1. **Kodlama:** Permütasyon kodlama, örn. `[A, D, B, E, C]`. *(İkili kodlama burada geçersiz turlar üretir, kullanılmaz!)*
  2. **Uygunluk:** Minimizasyon problemi olduğu için $f(\text{tur}) = \dfrac{1}{\text{Toplam Mesafe}(\text{tur})}$.
  3. **Seçim:** Turnuva seçimi ($k=3$) + Elitizm ($E=1$).
  4. **Çaprazlama:** **OX (Order Crossover)** veya **PMX** *(standart 1-noktalı çaprazlama YASAK — şehir tekrarı yaratır!)*.
  5. **Mutasyon:** **Inversion (Ters Çevirme)** veya **Swap (Takas)** *(bit-flip yapılamaz!)*.

---

## 13. Avantajları, Dezavantajları ve Uygulama Alanları

### Avantajlar
* Türev, süreklilik veya dışbükeylik şartı aramaz; karmaşık, gürültülü ve kombinatoryal NP-Zor problemlerde son derece etkilidir.
* Popülasyon tabanlı olduğu için **doğal olarak paralelleştirilebilir** ve çoklu hedefli optimizasyonda (**NSGA-II — Pareto Cephesi**) benzersizdir.
* Makine öğrenmesi modelleriyle hibritlenebilir (YSA hiperparametre/mimari araması — Neuroevolution, özellik seçimi, Bulanık Mantık üyelik fonksiyonu optimizasyonu!).

### Dezavantajlar
* **Global optimumu kesin garanti etmez**; stokastik olduğu için her çalıştırmada farklı sonuca gidebilir.
* **Uygunluk fonksiyonu değerlendirmesi pahalıysa** (ör. her kromozom için 10 dakikalık CFD aerodinamik simülasyonu) çok yüksek işlem maliyeti doğurur.
* Kodlama, uygunluk fonksiyonu ve hiperparametre ($N, p_c, p_m$) tasarımı problem bağımlıdır ve ustalık ister.

### Başlıca Uygulama Alanları (`YZM3217` & `ML 00`)
* Rotalama ve çizelgeleme (TSP, ders/sınav programı, fabrika iş çizelgeleme, uçuş ekibi planlama).
* Mühendislik tasarımı (NASA'nın evrimleşmiş uydu anteni, uçak kanat profili, devre/VLSI yerleşimi).
* Finans (portföy optimizasyonu, alım-satım kural keşfi).
* Yapay Zekâ ve ML (özellik seçimi, hiperparametre optimizasyonu, sinir ağı mimarisi araması — NAS).

---

⬅️ [Bölüm 3: Makine Öğrenmesi Algoritmaları](03-makine-ogrenmesi-algoritmalari.md) | 🏠 [Ana Sayfa](../README.md) | ➡️ [Bölüm 5: Uzman Sistemler](05-uzman-sistemler.md)
