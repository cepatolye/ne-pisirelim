# Ne Pişirelim? — Ürün fikirleri (30 Kasım 2026)

Sınırlar: tamamen ücretsiz, sunucu yok (GitHub Pages + tek `index.html` + `localStorage`), üyelik yok, ücretli servis yok.
Hedef kitle: anneler, ev hanımları, çalışan kadınlar. Uygulama WhatsApp'ta elden ele yayılıyor.
Bu listede olmayanlar (zaten planlandı): sporcu, çocuk, diyet ve şef menüleri, dünya ve Türk mutfağının genişletilmesi, daha detaylı tarifler.

---

## 0. Uygulamada şu an olanlar (fikirleri bunlarla çakıştırmamak için grep'le baktım)

- Bugün / Yarın menüsü, misafir modu, kişi sayısına göre ölçekleme (tarifler 5 kişilik, `TEMEL_KISI = 5`)
- Bu Hafta: 7 günlük menü, alışveriş listesi, listeyi WhatsApp'a gönderme
- Dolapta Ne Var (soğan, salça, yağ, un, baharat evde var sayılıyor)
- "Bunu pişirdim ✓" + 👍/👎 oyu, "Bunu bir daha önerme" / "Arada bir öner"
- Paylaşım: WhatsApp'a gönder, menüyü resim olarak paylaş, öneri kartı (durum/Instagram), "Arkadaşına öner", Gün daveti hazırla
- Saat 16:00'da takvime "Akşama ne pişiriyorsun?" hatırlatması (sunucusuz, .ics)
- Yedek al / geri yükle, aile için `?ev=bizim` linki (sadece yasaklı listesini taşıyor)
- GoatCounter sayacı (çerezsiz)
- **Olmayanlar:** menüyü link olarak paylaşma, aileye oylatma, özel gün takvimi (kandil, bayram, aşure, okul), bütçe/fiyat, artan yemek, favoriler, mutfakta adım adım mod, zamanlayıcı.

---

## 1. Araştırmadan çıkanlar (kısa)

**Türk kullanıcıların en büyük derdi yemeği yapmak değil, karar vermek.** Kadınlar Kulübü'nün "Yemek derdi" başlığında: "yemek yapmak değil de ne yapıcam derdi geriyor beni de!", "oturup hindi gibi düşünüyorum ne pişirsem diye", "işten gelip her akşam yemek hazırlamak bir tek bana mı zahmetli geliyor". Ev halkı da etkili: "Eşim sebze sevmiyor, çocuklar için ayrı yemek yapmak gerekiyor", "3 çeşitten azını kabul etmeyen bir eşim", "İki gün üst üste ev halkı aynı yemeği yemek istemiyor". [kadinlarkulubu.com/konu/yemek-derdi.1143471]
Elma Kedi Substack yazısı da aynı şeyi anlatıyor: "Sanki dünyada çözülemeyen tek soru da buydu." Sonunda çözüm çoğu zaman en kolayı oluyor, patatesli yumurta. [elmalikedi.substack.com/p/ksrdongu]

**Bütçe gerçek bir dert.** Aynı forumda fiyatlar tartışılıyor ("Kıymanın kilosu 400-550 lira", "Tavuk göğsü 180-190", "Bulgurun kilosu 25 liradan başlıyor"). Kadınlar Kulübü'nde "tasarruf", "ev ekonomisi", "ev geçindirmek zor", "israf", "stokçuluk" başlıkları ayrı ayrı açılmış. [kadinlarkulubu.com/konu/guncel-aylik-mutfak-masrafi.1481883]

**Hazır içerik kalıbı: "Bugün ne pişirsem diyenlere günün menüsü".** Hürriyet Lezizz ve Posta bunu her gün yayınlıyor. Talep belli; insanlar hazır menü istiyor. [hurriyet.com.tr/lezizz, posta.com.tr]

**Türk tarif uygulamalarının şikâyetleri (Kimola özetleri, App Store TR):**
- Nefis Yemek Tarifleri: reklam fazlası en sık şikâyet; tarife tıklayınca ana sayfaya atma hatası. Ayrıca boykot hassasiyeti var: bir reklam yüzünden tepki gelmiş. Bu, reklamsız olmamızın güçlü bir koz olduğunu gösteriyor.
- Yemek.com: donma, güncellemeden sonra kaybolan tarifler, tarif kaydedememe, giriş sorunları. → Üyeliksiz ve localStorage'lı olmamız avantaj; ama **veri kaybı korkusu** gerçek, yedekleme görünür olmalı.

