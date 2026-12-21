# 🤖 Bölüm 2: Yapay Zekâya Giriş (Foundations of Artificial Intelligence)

> **🎯 Sınav Kapsamı ve Ağırlık Notu:** Bu bölüm; hocanın `7-YapayZeka ilk.pdf` (68 slayt) ve `ML 00` (Bölüm 4) dökümanlarındaki **tüm ana başlıkları** eksiksiz koruyarak, sınavda çıkabilecek **yorum ve karşılaştırma sorularına** (AI türleri, Turing Testi & Çin Odası, AI kışları, zeki etmenler, etik ve sorumluluk tartışmaları) derin akademik dayanak sağlar.
>
> **📚 Birincil Kaynaklar:** `7-YapayZeka ilk.pdf`, `ML 00 Makine Öğrenmesi Ders Notu` (Bölüm 4), `Makina_Ogrenmesi 2` (ALVIN etik sorusu), Russell & Norvig (*Artificial Intelligence: A Modern Approach*), Alan Turing (1950), John Searle (1980).

---

## 📑 İçindekiler

1. [Yapay Zekâ Nedir? (Russell & Norvig 4 Yaklaşımı)](#1-yapay-zekâ-nedir-russell--norvig-4-yaklaşımı)
2. [Yapay Zekâ, Makine Öğrenmesi, Derin Öğrenme ve Üretken YZ İlişkisi](#2-yapay-zekâ-makine-öğrenmesi-derin-öğrenme-ve-üretken-yz-i̇lişkisi)
3. [Yapay Zekânın Tarihsel Gelişimi ve Yapay Zekâ Kışları](#3-yapay-zekânın-tarihsel-gelişimi-ve-yapay-zekâ-kışları)
4. [Turing Testi ve Felsefi Eleştirisi: Çin Odası Argümanı](#4-turing-testi-ve-felsefi-eleştirisi-çin-odası-argümanı)
5. [Yapay Zekâ Türleri (Kabiliyet ve İşlevsellik Eksenleri)](#5-yapay-zekâ-türleri-kabiliyet-ve-i̇şlevsellik-eksenleri)
6. [Zeki Etmenler (Intelligent Agents), PEAS ve Çevre Türleri](#6-zeki-etmenler-intelligent-agents-peas-ve-çevre-türleri)
7. [Yapay Zekânın Temel İlkeleri ve Alt Dalları](#7-yapay-zekânın-temel-i̇lkeleri-ve-alt-dalları)
8. [Arama ve Problem Çözme (Kör ve Sezgisel Arama)](#8-arama-ve-problem-çözme-kör-ve-sezgisel-arama)
9. [Uygulama Alanları, Dünya & Türkiye Örnekleri ve Güncel YZ Araçları](#9-uygulama-alanları-dünya--türkiye-örnekleri-ve-güncel-yz-araçları)
10. [Yapay Zekânın Avantajları, Dezavantajları, Etik Riskler ve Geleceği](#10-yapay-zekânın-avantajları-dezavantajları-etik-riskler-ve-geleceği)

---

## 1. Yapay Zekâ Nedir? (Russell & Norvig 4 Yaklaşımı)

**Yapay Zekâ (Artificial Intelligence — AI)**; insan zekâsına özgü algılama, öğrenme, akıl yürütme, problem çözme, planlama, dil anlama ve karar verme gibi bilişsel işlevleri bilgisayar sistemleri aracılığıyla modelleyen ve gerçekleştiren bilgisayar bilimi dalıdır.

Ders notlarındaki tanımların akademik temelini **Stuart Russell ve Peter Norvig** iki eksende (Düşünme vs Davranma × İnsan Gibi vs Rasyonel) dört yaklaşıma ayırır:

| Yaklaşım Boyutu | **İnsan Gibi (Humanly)** — *Ampirik / Bilişsel* | **Rasyonel (Rationally)** — *Matematiksel / Mühendislik* |
| :--- | :--- | :--- |
| **Düşünme (Thinking)** *(İçsel Akıl Yürütme)* | **İnsan Gibi Düşünen Sistemler:** Bilişsel modelleme; insan beyninin düşünme süreçlerini (psikoloji + sinirbilim) taklit eder. | **Rasyonel Düşünen Sistemler:** "Düşünce Yasaları" — biçimsel mantık (önermeler ve yüklemler mantığı) ile kusursuz çıkarım yapar. *(Kısıtı: Belirsiz gerçek dünyada her şeyi kesin mantığa dökmek zordur.)* |
| **Davranma (Acting)** *(Dışsal Eylem)* | **İnsan Gibi Davranan Sistemler:** **Turing Testi** yaklaşımı — bir insan yargıcın makineyi insandan ayırt edememesi hedeflenir. | **Rasyonel Davranan Sistemler:** **Rasyonel Etmen (Rational Agent)** yaklaşımı — eldeki algı ve bilgiyle **beklenen faydayı (performansı) maksimize eden** en iyi eylemi seçer. *(Modern YZ'nin ana paradigmasıdır!)* |

> **💡 Sınavlık Derin Yorum:** Modern mühendislikte neden *"insan gibi davranmak"* yerine *"rasyonel davranmak"* tercih edilir?
> Çünkü uçaklar kuşlar gibi kanat çırpmadan uçar! İnsanlar bilişsel önyargılara, yorgunluğa ve mantık hatalarına açıktır. Oysa rasyonel bir etmen (ör. tıbbi teşhis veya otonom fren sistemi) insan hatalarını taklit etmek yerine matematiksel olarak **en yüksek beklenen performansı** üretmeyi hedefler.

---

## 2. Yapay Zekâ, Makine Öğrenmesi, Derin Öğrenme ve Üretken YZ İlişkisi

Ders notlarında sıkça vurgulanan bu kavramlar **eş anlamlı değildir**, iç içe geçmiş kapsam katmanlarıdır:

![Yapay Zekâ Alt Alanlar Hiyerarşisi ve Tarihsel Evrimi](../assets/images/03_yapay_zeka_tarihce_ve_hiyerarsi.png)

* **Yapay Zekâ (AI):** En geniş şemsiye kavramdır. Veriden öğrenmeyen klasik sistemleri de kapsar (**Uzman Sistemler, Bulanık Mantık, A* Arama, Genetik Algoritmalar**).
* **Makine Öğrenmesi (ML):** AI'nın alt dalıdır. Kuralları elle programlamak yerine, veriden istatistiksel örüntüler öğrenir (Karar Ağaçları, SVM, KNN, Naive Bayes, K-Means). *Özellik mühendisliği (Feature Engineering) çoğunlukla insan eliyle yapılır.*
* **Derin Öğrenme (DL):** ML'nin alt dalıdır. Çok katmanlı Yapay Sinir Ağları (CNN, RNN, Transformer) kullanır. **Temel farkı:** Ham veriden (piksel, ses, metin) hiyerarşik öznitelikleri **otomatik olarak** kendisi çıkarır (*Representation Learning*); ancak çok büyük veri ve GPU gücü ister.
* **Üretken Yapay Zekâ (Generative AI):** DL'nin alt alanıdır. Yalnızca sınıflandırma/tahmin (*discriminative*) yapmak yerine veri dağılımını öğrenerek yeni metin, kod, görüntü, ses ve video **üretir** (LLM'ler, GAN'lar, Difüzyon modelleri).

---

## 3. Yapay Zekânın Tarihsel Gelişimi ve Yapay Zekâ Kışları

Yapay zekânın tarihi düz bir yükseliş değil, aşırı iyimser beklentiler ile donanım/teori darboğazları arasında dalgalanan döngülerden oluşur:

1. **1943 — McCulloch & Pitts:** İlk matematiksel yapay nöron modeli.
2. **1950 — Alan Turing:** *"Computing Machinery and Intelligence"* makalesi ve **Taklit Oyunu (Turing Testi)**.
3. **1956 — Dartmouth Konferansı (Doğum Yılı):** John McCarthy, Marvin Minsky, Claude Shannon ve Nathaniel Rochester *"Artificial Intelligence"* terimini resmen literatüre kazandırdı.
4. **1957–1969 — İlk Altın Çağ & Perceptron:** Frank Rosenblatt **Perceptron**'u geliştirdi; ELIZA (ilk sohbet botu, 1966), **Lotfi A. Zadeh Bulanık Mantık (1965)**, **DENDRAL (1965)** ilk uzman sistem.
5. **1974–1980 — 1. Yapay Zekâ Kışı (First AI Winter):**
   * *Nedenleri:* Minsky & Papert'ın (1969) tek katmanlı Perceptron'un basit **XOR problemini bile çözemediğini** matematiksel olarak kanıtlaması; kombinatoryal patlama; **Lighthill Raporu (1973)** ile Birleşik Krallık ve DARPA fonlarının kesilmesi.
6. **1980–1987 — Uzman Sistemler Patlaması:** **MYCIN**, **XCON/R1** (DEC şirketine yılda milyonlarca dolar tasarruf ettirdi) ve **Backpropagation (Rumelhart, Hinton & Williams, 1986)** algoritmasının yeniden popülerleşmesi.
7. **1987–1993 — 2. Yapay Zekâ Kışı (Second AI Winter):**
   * *Nedenleri:* Uzman sistemlerin bakım maliyetinin çok yüksek olması (*bilgi edinme darboğazı*, kırılganlık), özel LISP makinelerinin masaüstü PC'ler karşısında çökmesi ve Japonya'nın 5. Nesil Bilgisayar projesinin hedeflerine ulaşamaması.
8. **1997–2011 — İstatistiksel ML Yükselişi:** IBM **Deep Blue** (1997, Kasparov'u yendi), SVM ve Rassal Orman'ın endüstride baskınlaşması, IBM **Watson** (2011, Jeopardy!).
9. **2012 — Derin Öğrenme Devrimi:** **AlexNet** (Krizhevsky, Sutskever, Hinton) ImageNet yarışmasını GPU + CNN ile ezici farkla kazandı.
10. **2016 — AlphaGo (DeepMind):** Derin pekiştirmeli öğrenme + Monte Carlo Ağaç Araması ile Go dünya şampiyonu Lee Sedol'u yendi.
11. **2017–Günümüz — Transformer ve Üretken/Ajanik YZ Çağı:** *"Attention Is All You Need"* (2017) → GPT, BERT, Claude, Gemini, çok-modlu (multimodal) modeller ve araç kullanan otonom YZ ajanları.

---

## 4. Turing Testi ve Felsefi Eleştirisi: Çin Odası Argümanı

### 4.1. Turing Testi (Taklit Oyunu, 1950)
Alan Turing, *"Makineler düşünebilir mi?"* sorusunun muğlak olduğunu belirterek yerine operasyonel bir deney önerdi: Bir insan sorgulayıcı (C), yalnızca metin arayüzü üzerinden bir insan (B) ve bir makine (A) ile sohbet eder. Sorgulayıcı istatistiksel olarak makineyi insandan ayırt edemezse makine testi geçmiş sayılır.
* **Testi geçmek için gereken 4 temel YZ yeteneği:** Doğal Dil İşleme (NLP), Bilgi Temsili, Otomatik Akıl Yürütme, Makine Öğrenmesi. *(Tam Turing Testi için ayrıca Bilgisayarlı Görü ve Robotik eklenir.)*

### 4.2. John Searle — Çin Odası Argümanı (Chinese Room, 1980)
Filozof John Searle, **Güçlü YZ (gerçek bilinç/anlama)** iddiasına karşı ünlü düşünce deneyini ortaya attı:
* Çince bilmeyen bir kişi kapalı bir odadadır. Dışarıdan Çince sorular verilir; içerideki kişi elindeki çok detaylı İngilizce kural kitabına bakarak sembolleri eşleştirir ve dışarıya kusursuz Çince yanıtlar verir.
* Dışarıdaki gözlemciye göre oda Turing Testi'ni geçmiştir; ancak içerideki kişi **Çince tek bir kelime bile anlamamaktadır**.
* **Temel Felsefi Sonuç:** **Sözdizimi (Syntax — sembol manipülasyonu), anlambilimi (Semantics — gerçek anlama) üretmek için yeterli değildir.** Bugünkü LLM'lerin gerçek anlamda "anlayıp anlamadığı" tartışmasının doğrudan kökenidir!

---

## 5. Yapay Zekâ Türleri (Kabiliyet ve İşlevsellik Eksenleri)

Ders slaytlarında (`7-YapayZeka ilk.pdf`) Yapay Zekâ iki farklı eksende sınıflandırılır — **sınavda iki ekseni karıştırmamak kritik önemdedir!**

### 5.1. Kabiliyet / Zekâ Düzeyine Göre 3 Tür

| Tür | İngilizce | Durum | Özellikleri ve Örnekler |
| :--- | :--- | :---: | :--- |
| **1. Dar (Zayıf) YZ** | Artificial Narrow Intelligence (**ANI**) | **Günümüzde Mevcut (Tek gerçek tür)** | Yalnızca eğitildiği belirli bir görevde uzmanlaşır; başka alana kendiliğinden aktarım yapamaz. Örn: Satranç motoru, spam filtresi, yüz tanıma, Siri/Alexa, otonom sürüş, güncel LLM'ler. |
| **2. Genel (Güçlü) YZ** | Artificial General Intelligence (**AGI**) | **Henüz Yok (Araştırma Hedefi)** | Bir insanın yapabildiği **her türlü** zihinsel görevi öğrenebilen, alanlar arası transfer yapabilen, sağduyulu genel zekâ. |
| **3. Süper YZ** | Artificial Superintelligence (**ASI**) | **Teorik / Varsayımsal** | Bilimsel yaratıcılık, genel bilgelik ve sosyal beceriler dâhil tüm alanlarda en parlak insan zekâsını katbekat aşan sistem (Nick Bostrom / Teknolojik Tekillik — Singularity tartışması). |

### 5.2. İşlevsellik / Bellek Yeteneğine Göre 4 Tür (Arend Hintze Sınıflandırması)

```mermaid
flowchart LR
    T1["1. Reaktif Makineler<br/>(Bellek YOK, geçmişten öğrenmez)<br/>Örn: IBM Deep Blue"] --> T2["2. Sınırlı Bellek<br/>(Geçmiş veriden öğrenir,<br/>geçici bağlam tutar)<br/>Örn: Otonom Araçlar, ML/DL"]
    T2 --> T3["3. Zihin Teorisi<br/>(İnsan duygu, niyet ve<br/>inançlarını modelleme)<br/>🚧 Araştırma Aşamasında"]
    T3 --> T4["4. Öz-Farkındalık<br/>(Bilinç, benlik algısı,<br/>kendi iç durumunu bilme)<br/>🔮 Teorik"]
```

1. **Reaktif Makineler (Reactive Machines):** Geçmiş deneyimleri depolamaz, yalnızca o anki duruma (state) göre en iyi tepkiyi hesaplar. *Örnek:* IBM Deep Blue (tahtanın mevcut konumunu değerlendirir, önceki maçları hatırlamaz).
2. **Sınırlı Bellek (Limited Memory):** Geçmiş gözlemleri ve eğitim verilerini kullanarak karar verir. **Bugün kullandığımız neredeyse tüm makine öğrenmesi, derin öğrenme, sohbet botları ve otonom araçlar bu sınıftadır.** (Otonom araç son birkaç saniyedeki diğer araçların hız ve şerit hareketlerini izleyerek şerit değiştirir.)
3. **Zihin Teorisi (Theory of Mind):** Psikolojideki "başkalarının kendilerine ait inanç, arzu, duygu ve niyetleri olduğunu kavrama" yetisidir. Henüz tam anlamıyla geliştirilememiştir.
4. **Öz-Farkındalık (Self-Awareness):** Kendi varlığının, bilincinin ve içsel duygusal durumunun farkında olan sistemler. Tamamen teoriktir.

---

## 6. Zeki Etmenler (Intelligent Agents), PEAS ve Çevre Türleri

`7-YapayZeka ilk.pdf` sonunda yer alan **Zeki Etmen (Intelligent Agent)**, çevresini **algılayıcılar (sensors)** aracılığıyla algılayan ve **eyleyiciler (actuators)** aracılığıyla çevreye etki eden otonom yazılım/donanım birimidir.

### PEAS Tanımlaması (Sınavlarda Sistem Tasarımı İçin Çok Değerli!)
Bir zeki etmeni mühendislik açısından tanımlamak için 4 bileşen belirlenir:
* **P — Performance Measure (Performans Ölçütü):** Başarı nasıl ölçülür? *(Otonom takside: güvenlik, varış süresi, trafik kurallarına uyum, yakıt tasarrufu.)*
* **E — Environment (Çevre):** Etmenin çalıştığı ortam. *(Yollar, diğer araçlar, yayalar, hava durumu.)*
* **A — Actuators (Eyleyiciler):** Çevreye etki eden araçlar. *(Direksiyon, gaz, fren, sinyal, korna.)*
* **S — Sensors (Algılayıcılar):** Çevreden veri toplayan araçlar. *(Kamera, LiDAR, radar, GPS, hızölçer.)*

### Çevre Özellikleri
* **Tam Gözlenebilir vs Kısmi Gözlenebilir:** Satranç tam gözlenebilir; trafik ve poker kısmi gözlenebilir.
* **Deterministik vs Stokastik:** Satranç deterministik; trafik ve borsa stokastik (rastlantısal).
* **Statik vs Dinamik:** Çengel bulmaca statik (siz düşünürken dünya değişmez); otonom sürüş dinamik.
* **Kesikli vs Sürekli:** Satranç kesikli; robot kol açıları ve araç hızı sürekli.

---

## 7. Yapay Zekânın Temel İlkeleri ve Alt Dalları

`7-YapayZeka ilk.pdf` dökümanındaki ana konu başlıklarıyla tam örtüşen alt dallar:

1. **Makine Öğrenmesi (Machine Learning):** Veriden istatistiksel model öğrenme *(Bölüm 3)*.
2. **Derin Öğrenme (Deep Learning):** Çok katmanlı sinir ağları ile otomatik öznitelik çıkarımı *(Bölüm 3)*.
3. **Doğal Dil İşleme (NLP — Natural Language Processing):** İnsan dilini anlama, üretme, çeviri, duygu analizi, özetleme.
4. **Bilgisayarlı Görü (Computer Vision):** Görüntü/videodan nesne tanıma, yüz tanıma, tıbbi görüntü segmentasyonu, OCR.
5. **Uzman Sistemler (Expert Systems):** Alan uzmanı bilgisini `IF-THEN` kuralları ve çıkarım motoruyla modelleme *(Bölüm 5)*.
6. **Bulanık Mantık (Fuzzy Logic):** Kesin 0/1 yerine $[0,1]$ üyelik dereceleriyle belirsizlik ve dilsel değişken yönetimi *(Bölüm 6)*.
7. **Evrimsel Hesaplama / Genetik Algoritmalar:** Doğal seçilim, çaprazlama ve mutasyonla karmaşık optimizasyon *(Bölüm 4)*.
8. **Robotik (Robotics):** Algılama + planlama + fiziksel eylemin gerçek dünyada birleştirilmesi.
9. **Örüntü Tanıma (Pattern Recognition):** Sinyal, parmak izi, iris, ses ve davranış kalıplarının sınıflandırılması.

---

## 8. Arama ve Problem Çözme (Kör ve Sezgisel Arama)

Klasik Yapay Zekâda birçok problem (rota bulma, bulmaca, oyun oynama, planlama) bir **durum uzayı grafı (State Space Graph)** üzerinde arama olarak modellenir:

| Arama Algoritması | Tür | Strateji / Maliyet Fonksiyonu | Tamlık (Completeness) | En İyilik (Optimality) | Zaman / Bellek Karmaşıklığı |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **BFS** *(Genişlik Öncelikli)* | Kör (Uninformed) | Kuyruk (FIFO), katman katman | ✅ | ✅ *(eşit kenar maliyeti)* | $O(b^d)$ / $O(b^d)$ *(çok bellek yer)* |
| **DFS** *(Derinlik Öncelikli)* | Kör (Uninformed) | Yığın (LIFO), en derine in | ❌ *(sonsuz dal)* | ❌ | $O(b^m)$ / $O(b \cdot m)$ *(düşük bellek)* |
| **UCS** *(Tekdüze Maliyet)* | Kör (Uninformed) | $g(n)$: başlangıçtan gerçek maliyet | ✅ | ✅ | $O(b^{1+\lfloor C^*/\epsilon \rfloor})$ |
| **Açgözlü (Greedy Best-First)** | Sezgisel (Informed) | $h(n)$: hedefe tahmini uzaklık | ❌ | ❌ | $O(b^m)$ |
| **A\* (A-Star) Araması** | Sezgisel (Informed) | $f(n) = g(n) + h(n)$ | ✅ | ✅ *($h(n)$ kabul edilebilir ise)* | Üstel (iyi $h$ ile çok hızlı) |

* **A\*'ın Altın Şartı — Kabul Edilebilir Sezgisel (Admissible Heuristic):** $h(n) \le h^*(n)$ olmalıdır; yani sezgisel fonksiyon hedefe kalan gerçek maliyeti **asla olduğundan fazla tahmin etmemelidir** (ör. haritada kuş uçuşu Öklid mesafesi her zaman karayolu mesafesinden küçük veya eşittir).

---

## 9. Uygulama Alanları, Dünya & Türkiye Örnekleri ve Güncel YZ Araçları

Ders slaytlarında (`7-YapayZeka ilk.pdf` ve `Makina_Ogrenmesi 2`) vurgulanan başlıca uygulama ekosistemleri:
* **Sağlık:** Radyoloji/MR tümör tespiti, gen mikrodizilimleri (ALL/AML lösemi sınıflandırması — *Banu Diri Slayt 9*), ilaç keşfi (AlphaFold protein katlanması), klinik karar destek.
* **Finans ve Bankacılık:** Kredi risk skorlama, gerçek zamanlı dolandırıcılık (fraud) tespiti, algoritmik ticaret.
* **Ulaşım ve Savunma:** Otonom araçlar (ALVIN, Tesla, Waymo), akıllı trafik optimizasyonu, İHA/SİHA otonom sistemleri (Türkiye'de Baykar, ASELSAN, HAVELSAN, TÜBİTAK BİLGEM çalışmaları).
* **E-Ticaret ve Medya:** Öneri sistemleri (Amazon, Netflix, Spotify), kişiselleştirilmiş arama, spam filtreleme, doğal dil çevirisi.
* **Üretim ve Tarım (Endüstri 4.0):** Kestirimci bakım (*predictive maintenance*), görüntü işleme ile hatasız kalite kontrol, akıllı sulama ve verim tahmini.
* **Biyometri ve Güvenlik:** İris, yüz, parmak izi, ses ve dinamik imza doğrulama, kamera görüntülerinde anomali tespiti.

---

## 10. Yapay Zekânın Avantajları, Dezavantajları, Etik Riskler ve Geleceği

Sınavların **yorum sorularında** tek yönlü değil, **mühendislik + etik + toplumsal boyutları dengeli** analiz eden yanıtlar tam puan alır:

### Avantajlar
* 7/24 kesintisiz, yüksek hızda ve tutarlı işlem kapasitesi; insan gözünün kaçırdığı çok boyutlu örüntüleri yakalama.
* Tehlikeli ortamlarda (radyasyon, maden, uzay, bomba imha) insan hayatını koruma.
* Kişiselleştirilmiş tıp ve eğitim; yüksek ekonomik verimlilik ve karar destek hızı.

### Dezavantajlar, Teknik Sınırlar ve Etik Riskler
1. **Algoritmik Önyargı (Algorithmic Bias):** Model, insan önyargıları içeren geçmiş verilerle eğitilirse cinsiyet, ırk veya sosyoekonomik ayrımcılığı ölçekleyerek yeniden üretir (*ör. işe alım veya kredi/adalet sistemleri*).
2. **Kara Kutu Problemi ve Açıklanabilirlik (Black-Box vs XAI):** Derin sinir ağları yüksek doğruluk verse de *"Bu hastaya neden kanser teşhisi koydun?"* sorusuna doğrudan gerekçe sunamaz. Tıp, hukuk ve savunmada **Açıklanabilir Yapay Zekâ (Explainable AI — XAI: SHAP, LIME)** ve şeffaf modeller (Karar Ağaçları, Uzman Sistemler, Bulanık Mantık) kritik önemdedir.
3. **Veri Mahremiyeti ve Güvenlik:** Büyük veri toplama süreçleri KVKK/GDPR riskleri, deepfake dezenformasyonu ve hasım saldırıları (*Adversarial Attacks* — görüntüye insan gözünün fark edemediği pikseller ekleyerek otonom aracın "DUR" tabelasını "Hız Limiti" sanmasını sağlamak!).
4. **Sorumluluk ve Hukuki Boşluk (*Banu Diri — ALVIN Slayt 13*):** *"Otonom bir araç kaza yaparsa suçlu kimdir?"* — Araç sahibi mi, yazılım geliştirici mi, veri etiketleyici mi, sensör üreticisi mi?
5. **Halüsinasyon ve Aşırı Güven (Automation Bias):** Üretken YZ modellerinin gerçek olmayan bilgiyi son derece özgüvenli biçimde üretmesi ve insan operatörlerin modeli sorgulamadan kabullenmesi.
6. **İş Gücü Dönüşümü ve Enerji Tüketimi:** Rutin işlerin otomasyonu ile yeni yetkinlik ihtiyacı; dev modellerin yüksek elektrik ve su (veri merkezi soğutma) ayak izi.

---

⬅️ [Bölüm 1: Veri ve Veri Bilimi](01-veri-ve-veri-bilimi.md) | 🏠 [Ana Sayfa](../README.md) | ➡️ [Bölüm 3: Makine Öğrenmesi Algoritmaları](03-makine-ogrenmesi-algoritmalari.md)
