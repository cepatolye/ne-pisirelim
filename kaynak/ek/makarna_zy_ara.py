# ARALIK 2026: Yanında makarna/erişte (9) · Makarnalı ana yemek (6) · Zeytinyağlı meze (14) · Sporcu ara öğün (14)
# (kat, ad, mevsim, tür, süre_dk, ağırlık, not, [bayraklar], [bölgeler])
TY = "Tüm yıl"; KS = "Kış, Sonbahar"; IY = "İlkbahar, Yaz"; Y = "Yaz"
YENI = []
T = {}
BESIN = {}

# ---------------------------------------------------------------- 1) YANINDA: MAKARNA / ERİŞTE
YENI += [
  ("Yanında", "Közlenmiş biber soslu penne", TY, "Makarna", 30, "Orta", "", ["genel", "vej"], []),
  ("Yanında", "Sarımsaklı zeytinyağlı spagetti", TY, "Makarna", 20, "Hafif", "Balık ve tavuğun yanına hafif seçenek", ["genel", "vej"], []),
  ("Yanında", "Haşhaşlı erişte", KS, "Makarna", 25, "Orta", "Afyon usulü", ["genel", "vej"], ["Ege"]),
  ("Yanında", "Ispanaklı burgu makarna", KS, "Makarna", 25, "Orta", "", ["genel", "vej"], []),
  ("Yanında", "Kabaklı lorlu kelebek makarna", IY, "Makarna", 25, "Hafif", "", ["genel", "vej"], []),
  ("Yanında", "Közlenmiş patlıcanlı makarna", Y, "Makarna", 60, "Orta", "", ["genel", "vej"], []),
  ("Yanında", "Bezelyeli havuçlu kelebek makarna", TY, "Makarna", 25, "Hafif", "Dondurulmuş bezelyeyle olur", ["genel", "vej"], []),
  ("Yanında", "Zeytinli kapari soslu penne", TY, "Makarna", 25, "Orta", "", ["genel", "vej"], []),
  ("Yanında", "Karabiberli peynirli spagetti", TY, "Makarna", 20, "Orta", "", ["genel", "vej"], []),
]
T.update({
  "Közlenmiş biber soslu penne": (
    "500 gr penne makarna, 4 adet kırmızı kapya biber, 2 diş sarımsak, 1 adet kuru soğan, 3 yemek kaşığı zeytinyağı, 2 yemek kaşığı süzme yoğurt, 1 çay kaşığı pul biber, yarım demet maydanoz, tuz, karabiber",
    "Biberleri 220 derece fırında üst rafta kabukları kararana kadar 20-25 dakika közleyin; poşete koyup 10 dakika terletin ve kabuklarını soyun / Geniş tencerede bol suyu kaynatın, tuzlayın ve makarnayı paketteki süreden 1 dakika eksik haşlayın; süzmeden önce 1 su bardağı haşlama suyunu ayırın / Tavada zeytinyağını orta ateşte ısıtın, ince doğranmış soğanı 4-5 dakika pembeleşene kadar kavurun, sarımsağı ekleyip 1 dakika çevirin / Soyulmuş biberleri soğan ve sarımsakla birlikte rondodan geçirip pürüzsüz sos yapın / Sosu tavaya alın, kısık ateşte 2-3 dakika ısıtın; tuz, karabiber ve pul biberi ekleyin / Ocağı kapatıp yoğurdu karıştırın, süzülmüş makarnayı ekleyin; sos koyu kalırsa ayırdığınız haşlama suyundan azar azar katın / Üzerine kıyılmış maydanoz serpip sıcak servis edin",
    "Yoğurdu ocak kapandıktan sonra eklerseniz kesilmez. Biberleri közlemeye vaktiniz yoksa kavanoz közlenmiş biber de aynı lezzeti verir."),
  "Sarımsaklı zeytinyağlı spagetti": (
    "500 gr spagetti, 6 diş sarımsak, yarım su bardağı zeytinyağı, 1 tatlı kaşığı pul biber, 1 demet maydanoz, yarım limonun kabuğu rendesi, yarım su bardağı rendelenmiş eski kaşar, tuz",
    "Sarımsakları ince dilimleyin, maydanozu ince kıyın / Geniş tencerede bol suyu kaynatın, tuzlayın ve spagettiyi paketteki süreden 1 dakika eksik haşlayın; 1 su bardağı haşlama suyunu ayırın / Spagetti haşlanırken geniş tavaya zeytinyağı ve sarımsağı soğuk halde koyun, kısık ateşte 4-5 dakika sarımsaklar açık altın rengi olana kadar ısıtın / Pul biberi ekleyip 30 saniye çevirin ve ocağı kapatın / Süzülmüş spagettiyi tavaya alın, yarım su bardağı haşlama suyu ekleyip orta ateşte 1-2 dakika çevirin; sos makarnaya tutunup parlak bir kıvam almalı / Maydanozu ve limon kabuğunu ekleyip karıştırın, üzerine kaşar serperek hemen servis edin",
    "Sarımsağı yüksek ateşte kızartırsanız yanar ve bütün tencereyi acılaştırır; kısık ateşte yavaşça altın rengi olsun. Haşlama suyundaki nişasta yağla birleşip sosu bağlar, dökmeyin."),
  "Haşhaşlı erişte": (
    "500 gr erişte, 4 yemek kaşığı tahinli haşhaş ezmesi (yoksa 3 yemek kaşığı öğütülmüş haşhaş), 3 yemek kaşığı tereyağı, 1 yemek kaşığı sıvı yağ, yarım su bardağı iri kırılmış ceviz, 1 tatlı kaşığı pul biber, tuz",
    "Geniş tencerede bol suyu kaynatın, tuzlayın ve erişteyi 8-10 dakika yumuşayana kadar haşlayın; yarım su bardağı haşlama suyunu ayırıp süzün / Haşhaş ezmesini ayırdığınız haşlama suyunun yarısıyla bir kasede açın / Geniş tavada tereyağı ile sıvı yağı orta ateşte eritin, cevizi ekleyip 2 dakika çevirin / Pul biberi ekleyip 30 saniye kavurun / Açılmış haşhaşı tavaya ekleyin ve kısık ateşte 1 dakika karıştırın / Erişteyi tavaya alın, 2 dakika harmanlayın; kuru kalırsa kalan haşlama suyunu ekleyin ve sıcak servis edin",
    "Haşhaş ezmesi koyu olduğu için doğrudan tavaya koyarsanız topaklanır; önce sıcak haşlama suyuyla açın. Haşhaş kurusu kullanırsanız tereyağında 1 dakika kavurun, kokusu çıksın."),
  "Ispanaklı burgu makarna": (
    "500 gr burgu makarna, 500 gr ıspanak, 1 adet kuru soğan, 2 diş sarımsak, 3 yemek kaşığı zeytinyağı, 1 yemek kaşığı tereyağı, 200 gr beyaz peynir, 1 su bardağı süzme yoğurt, 1 çay kaşığı pul biber, tuz, karabiber",
    "Ispanakları bol suda 2-3 kez yıkayıp kalın saplarını ayırın ve iri doğrayın; soğanı ve sarımsağı ince doğrayın / Geniş tavada zeytinyağı ve tereyağını orta ateşte ısıtın, soğanı 4-5 dakika pembeleşene kadar kavurun / Sarımsağı ekleyip 1 dakika çevirin; ıspanağı ekleyin ve sönene kadar 3-4 dakika karıştırarak pişirin / Tuz, karabiber ve pul biberle tatlandırıp ocağı kapatın / Makarnayı bol tuzlu suda paketteki süre kadar haşlayın, yarım su bardağı haşlama suyunu ayırıp süzün / Makarnayı ıspanaklı tavaya alın, ufalanmış peyniri ve haşlama suyunu ekleyip orta ateşte 1-2 dakika harmanlayın / Servis tabağına alıp üzerine birer kaşık yoğurt koyarak servis edin",
    "Ispanağı uzun pişirirseniz rengi kararır ve suyu artar; sönünce ocağı kapatın. Peynir tuzlu olduğu için ıspanağa az tuz atın."),
  "Kabaklı lorlu kelebek makarna": (
    "500 gr kelebek makarna, 3 adet kabak, 250 gr lor peyniri, 2 diş sarımsak, 4 yemek kaşığı zeytinyağı, yarım demet dereotu, yarım limonun suyu, 1 çay kaşığı pul biber, tuz, karabiber",
    "Kabakları yıkayıp iri rendeleyin, avucunuzla sıkarak suyunu çıkarın; sarımsağı ince doğrayın / Geniş tavada zeytinyağını orta ateşte ısıtın, sarımsağı 1 dakika çevirin / Kabakları ekleyin ve suyunu çekip hafif renk alana kadar 6-7 dakika kavurun; tuz, karabiber ve pul biberle tatlandırın / Bu sırada makarnayı bol tuzlu suda paketteki süre kadar haşlayın, yarım su bardağı haşlama suyunu ayırıp süzün / Lor peynirini haşlama suyunun yarısıyla bir kasede ezerek kremamsı hale getirin / Makarnayı kabaklı tavaya alın, loru ve limon suyunu ekleyip kısık ateşte 1-2 dakika karıştırın / Kıyılmış dereotuyla karıştırıp ılık ya da sıcak servis edin",
    "Kabağın suyunu sıkmazsanız makarna sulanır. Lor ateşte çok kalırsa topaklanır; en sonda ekleyip sadece ısıtın."),
  "Közlenmiş patlıcanlı makarna": (
    "500 gr penne ya da burgu makarna, 3 adet patlıcan, 3 adet domates, 2 diş sarımsak, 1 adet sivri biber, 4 yemek kaşığı zeytinyağı, 1 tatlı kaşığı domates salçası, 1 çay kaşığı kekik, yarım demet fesleğen ya da maydanoz, yarım su bardağı rendelenmiş kaşar, tuz, karabiber",
    "Patlıcanları ocağın gözünde 15-20 dakika çevirerek ya da 220 derece fırında üst rafta 40-45 dakika kabukları kararıp içleri yumuşayana kadar közleyin; kabuklarını soyup iri doğrayın / Domatesleri rendeleyin, sarımsağı ve biberi ince doğrayın / Geniş tavada zeytinyağını orta ateşte ısıtın, biberi 2 dakika, ardından sarımsağı 1 dakika kavurun / Salçayı ekleyip 1 dakika çevirin; domatesi ve kekiği ekleyip kısık ateşte 8 dakika pişirin / Patlıcanları sosa katın, tuz ve karabiberle tatlandırıp 5 dakika daha pişirin / Makarnayı bol tuzlu suda paketteki süre kadar haşlayıp süzün ve sosa ekleyip 1-2 dakika karıştırın / Üzerine kaşar ve kıyılmış fesleğen serpip servis edin",
    "Közlenmiş patlıcanı soyduktan sonra bir süzgeçte 5 dakika bekletin; acı suyu akar ve sos sulanmaz."),
  "Bezelyeli havuçlu kelebek makarna": (
    "500 gr kelebek makarna, 1,5 su bardağı bezelye (dondurulmuş olur), 2 adet havuç, 1 adet kuru soğan, 2 yemek kaşığı tereyağı, 2 yemek kaşığı zeytinyağı, yarım su bardağı rendelenmiş kaşar, yarım demet dereotu, tuz, karabiber",
    "Havuçları küçük küpler halinde doğrayın, soğanı ince doğrayın / Geniş tavada tereyağı ve zeytinyağını orta ateşte ısıtın, soğanı 3-4 dakika pembeleşene kadar kavurun / Havucu ekleyip 5 dakika çevirin; bezelyeyi ve yarım su bardağı sıcak su ekleyin / Kapağı kapalı kısık ateşte sebzeler yumuşayıp su çekilene kadar 8-10 dakika pişirin; tuz ve karabiberle tatlandırın / Bu sırada makarnayı bol tuzlu suda paketteki süre kadar haşlayıp süzün / Makarnayı sebzeli tavaya alın, 1-2 dakika harmanlayın ve kıyılmış dereotunu ekleyin / Üzerine kaşar serpip sıcak servis edin",
    "Bezelyeyi en başta koyarsanız ezilir ve rengi solar; havuç yarı yumuşayınca ekleyin."),
  "Zeytinli kapari soslu penne": (
    "500 gr penne makarna, 1 su bardağı çekirdeksiz siyah zeytin, 2 yemek kaşığı kapari, 4 adet domates (ya da 1 kutu doğranmış domates), 3 diş sarımsak, 4 yemek kaşığı zeytinyağı, 1 çay kaşığı kekik, 1 çay kaşığı pul biber, yarım demet maydanoz, tuz, karabiber",
    "Zeytinleri halka halka doğrayın, kapariyi yıkayıp süzün; domatesleri rendeleyin ve sarımsağı ince doğrayın / Geniş tavada zeytinyağını orta ateşte ısıtın, sarımsağı ve pul biberi 1 dakika çevirin / Domatesi ve kekiği ekleyin; kısık ateşte 10 dakika sos koyulaşana kadar pişirin / Zeytin ve kapariyi ekleyip 3 dakika daha pişirin; tadına bakıp gerekirse tuz ekleyin / Bu sırada makarnayı bol tuzlu suda paketteki süreden 1 dakika eksik haşlayıp süzün / Makarnayı sosa alın ve orta ateşte 1-2 dakika çevirerek sosla buluşturun / Kıyılmış maydanoz serpip servis edin",
    "Zeytin ve kapari tuzlu olduğu için sosa tuzu en sonda tadarak ekleyin. Kapariyi yıkamazsanız salamura tadı sosu bastırır."),
  "Karabiberli peynirli spagetti": (
    "500 gr spagetti, 1,5 su bardağı ince rendelenmiş eski kaşar (ya da parmesan), yarım su bardağı ince rendelenmiş tulum peyniri, 2 yemek kaşığı tereyağı, 1,5 tatlı kaşığı taze çekilmiş iri karabiber, tuz",
    "Geniş tencerede bol suyu kaynatın, az tuzlayın ve spagettiyi paketteki süreden 1 dakika eksik haşlayın; süzmeden önce 1,5 su bardağı haşlama suyunu ayırın / Bu sırada iki peyniri bir kasede karıştırın / Geniş tavada tereyağını kısık ateşte eritin, karabiberi ekleyip kokusu çıkana kadar 1 dakika kavurun / Tavaya yarım su bardağı haşlama suyu ekleyip kaynatmadan ısıtın / Spagettiyi tavaya alın ve ocağı kapatın; peyniri azar azar serperek ve maşayla sürekli karıştırarak ekleyin / Sos kremamsı ve parlak olana kadar haşlama suyundan kaşık kaşık katın, hemen servis edin",
    "Peyniri ocak açıkken eklerseniz topaklanıp sakız gibi olur; ocağı kapatıp sürekli karıştırın. Peynirler tuzlu olduğu için haşlama suyuna az tuz atın."),
})

