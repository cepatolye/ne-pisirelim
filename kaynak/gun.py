# Gün / çay saati ve hafta sonu kahvaltısı: gun.json (id 4000+) ve tarifleri
import json
T = list(range(1, 13))
L = []
TARIF = {}
# id'ler isimle sabit tutulur (oylar id'ye bağlı); yeni isimler sıradaki boş id'yi alır
GID = {'Peynirli poğaça': 4000, 'Zeytinli poğaça': 4001, 'Açma': 4002, 'Patatesli gül böreği': 4003, 'Ispanaklı kol böreği': 4004, 'Kıymalı rulo börek': 4005, 'Mini pizza': 4007, 'Kaşarlı milföy': 4008, 'Sosisli milföy': 4009, 'Peynirli muffin (tuzlu)': 4010, 'Tuzlu kurabiye': 4012, 'Çiğ köfte dürüm tabağı': 4013, 'Havuçlu tarçınlı kek': 4014, 'Limonlu kek': 4015, 'Elmalı turta': 4016, 'Çikolatalı brownie': 4017, 'Muzlu rulo pasta': 4018, 'Ev usulü yaş pasta': 4019, 'Magnolia (bisküvili)': 4020, 'Fırında cheesecake': 4021, 'Profiterol': 4022, 'Un kurabiyesi': 4024, 'Elmalı kurabiye': 4025, 'Çikolata parçacıklı kurabiye': 4026, 'Tahinli kurabiye': 4027, 'Cevizli kurabiye': 4028, 'Hindistan cevizli kurabiye': 4029, 'Kakaolu yaprak kurabiye': 4030, 'Pankek': 4032, 'Sigara böreği ve sucuklu yumurta tabağı': 4033, 'Yumurtalı ekmek (French toast)': 4034, 'Bal, kaymak ve tereyağı tabağı': 4035, 'Reçel çeşitleri ve tereyağı': 4036, 'Söğüş domates, salatalık, biber ve yeşillik': 4037,
       'Erzurum ketesi': 4038, 'Puf böreği': 4039, 'Simit poğaça': 4040, 'Tahinli çörek': 4041, 'Mıhlama (kuymak)': 4042, 'Huevos rancheros': 4043, 'Hamsili kaygana': 4044, 'Murtuğa': 4045}
def e(k, ad, sure, tarif, tur="", ay=T, not_=""):
    L.append({"id": GID.get(ad) or max(GID.values()) + 1 + len([x for x in L if x["ad"] not in GID]), "k": k, "ad": ad, "ay": ay, "tur": tur, "not": not_, "sure": sure, "w": 1, "f": []})
    TARIF[ad] = tarif

# TUZLU HAMUR İŞİ
e("gun_tuzlu", "Peynirli poğaça", 50, ("3,5 su bardağı un, 1 su bardağı yoğurt, 1 su bardağı sıvı yağ, 1 paket kabartma tozu, 1 yumurta, tuz. İç: 200 g beyaz peynir, maydanoz. Üstü: yumurta sarısı, çörek otu",
 "Un, yoğurt, yağ, kabartma tozu, yumurta akı ve tuzla ele yapışmayan yumuşak bir hamur yoğurun / Ceviz büyüklüğünde parçalar alıp açın, peynirli iç koyup yarım ay şeklinde kapatın / Tepsiye dizip yumurta sarısı sürün, çörek otu serpin / 180°C fırında 25 dakika pişirin"))
e("gun_tuzlu", "Zeytinli poğaça", 50, ("3,5 su bardağı un, 1 su bardağı yoğurt, 1 su bardağı sıvı yağ, 1 paket kabartma tozu, 1 yumurta, 1 su bardağı çekirdeksiz siyah zeytin (doğranmış), dereotu, tuz",
 "Zeytini ve dereotunu hamur malzemeleriyle birlikte yoğurun / Ceviz büyüklüğünde yuvarlaklar yapıp tepsiye dizin / Üstlerine yumurta sarısı sürün / 180°C fırında 25 dakika pişirin"))
