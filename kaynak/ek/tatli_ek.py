# Tatlı menüsü ek: GRUPLAR, mevcut tatlıların grup ataması (REF), yeni tatlılar (YENI) ve tarifleri (T).
# YENI satırı: (kat, ad, mevsim, tür, süre_dk, ağırlık, not) — kat her zaman "Tatlı", tür = grup adı.
# Tarifler 5 kişilik; kek/pasta/tart için not alanında "1 kalıp" ve kalıp ölçüsü yazar.
TY = "Tüm yıl"; YZ = "Yaz"; IY = "İlkbahar, Yaz"; YS = "Yaz, Sonbahar"; KS = "Kış, Sonbahar"; SK = "Sonbahar, Kış"

GRUPLAR = ["Sütlü", "Şerbetli", "Kek ve kurabiye", "Pasta", "Pratik (20 dk)", "Meyveli",
           "Soğuk / dondurmalı", "Çay saati (tuzlu-tatlı)", "Bayram ve özel gün"]
SU, SE, KK, PA, PR, ME, SO, CS, BO = GRUPLAR

# Mevcut 72 tatlının grup ataması (adlar mevcut-adlar.txt'deki gibi aynen)
REF = {
    "Mevsim meyvesi": ME,
    "Sütlaç": SU,
    "Fırın sütlaç": SU,
    "Muhallebi": SU,
    "Keşkül": SU,
    "Ev pudingi (kakaolu / vanilyalı)": SU,
    "Supangle": SU,
    "Sütlü irmik tatlısı": SU,
    "İrmik helvası": BO,
    "Un helvası": BO,
    "Revani": SE,
    "Şekerpare": SE,
    "Kalburabastı": SE,
    "Ekmek kadayıfı": SE,
    "Baklava (hazır yufkayla)": BO,
    "Güllaç": BO,
    "Aşure": BO,
    "Lokma": SE,
    "Ayva tatlısı": ME,
    "Fırında tarçınlı elma": ME,
    "Komposto / hoşaf": ME,
    "Ev keki": KK,
    "Islak kek": KK,
    "Mozaik pasta": PA,
    "Kazandibi": SU,
    "Kemalpaşa tatlısı": SE,
    "Künefe (hazır kadayıfla)": SE,
    "Lor tatlısı": SE,
    "Tavuk göğsü (tatlı)": SU,
    "Zerde": BO,
    "Höşmerim": SU,
    "Tulumba tatlısı": SE,
    "Tel kadayıf (cevizli)": SE,
    "Trileçe": PA,
    "Saray lokması": SE,
    "Paluze (pelte)": SO,
    "Sakızlı muhallebi": SU,
    "Kabak tatlısı": ME,
    "Peynir helvası": BO,
    "Laz böreği": SE,
    "Kadayıf dolması": SE,
    "Şambali": SE,
    "Haytalı": SO,
    "Bici bici": SO,
    "Kerebiç": BO,
    "Sac arası": SE,
    "Cevizli lokum tatlısı (Kayseri)": SE,
    "Pepeçura": ME,
    "Fındık helvası": BO,
    "Kayısı tatlısı (Malatya)": ME,
    "Katmer": BO,
    "Şıllık": SE,
    "Burma kadayıf": SE,
    "Tiramisu (alkolsüz)": PA,
    "Panna cotta": SO,
    "Affogato": SO,
    "Galaktoboureko": SE,
    "Loukoumades (ballı lokma)": SE,
    "Tufahije (cevizli elma tatlısı)": ME,
    "Basbousa (Mısır revanisi)": SE,
    "Muhallabia (Arap muhallebisi)": SU,
    "Maamoul (hurmalı kurabiye)": KK,
    "Kheer (Hint sütlacı)": SU,
    "Gulab jamun": SE,
    "Mango sticky rice (hindistan cevizli pirinç)": ME,
    "Matcha puding": SU,
    "Kızarmış muz (ballı susamlı)": PR,
    "Churros": KK,
    "Tres leches (üç sütlü kek)": PA,
    "Arroz con leche (tarçınlı sütlaç)": SU,
    "Sütlü Nuriye": SE,
    "Sarığı burma": SE,
}

YENI = [
# SÜTLÜ
("Tatlı", "Çilekli magnolia", IY, SU, 40, "Orta", "Buzdolabında en az 3 saat dinlenir"),
("Tatlı", "Muzlu magnolia", TY, SU, 40, "Orta", "Buzdolabında en az 3 saat dinlenir"),
("Tatlı", "Kakaolu magnolia", TY, SU, 40, "Orta", "Buzdolabında en az 3 saat dinlenir"),
("Tatlı", "Tepsi muhallebisi (bisküvili)", TY, SU, 35, "Orta", "Buzdolabında 4 saat dinlenir · 1 tepsi"),
("Tatlı", "Kup griye", TY, SU, 30, "Orta", "Soğuk servis"),
("Tatlı", "Karamelli puding", TY, SU, 30, "Orta", "Soğuk servis"),
("Tatlı", "Beyaz çikolatalı puding", TY, SU, 25, "Orta", "Soğuk servis"),
("Tatlı", "Kahveli puding", TY, SU, 25, "Orta", "Soğuk servis"),
# ŞERBETLİ
("Tatlı", "Portakallı revani", KS, SE, 60, "Orta", "Şerbet önceden soğutulur · 1 tepsi"),
("Tatlı", "Hindistan cevizli şerbetli kek", TY, SE, 60, "Orta", "1 tepsi 25x35 cm"),
("Tatlı", "Yoğurtlu şerbetli tatlı", TY, SE, 55, "Orta", "Şerbet önceden soğutulur"),
("Tatlı", "Kadayıflı muhallebi", TY, SE, 50, "Ağır", "Buzdolabında 3 saat dinlenir"),
("Tatlı", "Cevizli yufka rulosu", TY, SE, 60, "Ağır", "Şerbet önceden soğutulur"),
("Tatlı", "Fıstıklı soğuk baklava (hazır yufkayla)", TY, SE, 70, "Ağır", "Buzdolabında soğuk servis"),
("Tatlı", "Limonlu şerbetli kurabiye", TY, SE, 50, "Orta", "Şerbet önceden soğutulur"),
("Tatlı", "Tahinli şerbetli tatlı", KS, SE, 55, "Orta", "Şerbet önceden soğutulur"),
# KEK VE KURABİYE
("Tatlı", "Limonlu haşhaşlı kek", TY, KK, 55, "Orta", "1 kalıp · 24 cm baton kek kalıbı"),
("Tatlı", "Balkabaklı tarçınlı kek", SK, KK, 60, "Orta", "1 kalıp · 24 cm yuvarlak kalıp"),
("Tatlı", "Elmalı tarçınlı kek", SK, KK, 60, "Orta", "1 kalıp · 24 cm yuvarlak kalıp"),
("Tatlı", "Portakallı kek", KS, KK, 55, "Orta", "1 kalıp · 22 cm yuvarlak kalıp"),
("Tatlı", "Muzlu kek", TY, KK, 55, "Orta", "1 kalıp · 24 cm baton kek kalıbı"),
("Tatlı", "Mermer kek", TY, KK, 60, "Orta", "1 kalıp · 22 cm delikli kek kalıbı"),
("Tatlı", "Kakaolu muffin", TY, KK, 35, "Orta", "12 adet muffin kalıbı"),
("Tatlı", "Marmelatlı kurabiye", TY, KK, 50, "Orta", "Yaklaşık 30 adet"),
("Tatlı", "Fındıklı kakaolu kurabiye", TY, KK, 45, "Orta", "Yaklaşık 30 adet"),
("Tatlı", "Yulaflı kurabiye", TY, KK, 35, "Hafif", "Yaklaşık 20 adet"),
# PASTA
("Tatlı", "Çilekli yaş pasta", IY, PA, 90, "Ağır", "1 kalıp · 24 cm yuvarlak · buzdolabında 4 saat dinlenir"),
("Tatlı", "Çikolatalı yaş pasta", TY, PA, 90, "Ağır", "1 kalıp · 24 cm yuvarlak · buzdolabında 4 saat dinlenir"),
("Tatlı", "San Sebastian cheesecake", TY, PA, 60, "Ağır", "1 kalıp · 22 cm kelepçeli · bir gece dinlenir"),
("Tatlı", "Limonlu cheesecake", TY, PA, 80, "Ağır", "1 kalıp · 24 cm kelepçeli · bir gece dinlenir"),
("Tatlı", "Fırınsız bisküvili cheesecake", YZ, PA, 30, "Ağır", "1 kalıp · 24 cm kelepçeli · buzdolabında 5 saat"),
("Tatlı", "Limonlu tart", TY, PA, 70, "Orta", "1 kalıp · 24 cm tart kalıbı"),
("Tatlı", "Çikolatalı tart", TY, PA, 60, "Ağır", "1 kalıp · 24 cm tart kalıbı · buzdolabında 3 saat"),
("Tatlı", "Ekler", TY, PA, 70, "Ağır", "Yaklaşık 25 adet"),
# PRATİK (20 DK)
("Tatlı", "Bisküvili muzlu pasta", TY, PR, 20, "Orta", "Fırın yok · buzdolabında 1 saat bekletilirse daha iyi"),
("Tatlı", "Kakaolu bisküvi topu", TY, PR, 20, "Orta", "Fırın yok · yaklaşık 25 adet"),
("Tatlı", "Fincanda kek (mikrodalga)", TY, PR, 10, "Orta", "Mikrodalga gerekir · 5 fincan"),
("Tatlı", "Çikolatalı krep", TY, PR, 20, "Orta", "Tavada"),
("Tatlı", "Karamelli bisküvili kup", TY, PR, 20, "Orta", "Fırın yok"),
("Tatlı", "Çikolata soslu meyve şişi", IY, PR, 15, "Hafif", "Fırın yok"),
("Tatlı", "Tavada karamelize elma (dondurmalı)", SK, PR, 15, "Orta", "Tavada"),
("Tatlı", "Pandispanyalı meyveli kup", TY, PR, 20, "Orta", "Hazır pandispanya ile"),
# MEYVELİ
("Tatlı", "Meyveli tart", IY, ME, 75, "Orta", "1 kalıp · 24 cm tart kalıbı"),
("Tatlı", "Vişneli kek", YZ, ME, 55, "Orta", "1 kalıp · 24 cm yuvarlak kalıp"),
("Tatlı", "Çilekli kup (kremalı)", IY, ME, 25, "Orta", "Soğuk servis"),
("Tatlı", "Şeftalili crumble (kıtır kumlu hamurlu)", YZ, ME, 45, "Orta", "Fırın kabı 20x30 cm"),
("Tatlı", "Meyveli beze (pavlova)", IY, ME, 120, "Orta", "Beze fırında 1,5 saat kurur"),
("Tatlı", "Elmalı milföy tatlısı", SK, ME, 40, "Orta", "Hazır milföy ile"),
("Tatlı", "Ananaslı ters kek", TY, ME, 60, "Orta", "1 kalıp · 24 cm yuvarlak kalıp"),
("Tatlı", "Orman meyveli muffin", TY, ME, 35, "Orta", "12 adet muffin kalıbı"),
# SOĞUK / DONDURMALI
("Tatlı", "Makinesiz vanilyalı dondurma", YZ, SO, 20, "Orta", "Dondurucuda 6 saat donar"),
("Tatlı", "Dondurmalı bisküvili pasta", YZ, SO, 25, "Ağır", "1 kalıp · 24 cm baton kalıp · dondurucuda 4 saat"),
("Tatlı", "Limonlu buzluk tatlısı", YZ, SO, 25, "Orta", "Dondurucuda 4 saat"),
("Tatlı", "Çikolatalı mus", TY, SO, 25, "Ağır", "Buzdolabında 3 saat"),
("Tatlı", "Çilekli sorbe", IY, SO, 15, "Hafif", "Dondurucuda 4 saat"),
("Tatlı", "Meyveli buz çubuğu (ev yapımı)", YZ, SO, 10, "Hafif", "Dondurucuda 6 saat · 10 adet"),
("Tatlı", "Fındıklı semifreddo", YZ, SO, 30, "Ağır", "1 kalıp · 24 cm baton kalıp · dondurucuda 6 saat"),
("Tatlı", "Dondurmalı sandviç kurabiye", YZ, SO, 50, "Ağır", "Dondurucuda 2 saat · 10 adet"),
# ÇAY SAATİ (TUZLU-TATLI)
("Tatlı", "Dereotlu peynirli açma", TY, CS, 120, "Orta", "Hamur 1 saat mayalanır · 15 adet"),
("Tatlı", "Pizza poğaça (sucuklu)", TY, CS, 100, "Orta", "Hamur 45 dakika mayalanır · 15 adet"),
("Tatlı", "Kıymalı milföy", TY, CS, 45, "Ağır", "Hazır milföy ile · 15 adet"),
("Tatlı", "Ispanaklı peynirli muska börek", KS, CS, 50, "Orta", "Hazır yufka ile · 20 adet"),
("Tatlı", "Susamlı çubuk kraker", TY, CS, 45, "Hafif", "Yaklaşık 40 adet"),
("Tatlı", "Çay simidi (ev usulü)", TY, CS, 50, "Orta", "Yaklaşık 25 adet"),
("Tatlı", "Zeytinli tuzlu kek", TY, CS, 55, "Orta", "1 kalıp · 24 cm baton kek kalıbı"),
("Tatlı", "Kaşarlı patatesli poğaça", TY, CS, 60, "Orta", "15 adet"),
("Tatlı", "Peynirli pişi", TY, CS, 80, "Ağır", "Hamur 40 dakika mayalanır · kızartma"),
("Tatlı", "Tarçınlı rulo çörek", KS, CS, 130, "Ağır", "Hamur 1 saat mayalanır · 12 adet"),
# BAYRAM VE ÖZEL GÜN
("Tatlı", "Bayram kurabiyesi (cevizli)", TY, BO, 50, "Orta", "Yaklaşık 35 adet · kutuda 1 hafta durur"),
("Tatlı", "Lokumlu kurabiye", TY, BO, 50, "Orta", "Yaklaşık 30 adet"),
("Tatlı", "Kandil simidi", TY, BO, 60, "Orta", "Yaklaşık 30 adet"),
("Tatlı", "Doğum günü pastası (meyveli)", TY, BO, 100, "Ağır", "1 kalıp · 26 cm yuvarlak · buzdolabında 4 saat"),
("Tatlı", "Kütük pasta (çikolatalı)", KS, BO, 70, "Ağır", "1 rulo · 30x40 cm fırın tepsisi"),
("Tatlı", "Fıstıklı beyaz çikolatalı pasta", TY, BO, 100, "Ağır", "1 kalıp · 24 cm yuvarlak · buzdolabında 4 saat"),
("Tatlı", "Ay çöreği", TY, BO, 130, "Ağır", "Hamur 1 saat mayalanır · 12 adet"),
("Tatlı", "Çikolatalı truf", TY, BO, 30, "Ağır", "Buzdolabında 2 saat · yaklaşık 30 adet"),
]