# ---------------------------------------------------------------- 2) ANA YEMEK: ETLİ / TAVUKLU MAKARNA
YENI += [
  ("Ana yemek", "Tavuklu mantarlı kremalı burgu makarna", TY, "Makarna", 40, "Orta", "Pilav gelmez", ["genel"], []),
  ("Ana yemek", "Tavuklu biberli erişte sote", TY, "Makarna", 35, "Orta", "Pilav gelmez", ["genel"], []),
  ("Ana yemek", "Kıymalı patlıcanlı makarna", Y, "Makarna", 50, "Orta", "Pilav gelmez", ["genel"], []),
  ("Ana yemek", "Kuşbaşı etli erişte", KS, "Makarna", 90, "Ağır", "Pilav gelmez", ["genel"], []),
  ("Ana yemek", "Sucuklu biberli penne", TY, "Makarna", 30, "Orta", "Pilav gelmez", ["genel"], []),
  ("Ana yemek", "Kıymalı bezelyeli kelebek makarna", TY, "Makarna", 35, "Orta", "Pilav gelmez", ["genel"], []),
]
T.update({
  "Tavuklu mantarlı kremalı burgu makarna": (
    "500 gr burgu makarna, 600 gr tavuk göğsü, 300 gr kültür mantarı, 1 adet kuru soğan, 2 diş sarımsak, 2 yemek kaşığı tereyağı, 2 yemek kaşığı sıvı yağ, 1 paket (200 ml) sıvı krema, 1 su bardağı süt, 1 su bardağı rendelenmiş kaşar, 1 çay kaşığı kekik, yarım demet maydanoz, tuz, karabiber",
    "Tavuk göğsünü küçük küpler halinde doğrayın; mantarları dilimleyin, soğanı ve sarımsağı ince doğrayın / Geniş tavada sıvı yağı yüksek ateşte ısıtın, tavukları ekleyip suyunu salıp çekene ve kenarları hafif kızarana kadar 7-8 dakika kavurun; tabağa alın / Aynı tavada tereyağını eritin, mantarları yüksek ateşte suyunu çekene kadar 5-6 dakika kavurun / Ateşi ortaya alın, soğanı ekleyip 3-4 dakika pembeleşene kadar kavurun; sarımsak ve kekiği ekleyip 1 dakika çevirin / Tavukları geri ekleyin, krema ve sütü dökün; kısık ateşte 5 dakika hafif koyulaşana kadar pişirip tuz ve karabiberle tatlandırın / Bu sırada makarnayı bol tuzlu suda paketteki süreden 1 dakika eksik haşlayıp süzün / Makarnayı sosa alın, kaşarı ekleyip kısık ateşte 2 dakika karıştırın / Kıyılmış maydanozla sıcak servis edin",
    "Tavuğu kalabalık tavada pişirirseniz haşlanıp sertleşir; geniş tavada yüksek ateşte mühürleyin. Sos soğudukça koyulaşır, servisten önce gerekirse 2-3 kaşık sıcak sütle açın."),
  "Tavuklu biberli erişte sote": (
    "500 gr erişte, 600 gr tavuk but (kemiksiz), 1 adet kırmızı kapya biber, 3 adet sivri biber, 1 adet kuru soğan, 2 adet domates, 2 diş sarımsak, 1 yemek kaşığı biber salçası, 4 yemek kaşığı sıvı yağ, 1 yemek kaşığı tereyağı, 1 çay kaşığı kimyon, 1 tatlı kaşığı pul biber, tuz, karabiber",
    "Tavuğu şerit şeklinde doğrayın; biberleri ve soğanı şerit, sarımsağı ince doğrayın, domatesleri rendeleyin / Erişteyi bol tuzlu suda 8-10 dakika haşlayıp süzün ve üzerine 1 yemek kaşığı yağ gezdirip karıştırın / Geniş tavada kalan sıvı yağı yüksek ateşte ısıtın, tavukları suyunu çekip hafif kızarana kadar 7-8 dakika soteleyin / Soğan ve biberleri ekleyip orta ateşte 5 dakika diriliği kaybolana kadar çevirin; sarımsağı ekleyip 1 dakika kavurun / Salçayı ekleyip 1 dakika kavurun, ardından domatesi ve baharatları ekleyip 5 dakika pişirin; tuz ve karabiberle tatlandırın / Tereyağını ve süzülmüş erişteyi tavaya ekleyin, yüksek ateşte 2-3 dakika harmanlayarak sotelemeyi bitirin / Sıcak servis edin",
    "Tavuk but göğse göre sulu kalır ve sotede kurumaz. Erişteyi haşladıktan sonra yağlarsanız birbirine yapışmaz."),
  "Kıymalı patlıcanlı makarna": (
    "500 gr penne ya da burgu makarna, 400 gr dana kıyma, 3 adet patlıcan, 1 adet kuru soğan, 3 adet domates, 2 adet sivri biber, 2 diş sarımsak, 1 yemek kaşığı domates salçası, 1 su bardağı sıvı yağ (patlıcan kızartmak için), 2 yemek kaşığı zeytinyağı, 1 su bardağı rendelenmiş kaşar, 1 çay kaşığı kimyon, tuz, karabiber",
    "Patlıcanları alacalı soyup küp doğrayın, tuzlu suda 20 dakika bekletin; sonra sıkıp kurulayın / Patlıcanları kızgın sıvı yağda orta-yüksek ateşte altın rengi olana kadar 6-7 dakika kızartıp kağıt havluya alın / Başka bir tavada zeytinyağını ısıtın, ince doğranmış soğanı 4 dakika kavurun; kıymayı ekleyip suyunu salıp çekene kadar 8-10 dakika kavurun / Biber ve sarımsağı ekleyip 2 dakika, salçayı ekleyip 1 dakika kavurun / Rendelenmiş domates ve kimyonu ekleyin, kısık ateşte 10 dakika pişirin; tuz ve karabiberle tatlandırıp patlıcanları katın / Makarnayı bol tuzlu suda haşlayıp süzün, kıymalı sosla karıştırıp fırın kabına yayın / Üzerine kaşar serpip 200 derece fırında üst rafta kaşar kızarana kadar 10 dakika pişirin ve sıcak servis edin",
    "Patlıcanı tuzlu suda bekletmezseniz acı kalır ve yağı fazla çeker. Kızartmak istemezseniz yağlayıp 220 derece fırında 25 dakika pişirebilirsiniz."),
  "Kuşbaşı etli erişte": (
    "500 gr erişte, 600 gr dana kuşbaşı, 2 adet kuru soğan, 2 adet domates, 1 yemek kaşığı biber salçası, 3 yemek kaşığı tereyağı, 1 yemek kaşığı sıvı yağ, 6 su bardağı sıcak su, 1 tatlı kaşığı pul biber, 1 çay kaşığı kekik, tuz, karabiber",
    "Düdüklü ya da kalın dipli tencerede sıvı yağı yüksek ateşte ısıtın, kuşbaşıları ekleyip suyunu salıp çekene kadar 10-12 dakika kavurun / Doğranmış soğanları ekleyip orta ateşte 5 dakika pembeleşene kadar çevirin; salçayı ekleyip 1 dakika kavurun / Rendelenmiş domatesi ekleyip 3 dakika pişirin; 4 su bardağı sıcak su ekleyin / Kapağı kapalı kısık ateşte et yumuşayana kadar 60 dakika pişirin (düdüklüde 25 dakika) / Kalan 2 su bardağı sıcak suyu ve tuzu ekleyip kaynamaya bırakın; erişteyi ekleyin / Kısık ateşte ara ara karıştırarak erişte suyu çekip yumuşayana kadar 12-15 dakika pişirin; ocağı kapatıp 10 dakika demlendirin / Küçük tavada tereyağını eritin, pul biber ve kekiği 30 saniye çevirip yemeğin üzerine gezdirerek servis edin",
    "Erişteyi etin suyunda pişirmek bütün lezzeti erişteye geçirir; suyu az gelirse azar azar sıcak su ekleyin, soğuk su erişteyi lapalaştırır."),
  "Sucuklu biberli penne": (
    "500 gr penne makarna, 250 gr dana sucuk, 2 adet sivri biber, 1 adet kırmızı kapya biber, 1 adet kuru soğan, 4 adet domates, 1 yemek kaşığı domates salçası, 2 yemek kaşığı zeytinyağı, 1 su bardağı rendelenmiş kaşar, 1 çay kaşığı kekik, tuz, karabiber",
    "Sucuğun zarını soyup küçük küpler halinde doğrayın; biberleri ve soğanı küp doğrayın, domatesleri rendeleyin / Geniş tavaya zeytinyağı ve sucuğu koyun, orta ateşte sucuk yağını salıp kenarları kızarana kadar 4-5 dakika çevirin / Soğanı ve biberleri ekleyip 5 dakika yumuşayana kadar kavurun / Salçayı ekleyip 1 dakika kavurun; domatesi ve kekiği ekleyin / Kısık ateşte 10 dakika sos koyulaşana kadar pişirin; sucuk tuzlu olduğu için tadına bakarak tuz ekleyin / Makarnayı bol tuzlu suda paketteki süre kadar haşlayıp süzün, sosa ekleyip 1-2 dakika karıştırın / Üzerine kaşar serpin, kapağı kapalı 2 dakika bekletip kaşar eriyince servis edin",
    "Sucuğu yağsız tavaya koyarsanız yanar; az zeytinyağıyla başlatın, sucuk kendi yağını salınca sebzeler o yağda pişer."),
  "Kıymalı bezelyeli kelebek makarna": (
    "500 gr kelebek makarna, 400 gr dana kıyma, 1,5 su bardağı bezelye (dondurulmuş olur), 1 adet havuç, 1 adet kuru soğan, 2 adet domates, 1 yemek kaşığı domates salçası, 2 yemek kaşığı sıvı yağ, 1 yemek kaşığı tereyağı, 1 su bardağı süzme yoğurt, 1 çay kaşığı kimyon, tuz, karabiber",
    "Soğanı ince, havucu küçük küp doğrayın; domatesleri rendeleyin / Geniş tavada sıvı yağı orta ateşte ısıtın, soğanı 4 dakika pembeleşene kadar kavurun / Kıymayı ekleyip suyunu salıp çekene kadar 8-10 dakika kavurun; havucu ekleyip 3 dakika çevirin / Salçayı ekleyip 1 dakika kavurun; domatesi, bezelyeyi ve yarım su bardağı sıcak su ekleyin / Kapağı kapalı kısık ateşte bezelye yumuşayana kadar 12-15 dakika pişirin; tuz, karabiber ve kimyonla tatlandırın / Makarnayı bol tuzlu suda paketteki süre kadar haşlayıp süzün, tereyağıyla karıştırıp kıymalı harca ekleyin ve 1-2 dakika harmanlayın / Tabaklara alıp yanında yoğurtla servis edin",
    "Kıymayı suyunu çekmeden salçaya geçerseniz haşlanmış gibi kokar; tavada çıtırdama sesi gelene kadar kavurun."),
})