e("gun_tuzlu", "Açma", 120, ("4 su bardağı un, 1 paket kuru maya, 1 su bardağı ılık süt, yarım su bardağı sıvı yağ, 1 yumurta, 1 yemek kaşığı şeker, tuz, 100 g tereyağı (yumuşak). Üstü: yumurta sarısı, susam",
 "Un, maya, süt, yağ, yumurta, şeker ve tuzla yumuşak hamur yoğurup 1 saat mayalandırın / Bezelere bölüp ince uzun açın, tereyağı sürüp rulo yapın, halka şeklinde birleştirin / Tepsiye dizip 20 dakika daha mayalandırın, yumurta sarısı sürüp susam serpin / 180°C fırında 25 dakika pişirin"))
e("gun_tuzlu", "Patatesli gül böreği", 60, ("5 yufka, 4 patates (haşlanmış, ezilmiş), 1 soğan, 2 yumurta, 1 su bardağı süt, yarım su bardağı sıvı yağ, pul biber, karabiber, tuz",
 "Soğanı kavurup baharatla birlikte patatese karıştırın / Yumurta, süt ve yağı çırpın / Yufkaları 4'e bölüp sosla ıslatın, kenarına harç koyup rulo yapın, gül şeklinde sarın / Tepsiye dizip kalan sosu sürün, 180°C fırında 35 dakika pişirin"))
e("gun_tuzlu", "Ispanaklı kol böreği", 70, ay=[10, 11, 12, 1, 2, 3, 4], tarif=("5 yufka, 500 g ıspanak, 1 soğan, 200 g beyaz peynir, 2 yumurta, 1 su bardağı süt, yarım su bardağı sıvı yağ, tuz",
 "Soğanı kavurup ıspanağı ekleyin, sönünce peynirle karıştırıp soğutun / Yumurta, süt ve yağı çırpın / Yufkaları sosla ıslatıp kenarına iç koyarak uzun rulo yapın, tepsiye spiral dizin / Kalan sosu sürüp 180°C fırında 40 dakika pişirin"))
e("gun_tuzlu", "Kıymalı rulo börek", 70, ("5 yufka, 300 g dana kıyma, 1 soğan, 2 yumurta, 1 su bardağı süt, yarım su bardağı sıvı yağ, karabiber, pul biber, tuz",
 "Soğan ve kıymayı kavurup baharatlayın, soğutun / Yumurta, süt ve yağı çırpın / Yufkaları sosla ıslatıp kıymayla rulo yapın, dilimleyip tepsiye dizin / Üstüne sos sürüp 180°C fırında 35 dakika pişirin"))
e("gun_tuzlu", "Mini pizza", 60, ("Hamur: 3 su bardağı un, 1 paket kuru maya, 1 su bardağı ılık süt, yarım su bardağı sıvı yağ, tuz. Üstü: 3 yemek kaşığı domates salçası (ya da sosu), kaşar rendesi, sucuk veya sosis, mısır, biber, zeytin, kekik",
 "Hamuru yoğurup 30 dakika mayalandırın / Küçük yuvarlaklar açıp tepsiye dizin / Salça sürüp malzemeleri ve kaşarı koyun / 200°C fırında 15 dakika pişirin"))
e("gun_tuzlu", "Kaşarlı milföy", 30, ("1 paket milföy, 200 g kaşar (küp veya rende), maydanoz, 1 yumurta sarısı, çörek otu",
 "Milföyleri hafifçe açıp kareler kesin / Ortalarına kaşar ve maydanoz koyup üçgen ya da zarf gibi kapatın / Yumurta sarısı sürüp çörek otu serpin / 200°C fırında kabarıp kızarana kadar 20 dakika pişirin"))
e("gun_tuzlu", "Sosisli milföy", 30, ("1 paket milföy, 10 sosis (dana veya tavuk), 1 yumurta sarısı, susam",
 "Milföyleri şeritler halinde kesin / Sosislerin etrafına spiral şeklinde sarın / Yumurta sarısı sürüp susam serpin / 200°C fırında 20 dakika pişirin"))
