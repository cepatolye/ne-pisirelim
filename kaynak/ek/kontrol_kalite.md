# Kalite kontrolü: Aralık 2026 ek dosyaları

Kontrol edilen dosyalar: `vej_ev.py` (53), `vej_ozel.py` (37), `vej_ikame.py` (29), `beslenme_kahvalti.py` (95), `makarna_zy_ara.py` (49). Toplam 263 tarif.
Dosyalarda hiçbir değişiklik yapılmadı.

Otomatik kontroller temiz çıktı:
- Her YENI satırının T'de tarifi var, T'de fazladan tarif yok.
- `vej` bayrağı içerikle tutarlı: vej işaretli hiçbir tarifte et, tavuk, balık, sucuk, et suyu ya da jelatin yok. Et içeren hiçbir tarif de vej işaretli değil.
- Sporcu ara öğünlerinin hepsinde BESIN var. Kaba hesapla değerler makul aralıkta (±%15).
- Adım sayıları 5-9 arasında.
- Kahvaltılık türü "Tatlı" **doğru ve gerekli**: `sablon.html:792` sahur kahvaltılığında tatlı ile tuzluyu `tur === 'Tatlı'` ile ayırıyor. Reçel, marmelat, fındık kreması, hurma, incir ve elma ezmesi (7 tarif) Tatlı olarak işaretli. Peynir, zeytin, tereyağı ezmesi ve biber kavurması (8 tarif) Tatlı değil. Ayrım doğru.

---

## KRİTİK (7)

| # | Dosya | Yemek | Sorun | Düzeltme |
|---|---|---|---|---|
| K1 | vej_ev.py + vej_ozel.py | **Mantarlı kaşarlı pide** | Aynı ad iki dosyada var. `veri2.py` içindeki `assert ad not in seen` derlemeyi durdurur. Sözlükle birleştirilirse de tariflerden biri sessizce ezilir. | vej_ozel.py'deki satırı ve T kaydını silin. vej_ev'deki sürüm kalsın. |
| K2 | vej_ev.py + vej_ozel.py | **Patatesli peynirli mantı** | Aynı ad iki dosyada var (vej_ev'de 3 cm bohça, vej_ozel'de 6 cm üçgen). Derleme yine durur. | vej_ozel.py'deki satırı silin. Üçgen sürüm tutulacaksa ad değişsin ve aynı yemek gibi durmasın, ör. "Patatesli peynirli kulak mantı". |
| K3 | vej_ozel.py + makarna_zy_ara.py | **Nohutlu domatesli makarna** | Aynı ad iki dosyada var (biri Ana yemek, biri Yanında). Derleme durur. | makarna_zy_ara.py'deki Yanında satırını silin ya da başka bir garnitürle değiştirin. vej_ozel'deki tek tencere Ana yemek sürümü kalsın. |
| K4 | beslenme_kahvalti.py | **Tavuk salatalı sandviç** | Yoğurtlu, pişmiş tavuk harcı 4-5 saat soğutmasız kalıyor. Kış aylarında kaloriferli sınıf da riskli. Notta ve adımlarda buz aküsü yok. | not: "Akşamki haşlanmış tavuktan yapın; mutlaka buz aküsüyle verin". Son adıma "Sabah çantaya buz aküsüyle koyun" eklensin. |
| K5 | beslenme_kahvalti.py | **Yumurta salatalı sandviç** | Not "mayonez yerine yoğurt kullanınca kapta bozulmadan durur" diyor. Bu yanıltıcı: ezilmiş haşlanmış yumurta ve yoğurt da çabuk bozulur. | not: "Yumurtayı akşamdan haşlayın; buz aküsüyle verin". "Bozulmadan durur" ifadesi kaldırılsın. |
| K6 | beslenme_kahvalti.py | **Yoğurtlu dolgulu yumurta** | Yoğurtlu dolgulu yumurta 4-5 saat soğutmasız beklemeye uygun değil. Buz aküsü uyarısı yok. | not sonuna "; buz aküsüyle verin" eklensin. Son adım: "Derin kaba dizip sabah buz aküsüyle çantaya koyun". |
| K7 | vej_ev.py | **Kaşarlı mantar güveç** | Püf noktası yanlış ve adımla çelişiyor. Adım güveci "önceden ısıtılmış 200 derece fırına" koyduruyor. Püf ise "soğuk fırına konursa çatlar… önceden ısıtılmış fırına değil" diyor. Gerçekte risk tersi: soğuk toprak güveç kızgın fırına girince çatlar. | Püf: "Toprak güveçleri soğuk fırına koyup fırınla birlikte ısıtın; soğuk güveç kızgın fırına girerse çatlayabilir. Sosa sütü unla çırpıp eklemek kesilmesini önler." Son adım: "Güveçleri soğuk fırına koyun, 200 dereceye ayarlayıp üst rafta 20-25 dakika kaşar kızarana kadar pişirin". |

