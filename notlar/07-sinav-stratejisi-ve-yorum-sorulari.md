# 🎯 Bölüm 7: Sınav Stratejisi, Başlık Kontrol Listesi ve Derin Yorum Soruları Bankası

> **📌 Sınav İstihbaratı (Ders Notu Özeti):**
> * **Soru Tarzı:** Ezber/tanım değil, **vizedeki gibi derin yorum, senaryo analizi ve "ne oluyor, nasıl işliyor?"** soruları!
> * **Ağırlık Dağılımı:**
>   1. **🧬 Genetik Algoritmalar:** **30–40 Puan KESİN!** *(Hem tasarım/yorum hem adım adım hesaplama/operatör analizi)*
>   2. **🧠 Makine Öğrenmesi Algoritmaları:** **KESİN 1 Soru** *(Algoritma seçimi, mekanizma, bias–variance, uzaklık/ölçekleme veya hesaplama)*
>   3. **📊 Veri & Veri Bilimi:** **Muhtemelen 1 Soru** *(Ön işleme, uzaklık metrikleri, boyut laneti, veri sızıntısı, ölçek türleri)*
>   4. **🌫️ Bulanık Mantık:** **Ders dokümanında anlattığı kadar** *(Klasik vs Bulanık, ≠ Olasılık, 3 üyelik fonksiyonu, min/max/1-μ, 4 aşama FIS, Mamdani/Sugeno, Centroid & 26°C fan örneği)*
>   5. **🏛️ Uzman Sistemler & 🤖 Yapay Zekâya Giriş:** Kavramsal ve karşılaştırmalı yorum soruları (Özellikle mimari, İleri/Geri zincirleme, YZ türleri, etik & açıklanabilirlik).
> * **Altın Uyarı:** *"Dökümanlardaki başlıklara dikkat edin; ne oluyor, nasıl işliyor iyi öğrenin!"*

---

## ✅ 1. Tüm Ders Dokümanları Ana Başlıklar Hızlı Kontrol Listesi

Sınava girmeden önce her bir başlığın *"Ne işe yarar? Nasıl işler? Zayıf noktası nedir?"* sorularına takılmadan cevap verebilmelisiniz:

- [ ] **Veri & Veri Bilimi:** DIKW Piramidi • Nitel/Nicel & NOIR (Nominal, Ordinal, Interval, Ratio) • 5V Büyük Veri • CRISP-DM 6 Aşama • Verilerin Sayısallaştırılması • Eksik Veri (MCAR/MAR/MNAR) & Aykırı Değer (IQR/Z-score) • Ölçekleme (Min-Max, Z-Score) & Veri Sızıntısı • **9 Uzaklık Metriği** (Öklid, Kosinüs, Hamming, Manhattan, Chebyshev, Minkowski, Jaccard, Haversine, Sørensen-Dice) & Boyut Laneti.
- [ ] **Yapay Zekâya Giriş:** 4 Yaklaşım (İnsan vs Rasyonel × Düşünme vs Davranma) • AI ⊃ ML ⊃ DL ⊃ GenAI • Tarihçe & AI Kışları • Turing Testi vs Çin Odası • **Kabiliyet Türleri** (ANI, AGI, ASI) • **İşlevsellik Türleri** (Reaktif, Sınırlı Bellek, Zihin Teorisi, Öz-Farkındalık) • Zeki Etmenler & PEAS • Alt Dallar, Uygulamalar, Etik/XAI/ALVIN sorumluluk sorusu.
- [ ] **Makine Öğrenmesi:** Denetimli/Denetimsiz/Pekiştirmeli • Özellik Seçimi (Filter: IG, S2N; Wrapper: Forward/Backward) & Çıkarımı (PCA vs LDA) • Doğrusal/Lojistik/Ridge/Lasso Regresyon • **Karar Ağaçları** (Entropi, Bilgi Kazancı, Gini, Budama) • **Rassal Orman** (Bagging, Özellik Rastgeleliği, OOB, Monte Carlo oyunu) • **KNN & LVQ** • **SVM** (Maksimum Marjin, Destek Vektörleri, $C$, Kernel Trick) • **Naive Bayes** (Koşullu bağımsızlık, Laplace) • **K-Means, DBSCAN, SOM & Kod Kitabı** • **Apriori** (Support, Confidence, Lift) • **YSA (Perceptron/XOR/Backprop/ReLU) & Derin Öğrenme (CNN/RNN/GAN/Autoencoder)** • Bias-Variance, K-Fold CV, Confusion Matrix, Precision/Recall/F1, ROC-AUC.
- [ ] **Genetik Algoritmalar (30–40 PUAN!):** Doğal Seçilim • Gen/Alel/Kromozom/Popülasyon/Genotip-Fenotip • Yaşam Döngüsü • 4 Kodlama (İkili+Gray, Permütasyon, Değer, Ağaç) • Uygunluk Fonksiyonu & Ceza/Negatif Kaydırma • 5 Seçim (Rulet, SUS, Turnuva, Rank, Elitizm) • Çaprazlama (1-Nokta, 2-Nokta, Uniform, Aritmetik, OX/PMX) • Mutasyon (Bit-Flip, Swap, Inversion, Gauss) • Durdurma Kriterleri • **Şema Teoremi & Yapı Taşı Hipotezi** • **Keşif vs Sömürü & Erken Yakınsama** • `f(x)=(a+c+e)-(b+d+f)` ve $f(x)=x^2$ tam çözümü!
- [ ] **Uzman Sistemler:** Bilgi–Kontrol Ayrımı • 6 Bileşenli Mimari (`Nasıl?` / `Neden?` Açıklama) • Bilgi Gösterimi (IF-THEN, Çerçeve, Anlamsal Ağ) • **İleri vs Geri Zincirleme** • Çatışma Çözme & Rete • **MYCIN Kesinsizlik Faktörü (MB, MD, CF)** • DENDRAL/MYCIN/XCON • Bilgi Edinme Darboğazı & Kırılganlık.
- [ ] **Bulanık Mantık:** Klasik (Aristo 0/1) vs Bulanık (Zadeh 1965) • **Bulanık Mantık ≠ Olasılık** • Dilsel Değişken & $\mu(x)$ • 3 Üyelik Fonksiyonu (Üçgen, Yamuk, Gauss) • Küme İşlemleri (`min`, `max`, `1-μ`) & EĞER–İSE • FIS 4 Aşama • **Mamdani vs Sugeno (TSK)** • **Centroid ($z^* = \sum z\mu / \sum\mu$)** • 26°C Akıllı Fan Hızı (%74) çözümü & kullanım alanları.