e("gun_tuzlu", "Peynirli muffin (tuzlu)", 35, ("2 yumurta, 1 su bardağı süt, yarım su bardağı sıvı yağ, 2 su bardağı un, 1 paket kabartma tozu, 150 g beyaz peynir, 100 g kaşar, dereotu, közlenmiş biber, tuz",
 "Yumurta, süt ve yağı çırpın / Un ve kabartma tozunu ekleyin / Peynirler, dereotu ve doğranmış biberi karıştırın / Muffin kalıplarına paylaştırıp 180°C fırında 25 dakika pişirin"))
e("gun_tuzlu", "Tuzlu kurabiye", 40, ("125 g tereyağı, yarım su bardağı sıvı yağ, 1 su bardağı yoğurt, 1 yumurta, 1 paket kabartma tozu, 1 tatlı kaşığı tuz, 3,5 su bardağı un. Üstü: yumurta sarısı, çörek otu, susam",
 "Malzemeleri ele yapışmayan yumuşak hamur olacak şekilde yoğurun / Bezeler yapıp parmak inceliğinde açın, kesip şekil verin / Yumurta sarısı sürüp çörek otu ve susam serpin / 180°C fırında 20 dakika pişirin"))
e("gun_tuzlu", "Erzurum ketesi", 90, ("Hamur: 4 su bardağı un, 1 paket kuru maya, 1 su bardağı ılık süt, yarım su bardağı yoğurt, yarım su bardağı sıvı yağ, tuz. İç (kavut): 1 su bardağı un, 125 g tereyağı. Üstü: 1 yumurta sarısı, çörek otu",
 "Hamuru yoğurup 1 saat mayalandırın / İç için unu tereyağında açık kahve renk alıp kokusu çıkana kadar kavurup soğutun / Hamuru bezelere bölüp açın, kavutu yayıp rulo yapın, salyangoz gibi kıvırıp elinizle hafifçe bastırın / Yumurta sarısı sürüp çörek otu serpin, 180°C fırında 30 dakika pişirin"))
e("gun_tuzlu", "Puf böreği", 40, ("Hamur: 1 su bardağı yoğurt, yarım su bardağı sıvı yağ, 1 yumurta, 1 paket kabartma tozu, 1 tatlı kaşığı tuz, 3,5 su bardağı un. İç: 250 g beyaz peynir, maydanoz. Kızartma yağı",
 "Yoğurt, yağ, yumurta, kabartma tozu ve tuzu karıştırıp unu azar azar ekleyerek yumuşak hamur yoğurun, 15 dakika dinlendirin / Hamuru yarım santim kalınlığında açıp çay bardağıyla yuvarlaklar kesin / Her yuvarlağa peynirli iç koyup yarım ay şeklinde kapatın, kenarlarını çatalla bastırın / Orta ısıdaki yağda iki yüzünü puf puf kabarıp kızarana kadar kızartın, kağıt havluya alın"))
e("gun_tuzlu", "Simit poğaça", 50, ("3,5 su bardağı un, 1 su bardağı yoğurt, 1 su bardağı sıvı yağ, 1 paket kabartma tozu, 1 yumurta (akı hamura, sarısı üstüne), tuz. İç: 200 g beyaz peynir, maydanoz. Üstü: 3 yemek kaşığı pekmez, 3 yemek kaşığı su, 1 su bardağı susam",
 "Un, yoğurt, yağ, kabartma tozu, yumurta akı ve tuzla yumuşak hamur yoğurun / Ceviz büyüklüğünde parçalar alıp açın, peynirli iç koyup yuvarlak kapatın / Önce suyla açılmış pekmeze, sonra susama bulayıp tepsiye dizin / 180°C fırında simit rengi alana kadar 25-30 dakika pişirin"))
e("gun_tuzlu", "Çiğ köfte dürüm tabağı", 40, ("Etsiz çiğ köfte (tarifine bakın), 5 lavaş, marul, maydanoz, nar ekşisi, limon",
 "Çiğ köfteyi hazırlayın / Lavaşları dörde kesin / Her parçaya çiğ köfte, marul ve maydanoz koyup sarın / Nar ekşisi ve limonla servis edin"))