---

## ORTA (22)

### Yinelenen ya da çok benzer yemekler (farklı ad, aynı yemek)

| # | Dosya | Yemek | Sorun | Düzeltme |
|---|---|---|---|---|
| O1 | vej_ev / vej_ozel | Ispanaklı lorlu fırın makarna ↔ **Ispanaklı yumurtalı fırın makarna** | Malzeme ve yöntem neredeyse aynı: 500 gr makarna, 500 gr ıspanak, lor, yumurta, süt, kaşar, fırın. | vej_ozel'deki silinsin ya da gerçekten farklı bir yemekle değiştirilsin (ör. "Kabaklı lorlu fırın erişte"). |
| O2 | vej_ev / makarna_zy_ara | Mercimekli erişte (Ana) ↔ **Yeşil mercimekli erişte** (Yanında) | İki tarif de yeşil mercimek, erişte, salça ve tereyağlı pul biberden oluşuyor. Aynı yemek, iki kategoride. | makarna_zy_ara'daki Yanında sürümü silinsin. Yanında gerekiyorsa "Soğanlı tereyağlı erişte" gibi mercimeksiz bir tarif yazılsın. |
| O3 | vej_ev / makarna_zy_ara | Nohutlu pazı yemeği ↔ **Zeytinyağlı nohutlu pazı** | Malzeme listesi birebir aynı: 1 kg pazı, 1,5 su bardağı nohut, 2 yemek kaşığı pirinç, 1 su bardağı su, limon, pul biber. Tek fark servis sıcaklığı. | makarna_zy_ara'daki silinsin ya da nohutsuz başka bir zeytinyağlıyla değiştirilsin (ör. "Zeytinyağlı pazı kavurması (soğanlı)"). |
| O4 | vej_ozel / makarna_zy_ara | Mantarlı kremalı makarna ↔ **Mantarlı kremalı penne** | Aynı sos ve aynı yöntem: mantar, krema, kaşar, kekik. | makarna_zy_ara'daki silinsin ya da kremasız yapılsın (ör. "Mantarlı sarımsaklı tereyağlı penne"). |
| O5 | vej_ozel / makarna_zy_ara | Cevizli peynirli erişte ↔ **Cevizli erişte** | Erişte, kavrulmuş ceviz, tereyağı ve peynir. Aynı yemek. | Biri silinsin. Yanında sürümü kalacaksa peynirsiz ve adı "Tereyağlı cevizli erişte" olsun. Ancak mevcut "Tereyağlı erişte" ile de yakın, o yüzden silmek daha temiz. |
| O6 | vej_ozel / makarna_zy_ara | Sarımsaklı yoğurtlu cevizli makarna ↔ **Yoğurtlu sarımsaklı makarna** | Fark yalnızca ceviz. | makarna_zy_ara'daki silinsin ya da değiştirilsin. |
| O7 | vej_ozel | **Pırasalı peynirli börek** | tum-adlar.txt'de "Pırasa böreği" (Ana yemek) zaten var. Aynı yemek. | Silinsin ya da farklılaştırılsın (ör. "Pırasalı lorlu kol böreği"; beslenmede zaten tepsi böreği var). |

### Uygulama mantığını bozan not hataları