# ---------------------------------------------------------------- 3) SALATA / MEZE: ZEYTİNYAĞLILAR (soğuk servis)
YENI += [
  ("Salata / meze", "Zeytinyağlı karnabahar", KS, "Zeytinyağlı", 40, "Hafif", "Soğuk servis edilir", ["genel", "vej"], []),
  ("Salata / meze", "Zeytinyağlı Brüksel lahanası", KS, "Zeytinyağlı", 40, "Hafif", "Soğuk servis edilir", ["genel", "vej"], []),
  ("Salata / meze", "Zeytinyağlı havuç", TY, "Zeytinyağlı", 35, "Hafif", "Soğuk servis edilir", ["genel", "vej"], ["Ege"]),
  ("Salata / meze", "Zeytinyağlı brokoli", KS, "Zeytinyağlı", 30, "Hafif", "Soğuk servis edilir", ["genel", "vej"], []),
  ("Salata / meze", "Zeytinyağlı kuşkonmaz", "İlkbahar", "Zeytinyağlı", 25, "Hafif", "Soğuk servis edilir", ["genel", "vej"], ["Ege"]),
  ("Salata / meze", "Zeytinyağlı ıspanak kökü", "Kış", "Zeytinyağlı", 35, "Hafif", "Soğuk servis edilir", ["genel", "vej"], ["Ege"]),
  ("Salata / meze", "Zeytinyağlı ebegümeci", "İlkbahar", "Zeytinyağlı", 35, "Hafif", "Soğuk servis edilir", ["genel", "vej"], ["Ege"]),
  ("Salata / meze", "Zeytinyağlı nohut pilakisi", TY, "Zeytinyağlı", 60, "Orta", "Nohut akşamdan ıslatılır. Soğuk servis edilir", ["genel", "vej"], ["Marmara"]),
  ("Salata / meze", "Zeytinyağlı mantar", TY, "Zeytinyağlı", 30, "Hafif", "Soğuk servis edilir", ["genel", "vej"], []),
  ("Salata / meze", "Zeytinyağlı beyaz lahana kapama", KS, "Zeytinyağlı", 50, "Hafif", "Soğuk servis edilir", ["genel", "vej"], ["Marmara"]),
  ("Salata / meze", "Zeytinyağlı arpacık soğan", KS, "Zeytinyağlı", 45, "Hafif", "Soğuk servis edilir", ["genel", "vej"], ["Ege"]),
  ("Salata / meze", "Zeytinyağlı patlıcan kapama", Y, "Zeytinyağlı", 50, "Hafif", "Soğuk servis edilir", ["genel", "vej"], ["Ege"]),
  ("Salata / meze", "Zeytinyağlı kuru patlıcan dolması", KS, "Zeytinyağlı", 75, "Orta", "Soğuk servis edilir", ["genel", "vej"], ["Ege"]),
  ("Salata / meze", "Zeytinyağlı ısırgan otu", "İlkbahar", "Zeytinyağlı", 35, "Hafif", "Soğuk servis edilir", ["genel", "vej"], ["Ege"]),
]
T.update({
  "Zeytinyağlı karnabahar": (
    "1 adet orta boy karnabahar, 1 adet kuru soğan, 1 adet havuç, 1 adet patates, yarım su bardağı zeytinyağı, 1 adet limonun suyu, 1 tatlı kaşığı toz şeker, 1,5 su bardağı sıcak su, yarım demet dereotu, tuz",
    "Karnabaharı küçük çiçeklerine ayırıp yıkayın; soğanı ince, havucu halka, patatesi küp doğrayın / Geniş tencerede zeytinyağını orta ateşte ısıtın, soğanı 4-5 dakika pembeleşene kadar kavurun / Havuç ve patatesi ekleyip 3 dakika çevirin / Karnabaharları üste yerleştirin; şeker, tuz, limon suyu ve sıcak suyu ekleyin / Kapağı kapalı kısık ateşte karnabahar yumuşayıp dağılmadan 20-25 dakika pişirin; karıştırmayın, tencereyi sallayın / Ocağı kapatın ve tencerede oda sıcaklığına gelene kadar soğumaya bırakın / Servis tabağına alıp kıyılmış dereotu serperek soğuk servis edin",
    "Limon suyu karnabaharın beyaz kalmasını sağlar. Kaşıkla karıştırırsanız çiçekler dağılır; tencereyi sallayarak pişirin."),
  "Zeytinyağlı Brüksel lahanası": (
    "750 gr Brüksel lahanası, 1 adet kuru soğan, 2 adet havuç, 2 diş sarımsak, yarım su bardağı zeytinyağı, 1 adet limonun suyu, 1 tatlı kaşığı toz şeker, 1,5 su bardağı sıcak su, yarım demet dereotu, tuz",
    "Brüksel lahanalarının sararmış dış yapraklarını ayıklayın, saplarını hafifçe kesip yarıya bölün / Lahanaları kaynar suda 3 dakika haşlayıp süzün; havucu halka, soğanı ince doğrayın / Geniş tencerede zeytinyağını orta ateşte ısıtın, soğanı 4-5 dakika pembeleşene kadar kavurun; sarımsağı ekleyip 1 dakika çevirin / Havucu ekleyip 3 dakika çevirin, ardından lahanaları ekleyin / Şeker, tuz, limon suyu ve sıcak suyu ekleyip kapağı kapalı kısık ateşte lahanalar yumuşayana kadar 20 dakika pişirin / Ocağı kapatıp tencerede soğumaya bırakın; kıyılmış dereotuyla soğuk servis edin",
    "Brüksel lahanasını önce kısa haşlamak acılığını alır. Fazla pişirirseniz rengi kararır ve kokusu ağırlaşır."),
  "Zeytinyağlı havuç": (
    "1 kg havuç, 1 adet kuru soğan, 2 diş sarımsak, yarım su bardağı zeytinyağı, 2 yemek kaşığı pirinç, 1 tatlı kaşığı toz şeker, yarım limonun suyu, 1,5 su bardağı sıcak su, yarım demet dereotu, tuz",
    "Havuçları soyup çapraz şekilde 1 cm kalınlığında dilimleyin; soğanı ince doğrayın, pirinci yıkayıp süzün / Geniş tencerede zeytinyağını orta ateşte ısıtın, soğanı 4-5 dakika pembeleşene kadar kavurun; sarımsağı ekleyip 1 dakika çevirin / Havuçları ekleyip 5 dakika çevirerek kavurun / Pirinci, şekeri, tuzu ve sıcak suyu ekleyin / Kapağı kapalı kısık ateşte havuçlar yumuşayıp pirinç pişene kadar 20-25 dakika pişirin / Ocağı kapatıp limon suyunu gezdirin ve tencerede soğumaya bırakın / Kıyılmış dereotuyla soğuk servis edin",
    "Havucu zeytinyağında birkaç dakika kavurmak tatlılığını ortaya çıkarır. Pirinç suyunu bağlar; yemek sulu kalmaz."),
  "Zeytinyağlı brokoli": (
    "2 adet orta boy brokoli, 1 adet kuru soğan, 1 adet havuç, 2 diş sarımsak, yarım su bardağı zeytinyağı, yarım limonun suyu, 1 çay kaşığı toz şeker, 1 su bardağı sıcak su, 1 çay kaşığı pul biber, tuz",
    "Brokoliyi küçük çiçeklerine ayırın, sapının kabuğunu soyup küp doğrayın; soğanı ince, havucu küçük küp doğrayın / Geniş tencerede zeytinyağını orta ateşte ısıtın, soğanı 4-5 dakika pembeleşene kadar kavurun; sarımsağı ekleyip 1 dakika çevirin / Havucu ve brokoli saplarını ekleyip 3 dakika çevirin / Brokoli çiçeklerini ekleyin; şeker, tuz, pul biber ve sıcak suyu koyun / Kapağı kapalı kısık ateşte brokoli yumuşayıp rengi canlı kalana kadar 10-12 dakika pişirin / Ocağı kapatıp limon suyunu gezdirin, kapağı aralık bırakarak soğumaya bırakın / Soğuk servis edin",
    "Brokoli çabuk pişer; 12 dakikayı geçerse rengi solar ve dağılır. Limonu pişerken değil soğurken ekleyin, böylece yeşil rengi kararmaz."),
  "Zeytinyağlı kuşkonmaz": (
    "750 gr yeşil kuşkonmaz, 1 adet kuru soğan, 2 diş sarımsak, yarım su bardağı zeytinyağı, yarım limonun suyu, 1 çay kaşığı toz şeker, yarım su bardağı sıcak su, yarım demet dereotu, tuz",
    "Kuşkonmazların sert alt uçlarını kırarak ayırın; kalan kısmı 4-5 cm boyunda doğrayın / Soğanı ince, sarımsağı dilim doğrayın / Geniş tavada zeytinyağını orta ateşte ısıtın, soğanı 4 dakika pembeleşene kadar kavurun; sarımsağı ekleyip 1 dakika çevirin / Kuşkonmazları ekleyip 2-3 dakika çevirin / Şeker, tuz ve sıcak suyu ekleyip kapağı kapalı kısık ateşte kuşkonmazlar yumuşayıp diriliği hafif kalana kadar 8-10 dakika pişirin / Ocağı kapatıp limon suyunu ve kıyılmış dereotunu ekleyin; soğuyunca servis edin",
    "Kuşkonmazı elinizle büktüğünüzde kendiliğinden kırıldığı yer sert kısmın bittiği yerdir. Kısa pişirin, çok yumuşarsa lifli ve sulu olur."),
  "Zeytinyağlı ıspanak kökü": (
    "1 kg ıspanak kökü (ıspanağın alt köklü kısmı), 1 adet kuru soğan, 2 diş sarımsak, yarım su bardağı zeytinyağı, 1 adet limonun suyu, 1 su bardağı sıcak su, tuz",
    "Ispanak köklerini toprağı tamamen gidene kadar bol suda 4-5 kez yıkayın; ince tüy köklerini kesip temizleyin / Kökleri kaynar tuzlu suda 5 dakika haşlayıp süzün / Soğanı ince, sarımsağı dilim doğrayın / Geniş tencerede zeytinyağını orta ateşte ısıtın, soğanı 4 dakika pembeleşene kadar kavurun; sarımsağı ekleyip 1 dakika çevirin / Kökleri ekleyin, tuzu ve sıcak suyu koyup kapağı kapalı kısık ateşte kökler yumuşayana kadar 15 dakika pişirin / Ocağı kapatıp limon suyunu gezdirin ve tencerede soğumaya bırakın; soğuk servis edin",
    "Ispanak kökü kumludur; her yıkamada suyun dibine kum çöküyorsa bir kez daha yıkayın. Kışın pazarlarda ıspanakçılardan ayrıca isteyebilirsiniz."),
  "Zeytinyağlı ebegümeci": (
    "1 kg ebegümeci (ıspanak gibi ayıklanmış), 1 adet kuru soğan, 2 yemek kaşığı pirinç ya da bulgur, 1 tatlı kaşığı biber salçası, yarım su bardağı zeytinyağı, 1 su bardağı sıcak su, 1 çay kaşığı pul biber, yarım limonun suyu, tuz. Yanı için: 1 su bardağı yoğurt, 1 diş sarımsak",
    "Ebegümecinin yapraklarını ve ince saplarını ayıklayıp bol suda 3 kez yıkayın ve iri doğrayın / Soğanı ince doğrayın, pirinci yıkayıp süzün / Geniş tencerede zeytinyağını orta ateşte ısıtın, soğanı 4-5 dakika pembeleşene kadar kavurun / Salçayı ekleyip 1 dakika kavurun; ebegümecini ekleyin ve sönene kadar 3-4 dakika çevirin / Pirinci, pul biberi, tuzu ve sıcak suyu ekleyin; kapağı kapalı kısık ateşte pirinç pişene kadar 15-20 dakika pişirin / Ocağı kapatıp limon suyunu gezdirin ve soğumaya bırakın / Soğuk ya da ılık servis edin; yanında sarımsaklı yoğurt yakışır",
    "Ebegümecinin kalın sapları sert kalır; sadece yaprak ve taze uçlarını kullanın. Ebegümeci yoksa aynı tarifi pazıyla yapabilirsiniz."),
  "Zeytinyağlı nohut pilakisi": (
    "2 su bardağı kuru nohut, 1 adet kuru soğan, 2 adet havuç, 1 adet patates, 3 diş sarımsak, 1 tatlı kaşığı domates salçası, yarım su bardağı zeytinyağı, 1 tatlı kaşığı toz şeker, yarım limonun suyu, yarım demet maydanoz, 2 su bardağı sıcak su, tuz",
    "Nohudu akşamdan bol suda ıslatın; ertesi gün süzüp düdüklü tencerede yeni suyla 20 dakika (normal tencerede 60 dakika) yumuşayana kadar haşlayın ve süzün / Soğanı ince, havucu ve patatesi küçük küp, sarımsağı dilim doğrayın / Geniş tencerede zeytinyağını orta ateşte ısıtın, soğanı 4-5 dakika pembeleşene kadar kavurun; sarımsağı ekleyip 1 dakika çevirin / Salçayı ekleyip 1 dakika kavurun; havuç ve patatesi ekleyip 3 dakika çevirin / Nohudu, şekeri, tuzu ve sıcak suyu ekleyin; su sebzelerin üzerini geçmeli / Kapağı kapalı kısık ateşte havuç ve patates yumuşayana kadar 20 dakika pişirin / Ocağı kapatıp limon suyunu ekleyin, soğumaya bırakın ve kıyılmış maydanozla soğuk servis edin",
    "Nohudu haşlarken tuz koymayın, kabuğu sertleşir; tuzu pilaki aşamasında ekleyin. Pilaki ertesi gün daha lezzetli olur."),
  "Zeytinyağlı mantar": (
    "750 gr kültür mantarı, 1 adet kuru soğan, 2 adet domates, 1 adet sivri biber, 2 diş sarımsak, yarım su bardağı zeytinyağı, yarım limonun suyu, 1 çay kaşığı kekik, yarım demet maydanoz, tuz, karabiber",
    "Mantarları nemli kağıt havluyla silip dörde bölün; soğanı, biberi ve sarımsağı ince doğrayın, domatesleri rendeleyin / Geniş tavada zeytinyağının yarısını yüksek ateşte ısıtın, mantarları ekleyip suyunu salıp çekene kadar 6-7 dakika kavurun ve kaba alın / Aynı tavada kalan zeytinyağını orta ateşte ısıtın, soğan ve biberi 4-5 dakika kavurun; sarımsağı ekleyip 1 dakika çevirin / Domatesi ve kekiği ekleyip kısık ateşte 8 dakika sos koyulaşana kadar pişirin / Mantarları sosa geri ekleyin, tuz ve karabiberle tatlandırıp 5 dakika daha pişirin / Ocağı kapatıp limon suyunu ekleyin, soğumaya bırakın ve kıyılmış maydanozla soğuk servis edin",
    "Mantarı yıkarsanız su çeker ve kavrulmaz; silerek temizleyin. Mantar soğudukça sosu çeker, bu yüzden sosu çok koyu bırakmayın."),
  "Zeytinyağlı beyaz lahana kapama": (
    "1 adet küçük beyaz lahana (yaklaşık 1 kg), 2 adet kuru soğan, 1 adet havuç, 2 yemek kaşığı pirinç, 1 yemek kaşığı domates salçası, yarım su bardağı zeytinyağı, 1 tatlı kaşığı toz şeker, 1 adet limonun suyu, 1 su bardağı sıcak su, 1 çay kaşığı pul biber, yarım demet dereotu, tuz",
    "Lahananın dış yapraklarını ve koçanını ayırın, kalanı iri şeritler halinde doğrayın; soğanı yarım ay, havucu rendeleyin / Pirinci yıkayıp süzün / Geniş tencerede zeytinyağını orta ateşte ısıtın, soğanı 5 dakika yumuşayana kadar kavurun; havucu ekleyip 2 dakika çevirin / Salçayı ekleyip 1 dakika kavurun; lahanayı ekleyin ve sönene kadar 5-6 dakika çevirin / Pirinci, şekeri, pul biberi, tuzu, limon suyunu ve sıcak suyu ekleyin / Kapağı kapalı kısık ateşte lahana yumuşayıp pirinç pişene kadar 25 dakika pişirin / Ocağı kapatıp soğumaya bırakın; kıyılmış dereotuyla soğuk servis edin",
    "Lahanayı soteleyerek söndürmek hacmini azaltır ve ağır kokusunu alır. Limon ve şeker dengesi zeytinyağlı lahananın sırrıdır."),
  "Zeytinyağlı arpacık soğan": (
    "1 kg arpacık soğan, 2 adet havuç, 4 diş sarımsak, yarım su bardağı zeytinyağı, 1 yemek kaşığı domates salçası, 1 tatlı kaşığı toz şeker, 1 yemek kaşığı nar ekşisi, 1,5 su bardağı sıcak su, 2 adet defne yaprağı, 1 çay kaşığı kekik, tuz, karabiber",
    "Arpacık soğanları kaynar suda 2 dakika bekletip süzün; uçlarını kesip kabuklarını soyun / Havuçları halka doğrayın / Geniş tencerede zeytinyağını orta ateşte ısıtın, soğanları ekleyip her yüzü hafif altın rengi olana kadar 7-8 dakika çevirin / Sarımsağı ve havucu ekleyip 2 dakika, salçayı ekleyip 1 dakika kavurun / Şekeri, nar ekşisini, defne yaprağını, kekiği, tuzu, karabiberi ve sıcak suyu ekleyin / Kapağı kapalı kısık ateşte soğanlar yumuşayıp sos koyulaşana kadar 25 dakika pişirin / Defne yapraklarını çıkarın, tencerede soğumaya bırakıp soğuk servis edin",
    "Arpacıkları kaynar suda bekletmek kabuklarını kolay soyulur hale getirir. Soğanları bütün pişirin; kökünü fazla keserseniz katları açılır."),
  "Zeytinyağlı patlıcan kapama": (
    "4 adet patlıcan, 2 adet kuru soğan, 4 adet domates, 3 adet sivri biber, 5 diş sarımsak, yarım su bardağı zeytinyağı, 1 tatlı kaşığı toz şeker, 1 su bardağı sıcak su, yarım demet maydanoz, tuz",
    "Patlıcanları alacalı soyup iri küp doğrayın, tuzlu suda 20 dakika bekletin; sonra sıkıp süzün / Soğanı yarım ay, biberleri halka doğrayın; sarımsakları bütün bırakın, domateslerin yarısını rendeleyin yarısını küp doğrayın / Geniş tencerede zeytinyağının yarısını orta-yüksek ateşte ısıtın, patlıcanları kenarları hafif renk alana kadar 8 dakika çevirin ve kaba alın / Aynı tencerede kalan zeytinyağıyla soğan ve biberleri 5 dakika kavurun; sarımsakları ekleyip 1 dakika çevirin / Patlıcanları geri koyun; domatesleri, şekeri, tuzu ve sıcak suyu ekleyin / Kapağı kapalı kısık ateşte patlıcanlar yumuşayıp sos koyulaşana kadar 20-25 dakika pişirin / Ocağı kapatıp soğumaya bırakın ve kıyılmış maydanozla soğuk servis edin",
    "Patlıcanı kızartmadan tencerede az yağla çevirmek hem hafif hem lezzetli olur. Tuzlu suda bekletmek acılığını ve fazla yağ çekmesini önler."),
  "Zeytinyağlı kuru patlıcan dolması": (
    "25 adet kuru patlıcan, 1,5 su bardağı pirinç, 3 adet kuru soğan, 1 su bardağı zeytinyağı, 2 adet domates, 1 yemek kaşığı domates salçası, 2 yemek kaşığı kuş üzümü, 2 yemek kaşığı dolmalık fıstık, 1 tatlı kaşığı toz şeker, 1 tatlı kaşığı nane, 1 çay kaşığı yenibahar, 1 çay kaşığı tarçın, 1 demet maydanoz, 1 adet limonun suyu, 3 su bardağı sıcak su, tuz, karabiber",
    "Kuru patlıcanları kaynar suya atıp kısık ateşte 5 dakika haşlayın ve süzün; yumuşayıp açılır hale gelmeliler / Pirinci ılık tuzlu suda 20 dakika bekletip süzün; soğanları ince doğrayın, domatesleri rendeleyin / Tavada zeytinyağının yarısını orta ateşte ısıtın, fıstıkları 2 dakika, ardından soğanları 5-6 dakika pembeleşene kadar kavurun / Salça, pirinç, kuş üzümü, şeker ve baharatları ekleyip 3 dakika çevirin; ocağı kapatıp domatesi ve kıyılmış maydanozu karıştırın / Patlıcanları dörtte üçüne kadar içle doldurun, ağızlarını içe doğru kapatın ve tencereye dik ya da yan yana sıkıca dizin / Kalan zeytinyağını, limon suyunu, tuzu ve sıcak suyu ekleyin; üzerine ters bir tabak kapatıp kapağı kapalı kısık ateşte 40-45 dakika pişirin / Ocağı kapatıp tencerede tamamen soğumaya bırakın ve soğuk servis edin",
    "İç pişerken şişer; patlıcanları ağzına kadar doldurursanız patlar. Üzerine tabak kapatmak dolmaların pişerken açılmasını önler."),
  "Zeytinyağlı ısırgan otu": (
    "750 gr taze ısırgan otu (yoksa ıspanak), 1 adet kuru soğan, 2 diş sarımsak, 2 yemek kaşığı pirinç, yarım su bardağı zeytinyağı, 1 su bardağı sıcak su, 1 çay kaşığı pul biber, yarım limonun suyu, tuz. Yanı için: 1 su bardağı yoğurt, 1 diş sarımsak",
    "Isırganı eldivenle tutarak sert saplarından ayıklayın ve bol suda 2-3 kez yıkayın / Isırganları kaynar suda 2 dakika haşlayıp süzün; yakıcılığı gider ve elle tutulur hale gelir / Haşlanmış ısırganı iri doğrayın; soğanı ince doğrayın, pirinci yıkayıp süzün / Geniş tencerede zeytinyağını orta ateşte ısıtın, soğanı 4-5 dakika pembeleşene kadar kavurun; sarımsağı ekleyip 1 dakika çevirin / Isırganı, pirinci, pul biberi, tuzu ve sıcak suyu ekleyin / Kapağı kapalı kısık ateşte pirinç pişene kadar 15 dakika pişirin / Ocağı kapatıp limon suyunu gezdirin, soğumaya bırakın; isterseniz sarımsaklı yoğurtla soğuk servis edin",
    "Isırganı ayıklarken mutlaka eldiven kullanın; kısa haşlamadan sonra yakıcılığı tamamen kaybolur. Sadece taze uç yapraklarını kullanın."),
})