# GÜN SALATASI / MEZESİ (mevcut salata yemeklerinden bayrakla seçilir — veri2'de 'gunsalata')
# KEK / PASTA / TATLI
e("gun_tatli", "Havuçlu tarçınlı kek", 55, ("3 yumurta, 1 su bardağı şeker, 2 havuç (rende), 3/4 su bardağı sıvı yağ, 2 su bardağı un, 1 paket kabartma tozu, 1 tatlı kaşığı tarçın, yarım su bardağı ceviz",
 "Yumurta ve şekeri köpürtün / Yağ ve havucu ekleyin / Un, kabartma tozu, tarçın ve cevizi karıştırın / Yağlı kalıpta 180°C fırında 40 dakika pişirin"))
e("gun_tatli", "Limonlu kek", 50, ("3 yumurta, 1 su bardağı şeker, 1 su bardağı süt, yarım su bardağı sıvı yağ, 1 limonun kabuğu rendesi ve suyu, 2,5 su bardağı un, 1 paket kabartma tozu. Şerbeti (isteğe bağlı): 1 limonun suyu, 3 yemek kaşığı pudra şekeri",
 "Yumurta ve şekeri köpürtüp süt, yağ, limon kabuğu ve suyunu ekleyin / Un ve kabartma tozunu karıştırın / 180°C fırında 40 dakika pişirin / Sıcakken limonlu şekerli suyu gezdirin"))
e("gun_tatli", "Elmalı turta", 70, ("Hamur: 125 g tereyağı, 1 yumurta, yarım su bardağı pudra şekeri, 2,5 su bardağı un, 1 paket kabartma tozu. İç: 4 elma (küp), 4 yemek kaşığı şeker, 1 tatlı kaşığı tarçın, yarım su bardağı ceviz",
 "Elmaları şeker ve tarçınla suyunu çekene kadar pişirin, cevizi ekleyip soğutun / Hamuru yoğurup ikiye ayırın, büyüğünü turta kalıbına yayın / İç harcı koyup kalan hamurla şeritler yaparak üstünü kafes gibi kapatın / 180°C fırında 35 dakika pişirin"))
e("gun_tatli", "Çikolatalı brownie", 45, ("150 g bitter çikolata, 125 g tereyağı, 3 yumurta, 1 su bardağı şeker, 3/4 su bardağı un, 2 yemek kaşığı kakao, yarım su bardağı ceviz",
 "Çikolata ve tereyağını benmari usulü eritin / Yumurta ve şekeri çırpıp çikolatayı ekleyin / Un, kakao ve cevizi karıştırın / Kare kalıpta 175°C fırında 25 dakika pişirin; ortası hafif nemli kalmalı"))
e("gun_tatli", "Muzlu rulo pasta", 50, ("Kek: 4 yumurta, 1 su bardağı şeker, 1 su bardağı un, 1 paket kabartma tozu. İç: 1 paket krem şanti, 1 su bardağı soğuk süt, 3 muz. Üstü: 100 g çikolata, yarım kutu krema",
 "Yumurta ve şekeri iyice köpürtüp un ve kabartma tozunu ekleyin; yağlı kağıtlı tepsiye ince yayıp 180°C'de 12 dakika pişirin / Sıcakken nemli bezle rulo yapıp soğutun / Açıp krem şanti sürün, muzları dizip tekrar sarın / Kremayla eritilmiş çikolatayı döküp buzdolabında 2 saat bekletin"))
e("gun_tatli", "Ev usulü yaş pasta", 90, ("Kek: 4 yumurta, 1 su bardağı şeker, 1,5 su bardağı un, 1 paket kabartma tozu. Krema: 1 litre süt, 1 su bardağı şeker, 4 yemek kaşığı un, 2 yemek kaşığı nişasta, vanilya, 1 paket krem şanti. Islatma: 1 su bardağı ılık süt. Meyve: muz veya çilek",
 "Keki pişirip soğutun, ikiye kesin / Muhallebi kremasını pişirip soğutun, krem şantiyle çırpın / Alt keki sütle ıslatın, krema ve meyve koyun, üst keki kapatın / Üstüne krema sürüp meyveyle süsleyin, buzdolabında 3 saat dinlendirin"))