| # | Dosya | Yemek | Sorun | Düzeltme |
|---|---|---|---|---|
| O8 | vej_ozel | **Mantarlı cevizli milföy böreği (Wellington usulü)** | Hamur işi ama notta "Pilav gelmez" yok. `pilavyok` bayrağı oluşmaz, uygulama yanına pilav ekler. | not: "Pilav gelmez. Yanına fırın patates ya da yeşil salata" |
| O9 | vej_ozel | **Mercimekli cevizli fırın rulo** | İçinde 1 su bardağı bulgur var, "Pilav gelmez" yok. | not: "Pilav gelmez. Yanına patates püresi ya da fırın sebze" |
| O10 | vej_ev | **Beğendi üstü mantar sote** | Not "Yanına pirinç pilavı gerekmez" diyor. `veri2.py` yalnızca "Pilav gelmez" ya da "pilav var" ifadesini tanıyor, bu yüzden pilav yine eklenir. | not: "Pilav gelmez. Yanına közlenmiş biber yakışır" |
| O11 | vej_ikame | **Soyalı İskender** | 3. adım "dilimleyin /Dilimleri" diye yazılmış, eğik çizgiden önce boşluk yok. " / " ile bölme çalışmaz, iki adım birleşir ve metinde "/" görünür. Ayrıca 5 kişiye 4 pide yazılmış. | "dilimleyin / Dilimleri" şeklinde düzeltilsin. "4 adet pide" → "5 adet pide". |

### Miktar, süre ve pişirme

| # | Dosya | Yemek | Sorun | Düzeltme |
|---|---|---|---|---|
| O12 | vej_ev | **Mercimekli erişte** | 5 kişilik ana yemek için 300 gr erişte az. Sıvı da çok: mercimek haşlama suyu (≈1,5 su bardağı kalır) ve 5 su bardağı su 300 gr erişteyle çorba kıvamında kalır. | "500 gr erişte", "3 su bardağı sıcak su". |
| O13 | vej_ev | **Tereyağlı otlu yumurta (Ege usulü)** | Ana yemek için çok hafif: 5 kişiye 6 yumurta ve yeşillik. Menemen ya da kahvaltı tabağı gibi duruyor. | "10 adet yumurta", ağırlık "Orta". Ya da kat "Kahvaltı" ve bayraklar `["ozelmenu","vej"]` yapılsın. |
| O14 | vej_ikame, makarna_zy_ara, vej_ev, vej_ozel | **Patlıcanlı lorlu burger** (20-25 dk), **Közlenmiş patlıcanlı makarna** (20-25 dk), **Beğendi üstü mantar sote** (30 dk), **Yeşil mercimekli közlenmiş patlıcan salatası** (30-35 dk) | Bütün patlıcan 220 derece fırında bu sürelerde közlenmez. İçi çiğ kalır, kabuğu soyulmaz. Aynı işlem için vej_ozel'deki Hellimli beğendi doğru olarak 35-40 dk yazıyor. | Fırın süresi hepsinde "40-45 dakika" olsun ("ocakta 15-20 dakika çevirerek" seçeneği kalabilir). |
| O15 | beslenme_kahvalti | **Ispanaklı kaşarlı tuzlu kek** | 1 tatlı kaşığı tuz, beyaz peynir ve kaşarla birlikte çocuk beslenmesi için fazla tuzlu. | "1 tatlı kaşığı tuz" → "yarım çay kaşığı tuz". |

### Beslenme soğuk zinciri (K4-K6 kadar acil değil)

| # | Dosya | Yemek | Sorun | Düzeltme |
|---|---|---|---|---|
| O16 | beslenme_kahvalti | **Hindi fümeli kaşarlı sandviç** | Şarküteri ürünü ama notta buz aküsü yok (aynı dosyadaki "Hindi füme ve kaşar ruloları"nda var). Hindi füme çocuk için ayrıca tuzlu. | not sonuna "; buz aküsüyle verin" eklensin. "10 dilim hindi füme" → "5 dilim" yapılıp yanına 5 dilim daha kaşar ya da haşlanmış yumurta eklenebilir. |
| O17 | beslenme_kahvalti | **Yoğurt dipli sebze çubukları** | Yoğurt sos 4-5 saat soğutmasız kalıyor. | not: "Sosu küçük kapaklı kaba koyun ve buz aküsüyle verin; …" |
| O18 | beslenme_kahvalti | **Mısırlı bezelyeli pirinç salatası**, **Kaşarlı mısırlı burgu makarna salatası** | Notlarda "zeytinyağlı sosla kapta bozulmaz" yazıyor. Pişmiş pirinç ve makarna oda sıcaklığında bakteri (B. cereus) için risklidir. Sos bunu engellemez. | "kapta bozulmaz" yerine "pişince hemen soğutup buzdolabında saklayın; buz aküsüyle verin". Makarna salatasında ayrıca 500 gr makarna 5 çocuk kabı için çok, "300 gr burgu makarna" olsun. |