---

## 🧠 2. 22 Adet Derin "Vize Tarzı" Yorum Sorusu ve Tam Akademik Cevap Anahtarı

### 🧬 A. Genetik Algoritmalar Yorum ve Tasarım Soruları (30–40 Puan Odağı!)

#### Soru 1: Bir mühendis, karmaşık ve çok tepeli (multimodal) bir optimizasyon probleminde Genetik Algoritma çalıştırıyor; ancak 15. nesilden itibaren popülasyondaki tüm kromozomların neredeyse aynı gen dizisine dönüştüğünü ve algoritmanın global optimum yerine çok daha düşük bir yerel optimumda takılı kaldığını gözlemliyor. Bu olguya ne ad verilir, neden gerçekleşmiştir ve en az 4 somut çözüm öneriniz nedir?
> **✅ Tam Puanlık Cevap:**
> Bu olgu **Erken Yakınsama (Premature Convergence)**'dır. Nedeni **Keşif (Exploration) ile Sömürü (Exploitation) dengesinin sömürü lehine aşırı bozulmasıdır**:
> * Yüksek seçim baskısı (ör. Rulet tekerleğinde bir "süper bireyin" orantısız dilim kapması veya Turnuva boyutunun $k$ çok büyük seçilmesi) ya da aşırı yüksek elitizm oranı, vasat bir yerel optimumun genlerini hızla tüm popülasyona yaymıştır.
> * Mutasyon oranının ($p_m$) sıfır veya aşırı düşük olması nedeniyle kaybolan aleller geri getirilememiş, genetik çeşitlilik sıfıra çökmüştür.
>
> **4 Somut Çözüm:**
> 1. **Seçim Baskısını Azaltmak:** Rulet yerine **Sıra (Rank) Seçimi** veya küçük boyutlu ($k=2$) **Turnuva Seçimi** kullanmak.
> 2. **Uyarlanabilir Mutasyon (Adaptive Mutation):** Popülasyon çeşitliliği (ör. ortalama Hamming uzaklığı veya standart sapma) düştüğünde $p_m$'yi geçici olarak yükseltmek.
> 3. **Popülasyon Boyutunu ($N$) Artırmak:** Daha geniş bir başlangıç arama uzayı kapsamak.
> 4. **Nişleme / Ada Modeli (Fitness Sharing / Island Model):** Birbirine aşırı benzeyen bireylerin uygunluğunu paylaşmaya zorlamak veya farklı alt popülasyonları ayrı evrimleştirip periyodik göç (*migration*) yaptırmak.