e("gun_tatli", "Magnolia (bisküvili)", 30, ("1 litre süt, 1 su bardağı şeker, 3 yemek kaşığı un, 2 yemek kaşığı nişasta, 1 yumurta sarısı, vanilya, 1 paket krem şanti, 1 paket petibör bisküvi, çilek veya muz",
 "Süt, şeker, un, nişasta ve yumurta sarısını koyulaşana kadar pişirin, vanilyayı ekleyip soğutun / Krem şantiyi çırpıp muhallebiyle karıştırın / Bardaklara kırılmış bisküvi, krema ve meyveyi kat kat koyun / Buzdolabında 2 saat bekletin"))
e("gun_tatli", "Fırında cheesecake", 90, ("Taban: 1 paket yulaflı bisküvi, 100 g tereyağı. Krema: 400 g labne, 1 kutu krema, 3 yumurta, 3/4 su bardağı şeker, 2 yemek kaşığı un, 1 limonun kabuğu rendesi. Sos: vişne veya orman meyveli reçel",
 "Bisküviyi ufalayıp eritilmiş tereyağıyla kalıbın tabanına bastırın / Krema malzemelerini pürüzsüz olana kadar çırpıp tabana dökün / 160°C fırında 60 dakika pişirin, fırının kapağını aralayıp içinde soğutun / Buzdolabında bir gece bekletip reçelle servis edin"))
e("gun_tatli", "Profiterol", 70, ("Hamur: 1 su bardağı su, 125 g tereyağı, 1 su bardağı un, 3 yumurta. İç: 1 paket krem şanti veya muhallebi. Sos: 2 su bardağı süt, 3 yemek kaşığı kakao, 3 yemek kaşığı şeker, 2 yemek kaşığı nişasta, 50 g çikolata",
 "Su ve tereyağını kaynatıp unu ekleyin, topak olana kadar karıştırın; ılıyınca yumurtaları tek tek yedirin / Tepsiye ceviz büyüklüğünde sıkıp 200°C fırında kapağı açmadan 25 dakika pişirin / Soğuyunca içlerine krema doldurun / Kakaolu sosu pişirip üstlerine dökün"))
e("gun_tatli", "Tahinli çörek", 70, ("Hamur: 4 su bardağı un, 1 paket kuru maya, 1 su bardağı ılık süt, yarım su bardağı sıvı yağ, 1 yumurta, 2 yemek kaşığı şeker, tuz. İç: 1 su bardağı tahin, 1 su bardağı şeker, 1 tatlı kaşığı tarçın. Üstü: 1 yumurta sarısı, susam",
 "Hamuru yoğurup 1 saat mayalandırın / Hamuru ikiye bölüp her birini tepsi büyüklüğünde ince açın, tahini sürüp şeker ve tarçın serpin / Rulo yapıp 8 parçaya kesin, her parçayı spiral gibi kıvırıp avuçla bastırarak yassılaştırın / Yumurta sarısı sürüp susam serpin, 180°C fırında 25 dakika pişirin"))
# KURABİYE
e("gun_kurabiye", "Un kurabiyesi", 40, ("250 g tereyağı (oda sıcaklığında), 1 su bardağı pudra şekeri, 1 paket vanilya, 3 su bardağı un, üstü için pudra şekeri",
 "Tereyağı, pudra şekeri ve vanilyayı krema kıvamına gelene kadar çırpın / Unu azar azar ekleyip yumuşak hamur yoğurun / Ceviz büyüklüğünde parçalar alıp ortasına parmakla bastırın / 170°C fırında rengi açık kalacak şekilde 15-18 dakika pişirin, soğuyunca pudra şekeri eleyin"))