### Kategori, bayrak, mevsim ve bölge

| # | Dosya | Yemek | Sorun | Düzeltme |
|---|---|---|---|---|
| O19 | vej_ikame | **Soyalı karnıyarık** | Mevsim "İlkbahar, Yaz". Patlıcan yemeği olduğu için ilkbaharda yanlış. Aynı dosyadaki musakka "Yaz". | mevsim: `"Yaz, Sonbahar"` (ya da `Y`). |
| O20 | beslenme_kahvalti | **Haşhaşlı çörek** | Notta "Afyon usulü" yazıyor ama bölge `["İç Anadolu"]`. Afyonkarahisar Ege Bölgesi'nde. makarna_zy_ara'daki "Haşhaşlı erişte (Afyon usulü)" doğru olarak `["Ege"]`. | bölge: `["Ege", "İç Anadolu"]`. Not "Afyon ve Konya usulü haşhaş ezmesiyle" olabilir. |
| O21 | vej_ikame | **Soyalı etli ekmek usulü pide** | Vejetaryen yemeğin adında "etli" geçiyor. Vej listesinde ya da arama sonucunda yanıltıcı. | Ad: "Soyalı Konya usulü ince pide". Bölge `["İç Anadolu"]` eklenebilir. |
| O22 | vej_ev, vej_ikame, vej_ozel | **misafirana** verilmiş ama sıradan ev yemekleri: Nohutlu fırın türlüsü, Mercimekli bulgurlu biber dolması, Fırında soya köfte patates, Fırında soya döner, Soyalı etli ekmek usulü pide, Ispanaklı lorlu gül böreği | Türlü, dolma, köfte-patates ve pide gündelik yemekler. Gül böreği zaten otomatik `arasicak` alıyor. | Bu altısından "misafirana" çıkarılsın. Misafir için yeterince gösterişli vejetaryen seçenek zaten çok: Wellington, bütün karnabahar, iç pilavlı balkabağı, hellimli beğendi, stroganof, imam bayıldı, hellimli şiş. |

---

## KÜÇÜK (30)

### Malzeme listesinde eksik ya da adımla uyumsuz

| # | Dosya | Yemek | Sorun | Düzeltme |
|---|---|---|---|---|
| S1 | vej_ev | Nohutlu bamya | Adımda "2 yemek kaşığı sirkeli su" var, listede sirke yok. | Listeye "2 yemek kaşığı sirke" eklensin (tuzdan önce). |
| S2 | vej_ev | Kuru börülce çorbası | Son adım "limonla servis edin" diyor, listede limon yok. | "1 adet limon" eklensin. |
| S3 | vej_ozel | Hellimli beğendi | Patlıcan "limonlu suda" bekletiliyor, listede limon yok. | Beğendi bölümüne "yarım limonun suyu" eklensin. |
| S4 | vej_ev | Terbiyeli nohutlu kereviz | Kereviz "limonlu suya" atılıyor, tek limon terbiyede kullanılıyor. | "2 limonun suyu (biri kereviz suyu için)" ya da ayrı "1 adet limon" eklensin. |
| S5 | vej_ozel | Bulgurlu hellimli kabak kayıkları | Listede 1,5 su bardağı sıcak su var. Adımlarda 1,5 (bulgur) ve 1 (tepsi) olmak üzere toplam 2,5 kullanılıyor. | "2,5 su bardağı sıcak su". |
| S6 | vej_ev | Mantarlı patates musakka | 6. adım "salçalı sıcak suyu" diyor ama salçanın tamamı harca gitti. | Adım: "Sıcak suyu kenarlardan gezdirin" (ya da listeye "1 tatlı kaşığı salça (su için)" eklensin). |
| S7 | vej_ozel | Mantarlı pırasalı tart | Kör pişirmede "kuru nohut" kullanılıyor, listede yok. | "Kuru nohut ya da fasulye (ağırlık için)" listeye eklensin ya da adım "yağlı kağıt ve ağırlık (kuru nohut)" diye açıklansın. |
| S8 | beslenme_kahvalti | Kaşarlı sebzeli quesadilla, Pırasalı lorlu tepsi böreği, Tavuklu mantarlı mini börek, Tavuklu fırın pirinç topları | Adımlarda sotelik ya da sürmelik yağ geçiyor (1 tatlı kaşığı / 2 yemek kaşığı / "az yağ"), listede yok. | Sırasıyla "1 tatlı kaşığı sıvı yağ", "2 yemek kaşığı sıvı yağ (sote için)", "2 yemek kaşığı sıvı yağ (sote için)", "1 yemek kaşığı sıvı yağ" eklensin. |
| S9 | beslenme_kahvalti | Otlu çökelek ezmesi | "Kuruysa 2 yemek kaşığı yoğurt" diyor, listede yoğurt yok. | "2 yemek kaşığı yoğurt (isteğe bağlı)" eklensin. |
| S10 | makarna_zy_ara | Zeytinyağlı nohut pilakisi | "Üzerini geçecek kadar sıcak su" diyor, listede su yok. | "2 su bardağı sıcak su" eklensin. |
| S11 | makarna_zy_ara | Zeytinyağlı ebegümeci, Zeytinyağlı ısırgan otu | Servis "sarımsaklı yoğurtla" yapılıyor, yoğurt ve sarımsak listede yok (ısırgan servisi zorunlu gibi yazılmış). | Isırgan: "sarımsaklı yoğurtla" → "isterseniz sarımsaklı yoğurtla". Ya da iki tarifte de "Yanı için: 1 su bardağı yoğurt, 1 diş sarımsak" eklensin. |
| S12 | beslenme_kahvalti | Ayva reçeli | Rendelenen ayva "limonlu suya" alınıyor, limon miktarı yalnızca 1 yemek kaşığı. | "1 limonun suyu (yarısı ayva suyu için)" olsun. |