# ---------------------------------------------------------------- 4) ARA ÖĞÜN: SPORCU (yüksek protein, pratik)
YENI += [
  ("Ara öğün", "Kakaolu fıstık ezmeli protein shake", TY, "Sütlü", 5, "Orta", "Antrenman sonrası ilk 1 saat içinde; porsiyonda ~22 gr protein", ["sporcu", "ozelmenu", "vej"], []),
  ("Ara öğün", "Lorlu kakaolu protein puding", TY, "Sütlü", 10, "Hafif", "Antrenman sonrası ya da yatmadan önce; porsiyonda ~28 gr protein", ["sporcu", "ozelmenu", "vej"], []),
  ("Ara öğün", "Fıstık ezmeli yulaflı protein bar", TY, "Tahıl", 20, "Orta", "Buzdolabında 1 saat dinlenir. Antrenman öncesi 60 dakika; porsiyonda ~20 gr protein", ["sporcu", "ozelmenu", "vej"], []),
  ("Ara öğün", "Humuslu tavuklu dürüm", TY, "Tavuk", 25, "Orta", "Antrenman sonrası; porsiyonda ~40 gr protein", ["sporcu", "ozelmenu"], []),
  ("Ara öğün", "Hindi fümeli peynirli salatalık rulosu", TY, "Tavuk", 15, "Hafif", "Gün ortası hafif ara öğün; porsiyonda ~18 gr protein", ["sporcu", "ozelmenu"], []),
  ("Ara öğün", "Yulaf kaplı fırın tavuk çubukları", TY, "Tavuk", 35, "Orta", "Antrenman sonrası; porsiyonda ~42 gr protein", ["sporcu", "ozelmenu"], []),
  ("Ara öğün", "Haşlanmış yumurtalı avokado tost", TY, "Yumurta", 15, "Orta", "Antrenman sonrası ya da sabah antrenmanından önce; porsiyonda ~22 gr protein", ["sporcu", "ozelmenu", "vej"], []),
  ("Ara öğün", "Lorlu ballı meyve kasesi", TY, "Peynir", 10, "Hafif", "Antrenman sonrası; porsiyonda ~25 gr protein", ["sporcu", "ozelmenu", "vej"], []),
  ("Ara öğün", "Ton balıklı salatalık kayıkları", TY, "Balık", 15, "Hafif", "Hafif ara öğün; porsiyonda ~30 gr protein", ["sporcu", "ozelmenu"], []),
  ("Ara öğün", "Nohutlu yumurta salatası kutusu", TY, "Yumurta", 20, "Orta", "Haşlanmış nohutla. Spor çantasına uygun; porsiyonda ~24 gr protein", ["sporcu", "ozelmenu", "vej"], []),
  ("Ara öğün", "Peynirli yumurtalı lavaş rulo", TY, "Yumurta", 15, "Orta", "Antrenman öncesi 90 dakika ya da sonrası; porsiyonda ~23 gr protein", ["sporcu", "ozelmenu", "vej"], []),
  ("Ara öğün", "Haşlanmış tavuk göğüslü cacık kasesi", IY, "Tavuk", 30, "Hafif", "Antrenman sonrası; porsiyonda ~47 gr protein", ["sporcu", "ozelmenu"], []),
  ("Ara öğün", "Fırında yumurtalı lorlu patates", TY, "Yumurta", 40, "Orta", "Antrenman sonrası karbonhidrat ve protein birlikte; porsiyonda ~22 gr protein", ["sporcu", "ozelmenu", "vej"], []),
  ("Ara öğün", "Tavuk göğüslü kaşarlı tam buğday tost", TY, "Tavuk", 20, "Orta", "Antrenman sonrası; porsiyonda ~40 gr protein", ["sporcu", "ozelmenu"], []),
]
BESIN.update({
  "Kakaolu fıstık ezmeli protein shake": (400, 22),
  "Lorlu kakaolu protein puding": (380, 28),
  "Fıstık ezmeli yulaflı protein bar": (460, 20),
  "Humuslu tavuklu dürüm": (500, 40),
  "Hindi fümeli peynirli salatalık rulosu": (180, 18),
  "Yulaf kaplı fırın tavuk çubukları": (380, 42),
  "Haşlanmış yumurtalı avokado tost": (480, 22),
  "Lorlu ballı meyve kasesi": (400, 25),
  "Ton balıklı salatalık kayıkları": (250, 30),
  "Nohutlu yumurta salatası kutusu": (360, 24),
  "Peynirli yumurtalı lavaş rulo": (470, 23),
  "Haşlanmış tavuk göğüslü cacık kasesi": (350, 47),
  "Fırında yumurtalı lorlu patates": (410, 22),
  "Tavuk göğüslü kaşarlı tam buğday tost": (450, 40),
})
T.update({
  "Kakaolu fıstık ezmeli protein shake": (
    "5 su bardağı soğuk süt, 500 gr süzme yoğurt, 3 adet olgun muz, 5 yemek kaşığı fıstık ezmesi (şekersiz), 2 yemek kaşığı kakao, 5 tatlı kaşığı bal, 1 su bardağı buz",
    "Muzları soyup iri parçalara bölün / Blendere sütün yarısını, yoğurdu, muzları, fıstık ezmesini, kakaoyu ve balı koyun / Yüksek devirde 30-40 saniye pürüzsüz olana kadar çekin / Kalan sütü ve buzu ekleyip 20 saniye daha çekin / Tadına bakın; daha tatlı isterseniz 1 tatlı kaşığı bal daha ekleyip birkaç saniye çekin / Bardaklara paylaştırıp hemen için",
    "Muzları dilimleyip dondurucuda saklarsanız buz koymadan koyu ve soğuk bir shake olur. Blender küçükse iki seferde hazırlayın, taşırırsınız."),
  "Lorlu kakaolu protein puding": (
    "750 gr lor peyniri, 500 gr süzme yoğurt, 4 yemek kaşığı kakao, 5 yemek kaşığı bal, 1 paket vanilin, yarım su bardağı iri kırılmış fındık, 1 adet muz",
    "Lor peyniri, süzme yoğurt, kakao, bal ve vanilini derin bir kaba koyun / El blenderıyla 1-2 dakika lorun taneleri kaybolup kremamsı bir kıvam alana kadar çekin / Tadına bakın; gerekirse 1 yemek kaşığı daha bal ekleyip karıştırın / Karışımı 5 kaseye paylaştırın / Kaseleri buzdolabında en az 30 dakika soğutun / Servis ederken üzerine dilimlenmiş muz ve kırık fındık serpin",
    "Lor blenderdan geçmezse taneli kalır; sabırla pürüzsüz olana kadar çekin. Kapalı kapta buzdolabında 2 gün dayanır, haftalık hazırlamaya uygundur."),
  "Fıstık ezmeli yulaflı protein bar": (
    "2 su bardağı yulaf ezmesi, 0,75 su bardağı fıstık ezmesi (şekersiz), 1 su bardağı yağsız süt tozu, 4 yemek kaşığı bal, 2 yemek kaşığı kakao, yarım su bardağı süt, yarım su bardağı kuru üzüm, 1 çay kaşığı tarçın, 1 tutam tuz",
    "Küçük tencerede fıstık ezmesi ve balı kısık ateşte 1-2 dakika karıştırarak akışkan hale getirin ve ocaktan alın / Geniş bir kapta yulaf, süt tozu, kakao, tarçın ve tuzu karıştırın / Fıstık ezmeli karışımı kuru malzemeye dökün; sütü azar azar ekleyerek kaşıkla yoğurun / Kuru üzümü ekleyip karışım elle sıkınca dağılmayan bir kıvam alana kadar karıştırın / Yaklaşık 20x20 cm kabı yağlı kağıtla kaplayın, karışımı yayıp kaşığın tersiyle sıkıca bastırın / Buzdolabında en az 1 saat sertleşmeye bırakın / Kabın içinden çıkarıp 10 bar halinde kesin; her porsiyon 2 bardır",
    "Karışımı kaba iyice bastırmazsanız kesince dağılır. Barları yağlı kağıda tek tek sarıp buzdolabında 1 hafta saklayabilirsiniz."),
  "Humuslu tavuklu dürüm": (
    "5 adet tam buğday lavaş, 600 gr tavuk göğsü, 1,5 su bardağı humus (hazır ya da ev yapımı), 2 adet domates, 1 adet salatalık, 5 yaprak marul, yarım demet maydanoz, 2 yemek kaşığı zeytinyağı, 1 çay kaşığı kimyon, 1 çay kaşığı pul biber, tuz, karabiber",
    "Tavuk göğsünü kelebek şeklinde açıp inceltin; zeytinyağı, kimyon, pul biber, tuz ve karabiberle ovun / Döküm ya da yapışmaz tavayı yüksek ateşte ısıtın, tavukları her yüzü 4-5 dakika kızarana kadar pişirin / Pişen tavukları 5 dakika dinlendirip ince şeritler halinde dilimleyin / Domatesi ve salatalığı ince dilimleyin, marulu ve maydanozu doğrayın / Lavaşları kuru tavada her yüzü 15'er saniye ısıtıp yumuşatın / Her lavaşın ortasına 3 yemek kaşığı humus sürün; tavuk ve sebzeleri dizin / Lavaşın alt kenarını ve yanlarını içe katlayıp sıkıca sarın, ortadan çapraz kesip servis edin",
    "Tavuğu dilimlemeden önce dinlendirirseniz suyu içinde kalır ve dürüm kurumaz. Spor çantasına koyacaksanız alüminyum folyoya sarın."),
  "Hindi fümeli peynirli salatalık rulosu": (
    "300 gr dilimlenmiş hindi füme, 3 adet uzun salatalık, 200 gr labne peyniri, 200 gr lor peyniri, yarım demet dereotu, 1 tatlı kaşığı pul biber, karabiber",
    "Labne ve loru bir kasede ezerek karıştırın; ince kıyılmış dereotu, pul biber ve karabiberi ekleyin / Salatalıkları yıkayıp uçlarını kesin ve boylamasına 4'e bölerek çubuk yapın / Hindi füme dilimlerini tezgaha yayın / Her dilimin üzerine 1 tatlı kaşığı peynirli karışım sürün / Kenarına bir salatalık çubuğu koyup sıkıca rulo yapın / Rulolar açılırsa kürdanla tutturun ve servis tabağına dizin",
    "Hindi füme zaten tuzlu olduğu için peynir karışımına tuz koymayın. Salatalığın çekirdekli kısmını kazırsanız rulo sulanmaz."),
  "Yulaf kaplı fırın tavuk çubukları": (
    "750 gr tavuk göğsü, 1,5 su bardağı yulaf ezmesi, 2 adet yumurta, 2 yemek kaşığı süt, 2 yemek kaşığı zeytinyağı, 1 tatlı kaşığı toz kırmızı biber, 1 çay kaşığı kekik, 1 çay kaşığı sarımsak tozu, tuz, karabiber. Sosu için: 1 su bardağı süzme yoğurt, 1 diş sarımsak, yarım demet dereotu, tuz",
    "Fırını 200 dereceye ısıtın, tepsiye yağlı kağıt serin / Tavuk göğsünü parmak kalınlığında uzun çubuklar halinde kesin; tuz ve karabiberle tatlandırın / Yulafı rondoda 3-4 saniye çekip iri kırıntı haline getirin; toz biber, kekik ve sarımsak tozuyla karıştırın / Yumurtaları sütle bir kasede çırpın / Tavuk çubuklarını önce yumurtaya batırın, sonra yulafa bastırarak her yüzünü kaplayın ve tepsiye aralıklı dizin / Üzerlerine zeytinyağını gezdirin; 200 derece fırında orta rafta 20-22 dakika, yarısında bir kez çevirerek altın rengi olana kadar pişirin / Bu sırada yoğurdu ezilmiş sarımsak, kıyılmış dereotu ve tuzla karıştırın; çubukları sosla birlikte servis edin",
    "Yulafı biraz kırarsanız tavuğa daha iyi yapışır ve çıtır olur. Çubukları tepsiye birbirine değmeden dizin, yoksa buharlanıp yumuşar."),
  "Haşlanmış yumurtalı avokado tost": (
    "10 dilim tam buğday ekmeği, 10 adet yumurta, 3 adet olgun avokado, yarım limonun suyu, 10 adet çeri domates, 1 çay kaşığı pul biber, 1 çay kaşığı kekik, tuz, karabiber",
    "Yumurtaları tencereye koyup üzerini geçecek kadar su ekleyin; kaynamaya başladıktan sonra orta ateşte 9 dakika haşlayın / Haşlanan yumurtaları soğuk suya alıp 5 dakika bekletin, soyup dilimleyin / Avokadoları ikiye bölüp çekirdeklerini çıkarın ve içlerini kaşıkla bir kaseye alın / Avokadoyu çatalla ezin; limon suyu, tuz ve karabiberle karıştırın / Ekmek dilimlerini tost makinesinde ya da kuru tavada her yüzü 1-2 dakika kızartın / Her dilime avokado ezmesi sürün; üzerine yumurta dilimlerini ve ikiye bölünmüş çeri domatesleri dizin / Pul biber ve kekik serpip hemen servis edin",
    "Avokado havayla temas edince kararır; limon suyunu hemen ekleyin ve ezmeyi servisten hemen önce hazırlayın. Avokado sertse kağıda sarıp 1-2 gün oda sıcaklığında bekletin."),
  "Lorlu ballı meyve kasesi": (
    "1 kg lor peyniri, 5 yemek kaşığı bal, 2 adet muz, 2 su bardağı mevsim meyvesi (çilek ya da elma ya da mandalina), yarım su bardağı iri kırılmış ceviz, 1 çay kaşığı tarçın",
    "Lor peynirini bir kasede çatalla ezerek yumuşatın; isterseniz 2-3 yemek kaşığı sütle daha kremamsı yapın / Muzları halka, diğer meyveleri küçük küp doğrayın / Loru 5 kaseye paylaştırın / Her kasenin üzerine meyveleri yerleştirin / Üzerine birer yemek kaşığı bal gezdirin / Ceviz ve tarçın serpip hemen servis edin",
    "Lor peyniri tuzsuz olanından seçin; tuzlu lor balla uyuşmaz. Meyveleri önceden doğrarsanız suyunu salar, servis anında doğrayın."),
  "Ton balıklı salatalık kayıkları": (
    "4 kutu ton balığı (her biri 160 gr süzülmüş ağırlık yaklaşık 120 gr), 4 adet uzun salatalık, 1 su bardağı süzme yoğurt, 3 yemek kaşığı konserve mısır, 2 adet taze soğan, yarım demet dereotu, yarım limonun suyu, 1 yemek kaşığı zeytinyağı, 1 çay kaşığı pul biber, tuz, karabiber",
    "Ton balıklarının yağını ya da suyunu iyice süzün ve bir kasede çatalla didikleyin / Taze soğanı ve dereotunu ince kıyın; mısırı süzün / Ton balığına süzme yoğurt, mısır, taze soğan, dereotu, limon suyu, zeytinyağı, tuz ve karabiberi ekleyip karıştırın / Salatalıkları yıkayıp boylamasına ikiye bölün / Çay kaşığıyla salatalıkların çekirdekli kısmını kazıyarak kayık şekli verin / Ton balıklı harcı kayıkların içine bol bol doldurun / Üzerine pul biber serpip soğuk servis edin",
    "Ton balığının suyunu iyice süzmezseniz harç sulanır. Harcı önceden hazırlayıp buzdolabında saklayın, salatalıkları servis anında doldurun."),
  "Nohutlu yumurta salatası kutusu": (
    "10 adet yumurta, 2 su bardağı haşlanmış nohut, 1 su bardağı süzme yoğurt, 2 adet kornişon turşu, 3 adet taze soğan, yarım demet maydanoz, yarım demet dereotu, 2 yemek kaşığı zeytinyağı, 1 tatlı kaşığı hardal, 1 çay kaşığı pul biber, tuz, karabiber",
    "Yumurtaları kaynamaya başladıktan sonra orta ateşte 9 dakika haşlayın; soğuk suda 5 dakika bekletip soyun / Yumurtaları iri doğrayın; turşuyu, taze soğanı, maydanozu ve dereotunu ince kıyın / Nohudu süzün; konserve ise iyice yıkayın / Ayrı bir kasede yoğurt, zeytinyağı, hardal, pul biber, tuz ve karabiberi çırparak sosu hazırlayın / Yumurta, nohut, turşu ve yeşillikleri geniş bir kapta birleştirin / Sosu ekleyip yumurtalar fazla ezilmeden kaşıkla nazikçe karıştırın / 5 saklama kabına paylaştırıp buzdolabında saklayın; soğuk servis edin",
    "Yumurtayı 9 dakikadan fazla haşlarsanız sarısı yeşillenir ve kükürt kokar. Kapalı kapta buzdolabında 2 gün taze kalır."),
  "Peynirli yumurtalı lavaş rulo": (
    "5 adet tam buğday lavaş, 8 adet yumurta, 200 gr beyaz peynir, yarım demet maydanoz, 2 adet domates, 1 adet yeşil biber, 1 yemek kaşığı tereyağı, 1 yemek kaşığı zeytinyağı, 1 çay kaşığı pul biber, karabiber",
    "Yumurtaları derin bir kasede çırpın; ufalanmış beyaz peyniri, kıyılmış maydanozu, pul biberi ve karabiberi ekleyin / Domatesleri ve biberi küçük küp doğrayın / Geniş tavada tereyağı ve zeytinyağını orta ateşte ısıtın; biberi 2 dakika, domatesi 2 dakika daha çevirin / Yumurtalı karışımı tavaya dökün; kısık ateşte spatulayla yavaşça karıştırarak yumurtalar yumuşak kıvamda pişene kadar 3-4 dakika pişirin / Lavaşları kuru tavada her yüzü 15'er saniye ısıtıp yumuşatın / Yumurtalı harcı lavaşlara paylaştırın; alt kenarı ve yanları içe katlayıp sıkıca sarın / Ortadan kesip sıcak servis edin",
    "Peynir tuzlu olduğu için yumurtaya tuz eklemeyin. Yumurtayı kısık ateşte yumuşak pişirin; kuru pişerse rulo boğazda kalır."),
  "Haşlanmış tavuk göğüslü cacık kasesi": (
    "750 gr tavuk göğsü, 750 gr süzme yoğurt, 3 adet salatalık, 2 diş sarımsak, yarım demet dereotu, 1 yemek kaşığı kuru nane, 2 yemek kaşığı zeytinyağı, 1 adet defne yaprağı, 1 adet kuru soğan, tuz, karabiber",
    "Tavuk göğsünü tencereye alın; soğan, defne yaprağı ve üzerini geçecek kadar suyla kaynatın / Kaynadıktan sonra köpüğünü alın, kısık ateşte 20-25 dakika pişirin ve suyunda ılımaya bırakın / Tavuğu suyundan çıkarıp elle iplik iplik didikleyin / Salatalıkları küçük küp doğrayın ya da rendeleyip suyunu sıkın / Süzme yoğurdu ezilmiş sarımsak, kıyılmış dereotu, nane, tuz ve karabiberle çırpın; salatalığı ekleyip karıştırın / Cacığı 5 kaseye paylaştırın, üzerine didiklenmiş tavuğu yerleştirin / Zeytinyağı gezdirip soğuk servis edin",
    "Tavuğu suyunda ılıtırsanız kurumaz ve yumuşak kalır. Tavuk suyunu dökmeyin; çorba ya da pilav için dondurabilirsiniz."),
  "Fırında yumurtalı lorlu patates": (
    "1 kg patates, 6 adet yumurta, 250 gr lor peyniri, 100 gr rendelenmiş kaşar, yarım demet maydanoz, 2 yemek kaşığı zeytinyağı, 1 tatlı kaşığı toz kırmızı biber, 1 çay kaşığı kekik, tuz, karabiber",
    "Fırını 200 dereceye ısıtın / Patatesleri soyup küçük küp doğrayın; zeytinyağı, toz biber, kekik, tuz ve karabiberle harmanlayın / Patatesleri fırın kabına yayın ve 200 derece fırında orta rafta kenarları kızarana kadar 20-25 dakika pişirin / Bu sırada yumurtaları bir kasede çırpın; lor peynirini ve kıyılmış maydanozu ekleyip karıştırın / Patatesleri fırından alın, yumurtalı lorlu karışımı üzerine eşit şekilde dökün / Üzerine kaşar serpip fırına geri verin; yumurta pişip kaşar kızarana kadar 10-12 dakika daha pişirin / 5 dakika dinlendirip dilimleyerek sıcak ya da ılık servis edin",
    "Patatesi önce tek başına pişirmezseniz yumurta piştiğinde patates çiğ kalır. Dilimleri saklama kabında buzdolabında 2 gün saklayabilirsiniz."),
  "Tavuk göğüslü kaşarlı tam buğday tost": (
    "10 dilim tam buğday ekmeği, 500 gr tavuk göğsü, 200 gr dilim kaşar, 3 yemek kaşığı süzme yoğurt, 1 tatlı kaşığı hardal, 2 adet domates, 1 avuç roka, 1 çay kaşığı kekik, 1 çay kaşığı pul biber, tuz, karabiber",
    "Tavuk göğsünü tencerede üzerini geçecek kadar suyla kaynatın; kaynayınca kısık ateşte 20 dakika pişirip suyunda ılıtın / Tavuğu didikleyin; süzme yoğurt, hardal, kekik, pul biber, tuz ve karabiberle karıştırın / Domatesleri ince dilimleyin / Ekmeklerin 5 tanesine birer dilim kaşar koyun, üzerine tavuklu harcı yayın / Harcın üzerine domates, roka ve ikinci kaşar dilimini koyup diğer ekmekle kapatın / Tostları ısınmış tost makinesinde ya da üzerine ağırlık koyarak kısık ateşte tavada her yüzü 3-4 dakika kaşar eriyene kadar kızartın / Çapraz kesip sıcak servis edin",
    "Tavuklu harcı kaşarın arasına koymak harcın ekmeği ıslatmasını önler. Akşamdan kalan haşlanmış ya da fırın tavukla da olur."),
})