e("gun_kurabiye", "Elmalı kurabiye", 60, ("Hamur: 125 g tereyağı, yarım su bardağı sıvı yağ, yarım su bardağı yoğurt, 3 yemek kaşığı pudra şekeri, 1 paket kabartma tozu, 3,5 su bardağı un. İç: 3 elma (rende), 4 yemek kaşığı şeker, tarçın, ceviz",
 "Elmayı şekerle suyunu çekene kadar pişirip tarçın ve cevizi ekleyin / Hamuru yoğurup bezelere bölün, daire açıp dilimleyin / Her dilimin geniş ucuna elma koyup rulo yapın / 180°C fırında 20 dakika pişirip pudra şekeri serpin"))
e("gun_kurabiye", "Çikolata parçacıklı kurabiye", 35, ("125 g tereyağı, yarım su bardağı esmer şeker, yarım su bardağı toz şeker, 1 yumurta, vanilya, 2 su bardağı un, 1 tatlı kaşığı kabartma tozu, 100 g damla çikolata",
 "Tereyağı ve şekerleri çırpın, yumurta ve vanilyayı ekleyin / Un ve kabartma tozunu karıştırın, çikolatayı ekleyin / Ceviz büyüklüğünde toplar yapıp aralıklı dizin / 180°C fırında 12 dakika pişirin; soğuyunca sertleşir"))
e("gun_kurabiye", "Tahinli kurabiye", 35, ("Yarım su bardağı tahin, yarım su bardağı sıvı yağ, 3/4 su bardağı şeker, 1 yumurta, 1 paket kabartma tozu, 2,5 su bardağı un, susam",
 "Tahin, yağ, şeker ve yumurtayı çırpın / Un ve kabartma tozuyla yumuşak hamur yoğurun / Ceviz büyüklüğünde toplar yapıp üstünü susama batırın / 180°C fırında 15 dakika pişirin"))
e("gun_kurabiye", "Cevizli kurabiye", 35, ("125 g tereyağı, yarım su bardağı sıvı yağ, 3/4 su bardağı pudra şekeri, 1 yumurta, 1 su bardağı ceviz (ince çekilmiş), 1 paket kabartma tozu, 3 su bardağı un",
 "Tereyağı, yağ ve şekeri çırpıp yumurtayı ekleyin / Ceviz, un ve kabartma tozuyla hamur yoğurun / Şekil verip üstlerine yarım ceviz bastırın / 180°C fırında 18 dakika pişirin"))
e("gun_kurabiye", "Hindistan cevizli kurabiye", 30, ("3 yumurta akı, 1 su bardağı toz şeker, 2 su bardağı Hindistan cevizi, 1 yemek kaşığı un",
 "Yumurta aklarını şekerle sert köpük olana kadar çırpın / Hindistan cevizi ve unu spatulayla karıştırın / Yağlı kağıda kaşıkla küçük tepecikler yapın / 160°C fırında 18-20 dakika, altları hafif kızarana kadar pişirin"))
e("gun_kurabiye", "Kakaolu yaprak kurabiye", 45, ("250 g tereyağı, 1 su bardağı pudra şekeri, 1 yumurta, 3,5 su bardağı un, 1 paket kabartma tozu, 3 yemek kaşığı kakao",
 "Tereyağı, şeker ve yumurtayla hamuru yoğurup ikiye ayırın, birine kakao ekleyin / İki hamuru ayrı ayrı açıp üst üste koyun, rulo yapın / Buzdolabında 30 dakika bekletip dilimleyin / 180°C fırında 15 dakika pişirin"))
# HAFTA SONU KAHVALTISI – sıcaklar ramazan.json'daki 'sahur' havuzundan, kahvaltılık 'sahuryan' havuzundan alınır; ek sıcaklar:
e("sahur", "Mıhlama (kuymak)", 20, ("3 yemek kaşığı tereyağı, 4 yemek kaşığı mısır unu, 300 g kolot veya tel peynir (eriyen peynir), 1,5 su bardağı su, tuz",
 "Tereyağını tavada eritin, mısır ununu ekleyip 2 dakika kavurun / Suyu ekleyip koyulaşana kadar karıştırın / Peyniri ekleyip eriyip uzayana ve yağını salana kadar karıştırmadan pişirin / Sıcak sıcak ekmekle servis edin"), "Peynir", not_="Karadeniz kahvaltısı")