T = {
# ---------------- SÜTLÜ ----------------
"Çilekli magnolia": (
 "Muhallebisi için: 1 litre süt, 1 su bardağı toz şeker, 3 yemek kaşığı un, 3 yemek kaşığı mısır nişastası, 2 yumurta sarısı, 1 paket vanilya, 1 yemek kaşığı tereyağı, 1 paket krem şanti, yarım su bardağı soğuk süt. Arası için: 1 paket pötibör bisküvi (yaklaşık 175 gr), 500 gr çilek",
 "Süt, şeker, un, nişasta ve yumurta sarılarını tencerede soğukken tel çırpıcıyla topaksız olana kadar çırpın / Orta ateşte sürekli karıştırarak pişirin, kaynayıp kaşığın arkasını kaplayacak kıvama gelince (8-10 dakika) ocaktan alın / Vanilya ve tereyağını ekleyip karıştırın, üstüne streç film yapıştırıp tamamen soğutun / Krem şantiyi yarım su bardağı soğuk sütle mikserde 3 dakika çırpıp soğuyan muhallebiye ekleyin, 2 dakika daha çırpın / Bisküvileri poşette elle iri kırın, çilekleri yıkayıp küçük doğrayın / Kaselere sırayla 2 yemek kaşığı bisküvi, 2 kepçe krema ve bir avuç çilek koyun, en üstte krema ve bütün çilek olsun / Buzdolabında en az 3 saat dinlendirip soğuk servis edin",
 "Muhallebiyi kremayla çırpmadan önce tamamen soğutun; ılıkken çırparsanız krem şanti söner ve magnolia sulanır."),
"Muzlu magnolia": (
 "Muhallebisi için: 1 litre süt, 1 su bardağı toz şeker, 3 yemek kaşığı un, 3 yemek kaşığı mısır nişastası, 2 yumurta sarısı, 1 paket vanilya, 1 yemek kaşığı tereyağı, 1 paket krem şanti, yarım su bardağı soğuk süt. Arası için: 1 paket pötibör bisküvi (yaklaşık 175 gr), 4 muz, 1 tatlı kaşığı limon suyu",
 "Süt, şeker, un, nişasta ve yumurta sarılarını tencerede soğukken topaksız çırpın / Orta ateşte sürekli karıştırarak koyulaşıp göz göz kaynayana kadar 8-10 dakika pişirin / Ocaktan alıp vanilya ve tereyağını karıştırın, streç filmle örtüp tamamen soğutun / Krem şantiyi soğuk sütle 3 dakika çırpıp muhallebiye ekleyin, kabarıp pürüzsüz olana kadar 2 dakika daha çırpın / Muzları halka doğrayıp limon suyuyla harmanlayın ki kararmasın / Kaselere kırık bisküvi, krema ve muz dilimlerini kat kat dizin / Üstünü bisküvi kırığıyla süsleyip buzdolabında en az 3 saat dinlendirin",
 "Muzu servisten en fazla birkaç saat önce koyun ve limonla harmanlayın; bir geceden fazla bekleyen muz kararır."),
"Kakaolu magnolia": (
 "Muhallebisi için: 1 litre süt, 1 su bardağı toz şeker, 3 yemek kaşığı un, 3 yemek kaşığı mısır nişastası, 2 yemek kaşığı kakao, 2 yumurta sarısı, 1 paket vanilya, 50 gr bitter çikolata, 1 paket krem şanti, yarım su bardağı soğuk süt. Arası için: 1 paket kakaolu bisküvi (yaklaşık 175 gr), 2 yemek kaşığı fındık içi (iri çekilmiş)",
 "Süt, şeker, un, nişasta, kakao ve yumurta sarılarını tencerede soğukken topaksız çırpın / Orta ateşte sürekli karıştırarak koyulaşıp kaynayana kadar 8-10 dakika pişirin / Ocaktan alıp doğranmış çikolata ve vanilyayı ekleyin, çikolata eriyene kadar karıştırın / Streç filmle örtüp tamamen soğutun / Krem şantiyi soğuk sütle 3 dakika çırpın, soğuyan muhallebiye ekleyip 2 dakika daha çırpın / Kaselere kırık bisküvi ve kremayı kat kat koyun, üstüne fındık serpin / Buzdolabında en az 3 saat dinlendirin",
 "Kakaoyu soğuk sütle çırpmadan ateşe koyarsanız topak yapar; her şey soğukken iyice çırpılmalı."),
"Tepsi muhallebisi (bisküvili)": (
 "1 litre süt, 1 su bardağı toz şeker, 4 yemek kaşığı un, 2 yemek kaşığı mısır nişastası, 2 yumurta sarısı, 1 paket vanilya, 1 yemek kaşığı tereyağı, 1 paket krem şanti, yarım su bardağı soğuk süt, 2 paket pötibör bisküvi (yaklaşık 350 gr), 1 su bardağı süt (bisküvi için), 2 yemek kaşığı Hindistan cevizi",
 "Süt, şeker, un, nişasta ve yumurta sarılarını tencerede soğukken topaksız çırpın / Orta ateşte sürekli karıştırarak koyulaşana kadar 10 dakika pişirin, vanilya ve tereyağını ekleyip ılımaya bırakın / 20x30 cm cam borcamın dibine bisküvileri tek kat dizin, üstüne yarım su bardağı süt gezdirin / Ilık muhallebinin yarısını yayın, üstüne ikinci kat bisküviyi dizip kalan sütü gezdirin / Kalan muhallebiyi döküp yüzeyini düzleyin, tamamen soğutun / Krem şantiyi soğuk sütle 3 dakika çırpıp üstüne sürün, Hindistan cevizi serpin / Buzdolabında en az 4 saat dinlendirip kare dilimleyin",
 "Bisküvileri sütle hafifçe ıslatmak yeter; fazla süt dökerseniz dilimler dağılır."),
"Kup griye": (
 "Karamel için: 5 yemek kaşığı toz şeker, 2 yemek kaşığı su. Muhallebisi için: 1 litre süt, 3 yemek kaşığı toz şeker, 3 yemek kaşığı un, 2 yemek kaşığı mısır nişastası, 1 yumurta sarısı, 1 paket vanilya, 1 yemek kaşığı tereyağı. Üstü için: 1 paket krem şanti, yarım su bardağı soğuk süt, 2 yemek kaşığı fındık içi (iri çekilmiş)",
 "Şekeri geniş tencerede kısık ateşte karıştırmadan eritin, koyu bal rengi olunca suyu dikkatle ekleyin (köpürür) / Karamele sütü yavaş yavaş ekleyin, karamel tamamen çözülene kadar orta ateşte 3-4 dakika karıştırın / Sütü biraz ılıtıp un, nişasta, şeker ve yumurta sarısını ayrı kapta azıcık sütle açıp tencereye ekleyin / Sürekli karıştırarak koyulaşıp kaynayana kadar 8-10 dakika pişirin, vanilya ve tereyağını ekleyin / Kaselere paylaştırıp oda sıcaklığında soğutun, sonra buzdolabında 2 saat bekletin / Krem şantiyi soğuk sütle çırpıp her kaseye bir kaşık koyun, fındık serpip servis edin",
 "Karamel koyu kahveye dönerse acılaşır; bal rengini görür görmez suyu ekleyin."),
"Karamelli puding": (
 "Karamel için: 6 yemek kaşığı toz şeker, 3 yemek kaşığı su. Puding için: 1 litre süt, 3 yemek kaşığı toz şeker, 4 yemek kaşığı mısır nişastası, 1 yemek kaşığı un, 2 yumurta sarısı, 1 paket vanilya, 1 yemek kaşığı tereyağı, 1 tutam tuz",
 "Şekeri tencerede kısık ateşte karıştırmadan eritin, bal rengi olunca suyu dikkatle ekleyin / Sütün yarısını karamele yavaş yavaş ekleyip karamel çözülene kadar orta ateşte karıştırın / Kalan soğuk sütle nişasta, un, şeker, yumurta sarısı ve tuzu ayrı kapta çırpın / Bu karışımı tencereye ekleyip sürekli karıştırarak koyulaşana kadar 8 dakika pişirin / Ocaktan alıp vanilya ve tereyağını karıştırın / Kaselere döküp üstlerine streç film yapıştırın, buzdolabında 2 saat soğutun",
 "Bir tutam tuz karamelin tadını belirginleştirir; streç filmi yüzeye değdirirseniz kabuk bağlamaz."),
"Beyaz çikolatalı puding": (
 "1 litre süt, yarım su bardağı toz şeker, 4 yemek kaşığı mısır nişastası, 1 yemek kaşığı un, 1 yumurta sarısı, 120 gr beyaz çikolata, 1 paket vanilya, 1 yemek kaşığı tereyağı, 2 yemek kaşığı Antep fıstığı (çekilmiş)",
 "Süt, şeker, nişasta, un ve yumurta sarısını tencerede soğukken topaksız çırpın / Orta ateşte sürekli karıştırarak koyulaşıp kaynayana kadar 8 dakika pişirin / Ocaktan alıp doğranmış beyaz çikolata, vanilya ve tereyağını ekleyin, çikolata eriyene kadar 1 dakika karıştırın / Kaselere paylaştırıp yüzeylerine streç film yapıştırın / Oda sıcaklığında ılıyınca buzdolabında 2 saat soğutun / Servis ederken Antep fıstığı serpin",
 "Beyaz çikolata çok tatlı olduğu için şekeri az tutun; çikolatayı ocaktan aldıktan sonra ekleyin ki kesilmesin."),
"Kahveli puding": (
 "1 litre süt, 2 yemek kaşığı granül kahve, yarım su bardağı toz şeker, 4 yemek kaşığı mısır nişastası, 1 yemek kaşığı un, 1 yumurta sarısı, 50 gr sütlü çikolata, 1 yemek kaşığı tereyağı, 1 paket krem şanti, yarım su bardağı soğuk süt, 1 tatlı kaşığı kakao",
 "Granül kahveyi 3 yemek kaşığı sıcak sütte eritin / Kalan süt, şeker, nişasta, un ve yumurta sarısını tencerede soğukken topaksız çırpın, eritilmiş kahveyi ekleyin / Orta ateşte sürekli karıştırarak koyulaşıp kaynayana kadar 8 dakika pişirin / Ocaktan alıp çikolata ve tereyağını eritin / Kaselere döküp streç filmle örtün, buzdolabında 2 saat soğutun / Krem şantiyi soğuk sütle çırpıp üstlerine koyun, kakao eleyerek servis edin",
 "Kahveyi önce az sıcak sütte eritin; doğrudan soğuk karışıma atarsanız tanecikler kalır."),
# ---------------- ŞERBETLİ ----------------
"Portakallı revani": (
 "Şerbeti için: 3 su bardağı toz şeker, 3 su bardağı su, 1 portakalın suyu, 1 portakalın rendelenmiş kabuğu. Hamuru için: 4 yumurta, 1 su bardağı toz şeker, 1 su bardağı yoğurt, yarım su bardağı sıvı yağ, 1 portakalın suyu, 1 portakalın rendelenmiş kabuğu, 1 su bardağı irmik, 1 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya. Üstü için: 2 yemek kaşığı Hindistan cevizi",
 "Şeker ve suyu tencerede orta ateşte kaynatın, portakal suyu ve kabuğunu ekleyip 10 dakika kaynatın, ocaktan alıp tamamen soğutun / Fırını 180 dereceye ısıtın, 25x35 cm tepsiyi yağlayıp unlayın / Yumurta ve şekeri mikserle rengi açılıp köpürene kadar 5 dakika çırpın / Yoğurt, yağ, portakal suyu ve kabuğunu ekleyip karıştırın / İrmik, un, kabartma tozu ve vanilyayı ekleyip spatulayla topaksız karıştırın / Hamuru tepsiye döküp orta rafta 30-35 dakika pişirin, kürdan batırıp kuru çıkarsa ve üstü altın rengi olduysa hazırdır / Sıcak revaniyi dilimleyip soğuk şerbeti kepçeyle yavaşça üstüne gezdirin / Şerbeti çekince Hindistan cevizi serpin, 1 saat dinlendirip servis edin",
 "Şerbetle tatlıdan biri soğuk biri sıcak olmalı; ikisi de sıcak olursa revani hamurlaşır."),
"Hindistan cevizli şerbetli kek": (
 "Şerbeti için: 2,5 su bardağı toz şeker, 3 su bardağı su, 1 tatlı kaşığı limon suyu. Hamuru için: 4 yumurta, 1 su bardağı toz şeker, 1 su bardağı süt, yarım su bardağı sıvı yağ, 1 su bardağı Hindistan cevizi, 2 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya. Üstü için: 3 yemek kaşığı Hindistan cevizi",
 "Şeker ve suyu 10 dakika kaynatın, limon suyunu ekleyip 2 dakika daha kaynatın ve tamamen soğutun / Fırını 175 dereceye ısıtın, 25x35 cm tepsiyi yağlı kağıtla kaplayın / Yumurta ve şekeri mikserle 5 dakika köpük köpük olana kadar çırpın / Süt ve yağı ekleyip çırpın, Hindistan cevizini karıştırın / Un, kabartma tozu ve vanilyayı eleyerek ekleyin, spatulayla karıştırın / Tepsiye döküp orta rafta 30-35 dakika pişirin, kürdan kuru çıkınca çıkarın / Sıcak keki kare dilimleyip soğuk şerbeti yavaşça gezdirin / Üstüne Hindistan cevizi serpin, 2 saat dinlendirip servis edin",
 "Şerbeti yavaş yavaş dökün ve kekin tamamen çekmesini bekleyin; hepsini birden dökerseniz alt kısım cıvık kalır."),
"Yoğurtlu şerbetli tatlı": (
 "Şerbeti için: 3 su bardağı toz şeker, 3,5 su bardağı su, birkaç damla limon suyu. Hamuru için: 2 yumurta, 1 su bardağı yoğurt, 1 su bardağı toz şeker, yarım su bardağı sıvı yağ, 1 paket kabartma tozu, 1 paket vanilya, 2,5 su bardağı un, 2 yemek kaşığı irmik. Üstü için: 2 yemek kaşığı fındık içi (iri çekilmiş)",
 "Şeker ve suyu 10 dakika kaynatıp limon suyunu ekleyin, tamamen soğumaya bırakın / Fırını 180 dereceye ısıtın, 25x35 cm tepsiyi yağlayın / Yumurta, yoğurt, şeker ve yağı kapta çırpın, kabartma tozu ve vanilyayı ekleyin / İrmik ve unu azar azar ekleyerek kek hamurundan biraz koyu kıvam elde edin / Tepsiye yayıp spatulayla düzleyin / Orta rafta 30-35 dakika pişirin, üstü altın rengi olup kürdan kuru çıkınca çıkarın / Sıcakken dilimleyip soğuk şerbeti dökün, fındık serpin / Şerbeti çekmesi için 2 saat bekletin",
 "Yoğurdun oda sıcaklığında olması hamurun iyi kabarmasını sağlar; buzdolabından yeni çıkmış yoğurt kullanmayın."),
"Kadayıflı muhallebi": (
 "Kadayıfı için: 250 gr tel kadayıf, 100 gr tereyağı (eritilmiş), 1 su bardağı ceviz içi (iri çekilmiş). Şerbeti için: 1 su bardağı toz şeker, 1 su bardağı su. Muhallebisi için: 1 litre süt, 1 su bardağı toz şeker, 3 yemek kaşığı un, 2 yemek kaşığı mısır nişastası, 1 yumurta sarısı, 1 paket vanilya, 1 paket krem şanti, yarım su bardağı soğuk süt",
 "Şeker ve suyu 8 dakika kaynatıp soğutun / Fırını 190 dereceye ısıtın, kadayıfı elle didip eritilmiş tereyağıyla harmanlayın / 20x30 cm borcamın dibine kadayıfı bastırarak yayın, üstüne cevizi serpin / Orta rafta 20-25 dakika kadayıf altın sarısı olana kadar pişirin, sıcakken soğuk şerbeti dökün / Süt, şeker, un, nişasta ve yumurta sarısını çırpıp orta ateşte koyulaşana kadar 10 dakika pişirin, vanilyayı ekleyin / Muhallebiyi ılıtıp kadayıfın üstüne dökün ve tamamen soğutun / Krem şantiyi soğuk sütle çırpıp üstüne sürün / Buzdolabında en az 3 saat dinlendirip dilimleyin",
 "Muhallebiyi kadayıf şerbeti çektikten sonra ılık dökün; sıcak dökerseniz kadayıf yumuşar ve çıtırlığı kaybolur."),
"Cevizli yufka rulosu": (
 "Şerbeti için: 3 su bardağı toz şeker, 3 su bardağı su, 1 tatlı kaşığı limon suyu. İçi için: 5 adet hazır yufka, 1,5 su bardağı ceviz içi (çekilmiş), 1 tatlı kaşığı tarçın. Arası için: 150 gr tereyağı, yarım su bardağı sıvı yağ",
 "Şeker ve suyu 10 dakika kaynatıp limon suyunu ekleyin, tamamen soğutun / Tereyağını sıvı yağla birlikte eritin, ceviz ve tarçını karıştırın / Fırını 180 dereceye ısıtın, 30x40 cm tepsiyi yağlayın / Yufkayı serip her yerine fırçayla yağ sürün, üstüne 3 yemek kaşığı cevizli karışım serpin / Yufkayı oklavaya sarıp iki uçtan ortaya doğru büzün, oklavayı çekip ruloyu tepsiye dizin / Tüm yufkalarla tekrarlayıp ruloları 5 cm boyunda kesin, kalan yağı üstlerine gezdirin / Orta rafta 35-40 dakika altın sarısı olana kadar pişirin / Sıcak rulolara soğuk şerbeti dökün, 2 saat dinlendirip servis edin",
 "Yağı her yufkaya iyice sürün; yağsız kalan yerler fırında beyaz kalır ve şerbeti çekmez."),
"Fıstıklı soğuk baklava (hazır yufkayla)": (
 "Şerbeti için: 2 su bardağı toz şeker, 2 su bardağı su. Sütlü sosu için: 1 litre süt, 1 su bardağı toz şeker, 1 paket vanilya. Arası için: 15 adet hazır baklava yufkası, 150 gr tereyağı (eritilmiş), 1 su bardağı Antep fıstığı (çekilmiş). Üstü için: 2 yemek kaşığı kakao, 2 yemek kaşığı Antep fıstığı (toz)",
 "Şeker ve suyu 8 dakika kaynatıp soğutun / Fırını 180 dereceye ısıtın, 25x35 cm tepsiyi yağlayın / Yufkaların 7 tanesini her birine yağ sürerek kat kat serin, üstüne fıstığı yayın / Kalan 8 yufkayı yine yağlayarak üstüne serin, keskin bıçakla küçük kareler kesin / Kalan yağı gezdirip orta rafta 40-45 dakika üstü açık altın rengi olana kadar pişirin / Sıcak baklavaya soğuk şerbeti dökün, 1 saat dinlendirin / Süt ve şekeri kaynatıp vanilyayı ekleyin, ılık sütü baklavanın üstüne gezdirin / Buzdolabında 4 saat soğutup üstüne kakao eleyin ve toz fıstık serpin",
 "Sütü baklava şerbeti tamamen çektikten sonra ılıkken dökün; sıcak süt hamuru lapa yapar."),
"Limonlu şerbetli kurabiye": (
 "Şerbeti için: 2 su bardağı toz şeker, 2 su bardağı su, 1 limonun suyu. Hamuru için: 125 gr tereyağı (oda sıcaklığında), 1 yumurta, yarım su bardağı pudra şekeri, 1 limonun rendelenmiş kabuğu, yarım su bardağı irmik, 1 paket kabartma tozu, 2 su bardağı un. Üstü için: 20 adet fındık içi",
 "Şeker ve suyu 8 dakika kaynatın, limon suyunu ekleyip 2 dakika daha kaynatın ve tamamen soğutun / Fırını 180 dereceye ısıtın, tepsiye yağlı kağıt serin / Tereyağı, yumurta, pudra şekeri ve limon kabuğunu kapta krema gibi olana kadar karıştırın / İrmik, kabartma tozu ve unu ekleyip ele yapışmayan yumuşak hamur yoğurun / Ceviz büyüklüğünde parçalar alıp yuvarlayın, hafifçe bastırıp ortalarına birer fındık koyun / Orta rafta 20-25 dakika altları kızarıp üstleri açık altın rengi olana kadar pişirin / Sıcak kurabiyelere soğuk şerbeti dökün, şerbeti çekmesi için 1 saat bekletin",
 "Hamuru fazla yoğurmayın; yağ ısınırsa kurabiyeler fırında yayılıp şekilsiz olur."),
"Tahinli şerbetli tatlı": (
 "Şerbeti için: 2,5 su bardağı toz şeker, 3 su bardağı su, birkaç damla limon suyu. Hamuru için: 2 yumurta, 1 su bardağı toz şeker, yarım su bardağı tahin, yarım su bardağı sıvı yağ, 1 su bardağı süt, 1 paket kabartma tozu, 1 paket vanilya, 2 su bardağı un. Üstü için: 2 yemek kaşığı susam (kavrulmuş)",
 "Şeker ve suyu 10 dakika kaynatıp limon suyunu ekleyin, tamamen soğutun / Fırını 180 dereceye ısıtın, 25x35 cm tepsiyi yağlayın / Yumurta ve şekeri 4 dakika çırpın, tahin ve yağı ekleyip karıştırın / Süt, kabartma tozu ve vanilyayı ekleyin, unu azar azar katıp kek kıvamında hamur yapın / Tepsiye döküp üstüne susam serpin / Orta rafta 30 dakika pişirin, kürdan kuru çıkınca çıkarın / Sıcakken dilimleyip soğuk şerbeti gezdirin, 2 saat dinlendirin",
 "Tahini iyice karıştırıp kullanın; kavanozun dibindeki koyu kısım hamura topak topak dağılır."),
# ---------------- KEK VE KURABİYE ----------------
"Limonlu haşhaşlı kek": (
 "Keki için: 3 yumurta, 1 su bardağı toz şeker, 1 su bardağı süt, yarım su bardağı sıvı yağ, 2 limonun rendelenmiş kabuğu, 1 limonun suyu, 2 yemek kaşığı haşhaş tohumu, 2,5 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya. Sosu için: 1 su bardağı pudra şekeri, 2 yemek kaşığı limon suyu",
 "Fırını 175 dereceye ısıtın, 24 cm baton kek kalıbını yağlayıp unlayın / Yumurta ve şekeri mikserle rengi açılıp kabarana kadar 5 dakika çırpın / Süt, yağ, limon kabuğu ve limon suyunu ekleyip 1 dakika çırpın / Un, kabartma tozu ve vanilyayı eleyerek ekleyin, haşhaşı katıp spatulayla alttan üste karıştırın / Hamuru kalıba döküp orta rafta 40-45 dakika pişirin / Kürdan batırın, kuru çıkarsa kek hazırdır; ıslak çıkarsa 5 dakika daha pişirin / Keki kalıpta 10 dakika bekletip çıkarın, tel ızgarada soğutun / Pudra şekeri ve limon suyunu karıştırıp soğuyan kekin üstüne gezdirin",
 "İlk 30 dakika fırının kapağını açmayın; kek söner ve ortası çöker."),
"Balkabaklı tarçınlı kek": (
 "3 yumurta, 1 su bardağı esmer şeker (yoksa toz şeker), 2 su bardağı balkabağı (rendelenmiş), yarım su bardağı sıvı yağ, yarım su bardağı süt, 2,5 su bardağı un, 1 paket kabartma tozu, 1 tatlı kaşığı tarçın, yarım çay kaşığı zencefil (toz), 1 su bardağı ceviz içi (iri kırılmış), 1 tutam tuz",
 "Fırını 175 dereceye ısıtın, 24 cm yuvarlak kalıbı yağlayıp unlayın / Balkabağını rendeleyip elle hafifçe sıkarak suyunu alın / Yumurta ve şekeri mikserle 5 dakika kabarana kadar çırpın, yağ ve sütü ekleyin / Un, kabartma tozu, tarçın, zencefil ve tuzu eleyerek ekleyin, spatulayla karıştırın / Balkabağı ve cevizi hamura katıp alttan üste karıştırın / Kalıba döküp orta rafta 45-50 dakika pişirin / Kürdan batırıp kuru çıkarsa çıkarın, kalıpta 10 dakika bekletip ters çevirin / Soğuyunca pudra şekeri eleyerek servis edin",
 "Balkabağının suyunu sıkmazsanız kekin ortası pişmez ve hamur gibi kalır."),
"Elmalı tarçınlı kek": (
 "3 yumurta, 1 su bardağı toz şeker, 1 su bardağı süt, yarım su bardağı sıvı yağ, 2,5 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya, 3 elma (küçük küp), 1 tatlı kaşığı tarçın, 2 yemek kaşığı toz şeker (elma için), yarım su bardağı ceviz içi (iri kırılmış)",
 "Fırını 180 dereceye ısıtın, 24 cm yuvarlak kalıbı yağlayıp unlayın / Elmaları küp doğrayıp tarçın ve 2 yemek kaşığı şekerle harmanlayın / Yumurta ve şekeri mikserle 5 dakika kabarana kadar çırpın / Süt ve yağı ekleyip çırpın, un, kabartma tozu ve vanilyayı eleyerek ekleyin / Elmaların yarısını ve cevizi 1 yemek kaşığı unla harmanlayıp hamura katın / Hamuru kalıba döküp kalan elmaları üstüne dizin / Orta rafta 45-50 dakika pişirin, kürdan kuru çıkınca fırından alın / Kalıpta 10 dakika bekletip çıkarın, ılıkken dilimleyin",
 "Elma ve cevizi azıcık una bularsanız hamurun dibine çökmez, kekin her yerine dağılır."),
"Portakallı kek": (
 "Keki için: 3 yumurta, 1 su bardağı toz şeker, 1 su bardağı portakal suyu (taze sıkılmış), yarım su bardağı sıvı yağ, 2 portakalın rendelenmiş kabuğu, 2,5 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya. Sosu için: 1 su bardağı portakal suyu, 3 yemek kaşığı toz şeker",
 "Fırını 175 dereceye ısıtın, 22 cm yuvarlak kalıbı yağlayıp unlayın / Yumurta ve şekeri mikserle 5 dakika kabarana kadar çırpın / Portakal suyu, yağ ve portakal kabuğunu ekleyip 1 dakika çırpın / Un, kabartma tozu ve vanilyayı eleyerek ekleyin, spatulayla topaksız karıştırın / Kalıba döküp orta rafta 40-45 dakika pişirin, kürdan kuru çıkınca çıkarın / Sos için portakal suyu ve şekeri küçük tencerede 3 dakika kaynatın / Kek ılıyınca üstüne kürdanla delikler açıp sosu kaşıkla gezdirin / Sosu çekmesi için 1 saat bekletip dilimleyin",
 "Kabuğu rendelerken beyaz kısmına inmeyin; beyaz kısım keke acılık verir."),
"Muzlu kek": (
 "3 olgun muz, 2 yumurta, 1 su bardağı toz şeker, yarım su bardağı sıvı yağ, yarım su bardağı süt, 2 su bardağı un, 1 paket kabartma tozu, 1 çay kaşığı karbonat, 1 paket vanilya, yarım su bardağı ceviz içi (iri kırılmış), 1 tutam tuz",
 "Fırını 175 dereceye ısıtın, 24 cm baton kek kalıbını yağlı kağıtla kaplayın / Muzları çatalla püre haline gelene kadar ezin / Yumurta ve şekeri 4 dakika çırpın, yağ, süt ve muz püresini ekleyin / Un, kabartma tozu, karbonat, vanilya ve tuzu eleyerek ekleyin, spatulayla karıştırın / Cevizi katıp hamuru kalıba dökün / Orta rafta 45-50 dakika pişirin; üstü fazla kızarırsa son 15 dakika alüminyum folyo örtün / Kürdan batırıp kuru çıkarsa çıkarın, kalıpta 10 dakika bekletip tel ızgarada soğutun",
 "Kabuğu kararmış çok olgun muz kullanın; kek hem daha tatlı hem daha nemli olur."),
"Mermer kek": (
 "4 yumurta, 1 su bardağı toz şeker, 1 su bardağı süt, yarım su bardağı sıvı yağ, 3 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya, 2 yemek kaşığı kakao, 2 yemek kaşığı süt (kakao için)",
 "Fırını 175 dereceye ısıtın, 22 cm delikli kek kalıbını yağlayıp unlayın / Yumurta ve şekeri mikserle rengi açılıp kabarana kadar 5 dakika çırpın / Süt ve yağı ekleyip çırpın, un, kabartma tozu ve vanilyayı eleyerek ekleyip karıştırın / Hamurun üçte birini ayrı kaba alın, kakao ve 2 yemek kaşığı sütle karıştırın / Kalıba önce sade hamurun yarısını, sonra kakaolu hamuru, en üste kalan sade hamuru dökün / Bıçağın ucunu hamura batırıp 3-4 kez zikzak çizerek damarlar oluşturun / Orta rafta 45-50 dakika pişirin, kürdan kuru çıkınca çıkarın / Kalıpta 10 dakika bekletip ters çevirerek çıkarın",
 "Bıçakla fazla karıştırmayın; 3-4 tur yeter, yoksa iki renk birbirine karışıp mermer deseni kaybolur."),
"Kakaolu muffin": (
 "2 yumurta, 1 su bardağı toz şeker, 1 su bardağı süt, yarım su bardağı sıvı yağ, 2 su bardağı un, 3 yemek kaşığı kakao, 1 paket kabartma tozu, 1 paket vanilya, 100 gr damla çikolata",
 "Fırını 180 dereceye ısıtın, 12'li muffin kalıbına kağıt kapsül yerleştirin / Yumurta ve şekeri 3 dakika çırpın, süt ve yağı ekleyin / Un, kakao, kabartma tozu ve vanilyayı eleyerek ekleyin, kaşıkla sadece karışana kadar karıştırın / Damla çikolatanın yarısını katın / Hamuru kapsüllerin üçte ikisine kadar doldurun, kalan damla çikolatayı üstlerine serpin / Orta rafta 20-22 dakika pişirin, kürdan kuru çıkınca çıkarın / Kalıpta 5 dakika bekletip tel ızgaraya alın",
 "Muffin hamurunu az karıştırın; çok çırparsanız muffinler sertleşir ve tepesi kabarmaz."),
"Marmelatlı kurabiye": (
 "250 gr tereyağı (oda sıcaklığında), 1 su bardağı pudra şekeri, 1 yumurta, 1 paket vanilya, 1 paket kabartma tozu, 3,5 su bardağı un, 6 yemek kaşığı kayısı marmelatı (yoksa vişne reçeli), 3 yemek kaşığı pudra şekeri (üstü için)",
 "Tereyağı ve pudra şekerini krema kıvamına gelene kadar karıştırın, yumurta ve vanilyayı ekleyin / Kabartma tozu ve unu azar azar katıp ele yapışmayan yumuşak hamur yoğurun, 15 dakika buzdolabında dinlendirin / Fırını 170 dereceye ısıtın, tepsiye yağlı kağıt serin / Hamuru yarım cm kalınlıkta açıp kurabiye kalıbıyla kesin, yarısının ortasını küçük kapakla delin / Orta rafta 15-18 dakika altları hafif kızarana kadar pişirin, üstleri beyaz kalsın / Soğuyan delikli kurabiyelere pudra şekeri eleyin / Delisiz kurabiyelere marmelat sürüp delikli olanları üstüne kapatın",
 "Kurabiyeleri tamamen soğumadan marmelatla birleştirmeyin; sıcakken marmelat akar ve kurabiye yumuşar."),
"Fındıklı kakaolu kurabiye": (
 "200 gr tereyağı (oda sıcaklığında), 1 su bardağı pudra şekeri, 1 yumurta, 3 yemek kaşığı kakao, 1 paket vanilya, 1 paket kabartma tozu, 1 su bardağı fındık içi (kavrulmuş ve iri çekilmiş), 3 su bardağı un",
 "Tereyağı ve pudra şekerini krema gibi olana kadar karıştırın, yumurta ve vanilyayı ekleyin / Kakao ve kabartma tozunu ekleyip karıştırın / Fındığı katın, unu azar azar ekleyerek ele yapışmayan yumuşak hamur yoğurun / Fırını 170 dereceye ısıtın, tepsiye yağlı kağıt serin / Ceviz büyüklüğünde parçalar alıp yuvarlayın, hafifçe bastırarak tepsiye 3 cm ara ile dizin / Orta rafta 15-18 dakika pişirin, kenarları sertleşince çıkarın / Tepside 10 dakika soğutup tabağa alın",
 "Kakaolu kurabiyenin renginden pişip pişmediği anlaşılmaz; süreyi aşmayın, soğudukça sertleşir."),
"Yulaflı kurabiye": (
 "125 gr tereyağı (oda sıcaklığında), yarım su bardağı esmer şeker (yoksa toz şeker), 1 yumurta, 1 paket vanilya, 1,5 su bardağı yulaf ezmesi, 1 su bardağı un, 1 çay kaşığı kabartma tozu, 1 çay kaşığı tarçın, yarım su bardağı kuru üzüm, 1 tutam tuz",
 "Fırını 180 dereceye ısıtın, tepsiye yağlı kağıt serin / Tereyağı ve şekeri krema gibi olana kadar karıştırın, yumurta ve vanilyayı ekleyin / Yulaf, un, kabartma tozu, tarçın ve tuzu ekleyip karıştırın / Kuru üzümü katıp kaşıkla toparlanan bir hamur elde edin / Yemek kaşığıyla hamurdan alıp tepsiye 4 cm ara ile koyun, kaşığın arkasıyla hafifçe bastırın / Orta rafta 12-15 dakika kenarları kızarana kadar pişirin / Tepside 5 dakika bekletip tel ızgaraya alın",
 "Fırından çıktığında ortası yumuşak görünür ama soğudukça toparlanır; fazla pişirirseniz taş gibi olur."),
# ---------------- PASTA ----------------
"Çilekli yaş pasta": (
 "Keki için: 4 yumurta, 1 su bardağı toz şeker, yarım su bardağı süt, yarım su bardağı sıvı yağ, 1,5 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya. Kreması için: 500 ml süt, yarım su bardağı toz şeker, 2 yemek kaşığı un, 2 yemek kaşığı mısır nişastası, 1 yumurta sarısı, 1 paket vanilya, 2 paket krem şanti, 1 su bardağı soğuk süt. Arası için: 500 gr çilek, 1 su bardağı süt (ıslatmak için)",
 "Fırını 170 dereceye ısıtın, 24 cm yuvarlak kalıbın tabanına yağlı kağıt serin / Yumurta ve şekeri mikserle rengi açılıp hacmi iki katına çıkana kadar 6 dakika çırpın, süt ve yağı ekleyin / Un, kabartma tozu ve vanilyayı eleyerek ekleyip spatulayla alttan üste karıştırın / Kalıba döküp orta rafta 30-35 dakika pişirin, kürdan kuru çıkınca çıkarın ve tamamen soğutun / Krema için süt, şeker, un, nişasta ve yumurta sarısını orta ateşte koyulaşana kadar pişirip soğutun, ardından krem şantiyle soğuk sütü çırpıp ekleyin / Keki yatay olarak ikiye kesin, alt katı yarım su bardağı sütle ıslatın / Üstüne kremanın üçte birini yayın, doğranmış çilekleri dizin, üst katı kapatıp kalan sütle ıslatın / Pastanın üstünü ve yanlarını kalan kremayla kaplayıp bütün çileklerle süsleyin / Buzdolabında en az 4 saat dinlendirip dilimleyin",
 "Keki tamamen soğumadan kesmeyin ve kremalamayın; ılık kek ufalanır ve krema erir."),
"Çikolatalı yaş pasta": (
 "Keki için: 4 yumurta, 1 su bardağı toz şeker, yarım su bardağı süt, yarım su bardağı sıvı yağ, 3 yemek kaşığı kakao, 1,5 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya. Kreması için: 500 ml süt, yarım su bardağı toz şeker, 2 yemek kaşığı un, 2 yemek kaşığı mısır nişastası, 2 yemek kaşığı kakao, 100 gr bitter çikolata, 2 paket krem şanti, 1 su bardağı soğuk süt. Üstü için: 100 gr bitter çikolata, 100 ml sıvı krema, 1 su bardağı süt (ıslatmak için)",
 "Fırını 170 dereceye ısıtın, 24 cm yuvarlak kalıbın tabanına yağlı kağıt serin / Yumurta ve şekeri 6 dakika çırpın, süt ve yağı ekleyin, un, kakao, kabartma tozu ve vanilyayı eleyerek katın / Kalıba döküp orta rafta 30-35 dakika pişirin, kürdan kuru çıkınca çıkarın ve tamamen soğutun / Krema için süt, şeker, un, nişasta ve kakaoyu koyulaşana kadar pişirin, ocaktan alıp çikolatayı eritin ve soğutun / Krem şantiyi soğuk sütle çırpıp soğuyan kremaya ekleyin, 2 dakika çırpın / Keki ikiye kesip alt katı sütle ıslatın, kremanın yarısını yayın, üst katı kapatıp ıslatın / Kalan kremayla pastayı kaplayın / Sıvı kremayı ısıtıp doğranmış çikolatanın üstüne dökün, 2 dakika bekleyip karıştırın ve ılıyınca pastanın üstüne dökün / Buzdolabında en az 4 saat dinlendirin",
 "Kek katını sütle ıslatırken kaşıkla azar azar dökün; tek seferde dökülen süt keki çamur yapar."),
"San Sebastian cheesecake": (
 "800 gr labne peyniri (oda sıcaklığında), 1 su bardağı toz şeker, 4 yumurta, 400 ml sıvı krema, 2 yemek kaşığı un, 1 paket vanilya, 1 tutam tuz",
 "Fırını 220 dereceye ısıtın, 22 cm kelepçeli kalıbın içine iki kat yağlı kağıdı buruşturarak kenarlardan taşacak şekilde yerleştirin / Labne ve şekeri tel çırpıcıyla pürüzsüz olana kadar karıştırın / Yumurtaları tek tek ekleyip her birinden sonra karıştırın / Krema, vanilya ve tuzu ekleyin, unu eleyerek katıp topak kalmayana kadar karıştırın / Karışımı kalıba döküp orta rafta 40-45 dakika pişirin; üstü koyu kahverengi olacak ama ortası sallanacak / Fırını kapatıp kapağı aralık şekilde 15 dakika bekletin / Oda sıcaklığına gelince buzdolabına alıp bir gece dinlendirin / Kağıdı açıp dilimleyerek servis edin",
 "Ortası jöle gibi sallanırken çıkarın; soğudukça kendiliğinden toparlanır, fazla pişirirseniz kuru olur."),
"Limonlu cheesecake": (
 "Tabanı için: 1 paket yulaflı bisküvi (yaklaşık 250 gr), 100 gr tereyağı (eritilmiş). İçi için: 800 gr labne peyniri (oda sıcaklığında), 1 su bardağı toz şeker, 3 yumurta, 200 ml sıvı krema, 2 yemek kaşığı un, 2 limonun rendelenmiş kabuğu, 3 yemek kaşığı limon suyu. Sosu için: 1 su bardağı su, yarım su bardağı toz şeker, 1 limonun suyu, 1 yemek kaşığı mısır nişastası, 1 yumurta sarısı",
 "Bisküvileri rondoda kum gibi çekip eritilmiş tereyağıyla karıştırın, 24 cm kelepçeli kalıbın tabanına bastırarak yayın ve buzdolabına koyun / Fırını 160 dereceye ısıtın, kalıbın dışını iki kat alüminyum folyoyla sarın / Labne ve şekeri pürüzsüz olana kadar karıştırın, yumurtaları tek tek ekleyin / Krema, limon kabuğu ve suyunu ekleyin, unu eleyerek katıp kısa karıştırın / Karışımı tabanın üstüne dökün, kalıbı içine 2 cm sıcak su dökülmüş derin tepsiye oturtun / Alt-orta rafta 60-70 dakika pişirin; kenarları sertleşip ortası hafif sallanınca fırını kapatın ve kapağı aralık 1 saat bekletin / Sos malzemelerini tencerede orta ateşte koyulaşana kadar 4 dakika pişirip ılıtın, cheesecake'in üstüne yayın / Buzdolabında bir gece dinlendirip dilimleyin",
 "Su banyosu ve fırında yavaş soğutma yüzeyin çatlamasını önler; malzemelerin oda sıcaklığında olması da şart."),
"Fırınsız bisküvili cheesecake": (
 "Tabanı için: 1 paket yulaflı bisküvi (yaklaşık 250 gr), 100 gr tereyağı (eritilmiş). İçi için: 600 gr labne peyniri, 2 paket krem şanti, 1 su bardağı soğuk süt, yarım su bardağı pudra şekeri, 1 paket vanilya, 1 limonun rendelenmiş kabuğu. Üstü için: 1 kavanoz vişne reçeli (yaklaşık 380 gr), 1 yemek kaşığı mısır nişastası, yarım su bardağı su",
 "Bisküvileri rondoda kum gibi çekip eritilmiş tereyağıyla karıştırın / 24 cm kelepçeli kalıbın tabanına bastırarak yayın, buzdolabında 20 dakika sertleştirin / Krem şantiyi soğuk sütle mikserde 4 dakika sertleşene kadar çırpın / Labne, pudra şekeri, vanilya ve limon kabuğunu ekleyip 2 dakika daha çırpın / Kremayı tabanın üstüne yayıp spatulayla düzleyin / Vişne reçeli, nişasta ve suyu tencerede orta ateşte koyulaşana kadar 3 dakika pişirip tamamen soğutun / Soğuyan sosu cheesecake'in üstüne yayın, buzdolabında en az 5 saat dinlendirin / Kelepçeyi açmadan önce kenarı ince bıçakla dolaşın",
 "Labneyi krema çırpıldıktan sonra ekleyin; önce eklerseniz krem şanti kabarmaz ve cheesecake kesilmez."),
"Limonlu tart": (
 "Hamuru için: 125 gr tereyağı (soğuk), 1 yumurta, yarım su bardağı pudra şekeri, 2 su bardağı un, 1 tutam tuz. Limon kreması için: 1 su bardağı su, 1 su bardağı toz şeker, 3 limonun suyu, 1 limonun rendelenmiş kabuğu, 3 yemek kaşığı mısır nişastası, 3 yumurta sarısı, 1 yemek kaşığı tereyağı",
 "Soğuk tereyağını unla parmak uçlarınızda kum gibi ufalayın, pudra şekeri, tuz ve yumurtayı ekleyip çabucak toparlayın, streç filme sarıp 30 dakika buzdolabında dinlendirin / Fırını 180 dereceye ısıtın, hamuru 24 cm tart kalıbına parmaklarınızla eşit kalınlıkta yayın, tabanını çatalla delin / Hamurun üstüne yağlı kağıt koyup içine kuru fasulye doldurun, orta rafta 15 dakika pişirin / Kağıt ve fasulyeyi alıp 10 dakika daha altın rengi olana kadar pişirin ve soğutun / Su, şeker, limon suyu, kabuk, nişasta ve yumurta sarılarını tencerede soğukken çırpın / Orta ateşte sürekli karıştırarak koyulaşıp kaynayana kadar 5-6 dakika pişirin, tereyağını ekleyin / Kremayı ılıkken tart tabanına döküp düzleyin / Buzdolabında 3 saat soğutup dilimleyin",
 "Hamuru fazla yoğurmayın ve mutlaka dinlendirin; ılık hamur fırında kalıbın kenarından aşağı kayar."),
"Çikolatalı tart": (
 "Hamuru için: 125 gr tereyağı (soğuk), 1 yumurta, yarım su bardağı pudra şekeri, 2 yemek kaşığı kakao, 1,75 su bardağı un, 1 tutam tuz. Ganajı için: 200 gr bitter çikolata, 250 ml sıvı krema, 1 yemek kaşığı tereyağı. Üstü için: 2 yemek kaşığı fındık içi (kavrulmuş ve iri çekilmiş)",
 "Soğuk tereyağını un ve kakaoyla kum gibi ufalayın, pudra şekeri, tuz ve yumurtayı ekleyip toparlayın, 30 dakika buzdolabında dinlendirin / Fırını 180 dereceye ısıtın, hamuru 24 cm tart kalıbına eşit yayın, tabanını çatalla delin / Üstüne yağlı kağıt ve kuru fasulye koyup orta rafta 15 dakika, sonra fasulyesiz 10 dakika pişirin ve soğutun / Kremayı küçük tencerede kenarları fokurdayana kadar ısıtın, kaynatmayın / Doğranmış çikolatanın üstüne döküp 2 dakika bekletin, tereyağını ekleyip parlak olana kadar karıştırın / Ganajı soğuyan tart tabanına dökün, üstüne fındık serpin / Buzdolabında 3 saat dondurup sıcak suya batırılmış bıçakla dilimleyin",
 "Kremayı kaynatırsanız ganaj yağ salar; kenarlar fokurdamaya başlayınca ocaktan alın."),
"Ekler": (
 "Hamuru için: 1 su bardağı su, 100 gr tereyağı, 1 tutam tuz, 1 su bardağı un, 4 yumurta. Kreması için: 500 ml süt, yarım su bardağı toz şeker, 2 yemek kaşığı un, 2 yemek kaşığı mısır nişastası, 1 yumurta sarısı, 1 paket vanilya, 1 paket krem şanti. Üstü için: 150 gr bitter çikolata, 100 ml sıvı krema",
 "Su, tereyağı ve tuzu tencerede kaynatın, unu bir seferde ekleyip kısık ateşte tahta kaşıkla hamur tencereden ayrılana kadar 2 dakika karıştırın / Hamuru kaba alıp 5 dakika ılıtın, yumurtaları tek tek ekleyerek her seferinde iyice karıştırın; hamur parlak ve kaşıktan şerit gibi akmalı / Fırını 200 dereceye ısıtın, hamuru sıkma torbasıyla yağlı kağıt serili tepsiye 8 cm uzunluğunda çubuklar halinde sıkın / Orta rafta 25 dakika pişirin; ilk 20 dakika fırın kapağını kesinlikle açmayın, ekler altın rengi ve hafif olunca çıkarın / Krema için süt, şeker, un, nişasta ve yumurta sarısını koyulaşana kadar pişirin, vanilyayı ekleyip soğutun ve toz krem şantiyle çırpın / Soğuyan eklerleri yandan kesip kremayı sıkma torbasıyla doldurun / Kremayı ısıtıp çikolatanın üstüne dökün, karıştırıp eklerlerin üstüne sürün / Buzdolabında 1 saat bekletip servis edin",
 "Ekler fırından erken çıkarsa söner; tamamen kuruyup hafifleşene kadar pişirin ve ilk 20 dakika kapağı açmayın."),
# ---------------- PRATİK (20 DK) ----------------
"Bisküvili muzlu pasta": (
 "2 paket kakaolu krem şanti, 1,5 su bardağı soğuk süt, 1 paket pötibör bisküvi (yaklaşık 175 gr), 1 su bardağı süt (bisküvi için), 3 muz, 2 yemek kaşığı fındık içi (iri çekilmiş)",
 "Krem şantiyi 1,5 su bardağı soğuk sütle mikserde 4 dakika sertleşene kadar çırpın / Bisküvileri tek tek süte batırıp hemen çıkararak 20x20 cm kare kabın dibine dizin / Üstüne kremanın üçte birini yayın, halka doğranmış muzun yarısını dizin / İkinci kat bisküviyi sütle ıslatıp dizin, kremanın üçte birini ve kalan muzu koyun / Son kat bisküviyi dizip kalan kremayla kaplayın, fındık serpin / Hemen servis edilebilir; buzdolabında 1 saat beklerse daha kolay dilimlenir",
 "Bisküviyi süte sadece batırıp çıkarın; bekletirseniz dağılır ve pasta lapa olur."),
"Kakaolu bisküvi topu": (
 "1 paket pötibör bisküvi (yaklaşık 175 gr), 100 gr tereyağı (oda sıcaklığında), 3 yemek kaşığı kakao, yarım su bardağı pudra şekeri, yarım su bardağı süt, yarım su bardağı ceviz içi (iri çekilmiş), 1 su bardağı Hindistan cevizi (bulamak için)",
 "Bisküvileri rondoda ya da poşette oklavayla toz haline getirin / Geniş kapta tereyağı, kakao ve pudra şekerini kaşıkla krema gibi olana kadar karıştırın / Bisküvi tozu ve cevizi ekleyin, sütü azar azar katarak elle şekil alan bir hamur yapın / Hamurdan ceviz büyüklüğünde parçalar alıp avuç içinde yuvarlayın / Topları Hindistan cevizine bulayıp tabağa dizin / Buzdolabında 15 dakika bekletip servis edin",
 "Sütü bir seferde dökmeyin; hamur ele yapışırsa topları yuvarlayamazsınız, bisküvi tozu ekleyerek düzeltin."),
"Fincanda kek (mikrodalga)": (
 "5 yumurta, 10 yemek kaşığı toz şeker, 10 yemek kaşığı süt, 5 yemek kaşığı sıvı yağ, 10 yemek kaşığı un, 5 yemek kaşığı kakao, 1 paket kabartma tozu, 1 paket vanilya, 5 tatlı kaşığı damla çikolata",
 "Büyük kapta yumurta ve şekeri tel çırpıcıyla 1 dakika çırpın / Süt ve yağı ekleyip karıştırın / Un, kakao, kabartma tozu ve vanilyayı ekleyin, topaksız olana kadar çırpın / Hamuru mikrodalgaya uygun 5 büyük kupaya yarısına kadar paylaştırın, her birine 1 tatlı kaşığı damla çikolata serpin / Kupaları tek tek mikrodalgada tam güçte 1,5-2 dakika pişirin; üstü kabarıp kuruyunca hazırdır / Kürdan batırın, kuru çıkmazsa 15 saniye daha pişirin / 1 dakika dinlendirip sıcak servis edin",
 "Kupayı yarıdan fazla doldurmayın, kek taşar; fazla pişirirseniz kauçuk gibi sertleşir."),
"Çikolatalı krep": (
 "Krep hamuru için: 3 yumurta, 2 su bardağı süt, 1,5 su bardağı un, 2 yemek kaşığı toz şeker, 2 yemek kaşığı sıvı yağ, 1 tutam tuz. İçi için: 10 yemek kaşığı fındık kreması, 2 muz, 2 yemek kaşığı fındık içi (iri çekilmiş), 1 yemek kaşığı tereyağı (tava için)",
 "Yumurta, süt, un, şeker, yağ ve tuzu tel çırpıcıyla topaksız akışkan bir hamur olana kadar çırpın / 22 cm yapışmaz tavayı orta ateşte ısıtıp kağıt havluyla çok az tereyağı sürün / Tavaya yarım kepçe hamur döküp tavayı çevirerek ince yayın / Kenarları kalkıp altı benekli kızarınca (yaklaşık 1 dakika) çevirin, diğer yüzünü 30 saniye pişirin / Tüm hamurla tekrarlayıp krepleri tabakta üst üste dizin / Her krebe 1 yemek kaşığı fındık kreması sürüp muz dilimleri koyun, dörde katlayın / Üstüne fındık serpip sıcak servis edin",
 "Hamuru 10 dakika dinlendirirseniz krepler yırtılmaz; tavaya yağı her seferinde çok az sürün."),
"Karamelli bisküvili kup": (
 "Karamel sos için: yarım su bardağı toz şeker, 100 ml sıvı krema, 1 yemek kaşığı tereyağı, 1 tutam tuz. Kreması için: 2 paket krem şanti, 1,5 su bardağı soğuk süt, 200 gr labne peyniri. Arası için: 1 paket karamelli bisküvi (yaklaşık 250 gr)",
 "Şekeri tencerede kısık ateşte karıştırmadan eritin, bal rengi olunca ocaktan alıp kremayı yavaşça ekleyin (köpürür) / Tekrar kısık ateşe alıp tereyağı ve tuzu ekleyin, pürüzsüz olana kadar 1 dakika karıştırıp soğumaya bırakın / Krem şantiyi soğuk sütle 4 dakika çırpın, labneyi ekleyip 1 dakika daha çırpın / Bisküvilerin çoğunu poşette elle iri kırın, birkaçını süs için ayırın / Kaselere sırayla bisküvi kırığı, krema ve 1 tatlı kaşığı karamel sos koyun / En üste karamel sos gezdirip bütün bisküvi oturtun, hemen ya da soğutarak servis edin",
 "Karameli acele edip yüksek ateşte yaparsanız yanar; acılaşan karamel bütün tatlıyı bozar."),
"Çikolata soslu meyve şişi": (
 "500 gr çilek, 2 muz, 2 kivi, 1 su bardağı üzüm (çekirdeksiz), 150 gr sütlü çikolata, 50 gr bitter çikolata, 50 ml sıvı krema, 2 yemek kaşığı fındık içi (çekilmiş), 15 adet ahşap şiş çubuğu",
 "Meyveleri yıkayıp kağıt havluyla iyice kurulayın / Çilekleri bütün bırakın, muz ve kiviyi 2 cm küp doğrayın / Meyveleri renk sırasıyla şiş çubuklarına dizin / Çikolataları doğrayıp kremayla birlikte ısıya dayanıklı kaba alın, kaynar su dolu tencerenin üstünde karıştırarak 5 dakika eritin / Şişleri servis tabağına dizip eritilmiş çikolatayı kaşıkla üstlerine gezdirin / Fındık serpin, çikolata donması için 5 dakika buzdolabında bekletip servis edin",
 "Meyveler ıslak kalırsa çikolata tutmaz; kurulamayı atlamayın."),
"Tavada karamelize elma (dondurmalı)": (
 "4 elma, 2 yemek kaşığı tereyağı, 4 yemek kaşığı esmer şeker (yoksa toz şeker), 1 tatlı kaşığı tarçın, 1 tatlı kaşığı limon suyu, yarım su bardağı ceviz içi (iri kırılmış), 5 top vanilyalı dondurma",
 "Elmaları soyup çekirdeklerini çıkarın, 8 dilim halinde kesip limon suyuyla harmanlayın / Geniş tavada tereyağını orta ateşte eritin / Elma dilimlerini tavaya dizip şekeri ve tarçını serpin / Ara ara çevirerek elmalar yumuşayıp kenarları karamel rengini alana kadar 8-10 dakika pişirin / Son 2 dakika cevizi ekleyip karıştırın / Sıcak elmaları tabaklara paylaştırıp yanına birer top dondurma koyun ve tavadaki sosu üstlerine gezdirin",
 "Ekşi yeşil elma kullanırsanız şekerle güzel dengelenir ve tavada dağılmaz."),
"Pandispanyalı meyveli kup": (
 "1 paket hazır pandispanya (yaklaşık 250 gr), 1 su bardağı portakal suyu, 2 paket krem şanti, 1,5 su bardağı soğuk süt, 1 paket vanilya, 300 gr çilek, 2 muz, 2 kivi",
 "Krem şantiyi soğuk süt ve vanilyayla mikserde 4 dakika sertleşene kadar çırpın / Pandispanyayı 2 cm küpler halinde doğrayın / Meyveleri küçük küp doğrayın, birkaç dilimi süs için ayırın / Kaselerin dibine bir avuç pandispanya koyup üstüne 2 yemek kaşığı portakal suyu gezdirin / Üstüne krema ve meyve koyup aynı sırayı bir kez daha tekrarlayın / En üste krema sıkıp ayırdığınız meyvelerle süsleyin ve hemen servis edin",
 "Portakal suyunu az az gezdirin; pandispanya sırılsıklam olursa kasenin dibinde su toplanır."),
# ---------------- MEYVELİ ----------------
"Meyveli tart": (
 "Hamuru için: 125 gr tereyağı (soğuk), 1 yumurta, yarım su bardağı pudra şekeri, 2 su bardağı un, 1 paket vanilya, 1 tutam tuz. Kreması için: 500 ml süt, yarım su bardağı toz şeker, 2 yemek kaşığı un, 2 yemek kaşığı mısır nişastası, 2 yumurta sarısı, 1 paket vanilya, 1 yemek kaşığı tereyağı. Üstü için: 250 gr çilek, 2 kivi, 1 muz, 1 su bardağı üzüm (çekirdeksiz), 1 paket pasta jölesi, 1 su bardağı su",
 "Soğuk tereyağını unla kum gibi ufalayın, pudra şekeri, vanilya, tuz ve yumurtayı ekleyip çabucak toparlayın, 30 dakika buzdolabında dinlendirin / Fırını 180 dereceye ısıtın, hamuru 24 cm tart kalıbına eşit yayın, tabanını çatalla delin / Üstüne yağlı kağıt ve kuru fasulye koyup orta rafta 15 dakika, sonra fasulyesiz 10 dakika altın rengi olana kadar pişirip soğutun / Krema için süt, şeker, un, nişasta ve yumurta sarılarını orta ateşte koyulaşana kadar pişirin, tereyağını ekleyip streç filmle örtüp soğutun / Soğuyan kremayı çırpıp tart tabanına yayın / Meyveleri dilimleyip kremanın üstüne halkalar halinde dizin / Pasta jölesini paketteki gibi suyla kaynatıp ılıtın, fırçayla meyvelerin üstüne sürün / Buzdolabında 2 saat soğutup dilimleyin",
 "Jöle meyveleri parlatır ve kararmasını önler; muz ve elma gibi kararan meyveleri mutlaka jöleyle kaplayın."),
"Vişneli kek": (
 "3 yumurta, 1 su bardağı toz şeker, 1 su bardağı süt, yarım su bardağı sıvı yağ, 2,5 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya, 2 su bardağı vişne (çekirdeği çıkarılmış), 1 yemek kaşığı un (vişne için), 2 yemek kaşığı pudra şekeri",
 "Fırını 180 dereceye ısıtın, 24 cm yuvarlak kalıbı yağlayıp unlayın / Vişnelerin suyunu süzdürüp 1 yemek kaşığı unla harmanlayın / Yumurta ve şekeri mikserle 5 dakika kabarana kadar çırpın / Süt ve yağı ekleyip çırpın, un, kabartma tozu ve vanilyayı eleyerek ekleyip karıştırın / Hamuru kalıba döküp vişneleri üstüne serpiştirin, hafifçe bastırın / Orta rafta 40-45 dakika pişirin, kürdan kuru çıkınca çıkarın (vişneye denk gelirse başka yerden deneyin) / Kalıpta 10 dakika bekletip çıkarın, soğuyunca pudra şekeri eleyin",
 "Vişnelerin suyunu iyice süzün; vişne suyu hamura karışırsa kekin içi mor ve hamurumsu olur."),
"Çilekli kup (kremalı)": (
 "500 gr çilek, 2 yemek kaşığı toz şeker, 1 paket krem şanti, 1 su bardağı soğuk süt, 200 gr labne peyniri, 1 paket vanilya, 1 paket pötibör bisküvi (yaklaşık 175 gr), 2 yemek kaşığı tereyağı (eritilmiş), birkaç yaprak nane",
 "Çileklerin yarısını küçük doğrayıp 2 yemek kaşığı şekerle harmanlayın, suyunu salması için 10 dakika bekletin / Bisküvileri poşette ufalayıp eritilmiş tereyağıyla karıştırın / Krem şantiyi soğuk sütle 4 dakika çırpın, labne ve vanilyayı ekleyip 1 dakika daha çırpın / Kaselerin dibine 2 yemek kaşığı bisküvili karışımı bastırın / Üstüne şekerli çilek ve kremayı kat kat koyun / En üste bütün çilek ve nane yaprağı koyup buzdolabında 1 saat soğutarak servis edin",
 "Çileği şekerle bekletmek kendi şurubunu çıkarır; ayrıca sos yapmaya gerek kalmaz."),
"Şeftalili crumble (kıtır kumlu hamurlu)": (
 "İçi için: 6 şeftali, 3 yemek kaşığı toz şeker, 1 tatlı kaşığı tarçın, 1 yemek kaşığı mısır nişastası, 1 tatlı kaşığı limon suyu. Kumlu hamuru için: 1 su bardağı un, yarım su bardağı yulaf ezmesi, yarım su bardağı esmer şeker (yoksa toz şeker), 100 gr tereyağı (soğuk ve küp), yarım su bardağı fındık içi (iri çekilmiş)",
 "Fırını 190 dereceye ısıtın / Şeftalileri soyup çekirdeğini çıkarın, dilimleyip şeker, tarçın, nişasta ve limon suyuyla harmanlayın / Şeftalileri 20x30 cm fırın kabına yayın / Un, yulaf, şeker ve soğuk tereyağını parmak uçlarınızla iri kırıntılar oluşana kadar ufalayın, fındığı katın / Kırıntıları şeftalilerin üstüne eşit serpin, bastırmayın / Orta rafta 30-35 dakika üstü altın rengi olup kenarlarda meyve suyu fokurdayana kadar pişirin / 10 dakika dinlendirip ılık servis edin; yanına dondurma ya da kaymak çok yakışır",
 "Tereyağı soğuk olmalı; ılık yağla yapılan kırıntı hamurlaşır ve fırında kıtır olmaz."),
"Meyveli beze (pavlova)": (
 "Bezesi için: 4 yumurta akı (oda sıcaklığında), 1 su bardağı toz şeker, 1 tatlı kaşığı mısır nişastası, 1 tatlı kaşığı limon suyu, 1 paket vanilya. Üstü için: 1 paket krem şanti, 1 su bardağı soğuk süt, 250 gr çilek, 2 kivi, 1 su bardağı yaban mersini (yoksa nar taneleri)",
 "Fırını 120 dereceye ısıtın, tepsiye yağlı kağıt serip üstüne 22 cm daire çizin / Yumurta aklarını tertemiz ve yağsız kapta mikserle köpük olana kadar çırpın / Şekeri kaşık kaşık ekleyerek 8-10 dakika parlak ve sert tepe oluşana kadar çırpın / Nişasta, limon suyu ve vanilyayı ekleyip spatulayla kısa karıştırın / Bezeyi çizili dairenin içine yayın, ortasını hafif çukur bırakın / Alt-orta rafta 1 saat 15 dakika pişirin, fırını kapatıp kapağı aralık şekilde beze içinde tamamen soğusun / Krem şantiyi soğuk sütle çırpıp bezenin ortasına yayın / Meyveleri dilimleyip üstüne dizin ve hemen servis edin",
 "Kaba tek damla yağ ya da sarı karışırsa aklar kabarmaz; şekeri bir seferde dökmeyin, kaşık kaşık ekleyin."),
"Elmalı milföy tatlısı": (
 "1 paket hazır kare milföy (10 adet), 4 elma (küçük küp), 4 yemek kaşığı toz şeker, 1 tatlı kaşığı tarçın, 1 yemek kaşığı tereyağı, yarım su bardağı ceviz içi (iri kırılmış), 1 yumurta sarısı, 2 yemek kaşığı pudra şekeri",
 "Tereyağını tavada eritip elmaları ekleyin, şeker ve tarçınla orta ateşte suyunu çekene kadar 8 dakika pişirin, cevizi katıp tamamen soğutun / Fırını 200 dereceye ısıtın, tepsiye yağlı kağıt serin / Milföyleri 5 dakika çözdürüp hafifçe açın / Her karenin ortasına 1 yemek kaşığı elmalı harç koyup üçgen şeklinde kapatın, kenarlarını çatalla bastırın / Üstlerine yumurta sarısı sürüp bıçakla 2 küçük çizik atın / Orta rafta 20 dakika kabarıp altın rengi olana kadar pişirin / Ilıyınca pudra şekeri eleyerek servis edin",
 "Harç sıcakken milföye koyarsanız hamurun yağı erir ve kat kat kabarmaz; harcı mutlaka soğutun."),
"Ananaslı ters kek": (
 "Tabanı için: 1 kutu dilim ananas konservesi (yaklaşık 560 gr), 3 yemek kaşığı tereyağı, 4 yemek kaşığı esmer şeker (yoksa toz şeker), 7 adet vişne (konserve ya da kurutulmuş). Keki için: 3 yumurta, 1 su bardağı toz şeker, yarım su bardağı ananas suyu (konserveden), yarım su bardağı sıvı yağ, 2 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya",
 "Fırını 175 dereceye ısıtın / 24 cm yuvarlak kalıbın tabanına eritilmiş tereyağını döküp esmer şekeri eşit serpin / Ananas dilimlerini tabana dizin, her dilimin ortasına birer vişne koyun / Yumurta ve şekeri mikserle 5 dakika kabarana kadar çırpın, ananas suyu ve yağı ekleyin / Un, kabartma tozu ve vanilyayı eleyerek ekleyip karıştırın, hamuru ananasların üstüne yavaşça dökün / Orta rafta 45-50 dakika pişirin, kürdan kuru çıkınca çıkarın / 5 dakika bekletip kalıbın üstüne servis tabağını kapatın ve ters çevirerek keki çıkarın",
 "Keki ters çevirmek için çok bekletmeyin; karamel soğuyup sertleşirse ananaslar kalıba yapışır."),
"Orman meyveli muffin": (
 "2 yumurta, 1 su bardağı toz şeker, 1 su bardağı yoğurt, yarım su bardağı sıvı yağ, 1 limonun rendelenmiş kabuğu, 2 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya, 1,5 su bardağı dondurulmuş orman meyvesi (yoksa yaban mersini), 1 yemek kaşığı un (meyve için)",
 "Fırını 180 dereceye ısıtın, 12'li muffin kalıbına kağıt kapsül yerleştirin / Yumurta ve şekeri 3 dakika çırpın, yoğurt, yağ ve limon kabuğunu ekleyin / Un, kabartma tozu ve vanilyayı ekleyip kaşıkla sadece karışana kadar karıştırın / Dondurulmuş meyveleri çözdürmeden 1 yemek kaşığı unla harmanlayıp hamura katın / Hamuru kapsüllerin üçte ikisine kadar doldurun / Orta rafta 22-25 dakika pişirin, kürdan kuru çıkınca çıkarın / Kalıpta 5 dakika bekletip tel ızgarada soğutun",
 "Meyveyi dondurulmuş halde katın; çözülürse suyu hamuru mora boyar ve muffin ıslak kalır."),
# ---------------- SOĞUK / DONDURMALI ----------------
"Makinesiz vanilyalı dondurma": (
 "2 paket krem şanti, 1 su bardağı soğuk süt, 1 kutu şekerli koyulaştırılmış süt (yaklaşık 397 gr), 1 paket vanilya, 200 ml sıvı krema, 2 yemek kaşığı Antep fıstığı (çekilmiş)",
 "Krem şanti, soğuk süt ve sıvı kremayı geniş kapta mikserle 5 dakika sert tepe oluşana kadar çırpın / Şekerli koyulaştırılmış süt ve vanilyayı ekleyip 1 dakika daha çırpın / Karışımı kapaklı plastik saklama kabına aktarın / Dondurucuya koyun, ilk 2 saat boyunca her 30 dakikada bir çatalla karıştırın / Toplam 6 saat ya da bir gece dondurun / Servisten 10 dakika önce dışarı alıp kaşıkla top yapın, fıstık serpin",
 "İlk saatlerde karıştırmak buz kristallerini kırar; dondurma pürüzsüz ve kremsi olur."),
"Dondurmalı bisküvili pasta": (
 "1 litre vanilyalı dondurma, 1 litre kakaolu dondurma, 2 paket kakaolu bisküvi (yaklaşık 350 gr), 1 su bardağı soğuk süt, 100 gr bitter çikolata, 100 ml sıvı krema, 2 yemek kaşığı fındık içi (iri çekilmiş)",
 "24 cm baton kalıbının içine kenarlardan taşacak şekilde streç film serin / Dondurmaları 10 dakika dışarıda bekleterek kaşıkla sürülebilir hale getirin / Bisküvileri süte batırıp hemen çıkararak kalıbın tabanına dizin / Üstüne vanilyalı dondurmayı yayın, ikinci kat bisküviyi dizin, kakaolu dondurmayı yayın ve son kat bisküviyle kapatın / Streç filmle örtüp dondurucuda en az 4 saat dondurun / Kremayı ısıtıp çikolatayı eritin, ılık kıvama gelene kadar bekletin / Pastayı kalıptan ters çevirip çıkarın, çikolata sosu üstüne dökün, fındık serpin ve hemen dilimleyin",
 "Dondurmayı tamamen eritmeyin; erimiş dondurma tekrar donunca buzlanır ve kumlu olur."),
"Limonlu buzluk tatlısı": (
 "1 paket yulaflı bisküvi (yaklaşık 250 gr), 75 gr tereyağı (eritilmiş), 1 kutu şekerli koyulaştırılmış süt (yaklaşık 397 gr), 2 limonun suyu, 2 limonun rendelenmiş kabuğu, 1 paket krem şanti, 1 su bardağı soğuk süt",
 "Bisküvileri ufalayıp eritilmiş tereyağıyla karıştırın, 20x20 cm kare kabın tabanına bastırarak yayın / Krem şantiyi soğuk sütle mikserde 4 dakika sertleşene kadar çırpın / Şekerli koyulaştırılmış süt, limon suyu ve kabuğunu ekleyip 1 dakika daha çırpın / Kremayı bisküvi tabanın üstüne yayıp düzleyin / Streç filmle örtüp dondurucuda en az 4 saat dondurun / Servisten 10 dakika önce çıkarıp sıcak suya batırılmış bıçakla kare dilimleyin",
 "Limon suyu şekerli sütü koyulaştırır; taze sıkılmış limon kullanın, hazır limon sosu acı tat bırakır."),
"Çikolatalı mus": (
 "200 gr bitter çikolata, 3 yumurta (sarısı ve akı ayrılmış), 2 yemek kaşığı toz şeker, 250 ml sıvı krema (soğuk), 1 tutam tuz, 1 tatlı kaşığı kakao (üstü için)",
 "Çikolatayı doğrayıp kaynar su dolu tencerenin üstünde ısıya dayanıklı kapta eritin, 5 dakika ılıtın / Yumurta sarılarını teker teker ılık çikolataya ekleyip karıştırın / Soğuk kremayı ayrı kapta mikserle yumuşak tepe oluşana kadar çırpın / Yumurta aklarını tuzla köpük olana kadar çırpın, şekeri azar azar ekleyip parlak ve sert olana kadar çırpın / Kremayı çikolataya spatulayla alttan üste karıştırarak katın, sonra yumurta aklarını iki seferde aynı şekilde katın / Musu kaselere paylaştırıp buzdolabında en az 3 saat soğutun / Servis ederken kakao eleyin",
 "Aklarla kremayı karıştırırken çırpmayın, spatulayla alttan üste katlayın; hava kaçarsa mus hafif olmaz. Çiğ yumurta kullanıldığı için yumurtalar taze olmalı."),
"Çilekli sorbe": (
 "750 gr çilek (yoksa dondurulmuş çilek), 1 su bardağı toz şeker, 1 su bardağı su, 1 limonun suyu, birkaç yaprak nane",
 "Şeker ve suyu küçük tencerede kaynatıp şeker eriyince 2 dakika daha kaynatın, tamamen soğutun / Çilekleri yıkayıp saplarını alın, blenderda püre haline getirin / Çilek püresi, soğuk şurup ve limon suyunu karıştırın / Karışımı geniş ve sığ bir kaba döküp dondurucuya koyun / 4 saat boyunca her 45 dakikada bir çatalla kazıyarak karıştırın / Servis ederken kaşıkla kazıyıp kaselere alın, nane yaprağıyla süsleyin",
 "Şurubu mutlaka soğutun; sıcak şurup çileğin rengini ve taze tadını öldürür."),
"Meyveli buz çubuğu (ev yapımı)": (
 "2 su bardağı karpuz (çekirdeksiz küp), 1 su bardağı çilek, 2 kivi, 1 su bardağı vişne suyu (yoksa portakal suyu), 2 yemek kaşığı bal, 10 adet buz çubuğu kalıbı ve çubuğu",
 "Karpuzu blenderda püre yapıp 1 yemek kaşığı balla karıştırın / Çileği ayrı püre yapıp vişne suyu ve kalan balla karıştırın / Kiviyi soyup ince halka doğrayın / Buz kalıplarının kenarlarına birer kivi dilimi yapıştırın / Kalıpları yarısına kadar karpuz püresiyle doldurup dondurucuda 1 saat dondurun / Üstüne çilekli karışımı döküp çubukları batırın, en az 5 saat daha dondurun / Çıkarırken kalıbı 10 saniye ılık suya tutun",
 "Katları ayrı dondurursanız renkler karışmaz; ilk katı yarı donunca ikincisini dökün."),
"Fındıklı semifreddo": (
 "4 yumurta (sarısı ve akı ayrılmış), 1 su bardağı pudra şekeri, 400 ml sıvı krema (soğuk), 1 paket vanilya, 1 su bardağı fındık içi (kavrulmuş ve iri çekilmiş), 100 gr sütlü çikolata (doğranmış), 1 tutam tuz",
 "24 cm baton kalıbının içine kenarlardan taşacak şekilde streç film serin / Yumurta sarılarını pudra şekerinin yarısıyla rengi açılıp koyulaşana kadar 5 dakika çırpın / Kremayı vanilyayla yumuşak tepe oluşana kadar ayrı kapta çırpın / Yumurta aklarını tuzla köpürtüp kalan pudra şekerini ekleyerek sert olana kadar çırpın / Sarılı karışıma önce kremayı, sonra akları spatulayla alttan üste katlayarak karıştırın / Fındık ve çikolatayı katıp kalıba dökün, streç filmle örtün / Dondurucuda en az 6 saat dondurun, servisten 10 dakika önce çıkarıp dilimleyin",
 "Fındığı mutlaka kavurun; çiğ fındık dondurulunca tatsız kalır. Çiğ yumurta kullanıldığı için yumurtalar taze olmalı."),
"Dondurmalı sandviç kurabiye": (
 "Kurabiyesi için: 125 gr tereyağı (oda sıcaklığında), yarım su bardağı toz şeker, yarım su bardağı esmer şeker (yoksa toz şeker), 1 yumurta, 1 paket vanilya, 2 su bardağı un, 2 yemek kaşığı kakao, 1 çay kaşığı kabartma tozu, 100 gr damla çikolata. Arası için: 1 litre vanilyalı dondurma",
 "Tereyağı ve şekerleri krema gibi olana kadar karıştırın, yumurta ve vanilyayı ekleyin / Un, kakao ve kabartma tozunu ekleyip karıştırın, damla çikolatayı katın / Fırını 180 dereceye ısıtın, tepsiye yağlı kağıt serin / Hamurdan 20 eşit parça alıp top yapın, avuçla bastırıp tepsiye 5 cm ara ile dizin / Orta rafta 10-12 dakika pişirin, kenarları sertleşip ortası hafif yumuşakken çıkarın ve tamamen soğutun / Dondurmayı 5 dakika dışarıda yumuşatın, bir kurabiyenin üstüne 1 top dondurma koyup ikinci kurabiyeyle bastırarak kapatın / Her sandviçi streç filme sarıp dondurucuda en az 2 saat dondurun",
 "Kurabiyeleri fazla pişirmeyin; dondurucuda daha da sertleşir, yumuşak pişirilmiş kurabiye ısırırken dağılmaz."),
# ---------------- ÇAY SAATİ (TUZLU-TATLI) ----------------
"Dereotlu peynirli açma": (
 "Hamuru için: 1 su bardağı ılık süt, yarım su bardağı ılık su, yarım su bardağı sıvı yağ, 1 yumurta (akı hamura sarısı üstüne), 1 paket kuru maya, 1 yemek kaşığı toz şeker, 1 tatlı kaşığı tuz, 4,5 su bardağı un, 75 gr tereyağı (yumuşak). İçi için: 200 gr beyaz peynir, yarım demet dereotu. Üstü için: 1 yemek kaşığı süt, 1 yemek kaşığı çörek otu",
 "Ilık süt, su, yağ, yumurta akı, maya ve şekeri karıştırın, unu ve tuzu azar azar ekleyip ele yapışmayan yumuşak hamur yoğurun / Üstünü örtüp ılık yerde 1 saat iki katına çıkana kadar mayalandırın / Peyniri ezip ince kıyılmış dereotuyla karıştırın / Hamuru 15 bezeye bölün, her bezeyi 25 cm uzunluğunda açıp üstüne tereyağı sürün / Kenarına peynirli harç koyup rulo yapın, iki ucunu birleştirerek halka yapın / Yağlı kağıt serili tepsiye dizip 20 dakika daha mayalandırın, fırını 180 dereceye ısıtın / Yumurta sarısını sütle çırpıp üstlerine sürün, çörek otu serpin / Orta rafta 25-30 dakika üstleri altın rengi olana kadar pişirin",
 "Maya ılık sıvıda çalışır, sıcakta ölür; elinizi yakmayan ılıklıkta süt kullanın."),
"Pizza poğaça (sucuklu)": (
 "Hamuru için: 1 su bardağı ılık süt, yarım su bardağı ılık su, yarım su bardağı sıvı yağ, 1 paket kuru maya, 1 tatlı kaşığı toz şeker, 1 tatlı kaşığı tuz, 4 su bardağı un. İçi için: 150 gr dana sucuk (küçük küp), 1 su bardağı kaşar (rendelenmiş), 1 kapya biber (küçük küp), 10 adet yeşil zeytin (doğranmış), 1 yemek kaşığı domates salçası, 1 çay kaşığı kekik. Üstü için: 1 yumurta sarısı, yarım su bardağı kaşar (rendelenmiş)",
 "Ilık süt, su, yağ, maya ve şekeri karıştırın, unu ve tuzu ekleyip yumuşak hamur yoğurun, 45 dakika mayalandırın / Sucuk, kaşar, biber, zeytin, salça ve kekiği kapta karıştırın / Mayalanan hamuru 15 bezeye bölün, her birini avuçta açıp ortasına 1 yemek kaşığı harç koyun / Kenarlarını toplayıp yuvarlak kapatın, ağzı alta gelecek şekilde yağlı kağıt serili tepsiye dizin / 15 dakika daha mayalandırın, fırını 180 dereceye ısıtın / Üstlerine yumurta sarısı sürüp kaşar serpin / Orta rafta 25 dakika üstleri kızarana kadar pişirin",
 "Harca salçayı az koyun; fazla salça hamuru ıslatır ve poğaçanın altı pişmez."),
"Kıymalı milföy": (
 "1 paket hazır kare milföy (15 adet), 300 gr dana kıyma, 1 soğan (küçük doğranmış), 1 yemek kaşığı sıvı yağ, 1 yemek kaşığı domates salçası, 1 çay kaşığı pul biber, yarım demet maydanoz, 1 yumurta sarısı, 1 yemek kaşığı susam, tuz, karabiber",
 "Tavada yağı ısıtıp soğanı orta ateşte pembeleşene kadar 4 dakika kavurun / Kıymayı ekleyip suyunu salıp çekene kadar 8 dakika kavurun, salça, pul biber, tuz ve karabiberi ekleyin / Ocaktan alıp maydanozu karıştırın ve harcı tamamen soğutun / Fırını 200 dereceye ısıtın, milföyleri 5 dakika çözdürün / Her karenin ortasına 1 yemek kaşığı harç koyup üçgen şeklinde kapatın, kenarlarını çatalla bastırın / Yağlı kağıt serili tepsiye dizip yumurta sarısı sürün ve susam serpin / Orta rafta 20-25 dakika kabarıp altın rengi olana kadar pişirin",
 "Milföy hamuru soğukken çalışılır; ısınıp yumuşarsa 5 dakika buzdolabına koyun, yoksa kat kat kabarmaz."),
"Ispanaklı peynirli muska börek": (
 "4 adet hazır yufka, 500 gr ıspanak, 1 soğan (küçük doğranmış), 200 gr beyaz peynir, 2 yemek kaşığı sıvı yağ (harç için). Sosu için: 1 yumurta, 1 su bardağı süt, yarım su bardağı sıvı yağ. Üstü için: 1 yumurta sarısı, 1 yemek kaşığı çörek otu, tuz, karabiber",
 "Ispanağı yıkayıp ince doğrayın, soğanı 2 yemek kaşığı yağda 4 dakika kavurup ıspanağı ekleyin ve sönene kadar 5 dakika pişirin / Suyunu süzüp soğutun, ezilmiş peynir, tuz ve karabiberle karıştırın / Yumurta, süt ve yağı çırparak sosu hazırlayın / Her yufkayı 5 uzun şeride kesin, şeridin her yerine sos sürün / Şeridin ucuna 1 yemek kaşığı harç koyup üçgen şeklinde katlayarak muska yapın / Fırını 180 dereceye ısıtıp muskaları yağlı kağıt serili tepsiye dizin, üstlerine yumurta sarısı sürüp çörek otu serpin / Orta rafta 25-30 dakika altın rengi olana kadar pişirin",
 "Ispanağın suyunu iyice süzün; sulu harç yufkayı yumuşatır ve muska fırında açılır."),
"Susamlı çubuk kraker": (
 "125 gr tereyağı (oda sıcaklığında), yarım su bardağı sıvı yağ, 1 su bardağı yoğurt, 1 yumurta (akı hamura sarısı üstüne), 1 paket kabartma tozu, 1 tatlı kaşığı tuz, 1 tatlı kaşığı toz şeker, 3,5 su bardağı un, 1 tatlı kaşığı kırmızı toz biber. Üstü için: 3 yemek kaşığı susam, 1 yemek kaşığı çörek otu",
 "Tereyağı, sıvı yağ, yoğurt, yumurta akı, kabartma tozu, tuz, şeker ve toz biberi kapta karıştırın / Unu azar azar ekleyip ele yapışmayan yumuşak hamur yoğurun / Fırını 180 dereceye ısıtın, tepsiye yağlı kağıt serin / Hamurdan fındık büyüklüğünde parçalar alıp tezgahta elinizle 12 cm uzunluğunda ince çubuklar haline yuvarlayın / Çubukları tepsiye dizip üstlerine yumurta sarısı sürün, susam ve çörek otu serpin / Orta rafta 20-25 dakika çubuklar sertleşip altın rengi olana kadar pişirin / Tepside soğutun; soğudukça çıtırlaşır",
 "Çubukları ince ve eşit kalınlıkta yuvarlayın; kalın olanlar içi pişmeden dışı yanar."),
"Çay simidi (ev usulü)": (
 "Hamuru için: 125 gr tereyağı (oda sıcaklığında), yarım su bardağı sıvı yağ, 1 su bardağı yoğurt, 1 yumurta, 1 paket kabartma tozu, 1 tatlı kaşığı tuz, 1 yemek kaşığı toz şeker, 4 su bardağı un. Üstü için: 3 yemek kaşığı üzüm pekmezi, 3 yemek kaşığı su, 1 su bardağı susam",
 "Tereyağı, yağ, yoğurt, yumurta, kabartma tozu, tuz ve şekeri karıştırın, unu azar azar ekleyip ele yapışmayan yumuşak hamur yoğurun / Fırını 180 dereceye ısıtın, tepsiye yağlı kağıt serin / Hamurdan ceviz büyüklüğünde parçalar alıp 15 cm uzunluğunda çubuk yapın, ikiye katlayıp burarak halka şeklinde birleştirin / Pekmezi suyla açın, susamı ayrı bir tabağa yayın / Her simidi önce pekmezli suya batırın, sonra susama bulayıp tepsiye dizin / Orta rafta 25 dakika koyu kızıl renk alana kadar pişirin",
 "Pekmez simide hem rengini hem kokusunu verir; pekmezsiz yaparsanız solgun kalır."),
"Zeytinli tuzlu kek": (
 "3 yumurta, 1 su bardağı süt, yarım su bardağı zeytinyağı, 1 su bardağı çekirdeksiz siyah zeytin (halka doğranmış), 150 gr beyaz peynir (ufalanmış), 1 kapya biber (küçük küp), yarım demet dereotu, 2 su bardağı un, 1 paket kabartma tozu, 1 tatlı kaşığı kekik, karabiber",
 "Fırını 180 dereceye ısıtın, 24 cm baton kek kalıbını yağlayıp unlayın / Yumurta, süt ve zeytinyağını tel çırpıcıyla 1 dakika çırpın / Un ve kabartma tozunu eleyerek ekleyip topaksız karıştırın / Zeytin, peynir, biber, ince kıyılmış dereotu, kekik ve karabiberi 1 yemek kaşığı unla harmanlayıp hamura katın / Hamuru kalıba döküp düzleyin / Orta rafta 40-45 dakika üstü altın rengi olana kadar pişirin, kürdan batırıp kuru çıkarsa hazırdır / Kalıpta 10 dakika bekletip çıkarın, ılık dilimleyerek servis edin",
 "Peynir ve zeytin zaten tuzlu olduğu için hamura tuz koymayın."),
"Kaşarlı patatesli poğaça": (
 "Hamuru için: 1 su bardağı yoğurt, 1 su bardağı sıvı yağ, 1 yumurta (akı hamura sarısı üstüne), 1 paket kabartma tozu, 1 tatlı kaşığı tuz, 3,5 su bardağı un. İçi için: 3 patates (haşlanmış ve ezilmiş), 1 su bardağı kaşar (rendelenmiş), 1 çay kaşığı pul biber, yarım demet maydanoz, karabiber. Üstü için: 1 yemek kaşığı susam",
 "Patatesleri haşlayıp ezin, kaşar, pul biber, ince kıyılmış maydanoz ve karabiberle karıştırıp soğutun / Yoğurt, yağ, yumurta akı, kabartma tozu ve tuzu karıştırın / Unu azar azar ekleyip ele yapışmayan yumuşak hamur yoğurun, 10 dakika dinlendirin / Fırını 180 dereceye ısıtın, tepsiye yağlı kağıt serin / Hamuru 15 bezeye bölün, avuçta açıp ortasına 1 yemek kaşığı harç koyun ve yarım ay şeklinde kapatın / Tepsiye dizip üstlerine yumurta sarısı sürün, susam serpin / Orta rafta 25-30 dakika altları ve üstleri kızarana kadar pişirin",
 "Hamura un fazla kaçarsa poğaça kuru olur; ele yapışmadığı an un eklemeyi bırakın."),
"Peynirli pişi": (
 "Hamuru için: 1 su bardağı ılık süt, 1 su bardağı ılık su, 1 paket kuru maya, 1 tatlı kaşığı toz şeker, 1 tatlı kaşığı tuz, 4 su bardağı un, 2 yemek kaşığı sıvı yağ. İçi için: 200 gr beyaz peynir, yarım demet maydanoz. Kızartmak için: 2 su bardağı sıvı yağ",
 "Ilık süt, su, maya ve şekeri karıştırıp 5 dakika bekletin, unu, tuzu ve yağı ekleyip yumuşak ve hafif yapışkan hamur yoğurun / Üstünü örtüp ılık yerde 40 dakika mayalandırın / Peyniri ezip ince kıyılmış maydanozla karıştırın / Yağlanmış elle hamurdan mandalina büyüklüğünde parçalar alıp avuçta açın, ortasına peynir koyup kapatın ve elinizle bastırarak yassılaştırın / Derin tavada yağı orta ateşte ısıtın; bir tutam hamur atınca hemen yüzeye çıkıyorsa yağ hazırdır / Pişileri iki yüzü altın rengi olana kadar her yüzünü 1,5-2 dakika kızartın / Kağıt havlu serili tabağa alıp sıcak servis edin",
 "Yağ çok kızgın olursa dışı yanar içi çiğ kalır; orta ateşte sabırla kızartın."),
"Tarçınlı rulo çörek": (
 "Hamuru için: 1 su bardağı ılık süt, 1 paket kuru maya, yarım su bardağı toz şeker, 1 yumurta, 75 gr tereyağı (eritilmiş), 1 çay kaşığı tuz, 4 su bardağı un. İçi için: 75 gr tereyağı (yumuşak), yarım su bardağı esmer şeker (yoksa toz şeker), 1 yemek kaşığı tarçın, yarım su bardağı ceviz içi (çekilmiş). Üstü için: 1 su bardağı pudra şekeri, 2 yemek kaşığı süt",
 "Ilık süt, maya ve şekeri karıştırıp 5 dakika bekletin, yumurta, eritilmiş tereyağı ve tuzu ekleyin / Unu azar azar katıp yumuşak hamur yoğurun, üstünü örtüp ılık yerde 1 saat mayalandırın / Hamuru 30x40 cm dikdörtgen açıp üstüne yumuşak tereyağı sürün, şeker, tarçın ve cevizi eşit serpin / Uzun kenarından sıkıca rulo yapın, 12 eşit dilime kesin / Dilimleri yağlanmış 25x35 cm tepsiye aralıklı dizin, 25 dakika daha mayalandırın / Fırını 180 dereceye ısıtıp orta rafta 25 dakika üstleri altın rengi olana kadar pişirin / Pudra şekeri ve sütü karıştırıp ılık çöreklerin üstüne gezdirin",
 "Ruloyu bıçakla değil, altından geçirilen sağlam bir iple sıkıştırarak keserseniz dilimler ezilmez."),
# ---------------- BAYRAM VE ÖZEL GÜN ----------------
"Bayram kurabiyesi (cevizli)": (
 "250 gr tereyağı (oda sıcaklığında), 1 su bardağı pudra şekeri, 1 yumurta, 1 paket vanilya, 1 paket kabartma tozu, 1 su bardağı ceviz içi (ince çekilmiş), 3,5 su bardağı un. Üstü için: 1 yumurta sarısı, 35 adet yarım ceviz içi",
 "Tereyağı ve pudra şekerini krema kıvamına gelene kadar 3 dakika karıştırın / Yumurta ve vanilyayı ekleyin, kabartma tozu ve cevizi katın / Unu azar azar ekleyerek ele yapışmayan yumuşak hamur yoğurun / Fırını 170 dereceye ısıtın, tepsiye yağlı kağıt serin / Ceviz büyüklüğünde parçalar alıp yuvarlayın, tepsiye dizip ortalarına başparmakla hafif bastırın / Üstlerine yumurta sarısı sürüp her birine yarım ceviz oturtun / Orta rafta 18-20 dakika altları açık kahve olana kadar pişirin / Tepside tamamen soğutup kapaklı kutuda saklayın",
 "Kurabiyeler fırından yumuşak çıkar, soğuyunca sertleşir; kızarmasını beklerseniz fazla pişer."),
"Lokumlu kurabiye": (
 "Hamuru için: 250 gr tereyağı (oda sıcaklığında), yarım su bardağı pudra şekeri, 1 yumurta, 1 paket vanilya, 1 paket kabartma tozu, 3,5 su bardağı un. İçi için: 300 gr sade ya da güllü lokum (küçük küp), yarım su bardağı ceviz içi (iri kırılmış). Üstü için: 1 su bardağı pudra şekeri",
 "Tereyağı ve pudra şekerini krema gibi olana kadar karıştırın, yumurta ve vanilyayı ekleyin / Kabartma tozu ve unu azar azar katıp ele yapışmayan yumuşak hamur yoğurun / Fırını 170 dereceye ısıtın, tepsiye yağlı kağıt serin / Hamurdan ceviz büyüklüğünde parçalar alıp avuçta yassılaştırın, ortasına 1 küp lokum ve birkaç parça ceviz koyun / Kenarlarını kapatıp hilal ya da yuvarlak şekil verin, tepsiye dizin / Orta rafta 18-20 dakika altları hafif kızarana kadar pişirin, üstleri beyaz kalsın / Ilık kurabiyeleri pudra şekerine bulayın, soğuyunca bir kez daha bulayın",
 "Lokumu hamurun tam içine kapatın; dışarıda kalan lokum fırında erir ve tepsiye yapışır."),
"Kandil simidi": (
 "125 gr tereyağı (oda sıcaklığında), yarım su bardağı sıvı yağ, 1 yumurta (akı hamura sarısı üstüne), yarım su bardağı süt, yarım su bardağı toz şeker, 1 paket kabartma tozu, 1 paket vanilya, 1 tatlı kaşığı mahlep, 1 çay kaşığı tuz, 4 su bardağı un. Üstü için: 1 yumurta sarısı, 1 yemek kaşığı süt, 1 su bardağı susam",
 "Tereyağı, yağ, yumurta akı, süt ve şekeri karıştırın / Kabartma tozu, vanilya, mahlep ve tuzu ekleyin, unu azar azar katıp ele yapışmayan yumuşak hamur yoğurun / Fırını 180 dereceye ısıtın, tepsiye yağlı kağıt serin / Hamurdan ceviz büyüklüğünde parçalar alıp 15 cm uzunluğunda çubuk yapın, uçlarını birleştirerek halka yapın / Yumurta sarısını sütle çırpıp simitlerin üstüne sürün, susama bastırıp tepsiye dizin / Orta rafta 20-25 dakika altın rengi olana kadar pişirin / Tepside soğutun; kapaklı kutuda 1 hafta taze kalır",
 "Mahlep kandil simidine o bildik kokuyu verir; atlamayın ama fazla koyarsanız acılaşır."),
"Doğum günü pastası (meyveli)": (
 "Keki için: 5 yumurta, 1 su bardağı toz şeker, yarım su bardağı süt, yarım su bardağı sıvı yağ, 2 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya. Kreması için: 750 ml süt, 1 su bardağı toz şeker, 3 yemek kaşığı un, 3 yemek kaşığı mısır nişastası, 2 yumurta sarısı, 1 paket vanilya, 3 paket krem şanti, 1,5 su bardağı soğuk süt. Arası ve üstü için: 300 gr çilek, 3 muz, 2 kivi, 1,5 su bardağı süt (ıslatmak için), 2 yemek kaşığı renkli şeker süs",
 "Fırını 170 dereceye ısıtın, 26 cm yuvarlak kalıbın tabanına yağlı kağıt serin / Yumurta ve şekeri mikserle hacmi iki katına çıkana kadar 7 dakika çırpın, süt ve yağı ekleyin / Un, kabartma tozu ve vanilyayı eleyerek katıp spatulayla karıştırın, kalıba dökün / Orta rafta 35-40 dakika pişirin, kürdan kuru çıkınca çıkarın ve tamamen soğutun / Krema için süt, şeker, un, nişasta ve yumurta sarılarını koyulaşana kadar pişirip soğutun, krem şantiyi soğuk sütle çırpıp kremaya ekleyin / Keki yatay olarak üç kata bölün, her katı yarım su bardağı sütle ıslatın / Her katın arasına krema ve doğranmış meyve koyup katları üst üste dizin / Pastanın tamamını kremayla kaplayın, üstünü meyvelerle ve renkli şekerle süsleyin / Buzdolabında en az 4 saat dinlendirip mumları dikin",
 "Pastayı bir gün önceden hazırlarsanız katlar kremayı çeker ve dilimler düzgün kesilir; meyveyi kararmaması için süslemeyi servis günü yapın."),
"Kütük pasta (çikolatalı)": (
 "Keki için: 5 yumurta, 1 su bardağı toz şeker, 3 yemek kaşığı süt, 1 su bardağı un, 2 yemek kaşığı kakao, 1 paket kabartma tozu, 1 paket vanilya. Arası için: 1 paket krem şanti, 1 su bardağı soğuk süt, 2 muz. Üstü için: 200 gr bitter çikolata, 200 ml sıvı krema, 1 yemek kaşığı pudra şekeri",
 "Fırını 180 dereceye ısıtın, 30x40 cm fırın tepsisine yağlı kağıt serin / Yumurta ve şekeri mikserle hacmi üç katına çıkana kadar 8 dakika çırpın, sütü ekleyin / Un, kakao, kabartma tozu ve vanilyayı eleyerek ekleyip spatulayla alttan üste karıştırın / Hamuru tepsiye eşit yayıp orta rafta 10-12 dakika pişirin; dokununca geri geliyorsa hazırdır / Sıcak keki temiz bir mutfak bezinin üstüne ters çevirin, kağıdı soyup bezle birlikte rulo yapın ve soğumaya bırakın / Krem şantiyi soğuk sütle çırpın, ruloyu açıp kremayı sürün, muzları uzun kenara dizip tekrar sıkıca rulo yapın / Kremayı ısıtıp çikolatayı eritin, ılıyınca ruloyu kaplayın ve çatalla kütük çizgileri çizin / Buzdolabında 2 saat bekletip üstüne pudra şekeri eleyerek kar görüntüsü verin",
 "Keki sıcakken rulo yapın; soğuduktan sonra sarmaya çalışırsanız çatlar."),
"Fıstıklı beyaz çikolatalı pasta": (
 "Keki için: 4 yumurta, 1 su bardağı toz şeker, yarım su bardağı süt, yarım su bardağı sıvı yağ, yarım su bardağı Antep fıstığı (toz), 1,5 su bardağı un, 1 paket kabartma tozu, 1 paket vanilya. Kreması için: 500 ml süt, yarım su bardağı toz şeker, 2 yemek kaşığı un, 2 yemek kaşığı mısır nişastası, 1 yumurta sarısı, 150 gr beyaz çikolata, 2 paket krem şanti, 1 su bardağı soğuk süt. Üstü için: 1 su bardağı Antep fıstığı (toz), 1 su bardağı süt (ıslatmak için), 50 gr beyaz çikolata (rendelenmiş)",
 "Fırını 170 dereceye ısıtın, 24 cm yuvarlak kalıbın tabanına yağlı kağıt serin / Yumurta ve şekeri 6 dakika çırpın, süt ve yağı ekleyin, fıstık, un, kabartma tozu ve vanilyayı katıp spatulayla karıştırın / Kalıba döküp orta rafta 30-35 dakika pişirin, kürdan kuru çıkınca çıkarın ve tamamen soğutun / Krema için süt, şeker, un, nişasta ve yumurta sarısını koyulaşana kadar pişirin, ocaktan alıp beyaz çikolatayı eritin ve soğutun / Krem şantiyi soğuk sütle çırpıp soğuyan kremaya ekleyin, 2 dakika çırpın / Keki ikiye kesip alt katı sütle ıslatın, kremanın yarısını yayın ve yarım su bardağı toz fıstık serpin / Üst katı kapatıp ıslatın, pastayı kalan kremayla kaplayın / Yanlarına ve üstüne toz fıstık bastırın, rendelenmiş beyaz çikolata serpin / Buzdolabında en az 4 saat dinlendirin",
 "Toz fıstığı kendiniz çekecekseniz rondoyu kısa kısa çalıştırın; uzun çekerseniz fıstık yağ salar ve ezme olur."),
"Ay çöreği": (
 "Hamuru için: 1 su bardağı ılık süt, 1 paket kuru maya, yarım su bardağı toz şeker, 1 yumurta (akı hamura sarısı üstüne), 75 gr tereyağı (eritilmiş), yarım su bardağı sıvı yağ, 1 çay kaşığı tuz, 1 tatlı kaşığı mahlep, 4,5 su bardağı un. İçi için: 1,5 su bardağı ceviz içi (çekilmiş), yarım su bardağı toz şeker, 1 yemek kaşığı tarçın, 2 yemek kaşığı kakao, 3 yemek kaşığı süt. Üstü için: 1 yemek kaşığı süt, 2 yemek kaşığı susam",
 "Ilık süt, maya ve şekeri karıştırıp 5 dakika bekletin, yumurta akı, tereyağı, yağ, tuz ve mahlebi ekleyin / Unu azar azar katıp yumuşak hamur yoğurun, üstünü örtüp ılık yerde 1 saat mayalandırın / Ceviz, şeker, tarçın, kakao ve sütü karıştırıp sürülebilir bir iç harç hazırlayın / Hamuru 12 bezeye bölün, her birini 20 cm oval açıp üstüne 1 yemek kaşığı harç yayın / Uzun kenardan rulo yapıp iki ucunu birleştirerek hilal şekli verin, dış kenarına bıçakla 4-5 çentik atın / Yağlı kağıt serili tepsiye dizip 20 dakika daha mayalandırın, fırını 180 dereceye ısıtın / Yumurta sarısını sütle çırpıp üstlerine sürün, susam serpin / Orta rafta 25-30 dakika altın rengi olana kadar pişirin",
 "Harç kuru olursa çörek içi ufalanır; sütü ekleyip kaşıkla sürülebilir kıvama getirin."),
"Çikolatalı truf": (
 "300 gr bitter çikolata, 200 ml sıvı krema, 2 yemek kaşığı tereyağı, 1 paket vanilya. Bulamak için: 3 yemek kaşığı kakao, yarım su bardağı Antep fıstığı (toz), yarım su bardağı Hindistan cevizi",
 "Çikolatayı küçük doğrayıp ısıya dayanıklı kaba alın / Kremayı küçük tencerede kenarları fokurdayana kadar ısıtın, kaynatmayın / Sıcak kremayı çikolatanın üstüne döküp 2 dakika bekletin, tereyağı ve vanilyayı ekleyip parlak olana kadar karıştırın / Ganajı streç filmle örtüp buzdolabında 2 saat şekil alacak kadar katılaşana kadar bekletin / Çay kaşığıyla ganajdan parçalar alıp avuç içinde hızlıca yuvarlayın / Toplarını üçe bölüp bir kısmını kakaoya, bir kısmını fıstığa, bir kısmını Hindistan cevizine bulayın / Kağıt kapsüllere dizip servise kadar buzdolabında saklayın",
 "Ellerinizi soğuk suyla serinletip kurulayarak yuvarlayın; sıcak el ganajı eritir ve toplar şekil tutmaz."),
}