**Yabancı uygulamalar:**
- Mealime: en çok sevilenler kolay kurulum (diyet, alerji, sevmediklerin), dokunmadan pişirme modu, otomatik alışveriş listesi ve "pişirildi" işareti. Şikâyetler: porsiyon sadece 2/4/6, menü değişince alışveriş listesindeki işaretlerin sıfırlanması, kahvaltının ve geçmiş menülerin ücretli olması, dolap ve dondurucu takibi olmaması. [plantoeat.com Mealime incelemesi]
- Paprika: menüyü kaydedip tekrar kullanma, son kullanma tarihli dolap, birden fazla zamanlayıcı, pişirirken malzemenin üstünü çizme. Şikâyetler: her işin çok adımda yapılması, pişirme sırasında ilerlemenin sıfırlanması, takvimle alışveriş listesinin bağlı olmaması. [plantoeat.com Paprika incelemesi]
- Samsung Food (Whisk): en çok aile/ev ile **paylaşılan alışveriş listesi** seviliyor. İstekler: **artan yemek (leftover) seçeneği**, menüyü paylaşabilmek, mağaza düzenine göre sıralama. Ayrıca sağlığa "iyi/kötü" puanı verilmesine itiraz var. [justuseapp Samsung Food yorumları]
- Supercook: "eldekiyle ne yaparım" seviliyor; israfı azaltıyor ve "ne yapsam" kararını bitiriyor. Şikâyetler: hep aynı tarifler, olmayan aletleri isteyen tarifler, oturum düşüp verinin kaybolması, reklamlı dış sitelere yönlendirme. [justuseapp Supercook yorumları]

**Bizim için dersler:**
1. Asıl ürün karar yükünü almak; tarif zaten her yerde var.
2. Reklamsız, üyeliksiz ve hızlı olmak başlı başına pazarlama cümlesi.
3. Aile paylaşımı (liste, oy) en çok sevilen paylaşım biçimi.
4. "Artan yemek" ve "eldekiyle" çözümleri israf ve bütçe derdine birlikte cevap veriyor.
5. Aynı yemeklerin tekrar etmesi her uygulamada şikâyet konusu; çeşitlilik görünür olmalı.

---

## 2. Fikirler (30 adet)

Zorluk: **Kolay** = birkaç saatlik iş, mevcut yapıya ekleme · **Orta** = yeni ekran veya veri · **Zor** = çok veri girişi veya kırılgan teknik.
Hepsi tek HTML + localStorage ile yapılabilir. Yapılamayan ya da sınırlı olanlar ayrıca belirtildi.

### A. Viral / paylaşım mekanikleri