### Tarif içi çelişkiler

| # | Dosya | Yemek | Sorun | Düzeltme |
|---|---|---|---|---|
| S13 | beslenme_kahvalti | Mantarlı kaşarlı mini kiş | Not "Hazır milföy yerine ev hamuru da olur" diyor, tarif ise zaten ev hamuru. | Not: "Ev hamuru yerine hazır milföy de olur; akşamdan pişirip buzdolabında saklayın". |
| S14 | vej_ikame | Fırında soya döner | Püf "ruloyu iyice soğutmadan keserseniz dağılır" diyor, adım "10 dakika ılıtıp" diyor. | Adım: "30 dakika ılıtıp kağıdı açın". |
| S15 | vej_ozel | Mercimekli mantı | "Kulak memesi kıvamında sert bir hamur" ifadesi çelişkili (kulak memesi yumuşak demektir). | "Orta sertlikte, pürüzsüz bir hamur". |
| S16 | vej_ev | Nohutlu fırın türlüsü | Islatılmış nohut normal tencerede 40-45 dakikada genelde pişmez. Süre 90 dk yazılmış, gerçekte ≈130 dk (haşlama ve 75 dk fırın). | "60-70 dakika (düdüklüde 15)". Süre: 130. |
| S17 | vej_ozel | Firik bulgurlu nar ekşili salata | 1,5 su bardağı firik için 2 su bardağı su az, firik diri kalır. | "3 su bardağı sıcak su". |
| S18 | vej_ozel | Buğday salatası (nohutlu, Ege usulü); Cevizli barbunya salatası; Beyaz peynirli kuru börülce salatası; Beyaz fasulyeli közlenmiş biber salatası | Süreler 20-30 dk ama tariflerdeki haşlama süreleri 30-60 dk. Uygulamadaki süre yanıltıcı. | Süreler sırasıyla 70 / 60 / 50 / 75 olsun ya da not başında "Haşlanmış (konserve) bakliyatla 20 dakika" yazsın. |

### Ad ve kategori