---

#### Soru 2: Genetik Algoritmada neden yalnızca Çaprazlama (Crossover) yeterli değildir ve Mutasyon ($p_m$) zorunludur? Öte yandan $p_m$ neden %1–%5 gibi küçük tutulur da %50 yapılmaz?
> **✅ Tam Puanlık Cevap:**
> * **Mutasyon ($p_m = 0$) olmazsa ne olur?** Çaprazlama, yalnızca mevcut popülasyonda var olan genleri yeniden karıştırır; yeni genetik materyal üretemez. Başlangıç popülasyonundaki tüm bireylerin 5. biti `0` ise (veya seçim sırasında `1` içeren tek birey elendiyse), milyarlarca kez çaprazlama yapılsa bile 5. bit asla `1` olamaz! Yani arama uzayının büyük bir bölümü **kalıcı olarak erişilemez** kalır. Mutasyon kaybolan genleri geri kazandırarak **ergodikliği** (her çözüme ulaşılabilirliği) ve yerel optimumdan kaçışı sağlar.
> * **$p_m = 0.50$ yapılırsa ne olur?** Holland'ın Şema Teoremi'ndeki $-o(H)p_m$ yıkım terimi devasa büyür; seçilim ve çaprazlama ile nesiller boyu biriktirilen tüm kaliteli **yapı taşları (building blocks)** her adımda parçalanır. GA evrimsel belleğini tamamen yitirir ve **kör rastgele aramaya (Random Search)** dönüşür.

---

#### Soru 3: Rulet Tekerleği (Roulette Wheel) seçiminin üç kritik matematiksel zaafı nedir? Hocanın ders slaytındaki `f(x₁)=-1, f(x₂)=-11, f(x₃)=+5, f(x₄)=+15` problemine doğrudan Rulet Tekerleği uygulanabilir mi? Nasıl çözersiniz?
> **✅ Tam Puanlık Cevap:**
> Rulet Tekerleğinin 3 zaafı:
> 1. **Negatif uygunluk değerleriyle çalışamaz** (olasılıklar $P_i = f_i / \sum f_j$ negatif olamaz ve toplamları sıfır bile olabilir!).
> 2. **Süper Birey Baskınlığı (Erken Nesiller):** Bir birey `1000`, diğerleri `5` puan alırsa süper birey %99 dilim kaplar ve çeşitliliği anında öldürür.
> 3. **Seçim Baskısının Kaybolması (Geç Nesiller):** Tüm bireyler `98, 99, 100, 101` gibi yüksek ama yakın skorlara ulaştığında rulet dilimleri neredeyse eşitlenir (%24.6 vs %25.4) ve algoritma en iyiyi ayırt edemez hâle gelir!
>
> **Ders Örneği İçin Çözüm:** `-1` ve `-11` negatif olduğundan doğrudan uygulanamaz! İki geçerli çözüm vardır:
> * **Uygunluk Kaydırma (Linear Shifting):** $f'(x) = f(x) - f_{\min} + 1 = f(x) + 12$ → yeni pozitif skorlar: `11, 1, 17, 27` (artık Rulet çalışır!).
> * **Daha İyi Mimari Çözüm:** Doğrudan negatif değerlerle sorunsuz çalışan **Turnuva Seçimi** veya **Sıra (Rank) Seçimi** kullanmak!

---