**1. "Akşama hangisi?" aile oylaması (WhatsApp'tan)**
- Ne işe yarar: Anne 2-3 menü seçer, WhatsApp grubuna link atar; linki açan eş veya çocuk birine dokunur ve uygulama "Ben 2'yi istiyorum 🍲" cevabını WhatsApp'ta hazırlar.
- Yayılma: Her oylama evdeki 2-4 kişiye daha uygulamayı açtırır. "Ne pişirsem" sorusunun sorumluluğunu aileye paylaştırır; forumdaki "eşim beğenmiyor" derdine doğrudan cevap verir.
- Zorluk: **Orta.** Menü kimlikleri URL'de taşınır (`?oy=12-45-7`). Oylar sunucuya gitmez, cevaplar WhatsApp'ta toplanır; sayım otomatik değildir.
- Öncelik: **9**

**2. Menüyü link olarak paylaşma ("Bu haftanın menüsü bende")**
- Ne işe yarar: Haftalık menü ve alışveriş listesi tek linke sıkıştırılır (`?h=...`). Linki açan kişi aynı menüyü kendi telefonuna "Benim haftama al" ile yükler.
- Yayılma: Resim paylaşılır ama işe yaramaz; link ise kullanılabilir. Komşu ve kardeş "senin menünü aldım" der ve uygulamaya kurulmuş olarak gelir.
- Zorluk: **Kolay-Orta.** Yemek kimlikleri kısa olduğu için 7 gün × 5 kat ≈ 35 sayı; base36 ile URL'ye rahat sığar.
- Öncelik: **9**

**3. Eş/çocuk için ortak alışveriş listesi (link ile)**
- Ne işe yarar: "Markete gidiyorum" diyen eşe tek link gider; açınca işaretlenebilir liste çıkar ve alınanlar telefonunda tutulur. Geri dönüş "Aldım ✓ (12/15), domates yoktu" diye WhatsApp'tan yollanır.
- Yayılma: Samsung Food'da en sevilen özellik bu. Erkekleri ve gençleri de uygulamaya sokar.
- Zorluk: **Orta.** Gerçek zamanlı eşitleme yok (sunucu yok); tek yönlü link ve WhatsApp cevabı ile çalışır.
- Öncelik: **8**

**4. "Bugünün menüsü" WhatsApp durumu kartı (tek dokunuş, her akşam)**
- Ne işe yarar: Var olan resim paylaşımı, durum (status) için dikey 9:16 formatta, tarihli ve şık bir "Bu akşam bizde: …" kartına dönüşür; altında küçük bir uygulama adresi olur.
- Yayılma: Durumlar her gün onlarca kişiye görünür. Hürriyet/Posta'nın "günün menüsü" kalıbının kişisel hali. Her paylaşım ücretsiz reklam.
- Zorluk: **Kolay.** Mevcut canvas kartının ikinci şablonu.
- Öncelik: **8**

**5. Tarif kartı paylaşma ("Kızım bunu nasıl yapıyordun?")**
- Ne işe yarar: Tek bir yemeğin tarifi, malzeme ve adımlarıyla birlikte düz metin olarak WhatsApp'a gider. Sonunda "Daha fazlası: …" linki olur ve link açılınca o tarif doğrudan açılır (`?t=123`).
- Yayılma: Türkiye'de tarif en çok anne-kız ve kardeşler arasında WhatsApp'la dolaşıyor. Her tarif paylaşımı uygulamaya bir giriş kapısı.
- Zorluk: **Kolay.**
- Öncelik: **8**

**6. Gün / misafir davetinde "kim ne getiriyor" listesi**
- Ne işe yarar: Mevcut "Gün daveti"ne, getirilecekler listesi eklenir (börek, kek, salata). Davet linkini açan kişi bir kalemi seçip "Ben poğaçayı getiriyorum" diye WhatsApp'tan bildirir.
- Yayılma: Gün grubundaki 8-15 kadının hepsi linki açar. Gün kültürünün en büyük derdi de çakışan ikramlar ("üç kişi kek getirdi").
- Zorluk: **Orta.** Oylamayla (1. fikir) aynı mekanizma.
- Öncelik: **8**

**7. "Bu ay kaç akşam kurtardım" karnesi (paylaşılabilir)**
- Ne işe yarar: "Pişirdim" işaretlerinden ay sonu özeti çıkar: "Kasım'da 22 akşam yemek yaptın, 31 farklı yemek, en sevilen: Fırında Köfte 👍". Özet kart olarak paylaşılabilir.
- Yayılma: Emeği görünür kılıyor ("bir tek bana mı zahmetli" duygusuna karşılık). Ay sonu hatırlatması ile geri gelmeyi artırır. Spotify Wrapped etkisi.
- Zorluk: **Kolay.** Veri zaten `pisti` alanında duruyor.
- Öncelik: **7**

**8. Yöresel "bizim memlekette böyle yapılır" kartı**
- Ne işe yarar: Bölgesel sekmesindeki yemeklerde "Bu yemek {il} usulü" kartı olur. Kullanıcı "Biz böyle yapmayız" diyerek kendi notunu yazar; not telefonunda saklanır ve paylaşılabilir.
- Yayılma: Memleket gururu, il grupları ve hemşehri WhatsApp gruplarında çok paylaşılır.
- Zorluk: **Kolay** (not alanı + paylaşım metni).
- Öncelik: **5**

### B. Mevsim ve özel gün içerikleri

**9. Özel gün takvimi ve otomatik vitrin**
- Ne işe yarar: Uygulama yaklaşan günü kendisi bilir ve 3 gün öncesinden ana sayfada şerit gösterir: "Perşembe Mevlid Kandili — kandil simidi, lokma, irmik helvası", "Aşure günü yaklaşıyor — komşulara kaç kâse?".
- Kapsam: Kandiller (Regaip, Miraç, Berat, Kadir, Mevlid), Ramazan ve Kurban Bayramı, Aşure günü, arefe, yılbaşı, Anneler Günü, okul açılışı, karne günü, Hıdırellez, 23 Nisan.
- Yayılma: Her özel gün uygulamayı yeniden açmak için bir sebep. Kandil ve bayram mesajları WhatsApp'ta zaten en çok dolaşan içerik.
- Zorluk: **Kolay-Orta.** Hicri günler tarayıcıdaki `Intl.DateTimeFormat('tr-TR-u-ca-islamic-umalqura')` ile hesaplanabilir. Ancak Diyanet takvimi bir gün farklı olabilir; o yüzden 2026-2030 için Diyanet tarihlerini elle yazılmış küçük bir tablo daha güvenli. Sunucu gerekmez.
- Öncelik: **9**

**10. Kurban Bayramı et rehberi**
- Ne işe yarar: "Elimde 8 kg kurban eti var" → bayramın ilk 4 günü için menü (kavurma, haşlama, tandır, kemikli çorba), parçasına göre ne yapılacağı (but, kol, kaburga, kıyma), dondurucuya porsiyonlama ve "kavurma bir kış nasıl saklanır".
- Yayılma: Yılda bir kez ama tüm ülke aynı hafta aynı soruyu soruyor. O hafta paylaşım patlar.
- Zorluk: **Orta** (içerik yazımı; teknik kısım basit).
- Öncelik: **7**

**11. Aşure / lokma / helva "dağıtım hesabı"**
- Ne işe yarar: "Kaç kâse dağıtacaksın?" sorusuna göre aşure, lokma veya irmik helvasının malzemesi ölçeklenir ("30 kâse için 1 kg buğday …"). Yanında komşuya gidecek kâse için dua/kart metni olur.
- Yayılma: Dağıtım kültürü (aşure, kandil helvası, mevlit) kalabalık ölçek ister ve kimse bunu kafadan hesaplayamıyor. Komşular "tarifini at" der.
- Zorluk: **Kolay.** Mevcut ölçekleme kodu kişi yerine kâse ile çalışır.
- Öncelik: **7**

**12. Okul dönemi: beslenme çantası haftası**
- Ne işe yarar: Eylül ve okul açılışında, ertesi günün beslenmesi akşam menüsünden türetilir ("akşamki köfteden yarın beslenmeye köfte-ekmek"). Beslenme listesi 5 günlük olur ve okul gününe özeldir.
- Yayılma: Anne WhatsApp grupları (sınıf grupları) çok güçlü bir yayılma kanalı. "Bu hafta beslenmeye ne koydunuz?" sorusu her gün soruluyor.
- Zorluk: **Orta** (beslenmeye uygun etiketleme). Çocuk menüsünden ayrı bir şey: okul günü lojistiği.
- Öncelik: **7**

**13. Yılbaşı / Anneler Günü / doğum günü sofrası**
- Ne işe yarar: Yılbaşında hindi yerine "fırın tavuk + iç pilav" gibi Türk evine uyan sofralar. Doğum günü ve Anneler Günü için "kızın annesine sürpriz sofrası".
- Yayılma: Özel gün sofraları Instagram ve durumda en çok paylaşılan fotoğraflar.
- Zorluk: **Kolay** (mevcut menü motoruna yeni MODLAR).
- Öncelik: **5**

**14. Mevsim sebzesi şeridi ("Pazarda bu hafta")**
- Ne işe yarar: Ayın ucuz ve taze sebze/meyveleri ana sayfada çıkar (Kasım: pırasa, ıspanak, kereviz, ayva…). Dokununca o malzemeyle yapılan yemekler listelenir.
- Yayılma: Mevsimindeki sebze ucuz olduğu için bütçe derdiyle doğrudan bağlantılı. Pazar günü "bugün pazardan ne alayım" sorusuna cevap.
- Zorluk: **Kolay.** Veride zaten `ay` alanı var; 12 aylık statik liste yeterli.
- Öncelik: **7**

**15. Turşu / salça / kışlık hazırlık takvimi**
- Ne işe yarar: Ağustos-Ekim arası "kışlık" görevleri: salça, turşu, közlenmiş biber, kurutma, reçel. Kilo başına hesap ve kavanoz sayısı ile.
- Yayılma: Anadolu'da kışlık hazırlık hâlâ çok yaygın. Mevsimsel geri dönüş sebebi.
- Zorluk: **Orta** (içerik).
- Öncelik: **4**

### C. Bütçe / ekonomik menüler

**16. "Ay sonu menüsü" / Ekonomik hafta modu**
- Ne işe yarar: Tek dokunuşla haftalık menü etsiz veya az etli, bakliyat, bulgur, yumurta ve mevsim sebzesi ağırlıklı kurulur. Lezzetten ödün vermeyen, "aile fark etmez" yemekler seçilir.
- Yayılma: Pahalılık döneminde en çok konuşulan konu. "Ay sonu" kelimesi kendi başına paylaşılabilir bir kanca.
- Zorluk: **Kolay.** Mevcut `tur` ve `not` alanlarından ("Etsiz, ekonomik gün") bir filtre ve ağırlık kuralı yeter; bazı yemeklere `ucuz` bayrağı eklenir.
- Öncelik: **9**

**17. Tahmini maliyet (kullanıcının kendi fiyatıyla)**
- Ne işe yarar: Her yemeğin yanında "≈ 180 ₺ (5 kişi)" yazar. Fiyat tablosu temel malzemeler için (kıyma, tavuk, pirinç, bulgur, yağ, …) varsayılanla gelir ve kullanıcı kendi marketinin fiyatını girebilir. Haftalık listenin toplamı da görünür.
- Yayılma: "Bu hafta 5 kişilik evi 1.400 ₺'ye doyurdum" paylaşımı. Bütçe derdine somut sayı.
- Zorluk: **Zor.** Her tarifin malzemesini ayrıştırmak ve fiyatlandırmak gerekiyor. Tarifler ev ölçüsüyle yazıldığı için "1 su bardağı pirinç = 180 gr" gibi bir çevirim tablosu şart. Fiyatlar enflasyonla eskiyeceği için kullanıcının girdiği fiyat esas olmalı, varsayılanlar da ayda bir repo'dan güncellenmeli. Yaklaşık değer yeterli; virgülüne kadar doğru olması gerekmiyor.
- Öncelik: **6**

**18. Haftalık bütçe hedefi**
- Ne işe yarar: "Bu hafta mutfağa 1.500 ₺" yazılır; menü kurucu buna göre pahalı yemekleri seyrekleştirir. 17. fikir yapılmadan kaba bir yöntemle (yemeklere ucuz/orta/pahalı etiketi) de olur.
- Yayılma: Ev ekonomisi başlıklarındaki kitlenin doğrudan derdi.
- Zorluk: **Orta** (etiket yöntemiyle). Gerçek tutar istenirse 17. fikre bağlı.
- Öncelik: **6**

**19. Bir alışverişle üç yemek ("tek tavuk, üç akşam")**
- Ne işe yarar: Bir bütün tavuk veya 1 kg kıyma alındığında 3 akşama nasıl bölüneceğini gösteren hazır planlar: haşlanıp suyu çorbaya, eti pilavın üstüne, kalanı tavuklu börek…
- Yayılma: Çok paylaşılabilir "püf" içeriği; ekonomi ve israf derdine birlikte cevap.
- Zorluk: **Orta** (10-15 hazır plan yazılır).
- Öncelik: **7**

### D. Artanları değerlendirme

**20. "Dünden kalan" (artan yemek) düğmesi**
- Ne işe yarar: Dünkü menüde "yarısı kaldı" diye işaretlenen yemek, ertesi günün menüsünde "dünden kalan pilav" olarak yer alır ve diğer katlar ona göre hafifletilir. Ya da artan yemeğin dönüşümü önerilir: bayat ekmek → ekmek tatlısı veya tirit, artan pilav → pilav köftesi veya dolma içi.
- Yayılma: Samsung Food kullanıcılarının açık isteği; Kadınlar Kulübü'nde "israf" başlığı var. Türk evinde artan pilav ve bayat ekmek her gün yaşanıyor.
- Zorluk: **Kolay-Orta.** İşaret kısmı kolay; dönüşüm tarifleri için 20-30 tariflik bir "artandan" listesi gerekiyor.
- Öncelik: **8**

**21. Bayat ekmek / kalan yoğurt / yumuşamış meyve köşesi**
- Ne işe yarar: Dolapta Ne Var'a "bitmek üzere olanlar" bölümü eklenir (bayat ekmek, ekşimiş yoğurt, olgun muz, yarım kalmış salça, kalan peynir). Bunlar menüde öncelik alır.
- Yayılma: Supercook'un en sevilen özelliği "eldekiyle yemek" ve israfı azaltmak.
- Zorluk: **Kolay** (mevcut dolap altyapısına öncelik ağırlığı).
- Öncelik: **6**

**22. Dondurucu defteri**
- Ne işe yarar: "Dondurucuda: 2 paket köfte (12 Kasım), 1 kap mantı, yarım kg kıyma" diye kayıt tutulur. 1 aydan eski olanlar menüde öne alınır; ayrıca "akşamdan çıkar" hatırlatması yapılır.
- Yayılma: Mealime ve Paprika şikâyetlerinde dondurucu takibinin eksikliği geçiyor. Toplu hazırlık yapan çalışan kadınlar için gerekli.
- Zorluk: **Orta.**
- Öncelik: **5**

### E. Misafir / gün kültürü

**23. Misafir sofrası planlayıcı (kişi sayısı + saat çizelgesi)**
- Ne işe yarar: "Cumartesi 12 kişi akşam yemeği" girilir; çıktı olarak menü, ölçeklenmiş alışveriş listesi ve geri sayım planı gelir: "Cuma akşamı: nohut ıslat, dolmayı sar · Cumartesi 14:00: tatlıyı yap · 18:30: pilavı demle".
- Yayılma: Misafir ağırlamak Türk kadınının en stresli ve en çok övüldüğü iş. Plan, kayınvalide/görümce davetinde hayat kurtarır.
- Zorluk: **Orta.** Misafir modu zaten var; zaman çizelgesi `sure` ve `not` (ıslatma, marine) alanlarından türetilebilir.
- Öncelik: **8**

**24. "Bu misafire ne yapmıştım?" defteri**
- Ne işe yarar: Misafir sofrası kişiye veya aileye bağlanarak kaydedilir ("Kayınvalidem — Mart: içli köfte, Haziran: kuzu tandır"). Böylece aynı kişiye aynı yemeği tekrar yapmazsın; o kişinin sevmediklerini de not alırsın.
- Yayılma: "Geçen sefer de dolma yapmıştın" lafından kaçmak. Uzun vadeli geri dönüş sebebi, çünkü veri biriktikçe uygulamadan vazgeçmek zorlaşır.
- Zorluk: **Kolay.**
- Öncelik: **6**

**25. Gün sırası ve altın günü takibi**
- Ne işe yarar: Gün grubunun sırası (kimde, hangi ay) ve kimin ne ikram ettiği kaydedilir. Sıra sana geldiğinde "geçen ay ne ikram edildi, sen farklı ne yapabilirsin" diye öneri gelir. Altın/para hesabı da tutulur.
- Yayılma: Gün grubu kapalı ve sürekli bir WhatsApp grubu; tüm grup uygulamayı kullanırsa sürekli dönüş olur.
- Zorluk: **Orta.**
- Öncelik: **6**

### F. Geri dönüş ve kullanım kolaylığı

**26. Mutfak modu (ekran açık, büyük yazı, adım adım)**
- Ne işe yarar: Tarifte "Pişirmeye başla" → ekran kararmaz (Screen Wake Lock API), büyük yazı olur, tek dokunuşla sonraki adıma geçilir, malzemeler tek tek işaretlenir. Adımdaki "15 dakika" yazısına dokununca zamanlayıcı kurulur.
- Yayılma: Mealime'nin en çok övülen özelliği. Paprika'da da çoklu zamanlayıcı ve işaretleme seviliyor; ama ilerlemenin sıfırlanması şikâyet konusu, o yüzden ilerleme localStorage'da tutulmalı.
- Zorluk: **Orta.** Wake Lock, Android Chrome'da çalışıyor; iOS Safari'de 16.4 ve sonrasında var. Zamanlayıcı sesi için sayfanın açık olması gerekiyor.
- Öncelik: **8**

**27. "Bunu da sevenler" ve favoriler / "Bizim evin klasikleri"**
- Ne işe yarar: 👍 alan yemekler "Bizim evin klasikleri" listesine girer ve menü kurucu bunları ayda bir-iki kez otomatik getirir. Kullanıcı tek tıkla favorilerinden menü kurabilir.
- Yayılma: Supercook'taki "hep aynı tarifler" şikâyetinin tersi de var: ev halkı sevdiğini ister. Kişiselleştikçe uygulama yeri doldurulamaz hale gelir.
- Zorluk: **Kolay.** `D.oy` zaten tutuluyor.
- Öncelik: **7**

**28. Yedek hatırlatması + "Telefonumu değiştirdim" linki**
- Ne işe yarar: 30 günde bir "Ayarlarını yedekle" uyarısı çıkar. Yedek WhatsApp'a kendine mesaj veya dosya olarak gönderilir; tek link (`?yedek=...`, sıkıştırılmış) yeni telefonda tüm ayarları yükler. Mevcut `?ev=bizim` bunun genelleştirilmesi olur.
- Yayılma: Doğrudan yayılmaz; ama Yemek.com'un 1 numaralı güvenilirlik şikâyeti "kaybolan tarifler". Verisini kaybeden kullanıcı bir daha dönmez.
- Zorluk: **Kolay** (LZ-string benzeri sıkıştırma yaklaşık 1,5 KB kod).
- Öncelik: **7**

**29. "Reklamsız, üyeliksiz, bedava" vitrini ve 10 saniyede kurulum**
- Ne işe yarar: İlk açılışta tek ekranda üç soru sorulur (kaç kişi, sevmedikleriniz, et sıklığı) ve hemen menü gelir. Paylaşım metinlerinin hepsinde "Reklam yok, üyelik yok" cümlesi geçer.
- Yayılma: Nefis Yemek Tarifleri'nin bir numaralı şikâyeti reklam; boykot hassasiyeti de ayrıca var. "Reklamsız" kendi başına bir tavsiye sebebi.
- Zorluk: **Kolay** (çoğu var, mesajı netleştirmek gerekiyor).
- Öncelik: **6**

**30. Ana ekrana ekle yönlendirmesi (PWA kurulum ipucu)**
- Ne işe yarar: 2. açılışta Android'de `beforeinstallprompt` ile "Ana ekrana ekle" düğmesi çıkar; iPhone'da resimli 2 adımlık anlatım gösterilir.
- Yayılma: WhatsApp linkinden gelen kişi uygulamayı ana ekrana eklemezse bir daha bulamaz. Geri dönüşün en ucuz kaldıracı bu.
- Zorluk: **Kolay.**
- Öncelik: **8**

---

## 3. İLK YAPILACAKLAR (en iyi 8)

Sıralama ölçütü: (yayılma + geri dönüş etkisi) ÷ emek. İlk 4'ü aynı haftada bitebilir.

| Sıra | Fikir | Neden önce | Zorluk |
|---|---|---|---|
| 1 | **#2 Menüyü link olarak paylaşma** + **#5 tarif linki** (`?h=`, `?t=`) | Bütün viral mekaniklerin altyapısı bu URL kodlaması. Bir kez yazılır; oylama, ortak liste ve gün listesi de üstüne kurulur. Resim paylaşımı insanları uygulamaya getirmiyor, link getiriyor. | Kolay-Orta |
| 2 | **#30 Ana ekrana ekle yönlendirmesi** | WhatsApp'tan gelen her yeni kullanıcı için en ucuz ve en etkili geri dönüş kaldıracı. Yarım günlük iş. | Kolay |
| 3 | **#1 "Akşama hangisi?" aile oylaması** | Asıl derde ("ne pişirsem" + "eşim beğenmiyor") birebir cevap. Her kullanım evde 2-4 yeni açılış demek. 1. maddenin altyapısını kullanır. | Orta |
| 4 | **#16 Ay sonu / ekonomik hafta modu** | Gündemdeki en büyük dert pahalılık. Mevcut veriyle bir filtre ve bayrakla yapılır. "Ay sonu menüsü" adı da tek başına paylaşılır. | Kolay |
| 5 | **#9 Özel gün takvimi ve vitrin** (kandil, bayram, aşure, okul açılışı, yılbaşı) | Yılda 15-20 kez kendiliğinden geri dönüş sebebi. Kandil ve bayram, WhatsApp'ın zaten en hareketli günleri. #11 (aşure/helva dağıtım hesabı) ve #10 (kurban rehberi) bunun içeriği olarak eklenir. | Kolay-Orta |
| 6 | **#20 Dünden kalan / artanlar** | İsraf ve bütçeye birlikte cevap; rakiplerde açık bir istek. Her gün kullanılan bir düğme. | Kolay-Orta |
| 7 | **#4 Durum kartı (9:16 "Bu akşam bizde")** | Her akşam bedava reklam. Mevcut canvas kodunun ikinci şablonu. | Kolay |
| 8 | **#23 Misafir sofrası planlayıcı (geri sayım çizelgesi)** | Misafir modu var ama asıl stres zamanlama. Gün/misafir kültürü en çok övülen ve paylaşılan sofraları üretiyor. #6 ("kim ne getiriyor") sonraki adımda bunun üstüne kurulur. | Orta |

**Hemen arkadan gelenler:** #26 mutfak modu (8), #3 ortak alışveriş listesi (8), #6 gün "kim ne getiriyor" (8), #28 yedek linki (7).

**Bilerek geride bıraktıklarım:**
- #17 gerçek maliyet hesabı: kullanıcıya değerli ama ev ölçülü malzemeyi fiyatlandırmak zor ve fiyatlar hızla eskiyor. Önce #16 ve #18'in etiket yöntemi denenmeli.
- #15 kışlık takvimi ve #25 gün sırası: kitlesi daha dar, emeği yüksek.

---

## 4. Teknik notlar (sınırlar içinde kalmak için)

- **Sunucusuz paylaşım:** Bütün "aile/grup" özellikleri tek yönlü çalışır: veri link içinde gider, cevap WhatsApp mesajı olarak döner. Gerçek zamanlı eşitleme ve otomatik oy sayımı sunucu ister; yapılmamalı.
- **Link uzunluğu:** WhatsApp ve tarayıcılar 2.000 karakterden kısa linkleri rahat taşıyor. Yemek kimliklerini base36 ile yazmak (`a3.k9.1z…`) ve ayarları sıkıştırmak yeter.
- **Hicri tarihler:** `Intl` takvimi Diyanet'ten ±1 gün sapabilir. 5 yıllık elle yazılmış bir tablo (kandil, bayram, aşure) en güvenlisi; tablonun bittiği yılda uyarı göstermek gerekir.
- **Wake Lock:** Desteklenmiyorsa sessizce atlanmalı; kullanıcıya hata göstermemeli.
- **Sayaç:** GoatCounter olayları (`sayac('oy')`, `sayac('link-acildi')`) eklenirse hangi viral mekaniğin çalıştığı ölçülebilir. Bu ücretsiz ve kişisel veri toplamıyor.
- **localStorage sınırı:** Yaklaşık 5 MB. Dondurucu defteri, misafir defteri ve karne bunun çok altında kalır; ama karne için geçmişin 1-2 yılla sınırlanması iyi olur.

---

## Kaynaklar
- Kadınlar Kulübü, "Yemek derdi": https://www.kadinlarkulubu.com/konu/yemek-derdi.1143471/
- Kadınlar Kulübü, "Güncel aylık mutfak masrafı": https://www.kadinlarkulubu.com/konu/guncel-aylik-mutfak-masrafi.1481883/
- Elma Kedi, "Akşama ne pişireceğim?": https://elmalikedi.substack.com/p/ksrdongu
- Kimola, Nefis Yemek Tarifleri yorum analizi: https://kimola.com/reports/dive-into-user-feedback-nefis-yemek-tarifleri-analysis-app-store-tr-141185
- Kimola, Yemek.com yorum analizi: https://kimola.com/reports/unlock-insights-yemek-com-app-feedback-analysis-app-store-tr-146082
- Plan to Eat, Mealime incelemesi: https://plantoeat.com/?p=37293
- Plan to Eat, Paprika incelemesi: https://plantoeat.com/?p=38013
- JustUseApp, Samsung Food yorumları: https://justuseapp.com/en/app/1133637674/samsung-food-meal-planner/reviews
- JustUseApp, Supercook yorumları: https://justuseapp.com/en/app/1477747816/supercook-recipe-by-ingredient/reviews
- Hürriyet Lezizz, "Bugün ne pişirsem diyenlere günlük ev yemeği menüsü" (günlük seri)
- Not: Ekşi Sözlük ve Kızlar Soruyor sayfaları otomatik okumaya kapalıydı; onların içeriği bu dosyaya girmedi. Tasty ile ilgili analiz sayfası da kaldırılmıştı.