| # | Dosya | Yemek | Sorun | Düzeltme |
|---|---|---|---|---|
| S19 | vej_ozel | Lorlu cevizli patlıcan kapama | Yemek sarma veya rulo, "kapama" değil. | Ad: "Lorlu cevizli patlıcan sarması". |
| S20 | beslenme_kahvalti | Kahvaltılık yumurtalı lavaş dürüm | Kat "Kahvaltı" ama adında "Kahvaltılık" geçiyor, kategoriyle karışıyor. | Ad: "Yumurtalı kahvaltı dürümü". |
| S21 | vej_ikame | Soyalı bolonez makarna | Tür "Hamur", diğer makarnalar "Makarna". | tür: "Makarna" (pilavyok notla zaten geliyor). |
| S22 | makarna_zy_ara | Zeytinyağlı karnabahar | Bölge `["Marmara"]` için dayanak yok (yöresel bir yemek değil). | bölge: `[]`. |
| S23 | beslenme_kahvalti | Kahvaltılık kırmızı biber kavurması | Not "Yaz sonu bol biberle" diyor, mevsim "İlkbahar, Yaz". Kapya biberin mevsimi yaz ve sonbahar. | mevsim: `"Yaz, Sonbahar"`. (Közlenmiş biberli lor ezmesi için de aynı öneri geçerli, ama orada kavanoz biber seçeneği verildiği için zorunlu değil.) |
| S24 | vej_ev | Nohutlu fette (Hatay usulü) | Fette Hatay'da kahvaltı ya da meze olarak bilinir. Misafir ana yemeği olarak zayıf. | "misafirana" çıkarılsın. |

### Türkçe yazım

| # | Dosya | Yemek | Sorun | Düzeltme |
|---|---|---|---|---|
| S25 | vej_ozel | Hellimli beğendi | 7. adımda "Helliminin yarısını". | "Hellimin yarısını". |
| S26 | makarna_zy_ara | Nohutlu domatesli makarna (5. adım), Zeytinyağlı nohut pilakisi (5. adım) | "Nohutu" yazılmış (ünsüz yumuşaması eksik). | "Nohudu". |
| S27 | beslenme_kahvalti | Cevizli incir ezmesi | 3. adımda "Ilıyınca". | "Ilınınca". |
| S28 | vej_ikame | Soyalı ekşili köfte, Nohutlu karnabahar döner | Listede "1 adet limon suyu". | "1 limonun suyu". |
| S29 | makarna_zy_ara | Zeytinyağlı brüksel lahanası | Yer adından gelen sözcük küçük harfle yazılmış. | "Zeytinyağlı Brüksel lahanası" (adda ve 1. adımda). |
| S30 | genel | Birden çok dosya | Tutarsız yazımlar: "balkabağı" / "bal kabağı" (vej_ozel'de aynı satırda ikisi birden); "blenderıyla" / "blenderiyle"; makarna_zy_ara'da "0,5 demet", "0,5 adet limonun suyu", diğer dosyalarda "yarım demet", "yarım limonun suyu". Dereotlu tereyağı ezmesinde "buzdolabında 1 saat dondurun" ifadesi yanlış. Otlu gözlemede malzeme "(ısırgan ya da ıspanak ve pazı ve semizotu ve dereotu)" diye okunması zor yazılmış. | TDK'ye uygun "bal kabağı" yazılsın. Tek biçim "blenderla" ya da "el blenderıyla" olsun. "0,5 demet" → "yarım demet", "0,5 adet limonun suyu" → "yarım limonun suyu". "1 saat dondurun" → "1 saat sertleştirin". Otlu gözleme: "4 su bardağı ince kıyılmış karışık ot (ıspanak pazı semizotu dereotu ya da ısırgan)". |

---

## Bilgi notu (hata değil)
- Mevsimler genel olarak doğru: taze bakla, enginar, kuşkonmaz, ebegümeci ve ısırgan İlkbahar'da; kayısı marmelatı Haziran-Temmuz'da; ayva reçeli Ekim-Aralık'ta; ıspanak kökü Kış'ta.
- Kahvaltı ve Kahvaltılık satırlarında yalnızca `ozelmenu` var (ve uygun olanlarda `vej`). Beslenme satırlarında `cocuk` + `ozelmenu` var. Brife uygun.
- Kuru bakliyat haşlama süreleri (barbunya 35-50 dk ve sonrasında yemekte pişme, fasulye 35-60 dk) toplamda yeterli. Çiğ kalma riski yok. Tek istisna S16.
- Beslenmede çocuk için acı kullanılmamış. Kıymalı mini pidede "pul biber koymayın" uyarısı doğru. Ceviz kullanılan yerlerde "okulda yasaksa çıkarın" notu var.