e("sahur", "Huevos rancheros", 25, ("6 yumurta, 6 tortilla (veya lavaş), 1 soğan, 2 diş sarımsak, 1 kutu domates, 1 kapya biber, kimyon, pul biber, 2 su bardağı haşlanmış barbunya (ezilmiş), kaşar, kişniş",
 "Soğan, sarımsak ve biberi kavurup domates ve baharatla koyu sos yapın / Tortillaları tavada ısıtın, üstüne ezilmiş fasulye sürün / Yumurtaları sahanda pişirip tortillaların üstüne koyun / Sosu döküp kaşar ve kişnişle servis edin"), "Yumurta", not_="Meksika kahvaltısı")
e("sahur", "Hamsili kaygana", 25, ("300 g hamsi (kılçıksız, ince kıyılmış), 4 yumurta, 4 yemek kaşığı mısır unu, 2 yeşil soğan, maydanoz, tuz, sıvı yağ",
 "Hamsi, yumurta, mısır unu ve kıyılmış yeşillikleri karıştırın / Az yağlı tavaya ince bir kat dökün / İki yüzünü kızarana kadar pişirin / Dilimleyip servis edin"), "Balık", ay=[9, 10, 11, 12, 1, 2, 3], not_="Karadeniz kahvaltısı; hamsi mevsiminde")
e("sahur", "Murtuğa", 20, ("4 yemek kaşığı tereyağı, 5 yemek kaşığı un, 4 yumurta, tuz. Yanına: bal veya pekmez, sıcak çay",
 "Tereyağını tavada eritin, unu ekleyip kokusu çıkıp açık kahve renk alana kadar kısık ateşte kavurun / Yumurtaları tuzla çırpıp kavrulmuş unun üstüne dökün / Sürekli karıştırarak yumurtalar pişip un topakçıklarla birleşene kadar 3-4 dakika pişirin / Sıcak sıcak, isteğe göre bal ya da pekmezle servis edin"), "Yumurta", not_="Van kahvaltısı")
e("sahur", "Pankek", 25, ("2 yumurta, 1,5 su bardağı süt, 2 yemek kaşığı şeker, 2 yemek kaşığı sıvı yağ, 1,5 su bardağı un, 1 paket kabartma tozu, bal veya reçel",
 "Yumurta, süt, şeker ve yağı çırpın / Un ve kabartma tozunu ekleyip pürüzsüz hamur yapın / Yağsız tavaya kepçeyle döküp üstü delik delik olunca çevirin / Bal ya da reçelle servis edin"))
e("sahur", "Sigara böreği ve sucuklu yumurta tabağı", 30, ("Sigara böreği (tarifine bakın), 10 dilim sucuk, 5 yumurta",
 "Sigara böreklerini kızartın / Sucukları tavada çevirip yumurtaları üstüne kırın / Kapağı kapalı pişirin / Birlikte servis edin"))
e("sahur", "Yumurtalı ekmek (French toast)", 20, ("6 dilim bayat ekmek, 3 yumurta, 1 su bardağı süt, tuz veya şeker, tereyağı",
 "Yumurta ve sütü çırpın, tuzlu ya da tatlı olarak tatlandırın / Ekmekleri karışıma batırın / Tereyağlı tavada iki yüzünü kızartın / Peynir ya da balla servis edin"))
e("sahuryan", "Bal, kaymak ve tereyağı tabağı", 5, ("", ""), "Tatlı")
e("sahuryan", "Reçel çeşitleri ve tereyağı", 5, ("", ""), "Tatlı")
e("sahuryan", "Söğüş domates, salatalık, biber ve yeşillik", 5, ("", ""), "Sebze")

json.dump(L, open('/home/claude/np-repo/kaynak/gun.json', 'w'), ensure_ascii=False)
if __name__ == '__main__':
    from collections import Counter
    print(len(L), Counter(x['k'] for x in L))