#### Soru 4: 50 şehirlik bir Gezgin Satıcı Problemini (TSP) Genetik Algoritma ile çözeceksiniz. Kromozom kodlamasını, uygunluk fonksiyonunu, çaprazlama ve mutasyon operatörlerini nasıl tasarlarsınız? Neden ikili kodlama ve standart tek noktalı çaprazlama kullanamazsınız?
> **✅ Tam Puanlık Cevap:**
> * **Neden İkili Kodlama & Standart 1-Nokta Çaprazlama Olmaz?** TSP'de her şehir turda **tam olarak bir kez** ziyaret edilmelidir. İkili kodlama veya standart tek noktalı çaprazlama `[A, B, C | D, E]` × `[E, D, A | B, C]` → `[A, B, C, B, C]` şeklinde **tekrarlı ve eksik şehirler içeren geçersiz çözümler** üretir; arama zamanının çoğu geçersiz kromozomlarla heba olur.
> * **Doğru Tasarım:**
>   1. **Kodlama:** 50 uzunluklu **Permütasyon Kodlaması** (`[S₁, S₂, ..., S₅₀]`).
>   2. **Uygunluk Fonksiyonu:** Toplam mesafe $D(\pi)$ minimize edileceğinden $f(\pi) = \dfrac{1}{D(\pi)}$ (veya $C_{\max} - D(\pi)$).
>   3. **Seçim:** Turnuva Seçimi ($k=3$) + Elitizm ($E=2$).
>   4. **Çaprazlama:** Geçerliliği garanti eden **OX (Order Crossover)** veya **PMX (Partially Mapped Crossover)**.
>   5. **Mutasyon:** **Inversion (Ters Çevirme)** *(rotadaki çaprazlaşan yolları açtığı için TSP'de en verimli mutasyondur!)* veya **Swap (Takas)**.

---

#### Soru 5: Bir Genetik Algoritmada Elitizm (Elitism) kapatılırsa ne gibi bir risk oluşur? Elitizm oranı %50 yapılırsa ne olur?
> **✅ Tam Puanlık Cevap:**
> * **Elitizm = 0 (Kapalı):** 40. nesilde çok zor bulunmuş harika bir çözüm, 41. nesildeki çaprazlama veya mutasyon sırasında parçalanarak **kalıcı olarak kaybedilebilir** (en iyi uygunluk grafiği aşağı düşüşler gösterir).
> * **Elitizm = %50 (Aşırı Yüksek):** Popülasyonun yarısı hiç değişmeden kopyalandığı için yeni keşiflere yer kalmaz, popülasyon hızla mevcut yerel optimumun klonlarıyla dolar ve **erken yakınsama** yaşanır. **İdeal değer %1–%5 (genellikle en iyi 1–2 birey)**'dir.

---

#### Soru 6: İkili kodlamada "Hamming Uçurumu (Hamming Cliff)" nedir ve Gray Kodu bunu nasıl çözer?
> **✅ Tam Puanlık Cevap:**
> Standart ikili kodlamada sayısal olarak birbirine en yakın iki tam sayı olan `7 (0111)` ve `8 (1000)` arasındaki **Hamming uzaklığı 4'tür!** Yani global optimum `8` iken algoritma `7`'ye ulaşmışsa, tek bitlik bir mutasyon onu `8`'e götüremez — 4 bitin aynı anda terslenmesi gerekir (olasılığı $p_m^4$, neredeyse imkânsız!). **Gray Kodu**'nda ardışık her iki tam sayı (`7 = 0100`, `8 = 1100`) yalnızca **1 bit farklıdır**, bu yüzden tek bit mutasyonuyla komşu sayıya pürüzsüz geçilir.

---

#### Soru 7: Holland'ın Şema Teoremi'ne göre `1*0*******` ve `1*******0*` şemalarının ortalama uygunlukları eşitse hangisinin bir sonraki nesilde hayatta kalma şansı daha yüksektir? Neden?
> **✅ Tam Puanlık Cevap:**
> İkisinin de derecesi $o(H) = 2$'dir (mutasyon yıkım riski eşit: $2p_m$). Ancak **tanımlayıcı uzunlukları ($\delta$)** çok farklıdır:
> * `1*0*******` için sabit konumlar 1 ve 3 → $\delta_1 = 3 - 1 = \mathbf{2}$. Tek noktalı çaprazlamada bozulma riski $p_c \cdot \frac{2}{9}$.
> * `1*******0*` için sabit konumlar 1 ve 9 → $\delta_2 = 9 - 1 = \mathbf{8}$. Bozulma riski $p_c \cdot \frac{8}{9}$ (**4 kat daha yüksek!**).
> Dolayısıyla kısa tanımlayıcı uzunluğa sahip **`1*0*******`** çok daha yüksek olasılıkla hayatta kalır ve iyi bir **yapı taşıdır (building block)**.

---

#### Soru 8: "Sırt çantası (Knapsack) gibi kısıtlı bir problemde ağırlık sınırını 1 kg aşan bireyi doğrudan popülasyondan silmek (ölüm cezası) mi, yoksa kademeli ceza fonksiyonu uygulamak mı daha doğrudur?" Yorumlayınız.
> **✅ Tam Puanlık Cevap:**
> **Kademeli ceza fonksiyonu** (veya onarım) çoğu durumda çok daha üstündür! Çünkü sınırı yalnızca 1 kg aşan bir kromozom, çok değerli yapı taşlarını barındırıyor olabilir ve hafif bir başka bireyle çaprazlandığında geçerli bölgedeki global optimumu doğurabilir (**geçersiz bölgeden geçerli adaya köprü kurma**). Ölüm cezası (*death penalty*), özellikle geçerli çözüm alanının çok dar olduğu problemlerde başlangıç popülasyonunun neredeyse tamamını öldürüp evrimi tıkayabilir.

---

### 🧠 B. Makine Öğrenmesi Algoritmaları Yorum Soruları (Kesin 1 Soru!)

#### Soru 9: Bir hastanede nadir görülen bir kanser türünü (verinin %98'i sağlıklı, %2'si hasta) sınıflandıran modelin Doğruluk (Accuracy) skoru %98.0 çıkmıştır. Bu model başarıyla canlıya alınabilir mi? Hangi metrikleri önceliklendirirsiniz?
> **✅ Tam Puanlık Cevap:**
> **KESİNLİKLE HAYIR!** Bu, **Doğruluk Paradoksu (Accuracy Paradox)**'dur. Hiçbir şey öğrenmeyip gelen her hastaya körlemesine *"Sağlıklı"* diyen bir model bile %98 doğruluk alır ama **tüm kanser hastalarını kaçırır (`Recall = %0`)!**
> * Tıbbi taramada **Yanlış Negatif (FN — hasta kişiye sağlıklı demek)** ölümcüldür. Bu yüzden **Duyarlılık (Recall)** birincil kritik metriktir; aşırı yanlış alarmı (FP) da dengede tutmak için **F1-Skoru**, **PR-AUC** (dengesiz veride ROC-AUC'dan bile bilgilendiricidir) ve **Stratified K-Fold CV** ile **SMOTE / sınıf ağırlıklandırma (`class_weight='balanced'`)** kullanılmalıdır.

---

#### Soru 10: Tek bir Karar Ağacı yüksek doğruluklu eğitim performansı verip testte ciddi düşüş yaşıyor (Overfitting). Rassal Orman (Random Forest) bu sorunu tam olarak hangi İKİ mekanizma ile çözer? Sadece Bagging yetmez miydi?
> **✅ Tam Puanlık Cevap:**
> Rassal Orman, tek karar ağacının **yüksek varyans** sorununu iki mekanizmayla çözer:
> 1. **Bagging (Bootstrap Aggregating):** Her ağacı yerine koyarak çekilen farklı alt örneklemler (~%63.2 benzersiz veri) üzerinde eğiterek veri gürültüsüne hassasiyeti azaltır.
> 2. **Özellik Rastgeleliği (`max_features`):** Her düğüm bölünmesinde tüm özellikler yerine rastgele bir alt küme ($\sqrt{d}$) içinden en iyiyi seçer.
>
> **Neden sadece Bagging yetmez?** Topluluk varyansı $\rho\sigma^2 + \frac{1-\rho}{B}\sigma^2$ formülüne uyar. Eğer veride 1–2 çok baskın özellik varsa, sadece Bagging yapılan tüm ağaçlar aynı kökle başlar ve neredeyse aynı hataları yapar (**yüksek korelasyon $\rho$**). Ağaç sayısını $B \to \infty$ yapsanız bile $\rho\sigma^2$ düşmez! Özellik rastgeleliği ağaçları birbirinden **ilişkisiz (düşük $\rho$)** kılarak varyansı dramatik biçimde düşürür.

---

#### Soru 11: Yaş (`18–80`) ve Yıllık Gelir (`100.000 – 5.000.000 TL`) özniteliklerini içeren bir veri setinde ölçekleme yapmadan (a) KNN, (b) SVM, (c) Karar Ağacı eğitirseniz her biri nasıl etkilenir? Neden?
> **✅ Tam Puanlık Cevap:**
> * **(a) KNN & (b) SVM Ağır Biçimde Bozulur:** Her ikisi de geometrik Öklid mesafesine ve iç çarpıma ($\|\mathbf{x}_i - \mathbf{x}_j\|_2$) dayanır. Gelir sütunundaki farklar milyonlar düzeyindeyken yaş farkı onlar düzeyindedir; mesafe hesabında **Yaş tamamen yok olur** ve karar sınırı yalnızca Gelir'e göre çizilir. Öncesinde `StandardScaler` veya `MinMaxScaler` (yalnızca eğitim setine `fit` edilerek!) şarttır.
> * **(c) Karar Ağacı Hiç Etkilenmez:** Karar ağaçları her özelliği kendi içinde tek tek sıralayıp eşiklerle ($x_j \le t$) böler; bir özelliğin birimini değiştirmek entropi veya Gini kazancını değiştirmez!

---

#### Soru 12: Boyut indirgeme yaparken ne zaman PCA yerine LDA seçmelisiniz? (Banu Diri Slayt 28 senaryosu!)
> **✅ Tam Puanlık Cevap:**
> **PCA denetimsizdir** — sınıf etiketlerine bakmadan sadece **toplam varyansın en yüksek olduğu** ekseni seçer. İki sınıf birbirine paralel uzun iki bulut hâlindeyse (Şekil 7-C'deki gibi), maksimum varyans ekseni iki sınıfın uzunluğu boyunca gider ve bu eksene iz düşüm yapıldığında **iki sınıf tamamen üst üste biner (sınıflandırma çöker!)**.
> **LDA ise denetimlidir** — sınıf bilgisini kullanarak **sınıflar arası uzaklığı maksimize, sınıf içi saçılımı minimize** eden dik ekseni seçer ve sınıfları temizce ayırır. Sınıflandırma öncesi etiketler elimizde varsa LDA (en fazla $C-1$ boyut), etiketsiz veri sıkıştırma/görselleştirme veya $C-1$'den fazla boyut gerekiyorsa PCA seçilir.

---

#### Soru 13: SVM'de "Çekirdek Hilesi (Kernel Trick)" nedir ve neden doğrudan yüksek boyuta haritalama ($\phi(\mathbf{x})$) yapmak yerine çekirdek fonksiyonu $K(\mathbf{x}, \mathbf{x}')$ kullanılır?
> **✅ Tam Puanlık Cevap:**
> Orijinal uzayda doğrusal ayrılamayan (ör. iç içe halkalar) veriler daha yüksek boyutlu bir uzaya taşındığında doğrusal bir hiperdüzlemle ayrılabilir. Ancak tüm verileri açıkça yüksek boyuta (hele RBF çekirdeğinde **sonsuz boyuta!**) dönüştürüp koordinatları saklamak hem bellek hem işlem açısından imkânsızdır. SVM'in ikil (dual) optimizasyonu yalnızca veri çiftlerinin **iç çarpımlarına** ($\phi(\mathbf{x}_i)^T \phi(\mathbf{x}_j)$) ihtiyaç duyar. **Kernel Trick**, bu yüksek boyutlu iç çarpımı orijinal düşük boyutlu uzayda doğrudan ucuz bir fonksiyonla ($K(\mathbf{x}_i, \mathbf{x}_j) = e^{-\gamma\|\mathbf{x}_i-\mathbf{x}_j\|^2}$) hesaplayarak yüksek boyutun gücünü düşük maliyetle elde eder.

---

#### Soru 14: Naive Bayes neden "saf (naive)" olarak adlandırılır? Bu varsayım gerçek hayatta (ör. spam e-posta filtrelemede) açıkça ihlal edildiği hâlde neden hâlâ çok iyi sınıflandırma performansı verir?
> **✅ Tam Puanlık Cevap:**
> Sınıf verildiğinde tüm özelliklerin **koşullu bağımsız** olduğunu varsayar (ör. *"ücretsiz"* ve *"hediye"* kelimelerinin bir spam mailde birlikte geçme olasılığını bağımsız sayar — oysa korelasyonludurlar!). Buna rağmen sınıflandırmada mükemmel çalışmasının derin nedeni şudur: Sınıflandırma için **tam kalibre olasılık değerleri gerekmez**, yalnızca doğru sınıfın sonul skorunun diğer sınıflardan **daha büyük olması (sıralamanın korunması — argmax)** yeterlidir! Ayrıca çok az parametre öğrendiği için yüksek boyutta overfitting'e karşı aşırı dirençlidir. *(Sıfır olasılık çökmesini önlemek için **Laplace Smoothing** mutlaka uygulanır.)*

---

### 📊 C. Veri Bilimi & Uzaklık Metrikleri Yorum Soruları (Maarten Grootendorst Odağı!)

#### Soru 15: Bir haber arama motorunda 300 kelimelik kısa bir futbol haberi ile 3000 kelimelik kapsamlı bir futbol analizinin benzerliğini ölçeceksiniz. TF-IDF / kelime frekansı vektörleri üzerinde Öklid Uzaklığı mı yoksa Kosinüs Benzerliği mi kullanırsınız? Neden?
> **✅ Tam Puanlık Cevap:**
> Kesinlikle **Kosinüs Benzerliği!** Çünkü iki belge de aynı konudan (futbol) bahsediyorsa kelime dağılım **oranları (vektör yönleri)** neredeyse aynıdır ($\theta \approx 0^\circ \implies \cos\theta \approx 1$). Ancak ikinci belge 10 kat uzun olduğu için vektör uzunluğu (magnitude) 10 kat büyüktür; **Öklid uzaklığı** bu uzunluk farkı yüzünden aynı konudaki iki metni çok uzak (benzemez) sanır! Ayrıca metin vektörleri binlerce boyutlu ve seyrek olduğundan Öklid **Boyut Laneti** nedeniyle iyice çöker.

---

#### Soru 16: Boyut sayısı $d = 2$'den $d = 500$'e çıktığında Öklid Uzaklığı ($L_2$) kullanan bir KNN algoritmasının başarısı neden dramatik biçimde düşer? Nasıl çözersiniz?
> **✅ Tam Puanlık Cevap:**
> **Boyut Laneti (Curse of Dimensionality)** ve **Mesafe Konsantrasyonu** olgusu (Beyer et al.; Aggarwal, Hinneburg & Keim) nedeniyle $d \to \infty$ iken bir sorgu noktasına en yakın komşu ile en uzak nokta arasındaki göreli mesafe farkı sıfıra yaklaşır: $\frac{D_{\max}-D_{\min}}{D_{\min}} \to 0$. Uzaydaki her nokta birbirine neredeyse eşit uzaklıkta görünür, "en yakın komşu" kavramı anlamını yitirir.
> **Çözümler:** (1) Özellik seçimi (Filter/Wrapper) veya boyut indirgeme (PCA/LDA), (2) $L_2$ yerine yüksek boyutta kontrastı daha iyi koruyan **Manhattan ($L_1$)**, **Kosinüs** veya kesirli normlar ($0<p<1$) kullanmak, (3) Ağaç tabanlı (Random Forest) veya marjin tabanlı (Linear SVM) modellere geçmek.

---

#### Soru 17: Bir veri bilimci eksik değerleri doldurup (`SimpleImputer`) ve veriyi standardize ettikten (`StandardScaler`) SONRA veriyi `%80 Eğitim / %20 Test` diye ayırıyor ve %96 doğruluk raporluyor. Bu süreçte hangi kritik metodolojik hata yapılmıştır?
> **✅ Tam Puanlık Cevap:**
> **Veri Sızıntısı (Data Leakage)!** Tüm veri seti üzerinden ortalama/standart sapma hesaplandığında, test setinin istatistiksel bilgisi (gelecekteki görülmemesi gereken veri) eğitim setinin dönüşümüne sızmış olur. Bu durum test başarımını yapay olarak şişirir; model gerçek üretim verisinde çok daha düşük performans gösterir. **Doğru sıra:** Önce Train/Test (veya K-Fold) ayrımı yapılır → ön işleme araçları **yalnızca `X_train` üzerinde `fit`** edilir → aynı parametrelerle `X_test`'e yalnızca `transform` uygulanır (Scikit-learn `Pipeline` kullanımı!).

---

#### Soru 18: Bir harita uygulamasında İstanbul–New York uçuş mesafesini hesaplamak için Öklid yerine neden Haversine kullanılır? Haversine'in bile yetersiz kaldığı durum nedir?
> **✅ Tam Puanlık Cevap:**
> Öklid uzaklığı düzlemsel (Kartezyen) mesafeyi ölçer; iki kıta arasında Öklid hesaplarsanız yer kürenin içinden düz tünel açmış olursunuz! **Haversine**, enlem–boylam koordinatlarıyla küre yüzeyi üzerindeki **büyük çember yayını** hesaplar. Ancak Haversine Dünya'yı **kusursuz küre** varsayar; Dünya kutuplardan basık bir **elipsoid** olduğundan (~%0.5 sapma) milimetrik jeodezik/havacılık hassasiyetinde **Vincenty formülü** gerekir.

---

### 🌫️ D. Bulanık Mantık Yorum Soruları (Ders Dokümanı Odağı!)

#### Soru 19: "Hava sıcaklığının 26°C olduğu bir günde 'Sıcak' kümesine üyeliğin 0.6 olması" ile "Yarın havanın sıcak olma olasılığının %60 olması" aynı şey midir? Neden?
> **✅ Tam Puanlık Cevap:**
> **HAYIR, tamamen farklı kavramlardır! (Bulanık Mantık ≠ Olasılık)**
> * **Olasılık (%60):** Yarın henüz gerçekleşmemiştir; olay yaşandığında belirsizlik biter (ya sıcak olacak ya olmayacak — rastlantısal belirsizlik).
> * **Bulanık Üyelik (0.6):** Sıcaklık bugün `26°C` olarak **kesin biçimde ölçülmüştür**, ancak "Sıcak" kavramının keskin sınırı olmadığı için bu kesin sayı `'Sıcak'` kümesine `0.6`, `'Ilık'` kümesine `0.4` dereceyle aittir (kavramsal/sınır belirsizliği). Zadeh'in çöl şişesi örneği: `0.9` içilebilirlik üyeliği (hafif bulanık ama güvenli su) vs `0.9` içilebilirlik olasılığı (%10 zehir ihtimali!).

---

#### Soru 20: Bir inverter klima veya otomatik şanzıman kontrolöründe Mamdani yerine ne zaman Takagi–Sugeno (TSK) çıkarımı tercih edilir? Aralarındaki temel mimari fark nedir?
> **✅ Tam Puanlık Cevap:**
> * **Mamdani:** Kural sonuçları (`THEN`) **bulanık kümelerdir** (`Fan = Hızlı`). İnsan mantığına en yakındır ve yüksek yorumlanabilirlik sunar, ancak çıkış alanlarının kırpılıp birleştirilmesi ve **Centroid integrali ile durulaştırılması** hesaplama açısından daha maliyetlidir.
> * **Takagi–Sugeno (TSK):** Kural sonuçları bulanık küme değil, **sabit sayı veya doğrusal denklemdir** ($z_i = p_i x + q_i y + r_i$). İntegral tabanlı durulaştırma yerine doğrudan hızlı **ağırlıklı ortalama** ($z^* = \sum \alpha_i z_i / \sum \alpha_i$) hesaplar. Gerçek zamanlı milisaniye tepki isteyen **gömülü kontrol mühendisliğinde**, matematiksel kararlılık analizinde ve **ANFIS** gibi uyarlanabilir hibrit sistemlerde Sugeno tercih edilir.

---

### 🏛️ E. Uzman Sistemler & Paradigma Sentez Soruları

#### Soru 21: Bir hastanedeki enfeksiyon teşhis sisteminde (MYCIN gibi) İleri Zincirleme mi yoksa Geri Zincirleme mi daha verimlidir? Bir endüstriyel nükleer santral alarm izleme sisteminde hangisi seçilmelidir? Neden?
> **✅ Tam Puanlık Cevap:**
> * **Tıbbi Teşhis → Geri Zincirleme (Hedef Odaklı):** Hekimin aklında sınırlı sayıda olası hastalık hipotezi vardır (*"Zatürre mi?"*). Geri zincirleme bu hipotezden geriye doğru yalnızca ilgili tahlil ve semptomları sorgular; hastaya yüzlerce alakasız soru sorulmasını ve gereksiz test yapılmasını engeller.
> * **Santral Alarm İzleme → İleri Zincirleme (Veri Odaklı):** Sensörlerden sürekli yeni sıcaklık, basınç ve radyasyon verileri akmaktadır; önceden hangi arızanın çıkacağını tahmin etmek yerine **gelen verilerden otomatik olarak hangi tehlike kurallarının tetiklendiğini** gerçek zamanlı türetmek gerekir!

---

#### Soru 22 (Büyük Sentez Sorusu): Aşağıdaki 4 gerçek dünya probleminin her biri için **Uzman Sistem, Makine Öğrenmesi (DL), Bulanık Mantık veya Genetik Algoritma** paradigmalarından hangisini seçersiniz? Gerekçelendiriniz.
1. *500.000 akciğer röntgeninden zatürre tespiti:* → **Makine Öğrenmesi / Derin Öğrenme (CNN)** *(kuralları insan eliyle `IF-THEN` yazılamayan yüksek boyutlu yapısal olmayan görüntü verisi; bol etiketli veri var).*
2. *Bir fabrikanın 120 makinesinde 400 işin teslim tarihini aksatmadan en düşük enerjiyle çizelgelenmesi:* → **Genetik Algoritma** *(türevlenemeyen, kombinatoryal NP-Zor arama ve optimizasyon problemi).*
3. *Çamaşır makinesinde kirlilik, kumaş ve yük sensörüne göre sarsıntısız su/deterjan/devir ayarı:* → **Bulanık Mantık** *(kesin diferansiyel denklemi zor, sürekli ara değerler içeren dilsel uzman kontrol problemi; mikrodenetleyicide ucuz ve pürüzsüz).*
4. *Resmî vergi mevzuatına göre şirketlerin teşvik uygunluğunu denetleyen ve her kararını "hangi kanun maddesine göre?" diye gerekçelendiren sistem:* → **Uzman Sistem** *(kesin ve açık mevzuat kuralları, yüksek şeffaflık ve `Nasıl?/Neden?` açıklama alt sistemi gereksinimi).*

---

⬅️ [Bölüm 6: Bulanık Mantık](06-bulanik-mantik.md) | 🏠 [Ana Sayfa (README)](../README.md)
