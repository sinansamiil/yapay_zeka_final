# 🏛️ Bölüm 5: Uzman Sistemler (Expert Systems)

> **🎯 Sınav Kapsamı ve Ağırlık Notu:** Sınav kapsam listesinde açık bir ana başlık olarak yer alan **Uzman Sistemler**, sembolik yapay zekânın (GOFAI — *Good Old-Fashioned AI*) en önemli mühendislik paradigmasıdır. Sınavda özellikle **mimari bileşenler (Bilgi Tabanı vs Çıkarım Motoru ayrımı)**, **İleri vs Geri Zincirleme**, **MYCIN Kesinsizlik Faktörü (CF) hesaplama ve yorumlama**, **Bilgi Edinme Darboğazı** ve **Uzman Sistem – Makine Öğrenmesi – Bulanık Mantık karşılaştırması** yorum sorusu olarak öne çıkar.
>
> **📚 Birincil Kaynaklar:** `7-YapayZeka ilk.pdf` (Uzman Sistemler alt dalı), Russell & Norvig (*AIMA*), Jackson (*Introduction to Expert Systems*), Shortliffe & Buchanan (*MYCIN — Stanford*), Giarratano & Riley (*Expert Systems: Principles and Programming*).

---

## 📑 İçindekiler

1. [Uzman Sistem Nedir? Geleneksel Yazılımdan Temel Farkı](#1-uzman-sistem-nedir-geleneksel-yazılımdan-temel-farkı)
2. [Uzman Sistemlerin 6 Bileşenli Mimarisi](#2-uzman-sistemlerin-6-bileşenli-mimarisi)
3. [Bilgi Gösterimi (Knowledge Representation) Yöntemleri](#3-bilgi-gösterimi-knowledge-representation-yöntemleri)
4. [Çıkarım Motoru: İleri Zincirleme vs Geri Zincirleme (Örnekli İzleme)](#4-çıkarım-motoru-i̇leri-zincirleme-vs-geri-zincirleme)
5. [Çatışma Çözme (Conflict Resolution) ve Rete Algoritması](#5-çatışma-çözme-conflict-resolution-ve-rete-algoritması)
6. [Belirsizlik Yönetimi: MYCIN Kesinsizlik Faktörü (Certainty Factor — CF)](#6-belirsizlik-yönetimi-mycin-kesinsizlik-faktörü-cf)
7. [Tarihsel Öncü Uzman Sistemler (DENDRAL, MYCIN, PROSPECTOR, XCON)](#7-tarihsel-öncü-uzman-sistemler)
8. [Uzman Sistemlerin Sınırları ve Bilgi Edinme Darboğazı](#8-uzman-sistemlerin-sınırları-ve-bilgi-edinme-darboğazı)
9. [Büyük Karşılaştırma: Klasik Yazılım vs Uzman Sistem vs ML vs Bulanık Mantık](#9-büyük-karşılaştırma)

---

## 1. Uzman Sistem Nedir? Geleneksel Yazılımdan Temel Farkı

**Uzman Sistem (Expert System / Bilgi Tabanlı Sistem)**; tıp, kimya, hukuk, finans veya arıza teşhisi gibi dar ve zor bir uzmanlık alanında **insan bir uzmanın bilgi birikimini, sezgisel (heuristic) deneyimini ve akıl yürütme sürecini** taklit ederek karar desteği sağlayan yapay zekâ yazılımıdır.

### Geleneksel Yazılım ile Kritik Mimari Fark: Bilgi–Kontrol Ayrımı!
* **Geleneksel Program:** $\text{Program} = \text{Veri} + \text{Algoritma}$. Alan bilgisi (`if/else` iş kuralları) doğrudan program kodunun içine gömülüdür. Yeni bir tıbbi kural eklemek için kaynak kodu değiştirmek ve yazılımı yeniden derlemek gerekir.
* **Uzman Sistem:** $\text{Uzman Sistem} = \text{Bilgi Tabanı} + \text{Çıkarım Motoru}$. **Alan bilgisi (ne bilindiği)** ile **akıl yürütme mekanizması (nasıl çıkarım yapıldığı)** birbirinden **tamamen ayrılmıştır!**
  * *Mühendislik Kazancı (Kabuk / Shell Kavramı):* Aynı çıkarım motoru (ör. MYCIN'in bilgi tabanı boşaltılarak üretilen **EMYCIN** kabuğu veya **CLIPS**, **Drools**) içine tıp kuralları konursa tıbbi teşhis sistemi, jeoloji kuralları konursa maden arama sistemi elde edilir!

---

## 2. Uzman Sistemlerin 6 Bileşenli Mimarisi

![Uzman Sistem Mimarisi ve MYCIN Kesinsizlik Faktörü Birleştirme Grafiği](../assets/images/13_uzman_sistem_zincirleme_ve_cf.png)

Bir uzman sistem 6 temel bileşenden ve bunları inşa eden/kullanan 3 aktörden (*Alan Uzmanı, Bilgi Mühendisi, Son Kullanıcı*) oluşur:

1. **Bilgi Tabanı (Knowledge Base — KB):** Sistemin **kalbidir**. Alan uzmanından elde edilen **olguları (facts)**, **üretim kurallarını (`IF-THEN`)**, ilişkileri ve sezgisel (*heuristic*) kuralları barındırır.
2. **Çıkarım Motoru (Inference Engine):** Sistemin **beynidir**. Çalışma belleğindeki anlık verilerle bilgi tabanındaki kuralları eşleştirerek (İleri/Geri Zincirleme) yeni sonuçlar ve nihai kararlar türetir.
3. **Çalışma Belleği (Working Memory / Fact Base):** O anki oturuma/vakaya özgü dinamik verileri (ör. mevcut hastanın ateşi, tahlil sonuçları) ve çıkarım sırasında türetilen ara sonuçları geçici olarak tutar.
4. **Açıklama Alt Sistemi (Explanation Facility):** Uzman sistemleri derin öğrenmeden ayıran **en büyük güven unsurudur!** Kullanıcıya iki sorunun yanıtını şeffaf biçimde verir:
   * **`NASIL?` (How?):** *"Bu teşhise nasıl ulaştın?"* → Tetiklenen kurallar zincirini adım adım geriye doğru gösterir.
   * **`NEDEN?` (Why?):** *"Bana bu soruyu/tahlili neden soruyorsun?"* → Şu an doğrulanmaya çalışılan hipotezi ve ilgili kuralı açıklar.
5. **Bilgi Edinme Alt Sistemi (Knowledge Acquisition Subsystem):** **Bilgi Mühendisi (Knowledge Engineer)** aracılığıyla insan uzmanlardan, ders kitaplarından veya vakalardan kuralların çıkarılması, çelişki kontrolü (*consistency check*) yapılması ve bilgi tabanına eklenmesi modülüdür.
6. **Kullanıcı Arayüzü (User Interface):** Uzman olmayan son kullanıcının doğal dil veya menülerle veri girip öneri ve gerekçeleri okumasını sağlar.

---

## 3. Bilgi Gösterimi (Knowledge Representation) Yöntemleri

Alan uzmanının zihnindeki bilgi bilgisayarda 4 temel biçimde temsil edilir:

1. **Üretim Kuralları (Production Rules — `IF-THEN`):** En yaygın yöntemdir. Modüler, okunabilir ve kolay güncellenebilir.
   ```text
   KURAL 14: EĞER (motor_marş_alıyor = HAYIR) VE (farlar_yanıyor = HAYIR)
             İSE  (arıza = akü_bitmiş) [CF = 0.85]
   ```
2. **Anlamsal Ağlar (Semantic Networks):** Kavramların düğümler (*nodes*), ilişkilerin yönlü kenarlar (*edges*: `IS-A`, `HAS-A`, `PART-OF`) ile gösterildiği graf yapısıdır. Kalıtımı (*inheritance*) destekler (`Kuş —[HAS-A]→ Kanat`, `Kanarya —[IS-A]→ Kuş` ⇒ Kanarya'nın kanadı vardır).
3. **Çerçeveler (Frames — Marvin Minsky, 1975):** Nesne yönelimli programlamadaki sınıflara benzer; bir kavramı **yuvalar (slots)**, **varsayılan değerler (defaults)** ve tetiklenen prosedürlerle tanımlar.
4. **Birinci Dereceden Yüklem Mantığı (First-Order Logic — FOL):** $\forall x \; (\text{Hasta}(x) \land \text{YüksekAteş}(x) \implies \text{EnfeksiyonRiski}(x))$ şeklinde kesin çıkarım sağlar (Prolog dilinin temeli).

---

## 4. Çıkarım Motoru: İleri Zincirleme vs Geri Zincirleme

Çıkarım motoru bilgi tabanını iki zıt yönde tarayabilir:

```mermaid
flowchart LR
    subgraph FC["İLERİ ZİNCİRLEME (Forward Chaining — Veri Odaklı)"]
        direction LR
        F1["Bilinen Olgular<br/>(A, B)"] --> R1["Kural: A ∧ B → C"] --> F2["Yeni Olgu: C"] --> R2["Kural: C → D"] --> G1["Sonuç: D"]
    end
    subgraph BC["GERİ ZİNCİRLEME (Backward Chaining — Hedef Odaklı)"]
        direction LR
        G2["Hipotez / Hedef:<br/>D doğru mu?"] --> R3["D için C gerekli"] --> F3["C için A ve B<br/>gerekli"] --> Q["Kullanıcıya sor:<br/>A ve B var mı?"]
    end
```

### 4.1. Derin Karşılaştırma Tablosu

| Özellik | İleri Zincirleme (Forward Chaining) | Geri Zincirleme (Backward Chaining) |
| :--- | :--- | :--- |
| **Yaklaşım Yönü** | **Veri Odaklı (Data-Driven)** — Aşağıdan yukarıya (*Bottom-Up*) | **Hedef Odaklı (Goal-Driven)** — Yukarıdan aşağıya (*Top-Down*) |
| **Başlangıç Noktası** | Çalışma belleğindeki mevcut veriler / olgular | Kanıtlanmak istenen bir **hipotez / hedef** |
| **Temel Soru** | *"Elimdeki bu verilerden hangi sonuçlar çıkar?"* | *"Bu sonucun doğru olması için hangi kanıtlar gerekir?"* |
| **Çalışma Tarzı** | Öncülü (IF) sağlanan tüm kuralları tetikler, yeni olgular üretir, hedefe veya kural kalmayana dek ilerler. | Sonucu (THEN) hedefle eşleşen kuralları bulur; öncüllerini alt-hedef yaparak geriye doğru doğrular. |
| **İdeal Kullanım Alanı** | **İzleme, planlama, konfigürasyon, kontrol, alarm sistemleri** *(XCON, endüstriyel SCADA).* | **Teşhis (diagnostik), hata ayıklama, tıbbi tanı** *(MYCIN, araç arıza tespiti).* |
| **Avantaj / Dezavantaj** | Tüm olası sonuçları keşfeder; ancak hedefle ilgisiz birçok gereksiz kuralı da çalıştırabilir. | Yalnızca hedefle ilgili soruları sorar (çok verimlidir); ancak olası hedeflerin sayısı çok fazlaysa hepsini tek tek denemek zordur. |

### 4.2. Somut İzleme Örneği (Tıbbi Teşhis Kural Tabanı)

**Bilgi Tabanı:**
* **K1:** `EĞER Ateş ∧ BoğazAğrısı İSE ÜstSolunumYoluEnfeksiyonu`
* **K2:** `EĞER ÜstSolunumYoluEnfeksiyonu ∧ Öksürük İSE GripŞüphesi`
* **K3:** `EĞER GripŞüphesi ∧ KasAğrısı İSE Grip`
* **K4:** `EĞER Ateş ∧ Döküntü İSE Kızamık`

**Çalışma Belleği (Mevcut Olgular):** `{Ateş, BoğazAğrısı, Öksürük, KasAğrısı}`
* **İleri Zincirleme İzlemesi:**
  1. `Ateş` ve `BoğazAğrısı` var → **K1 tetiklenir** → Çalışma belleğine `ÜstSolunumYoluEnfeksiyonu` eklenir.
  2. `ÜstSolunumYoluEnfeksiyonu` ve `Öksürük` var → **K2 tetiklenir** → `GripŞüphesi` eklenir.
  3. `GripŞüphesi` ve `KasAğrısı` var → **K3 tetiklenir** → **`Grip` sonucuna ulaşılır!** *(K4 `Döküntü` olmadığı için tetiklenmez.)*
* **Geri Zincirleme İzlemesi (Hedef = `Grip mi?`):**
  1. `Grip` sonucu **K3**'te → Alt hedefler: `GripŞüphesi` ve `KasAğrısı` (bellekte var ✅).
  2. `GripŞüphesi` **K2**'de → Alt hedefler: `ÜstSolunumYoluEnfeksiyonu` ve `Öksürük` (var ✅).
  3. `ÜstSolunumYoluEnfeksiyonu` **K1**'de → Alt hedefler: `Ateş` (var ✅) ve `BoğazAğrısı` (var ✅).
  4. Tüm yapraklar doğrulandı → **`Grip` DOĞRULANDI!** *(Dikkat: K4'e hiç bakılmadı bile!)*

---

## 5. Çatışma Çözme (Conflict Resolution) ve Rete Algoritması

İleri zincirlemede aynı anda birden fazla kuralın `IF` koşulu sağlanabilir (**Çatışma Kümesi — Conflict Set**). Hangisinin önce çalıştırılacağına **Çatışma Çözme Stratejileri** karar verir:
1. **Özgünlük (Specificity):** Daha fazla koşula sahip (daha spesifik) kural genel kurala üstündür *(ör. "Ateş + Öksürük + 65 yaş üstü" kuralı, tek "Ateş" kuralından önce çalışır)*.
2. **Öncelik / Belirginlik (Salience / Priority):** Uzmanın atadığı statik öncelik puanı yüksek olan çalışır.
3. **Yenilik (Recency):** Çalışma belleğine en son eklenen olguyla eşleşen kural seçilir.
4. **Kırılma / Tekrar Önleme (Refraction):** Aynı kuralın aynı veri kümesiyle sonsuz döngüde tekrar tekrar tetiklenmesi engellenir.

**Rete Algoritması (Charles Forgy, 1979):** Binlerce kural ve olgu olduğunda her döngüde tüm kuralları baştan taramak $O(R \cdot F)$ ile aşırı yavaştır. Rete, kuralların ortak koşullarını bir **yönlü çevrimsiz graf (DAG)** ağında önbelleğe alarak yalnızca **yeni değişen olguları** ağdan geçirir ve çıkarımı binlerce kat hızlandırır (CLIPS ve Drools'un çekirdeğidir).

---

## 6. Belirsizlik Yönetimi: MYCIN Kesinsizlik Faktörü (CF)

Gerçek dünyada ne uzman kuralları ne de hasta/sensör verileri %100 kesindir. Stanford'da **MYCIN** için Shortliffe ve Buchanan tarafından geliştirilen **Kesinsizlik Faktörü (Certainty Factor — CF)** modeli belirsizliği $[-1, +1]$ aralığında sayısallaştırır:

### 6.1. Temel Tanım: İnanç (MB) ve İnanmama (MD) Ölçüleri
* **$MB[h, e] \in [0, 1]$ (Measure of Belief):** $e$ kanıtının $h$ hipotezine olan inancı ne kadar artırdığı.
* **$MD[h, e] \in [0, 1]$ (Measure of Disbelief):** $e$ kanıtının $h$ hipotezine olan kuşkuyu ne kadar artırdığı.
* **Kesinsizlik Faktörü:**
  $$CF[h, e] = MB[h, e] - MD[h, e] \in [-1, +1]$$
  * $CF = +1$: Kesinlikle doğru | $CF = 0$: Bilgi yok / nötr | $CF = -1$: Kesinlikle yanlış.

### 6.2. Kural İçi İşlemler ve Yayılım (Propagation)
* **VE (AND):** $CF(E_1 \land E_2) = \min\big(CF(E_1),\; CF(E_2)\big)$
* **VEYA (OR):** $CF(E_1 \lor E_2) = \max\big(CF(E_1),\; CF(E_2)\big)$
* **DEĞİL (NOT):** $CF(\neg E) = -CF(E)$
* **Kural Sonucunun CF'si:** Kuralın kendi güvenilirliği $CF_{\text{kural}}$ ve öncülün kesinliği $CF_{\text{öncül}}$ olmak üzere:
  $$CF_{\text{sonuç}} = CF_{\text{kural}} \times \max(0,\; CF_{\text{öncül}})$$

### 6.3. Paralel Kuralların Birleştirilmesi (Aynı Hipoteze Giden İki Bağımsız Kural)
İki bağımsız kural aynı $h$ hipotezi için $CF_1$ ve $CF_2$ üretiyorsa birleşik değer $CF_{\text{comb}}$ işaretlerine göre 3 formülle hesaplanır:

1. **İkisi de Pozitif ($CF_1 > 0,\ CF_2 > 0$):** *(+1'i asla aşmaz!)*
   $$CF_{\text{comb}} = CF_1 + CF_2 (1 - CF_1)$$
2. **İkisi de Negatif ($CF_1 < 0,\ CF_2 < 0$):** *(-1'in altına inmez!)*
   $$CF_{\text{comb}} = CF_1 + CF_2 (1 + CF_1)$$
3. **Zıt İşaretli (Biri Pozitif, Biri Negatif):** *(Çatışan kanıtlar birbirini dengeler!)*
   $$CF_{\text{comb}} = \frac{CF_1 + CF_2}{1 - \min(|CF_1|,\; |CF_2|)}$$

### 🏆 Adım Adım MYCIN CF Çözümlü Sınav Örneği
* **Kural 1:** `EĞER Ateş (CF=0.8) VE Öksürük (CF=0.6) İSE Zatürre` ($CF_{\text{kural1}} = 0.75$)
* **Kural 2:** `EĞER RöntgenLekesi (CF=0.9) İSE Zatürre` ($CF_{\text{kural2}} = 0.80$)
* **Kural 3 (Karşı Kanıt):** `EĞER CRP_Normal (CF=0.5) İSE DEĞİL Zatürre` ($CF_{\text{kural3}} = -0.60$)

**Çözüm:**
1. **Kural 1 Sonucu:** $CF_{\text{öncül1}} = \min(0.8, 0.6) = 0.6 \implies CF_1 = 0.75 \times 0.6 = \mathbf{+0.45}$.
2. **Kural 2 Sonucu:** $CF_2 = 0.80 \times 0.9 = \mathbf{+0.72}$.
3. **K1 ve K2 Birleşimi (ikisi de pozitif):**
   $$CF_{12} = 0.45 + 0.72 \times (1 - 0.45) = 0.45 + 0.396 = \mathbf{+0.846}$$
4. **Kural 3 Karşı Kanıtı:** $CF_3 = -0.60 \times 0.5 = \mathbf{-0.30}$.
5. **$CF_{12}$ (+0.846) ve $CF_3$ (-0.30) Birleşimi (zıt işaretli):**
   $$CF_{\text{final}} = \frac{0.846 + (-0.30)}{1 - \min(0.846,\; 0.30)} = \frac{0.546}{1 - 0.30} = \frac{0.546}{0.70} = \mathbf{+0.78}$$
* **Yorum:** Karşı kanıt inancı $+0.846$'dan $+0.78$'e düşürmüştür, ancak röntgen ve semptomların birleşik gücü hâlâ güçlü bir Zatürre şüphesi vermektedir!

---

## 7. Tarihsel Öncü Uzman Sistemler

| Sistem | Yıl / Kurum | Uzmanlık Alanı | Tarihi Önemi ve Yeniliği |
| :--- | :--- | :--- | :--- |
| **DENDRAL** | 1965 / Stanford | Organik Kimya | **İlk uzman sistem!** Kütle spektrometrisi verilerinden molekül yapısını çıkardı; bilgi–kontrol ayrımını başlattı. |
| **MYCIN** | 1974 / Stanford | Tıp (Kan Enfeksiyonları) | ~450 kural, **Geri Zincirleme**, **Açıklama Alt Sistemi** ve **Kesinsizlik Faktörü (CF)** modelini tanıttı. Doğruluğu uzman hekimlerle yarıştı! |
| **PROSPECTOR** | 1978 / SRI | Jeoloji / Madencilik | Bayesci olasılık ağı kullanarak 100 milyon dolarlık molibden yatağını başarıyla keşfetti. |
| **XCON (R1)** | 1980 / DEC & CMU | Bilgisayar Donanım Konfigürasyonu | **İleri Zincirleme** kullanan ilk dev ticari başarı (DEC'e yılda ~40 milyon dolar tasarruf ettirdi). |

---

## 8. Uzman Sistemlerin Sınırları ve Bilgi Edinme Darboğazı

Uzman sistemlerin 1980'lerin sonunda neden **2. Yapay Zekâ Kışını** tetiklediğini anlamak sınav yorum soruları için çok önemlidir:
1. **Bilgi Edinme Darboğazı (Knowledge Acquisition Bottleneck):** İnsan uzmanlar çoğu zaman **örtük bilgiye (tacit knowledge)** sahiptir — *"Neden o kararı verdin?"* sorusunu kesin `IF-THEN` kurallarına dökemezler (Polanyi Paradoksu: *"Söyleyebildiğimizden fazlasını biliriz"*).
2. **Kırılganlık (Brittleness):** Bilgi tabanının kapsadığı dar sınırın hemen dışına çıkıldığında performans yavaşça azalmaz, **aniden sıfıra çöker!** Sağduyu (*common sense*) yoktur.
3. **Kendiliğinden Öğrenememe:** Veriden otomatik öğrenmez; yeni kural veya güncellemeler insan eliyle girilmek zorundadır.
4. **Bakım ve Çelişki Maliyeti:** Kural sayısı 10.000'i aştığında kurallar arası çelişki, döngü ve geçersizlik kontrolü sürdürülemez hâle gelir.

---

## 9. Büyük Karşılaştırma: Klasik Yazılım vs Uzman Sistem vs ML vs Bulanık Mantık

| Boyut | Klasik Yazılım | Uzman Sistem (Expert System) | Makine Öğrenmesi (ML/DL) | Bulanık Mantık (Fuzzy Logic) |
| :--- | :--- | :--- | :--- | :--- |
| **Bilgi Kaynağı** | Programcının algoritması | **İnsan uzmanın kuralları** | **Büyük veri setleri** | **Uzman dilsel kuralları + Üyelik eğrileri** |
| **Akıl Yürütme** | Deterministik prosedür | Sembolik mantık (İleri/Geri Zincirleme, CF) | İstatistiksel optimizasyon / ağırlıklar | Sürekli $[0,1]$ dereceli çıkarım (Mamdani/Sugeno) |
| **Açıklanabilirlik** | Yüksek | **Çok Yüksek (`Nasıl?` / `Neden?`)** | Düşük–Orta *(DL: Kara Kutu)* | **Çok Yüksek** *(dilsel kurallar)* |
| **Öğrenme Yeteneği** | Yok | Yok *(manuel güncelleme)* | **Var (Veriden otomatik)** | Yok *(ANFIS/GA ile hibritlenirse var)* |
| **Belirsizlik / Ara Değer** | Zayıf (katı `if x >= 25`) | Orta (MYCIN CF ile) | Olasılıksal | **Çok Güçlü (Sürekli geçişken sınırlar)** |
| **İdeal Senaryo** | Muhasebe, veri tabanı | Sabit mevzuat/kural içeren teşhis, vergi, hukuk | Görüntü/ses/metin, kuralları yazılamayan karmaşık veriler | Kesin denklemi zor fiziksel kontrol (klima, ABS, çamaşır mak.) |

---

⬅️ [Bölüm 4: Genetik Algoritmalar](04-genetik-algoritmalar.md) | 🏠 [Ana Sayfa](../README.md) | ➡️ [Bölüm 6: Bulanık Mantık (Fuzzy Logic)](06-bulanik-mantik.md)
