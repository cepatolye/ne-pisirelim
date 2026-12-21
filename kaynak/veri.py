import json
T="Tüm yıl"; K="Kış"; I="İlkbahar"; Y="Yaz"; S="Sonbahar"
def m(*a): return ", ".join(a)
# Tek tek ay adları da kullanılabilir (veri2.AY içinde tanımlı)
HE = m("Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim")  # taze patlıcan / yaz sebzesi dönemi
EN = m("Ekim", "Kasım", "Aralık", "Ocak", "Şubat", "Mart", "Nisan")  # ıspanak dönemi
R=[]
def c(kat, ad, mev, tur, sure, ag, not_=""):
    R.append([kat, ad, None, mev, tur, sure, ag, not_ or None])
# ÇORBA
for a in [
 ("Mercimek çorbası", T, "Bakliyat", 30, "Hafif", ""),
 ("Ezogelin çorbası", T, "Bakliyat", 35, "Hafif", ""),
 ("Yeşil mercimek çorbası", m(K,S), "Bakliyat", 40, "Orta", ""),
 ("Nohut çorbası", K, "Bakliyat", 45, "Orta", "Nohut akşamdan ıslatılır"),
 ("Yayla çorbası", T, "Yoğurtlu", 25, "Hafif", ""),
 ("Ayran aşı", T, "Yoğurtlu", 40, "Hafif", "Doğu Anadolu / Van. Yazın soğuk da içilir"),
 ("Toyga çorbası", m(K,S), "Yoğurtlu", 35, "Hafif", "Doğu Anadolu"),
 ("Lebeniye çorbası", K, "Yoğurtlu", 50, "Orta", "Nohut ıslatılır; minik kıyma köfteli"),
 ("Tarhana çorbası", m(K,S), "Tahıl", 20, "Hafif", ""),
 ("Domates çorbası", T, "Sebze", 25, "Hafif", ""),
 ("Şehriye çorbası", T, "Tahıl", 20, "Hafif", ""),
 ("Tavuk suyu şehriye çorbası", T, "Tavuk", 40, "Hafif", ""),
 ("Terbiyeli tavuk çorbası", m(K,S), "Tavuk", 45, "Hafif", ""),
 ("Düğün çorbası (dana etiyle)", K, "Et", 100, "Orta", "Kuzu yerine dana"),
 ("Kesme aşı (erişte çorbası)", K, "Tahıl", 40, "Orta", "Doğu Anadolu"),
 ("Tutmaç çorbası", K, "Yoğurtlu", 45, "Orta", "Erişte, yeşil mercimek, yoğurt"),
 ("Un çorbası (tereyağlı)", K, "Tahıl", 20, "Hafif", ""),
 ("Bulgur çorbası (domatesli)", T, "Tahıl", 30, "Hafif", ""),
 ("Sebze çorbası (havuç, patates, bezelye)", T, "Sebze", 35, "Hafif", "Pırasa, kabak, kereviz, brokoli, karnabahar girmez"),
 ("Patates çorbası", K, "Sebze", 30, "Hafif", ""),
 ("Havuç çorbası", K, "Sebze", 30, "Hafif", ""),
 ("Mantar çorbası", m(S,K), "Sebze", 30, "Hafif", ""),
 ("Ispanak çorbası (yoğurtlu)", m(K,I), "Sebze", 30, "Hafif", ""),
 ("Mısır çorbası", m(Y,S), "Sebze", 30, "Hafif", ""),
 ("Cacık (yazın çorba yerine)", Y, "Yoğurtlu", 10, "Hafif", "Sıcak günlerde çorbanın yerine"),
]: c("Çorba", *a)
# ANA YEMEK
for a in [
 ("Karnıyarık", HE, "Kıyma", 60, "Ağır", ""),
 ("Patlıcan musakka", HE, "Kıyma", 60, "Ağır", ""),
 ("Patates musakka", T, "Kıyma", 50, "Orta", ""),
 ("Ali Nazik", HE, "Kıyma", 60, "Orta", "Közlenmiş patlıcan, yoğurt"),
 ("Patlıcan kebabı (fırın)", HE, "Kıyma", 70, "Ağır", ""),
 ("Biber dolması (kıymalı)", HE, "Kıyma", 60, "Orta", ""),
 ("Lahana sarması (kıymalı)", m(K,S), "Kıyma", 90, "Orta", "Zahmetli: hafta sonu"),
 ("Yaprak sarma (kıymalı)", T, "Kıyma", 90, "Orta", "Zahmetli: hafta sonu"),
 ("Kıymalı ıspanak", m(K,I), "Kıyma", 35, "Hafif", "Yanına yoğurt"),
 ("Kapuska (kıymalı lahana)", K, "Kıyma", 45, "Orta", ""),
 ("Fırında köfte patates", T, "Kıyma", 60, "Ağır", ""),
 ("Izgara / tava köfte", T, "Kıyma", 30, "Orta", "Yanına piyaz ya da patates"),
 ("Cızbız köfte", T, "Kıyma", 30, "Orta", ""),
 ("İzmir köfte", T, "Kıyma", 60, "Orta", ""),
 ("Kadınbudu köfte", T, "Kıyma", 50, "Orta", ""),
 ("Sulu köfte (patatesli)", m(K,S), "Kıyma", 45, "Orta", ""),
 ("Ekşili köfte", m(K,S), "Kıyma", 50, "Orta", "Doğu Anadolu"),
 ("İçli köfte", T, "Kıyma", 120, "Ağır", "Zahmetli: misafir / hafta sonu"),
 ("Kıymalı fırın makarna", T, "Kıyma", 50, "Ağır", "Pilav gelmez"),
 ("Kıymalı tepsi böreği", T, "Kıyma", 70, "Ağır", "Pilav gelmez"),
 ("Mantı", T, "Kıyma", 40, "Ağır", "Hazır mantıyla kolay; ev yapımı zahmetli. Pilav gelmez"),
 ("Etli taze fasulye", HE, "Et", 50, "Orta", ""),
 ("Etli bamya", HE, "Et", 50, "Orta", ""),
 ("Etli bezelye", I, "Et", 45, "Orta", ""),
 ("Etli patates yemeği", T, "Et", 45, "Orta", ""),
 ("Etli türlü (kabaksız)", Y, "Et", 60, "Orta", "Kabak konmaz"),
 ("Etli kuru fasulye", m(K,S), "Bakliyat", 70, "Ağır", "Akşamdan ıslatılır. Yanına pilav ve turşu"),
 ("Etli nohut", m(K,S), "Bakliyat", 60, "Ağır", "Akşamdan ıslatılır. Yanına pilav"),
 ("Etli kuru barbunya", m(K,S), "Bakliyat", 70, "Ağır", "Akşamdan ıslatılır"),
 ("Kıymalı yeşil mercimek yemeği", K, "Bakliyat", 45, "Orta", "Yanına bulgur pilavı"),
 ("Keledoş (dana etiyle)", K, "Bakliyat", 90, "Ağır", "Van yemeği; kurut, dövme, nohut. Kuzu yerine dana. Ön hazırlık ister"),
 ("Tas kebabı (dana)", T, "Et", 90, "Orta", ""),
 ("Dana kavurma", T, "Et", 60, "Orta", ""),
 ("Dana sote", T, "Et", 40, "Orta", ""),
 ("Orman kebabı (dana)", T, "Et", 70, "Orta", ""),
 ("Dana haşlama (sebzeli)", K, "Et", 100, "Orta", "Kabak, kereviz girmez"),
 ("Hünkar beğendi (dana)", HE, "Et", 80, "Ağır", "Zahmetli: misafir"),
 ("Et güveç", HE, "Et", 80, "Orta", ""),
 ("Tavuk sote", T, "Tavuk", 30, "Hafif", ""),
 ("Fırında tavuk but ve patates", T, "Tavuk", 70, "Orta", ""),
 ("Tavuk şiş (fırın / tava)", T, "Tavuk", 40, "Hafif", "Akşamdan marine edilebilir"),
 ("Tavuk pirzola", T, "Tavuk", 30, "Hafif", ""),
 ("Tavuk döner (ev usulü)", T, "Tavuk", 40, "Orta", "Akşamdan marine edilebilir"),
 ("Tavuk köfte", T, "Tavuk", 40, "Hafif", ""),
 ("Tavuklu bezelye", I, "Tavuk", 40, "Hafif", ""),
 ("Tavuk güveç (sebzeli, kabaksız)", HE, "Tavuk", 60, "Orta", ""),
 ("Tavuklu patates yemeği", T, "Tavuk", 45, "Hafif", ""),
 ("Tavuk kapama (pilavlı)", T, "Tavuk", 70, "Orta", "İçinde pilav var, ayrı pilav gelmez"),
 ("Hamsi tava", m(S,K,"Mart"), "Balık", 30, "Orta", "Eylül–Mart (av yasağı 15 Nisan–1 Eylül)"),
 ("Palamut (tava / ızgara)", m(S,"Aralık"), "Balık", 30, "Orta", ""),
 ("Mezgit tava", K, "Balık", 30, "Hafif", ""),
 ("İnci kefali tava", m("Ağustos",S,K,"Mart"), "Balık", 30, "Hafif", "Van Gölü. Av yasağı 15 Nisan–15 Temmuz arasında gelmez"),
 ("Alabalık (tava / fırın)", T, "Balık", 30, "Hafif", ""),
 ("Fırında levrek / çipura", T, "Balık", 40, "Hafif", ""),
 ("Ispanaklı tepsi böreği", EN, "Hamur", 60, "Orta", "Etsiz gün. Yanına çorba ve cacık"),
 ("Patatesli börek", T, "Hamur", 60, "Orta", "Etsiz gün"),
 ("Fırın makarna (beşamelli)", T, "Hamur", 50, "Orta", "Pilav gelmez"),
 ("Patates oturtma (yumurtalı)", T, "Yumurta", 30, "Hafif", "Etsiz, ekonomik gün"),
]: c("Ana yemek", *a)
# YANINDA
for a in [
 ("Şehriyeli pirinç pilavı", T, "Pilav", 25, "Orta", ""),
 ("Sade pirinç pilavı", T, "Pilav", 25, "Orta", ""),
 ("Bulgur pilavı (domatesli)", T, "Pilav", 25, "Orta", ""),
 ("Biberli bulgur pilavı", m(Y,S), "Pilav", 25, "Orta", ""),
 ("Mercimekli bulgur pilavı", m(K,S), "Pilav", 30, "Orta", ""),
 ("Nohutlu pilav", T, "Pilav", 30, "Orta", "Haşlanmış nohutla kolay"),
 ("Firik pilavı", m(S,K), "Pilav", 30, "Orta", ""),
 ("Domatesli pilav", Y, "Pilav", 25, "Orta", ""),
 ("Arpa şehriye pilavı", T, "Pilav", 20, "Orta", ""),
 ("İç pilav (ciğersiz)", T, "Pilav", 40, "Ağır", "Misafir menüsü"),
 ("Tereyağlı erişte", T, "Makarna", 20, "Orta", ""),
 ("Salçalı makarna", T, "Makarna", 15, "Orta", ""),
 ("Patates püresi", T, "Patates", 25, "Orta", ""),
 ("Fırın patates", T, "Patates", 40, "Orta", ""),
 ("Patates kızartması", T, "Patates", 25, "Orta", ""),
 ("Yok (bugün pilav gerekmez)", T, "—", 0, "—", "Makarna, mantı, börek ya da pilavlı yemeklerde"),
]: c("Yanında", *a)
# SALATA / MEZE
for a in [
 ("Çoban salatası", m(Y,S), "Salata", 10, "Hafif", ""),
 ("Mevsim salatası (marul, havuç, nar)", m(K,S), "Salata", 10, "Hafif", ""),
 ("Yeşil salata (marul)", T, "Salata", 10, "Hafif", ""),
 ("Lahana salatası", K, "Salata", 10, "Hafif", ""),
 ("Kırmızı lahana salatası", K, "Salata", 10, "Hafif", ""),
 ("Roka salatası", T, "Salata", 10, "Hafif", "Balıkla iyi gider"),
 ("Soğan salatası (sumaklı)", T, "Salata", 10, "Hafif", "Balık ve köfteyle"),
 ("Gavurdağı salatası", Y, "Salata", 15, "Hafif", ""),
 ("Pancar salatası", K, "Salata", 15, "Hafif", ""),
 ("Semizotu salatası (yoğurtlu)", m(I,Y), "Salata", 10, "Hafif", ""),
 ("Piyaz", T, "Salata", 15, "Orta", "Köfteyle"),
 ("Patates salatası", T, "Salata", 25, "Orta", ""),
 ("Kısır", T, "Salata", 20, "Orta", ""),
 ("Mercimek köftesi", T, "Meze", 40, "Orta", ""),
 ("Cacık", T, "Meze", 10, "Hafif", ""),
 ("Haydari", T, "Meze", 10, "Hafif", ""),
 ("Yoğurtlu havuç", T, "Meze", 15, "Hafif", ""),
 ("Yoğurtlu patlıcan", Y, "Meze", 25, "Hafif", ""),
 ("Patlıcan salatası (köz)", Y, "Meze", 25, "Hafif", ""),
 ("Acılı ezme", m(Y,S), "Meze", 15, "Hafif", ""),
 ("Turşu (ev turşusu)", T, "Eşlikçi", 0, "Hafif", "Kuru fasulye ve nohutla"),
 ("Zeytinyağlı taze fasulye", Y, "Zeytinyağlı", 45, "Hafif", "Zeytinyağlılar ana yemek değil, yanında gelir"),
 ("Zeytinyağlı barbunya", Y, "Zeytinyağlı", 50, "Hafif", ""),
 ("Zeytinyağlı bezelye", I, "Zeytinyağlı", 35, "Hafif", ""),
 ("Zeytinyağlı biber dolması", Y, "Zeytinyağlı", 60, "Hafif", "Zahmetli"),
 ("Zeytinyağlı yaprak sarma", m(I,Y), "Zeytinyağlı", 90, "Hafif", "Zahmetli"),
 ("Zeytinyağlı lahana sarması", K, "Zeytinyağlı", 90, "Hafif", "Zahmetli"),
]: c("Salata / meze", *a)
# TATLI
for a in [
 ("Mevsim meyvesi", T, "Meyve", 0, "Hafif", "Çoğu akşam bu gelecek; yapılan tatlı haftada 2–3 kez"),
 ("Sütlaç", T, "Sütlü", 40, "Hafif", ""),
 ("Fırın sütlaç", T, "Sütlü", 50, "Hafif", ""),
 ("Muhallebi", T, "Sütlü", 25, "Hafif", ""),
 ("Keşkül", T, "Sütlü", 30, "Hafif", ""),
 ("Ev pudingi (kakaolu / vanilyalı)", T, "Sütlü", 20, "Hafif", ""),
 ("Supangle", T, "Sütlü", 30, "Orta", ""),
 ("Sütlü irmik tatlısı", T, "Sütlü", 25, "Hafif", ""),
 ("İrmik helvası", T, "Helva", 30, "Orta", "Balık akşamına yakışır"),
 ("Un helvası", K, "Helva", 30, "Orta", ""),
 ("Revani", T, "Şerbetli", 50, "Ağır", "Ağır yemekten sonra gelmez"),
 ("Şekerpare", T, "Şerbetli", 60, "Ağır", "Ağır yemekten sonra gelmez"),
 ("Kalburabastı", T, "Şerbetli", 60, "Ağır", ""),
 ("Ekmek kadayıfı", T, "Şerbetli", 40, "Ağır", ""),
 ("Baklava (hazır yufkayla)", T, "Şerbetli", 90, "Ağır", "Bayram ve misafir"),
 ("Güllaç", T, "Sütlü", 30, "Hafif", "Ramazan"),
 ("Aşure", T, "Diğer", 120, "Orta", "Muharrem ayı. Akşamdan ıslatılır"),
 ("Lokma", T, "Şerbetli", 60, "Ağır", "Kandil geceleri"),
 ("Ayva tatlısı", m(S,K), "Meyveli", 60, "Orta", ""),
 ("Fırında tarçınlı elma", m(S,K), "Meyveli", 35, "Hafif", ""),
 ("Komposto / hoşaf", T, "Meyveli", 25, "Hafif", "Kışın kuru meyveyle"),
 ("Ev keki", T, "Kek", 45, "Orta", ""),
 ("Islak kek", T, "Kek", 45, "Orta", ""),
 ("Mozaik pasta", T, "Pişmeyen", 20, "Orta", ""),
]: c("Tatlı", *a)

# ---- GENEL TÜRK MUTFAĞI (Karadeniz hariç; kardeş onayından geçmedi, daha seyrek gelir) ----
GENEL_BAS = len(R)
for a in [
 ("Yüksük çorbası", m(K,S), "Tahıl", 45, "Orta", "İç Anadolu; minik hamurlu"),
 ("Arabaşı çorbası (tavuklu)", K, "Tavuk", 60, "Orta", "Konya; hamuru ayrı yenir"),
 ("Malhıta çorbası", m(K,S), "Bakliyat", 40, "Hafif", "Gaziantep; mercimek ve bulgur"),
 ("Alaca çorbası", m(K,S), "Bakliyat", 45, "Orta", "Gaziantep; yeşil mercimek ve bulgur"),
 ("Firik çorbası", m(K,S), "Tahıl", 40, "Hafif", "Güneydoğu"),
 ("Sütlü pirinç çorbası", K, "Tahıl", 30, "Hafif", "İç Anadolu"),
 ("Analı kızlı çorbası (dana kıymalı)", K, "Kıyma", 90, "Orta", "Güneydoğu. Zahmetli: hafta sonu"),
]: c("Çorba", *a)
for a in [
 ("Çökertme kebabı (dana)", T, "Et", 60, "Ağır", "Muğla; çıtır patates, yoğurt. Pilav gelmez"),
 ("Testi kebabı (dana)", T, "Et", 120, "Orta", "Kapadokya. Zahmetli: hafta sonu"),
 ("Elbasan tava (dana etiyle)", T, "Et", 90, "Ağır", "Yoğurtlu fırın yemeği"),
 ("Kağıt kebabı (dana)", T, "Et", 70, "Orta", ""),
 ("Sac kavurma (dana)", T, "Et", 40, "Orta", ""),
 ("Maklube (tavuklu)", HE, "Tavuk", 80, "Ağır", "Hatay; içinde pilav var, ayrı pilav gelmez"),
 ("Tepsi kebabı (dana kıyma)", T, "Kıyma", 60, "Ağır", "Hatay"),
 ("Fırında beyti (dana)", T, "Kıyma", 50, "Ağır", ""),
 ("Patlıcan oturtma (kıymalı)", HE, "Kıyma", 50, "Orta", ""),
 ("Kuru dolma (patlıcan ve biber)", m(K,S), "Kıyma", 100, "Orta", "Gaziantep. Zahmetli: hafta sonu"),
 ("Tavuk tandır (fırında)", T, "Tavuk", 90, "Orta", "Akşamdan marine edilebilir"),
 ("Fırında tavuk kanat ve patates", T, "Tavuk", 50, "Orta", ""),
 ("Tavuklu bamya", Y, "Tavuk", 45, "Orta", ""),
 ("Mantarlı tavuk sote", T, "Tavuk", 30, "Hafif", ""),
 ("Fırında balık buğulama", T, "Balık", 40, "Hafif", "Ege"),
 ("Sardalya tava", m(S,K), "Balık", 25, "Orta", "Ege"),
 ("Lüfer / çinekop ızgara", S, "Balık", 30, "Orta", "Marmara"),
 ("Ev lahmacunu", T, "Hamur", 60, "Orta", "Pilav gelmez"),
 ("Kıymalı pide (ev)", T, "Hamur", 60, "Orta", "Pilav gelmez"),
 ("Su böreği", T, "Hamur", 120, "Ağır", "Zahmetli: misafir. Pilav gelmez"),
 ("Peynirli gözleme", T, "Hamur", 40, "Orta", "Pilav gelmez"),
 ("Hasanpaşa köfte", T, "Kıyma", 60, "Ağır", "Patates püreli"),
 ("Terbiyeli köfte (sulu)", m(K,S), "Kıyma", 45, "Orta", ""),
 ("Kaşarlı köfte", T, "Kıyma", 40, "Orta", ""),
 ("Islama köfte", T, "Kıyma", 40, "Ağır", "Sakarya. Pilav gelmez"),
 ("Etli ekmek", T, "Hamur", 60, "Orta", "Konya. Pilav gelmez"),
 ("Kayseri yağlaması", T, "Hamur", 90, "Ağır", "Zahmetli: hafta sonu. Pilav gelmez"),
 ("Ankara tava (dana)", T, "Et", 90, "Ağır", "İçinde pilav var, ayrı pilav gelmez"),
 ("Ev usulü İskender (dana)", T, "Et", 50, "Ağır", "Bursa. Pilav gelmez"),
 ("Beğendili tavuk", HE, "Tavuk", 50, "Ağır", ""),
]: c("Ana yemek", *a)
for a in [
 ("Perde pilavı (tavuklu)", T, "Pilav", 90, "Ağır", "Siirt. Zahmetli: misafir"),
 ("Kuskus pilavı", T, "Makarna", 20, "Orta", ""),
 ("Domates soslu spagetti", T, "Makarna", 20, "Orta", ""),
]: c("Yanında", *a)
for a in [
 ("Humus", T, "Meze", 15, "Hafif", "Akdeniz"),
 ("Atom (yoğurtlu acı biber)", T, "Meze", 10, "Hafif", "Ege"),
 ("Babagannuş", Y, "Meze", 30, "Hafif", ""),
 ("Şakşuka (kabaksız)", Y, "Meze", 40, "Hafif", "Patlıcan ve biber"),
 ("Fava", T, "Meze", 40, "Hafif", "Ege"),
 ("Muhammara", T, "Meze", 15, "Hafif", "Gaziantep; ceviz ve biber"),
 ("Etsiz çiğ köfte", T, "Meze", 40, "Orta", "Marul ve limonla"),
 ("Rus salatası", T, "Salata", 30, "Orta", ""),
 ("Sigara böreği", T, "Meze", 30, "Orta", "Peynirli"),
]: c("Salata / meze", *a)
for a in [
 ("Kazandibi", T, "Sütlü", 60, "Orta", ""),
 ("Kemalpaşa tatlısı", T, "Şerbetli", 40, "Ağır", ""),
 ("Künefe (hazır kadayıfla)", T, "Şerbetli", 40, "Ağır", "Hatay"),
 ("Lor tatlısı", T, "Şerbetli", 60, "Orta", ""),
 ("Tavuk göğsü (tatlı)", T, "Sütlü", 60, "Orta", ""),
 ("Zerde", m(Y,S), "Diğer", 40, "Hafif", ""),
 ("Höşmerim", T, "Sütlü", 30, "Orta", "Balıkesir"),
 ("Tulumba tatlısı", T, "Şerbetli", 50, "Ağır", ""),
 ("Tel kadayıf (cevizli)", T, "Şerbetli", 50, "Ağır", ""),
 ("Trileçe", T, "Sütlü", 50, "Orta", ""),
]: c("Tatlı", *a)

# ---- OSMANLI SARAY MUTFAĞI (yeni; kuzu yerine dana) ----
SARAY_BAS = len(R)
for a in [
 ("Bademli saray çorbası (tavuklu)", m(K,S), "Tavuk", 50, "Orta", "Badem ve tavuk suyuyla"),
 ("Ekşili mercimek çorbası (sumaklı)", m(K,S), "Bakliyat", 40, "Hafif", "Nar ekşisi ve sumakla"),
 ("Sultan çorbası (sebzeli, terbiyeli)", T, "Sebze", 40, "Hafif", ""),
]: c("Çorba", *a)
for a in [
 ("Mahmudiye (kayısılı tavuk)", T, "Tavuk", 50, "Orta", "Kuru kayısı, badem, kuş üzümü"),
 ("Mutancana (dana)", T, "Et", 90, "Ağır", "Kuru kayısı, üzüm ve bademle tatlı-ekşi et"),
 ("İslim kebabı (dana)", Y, "Et", 90, "Ağır", "Patlıcana sarılı et. Zahmetli: hafta sonu"),
 ("Etli ayva dolması", m(S,K), "Kıyma", 70, "Orta", ""),
 ("Kavun dolması", Y, "Kıyma", 80, "Orta", "Zahmetli: misafir"),
 ("Talaş böreği (dana)", T, "Et", 70, "Ağır", "Pilav gelmez"),
 ("Beykoz kebabı (dana)", Y, "Et", 90, "Ağır", "Patlıcan yuvalarında et"),
 ("Fırında dana incik", m(K,S), "Et", 150, "Ağır", "Uzun pişer. Zahmetli: hafta sonu"),
 ("Paşa köftesi", T, "Kıyma", 60, "Ağır", "Patates püresi ve beşamel üstüne köfte"),
 ("Kağıtta levrek", T, "Balık", 40, "Hafif", ""),
 ("Uskumru dolması", m(S,K), "Balık", 90, "Orta", "Zahmetli: misafir"),
 ("Saray kebabı (beğendili dana)", HE, "Et", 80, "Ağır", "Patlıcan beğendisi ve yoğurtla"),
]: c("Ana yemek", *a)
for a in [
 ("Acem pilavı (bademli, üzümlü)", T, "Pilav", 40, "Orta", ""),
 ("Kestaneli pilav", K, "Pilav", 40, "Orta", ""),
 ("Patlıcanlı pilav", Y, "Pilav", 45, "Orta", ""),
]: c("Yanında", *a)
for a in [
 ("Çerkez tavuğu", T, "Meze", 50, "Orta", "Cevizli"),
 ("Tarator (cevizli)", T, "Meze", 15, "Hafif", ""),
 ("Patlıcan beğendi meze", Y, "Meze", 40, "Hafif", ""),
]: c("Salata / meze", *a)
for a in [
 ("Saray lokması", T, "Şerbetli", 50, "Orta", ""),
 ("Paluze (pelte)", T, "Diğer", 20, "Hafif", ""),
 ("Sakızlı muhallebi", T, "Sütlü", 30, "Hafif", ""),
 ("Kabak tatlısı", m(S,K), "Diğer", 60, "Orta", "Tahin ve cevizle"),
]: c("Tatlı", *a)
# ---- GENEL'E EK: sizin evde yenmeyen ama yaygın sebze yemekleri ----
SEBZE_BAS = len(R)
for a in [
 ("Karnabahar graten", m(K,S), "Sebze", 50, "Orta", ""),
 ("Kabak dolması (kıymalı)", Y, "Kıyma", 60, "Orta", ""),
]: c("Ana yemek", *a)
for a in [
 ("Zeytinyağlı pırasa", m(K,I), "Meze", 45, "Hafif", ""),
 ("Zeytinyağlı enginar", I, "Meze", 50, "Hafif", ""),
 ("Mücver", Y, "Meze", 40, "Hafif", ""),
]: c("Salata / meze", *a)

# ---- BÖLGESEL EKLER (bölge sekmesi için; Karadeniz olanlar sadece orada çıkar) ----
BOLGE_BAS = len(R)
for a in [
 ("Karalahana çorbası", m(K,S), "Sebze", 50, "Orta", "Karadeniz"),
]: c("Çorba", *a)
for a in [
 ("İnegöl köfte", T, "Kıyma", 40, "Orta", "Marmara"),
 ("Tekirdağ köftesi", T, "Kıyma", 40, "Orta", "Marmara"),
 ("Tavuklu keşkek", m(S,K), "Tavuk", 120, "Ağır", "Ege. Zahmetli: hafta sonu. Pilav gelmez"),
 ("Ev usulü Adana kebap (dana)", T, "Kıyma", 40, "Ağır", "Akdeniz. Pilav gelmez"),
 ("Tantuni (dana)", T, "Et", 40, "Orta", "Mersin. Pilav gelmez"),
 ("Tirit (dana)", T, "Et", 90, "Ağır", "İç Anadolu. Pilav gelmez"),
 ("Hingel", m(K,S), "Hamur", 70, "Orta", "Doğu Anadolu; patatesli hamur bohçası. Pilav gelmez"),
 ("Hamsili pilav", m(S,K), "Balık", 70, "Orta", "Karadeniz. Zahmetli: hafta sonu"),
 ("Karalahana sarması (kıymalı)", m(K,S), "Kıyma", 80, "Orta", "Karadeniz"),
 ("Kıymalı karalahana", m(K,S), "Kıyma", 40, "Orta", "Karadeniz"),
]: c("Ana yemek", *a)
for a in [
 ("Mısır ekmeği", T, "Hamur", 40, "Orta", "Karadeniz"),
]: c("Yanında", *a)
for a in [
 ("Fasulye turşusu kavurması", m(K,S), "Meze", 20, "Orta", "Karadeniz"),
]: c("Salata / meze", *a)
for a in [
 ("Peynir helvası", T, "Diğer", 30, "Orta", "Marmara"),
 ("Laz böreği", T, "Sütlü", 60, "Orta", "Karadeniz"),
 ("Kadayıf dolması", T, "Şerbetli", 50, "Ağır", "Doğu Anadolu"),
]: c("Tatlı", *a)

# ---- BÖLGESEL TAM LİSTE (bolge_ek.py) ----
BOLGE2_BAS = len(R)
exec(open('/home/claude/np-repo/kaynak/bolge_ek.py').read())
for e in EK: c(*e[:7])

# ---- DÜNYA MUTFAĞI (dunya_ek.py) ----
DUNYA_BAS = len(R)
exec(open('/home/claude/np-repo/kaynak/dunya_ek.py').read())
for e in DUNYA: c(*e[:7])

# ---- GÜNLÜK EV YEMEKLERİ 2 (Kasım 2026 ekleri; genel havuz, w=0.6) ----
EV2_BAS = len(R)
for a in [
 ("Etsiz kuru fasulye", m(K,S,I), "Bakliyat", 60, "Orta", "Fasulye akşamdan ıslatılır. Yanına pilav ve turşu"),
 ("Etsiz nohut yemeği", m(K,S,I), "Bakliyat", 50, "Orta", "Nohut akşamdan ıslatılır. Yanına pilav"),
 ("Etsiz yeşil mercimek yemeği", m(K,S,I), "Bakliyat", 40, "Hafif", "Yanına bulgur pilavı ve yoğurt"),
 ("Kıymalı patates yemeği", T, "Kıyma", 40, "Orta", ""),
 ("Kıymalı bezelye", m(I,"Haziran"), "Kıyma", 35, "Orta", ""),
 ("Tavuk şinitzel", T, "Tavuk", 35, "Orta", "Yanına patates püresi ya da salata"),
 ("Nohutlu tavuklu pilav", T, "Tavuk", 50, "Orta", "İçinde pilav var, ayrı pilav gelmez"),
 ("Kızartma tabağı (patlıcan, biber, patates)", HE, "Sebze", 45, "Orta", "Sarımsaklı yoğurt ve domates sosuyla. Etsiz gün"),
 ("Fakir mantısı (yoğurtlu kıymalı makarna)", T, "Hamur", 30, "Orta", "Pilav gelmez"),
 ("Fırında uskumru", m("Ekim","Kasım","Aralık","Ocak","Şubat","Mart"), "Balık", 35, "Hafif", "Yanına roka ve soğan salatası"),
 ("Pazı kavurması", m(S,K,I), "Sebze", 30, "Hafif", "Hafif akşam; yanına yoğurt ve bulgur pilavı"),
 ("Sebzeli tavuk haşlama", T, "Tavuk", 60, "Hafif", "Kabak, kereviz girmez"),
 ("Patatesli gözleme", T, "Hamur", 50, "Orta", "Pilav gelmez. Yanına ayran"),
]: c("Ana yemek", *a)
for a in [
 ("Patates köftesi", T, "Patates", 40, "Orta", "Kızartılmış patates köftesi; pilav yerine"),
]: c("Yanında", *a)
for a in [
 ("İmam bayıldı (zeytinyağlı)", HE, "Zeytinyağlı", 70, "Hafif", ""),
 ("Barbunya pilaki", m(S,K,I), "Zeytinyağlı", 60, "Hafif", "Kuru barbunya akşamdan ıslatılır"),
 ("Kuru fasulye pilakisi", m(S,K,I), "Zeytinyağlı", 60, "Hafif", "Fasulye akşamdan ıslatılır"),
 ("Makarna salatası", T, "Salata", 25, "Orta", ""),
 ("Zeytinyağlı karışık dolma (biber, domates, patlıcan)", HE, "Zeytinyağlı", 80, "Hafif", "Zahmetli"),
]: c("Salata / meze", *a)
for a in [
 ("Sütlü Nuriye", T, "Şerbetli", 60, "Orta", "Sütlü şerbetli, hafif baklava"),
 ("Sarığı burma", T, "Şerbetli", 70, "Ağır", "Ağır yemekten sonra gelmez"),
]: c("Tatlı", *a)

# ---- EK MENÜLER VE GENİŞLEMELER (ek/*.py; Kasım 2026 ajan içerikleri) ----
import os
OZEL_BAS = len(R)
OZEL = {}      # yeni satır adı -> {"f": [...], "dm": ..., "w": ...}
OZEL_REF = {}  # mevcut ya da yeni ad -> ek bayraklar
BESIN = {}     # ad -> (kcal, protein)
TGRUP = {}     # tatlı adı -> tatlı grubu
MUTFAK_YENI = []
EK_ARALIK = ['vej_ev.py', 'vej_ozel.py', 'beslenme_kahvalti.py', 'makarna_zy_ara.py', 'vej_ikame.py', 'kis_hasta.py']
def _ek(f):
    p = '/home/claude/np-repo/kaynak/ek/' + f
    if not os.path.exists(p) or f in os.environ.get('EKSKIP', ''): return None
    d = {}; exec(open(p).read(), d); return d
def _var(ad): return any(r[1] == ad for r in R)
def _ekle(satir, f, dm=None, w=1):
    ad = satir[1]
    if _var(ad): OZEL_REF.setdefault(ad, set()).update(x for x in f if x not in ("ozelmenu", "genel")); return
    c(*satir[:7]); OZEL[ad] = {"f": list(f), "dm": dm, "w": w}
_d = _ek('turk_ek.py')
if _d:
    for e in _d['YENI']:
        f = ["genel"] + (["karadeniz"] if (e[6] or "").startswith("Karadeniz") else [])
        _ekle(e, f, w=0.6)
_d = _ek('dunya_ek2.py')
if _d:
    MUTFAK_YENI = _d.get('MUTFAK_YENI', [])
    for e in _d['DUNYA2']: _ekle(e, ["dunya"], dm=e[7])
_d = _ek('tatli_ek.py')
if _d:
    TGRUP.update(_d['REF'])
    for e in _d['YENI']:
        TGRUP[e[1]] = e[3]
        _ekle(e, ["tatlimenu"] + (["ozelmenu"] if e[3].startswith("Çay saati") else ["genel"]) + (["ozel"] if e[3] in ("Pasta", "Bayram ve özel gün") else []), w=0.5)
_d = _ek('sebze_ek.py')
if _d:
    for e in _d['YENI']:
        h = e[7]
        if h == "genel": _ekle(e, ["genel"], w=0.6)
        elif h in ("cocuk", "sporcu", "diyet", "sef"): _ekle(e, [h, "ozelmenu"])
        else: _ekle(e, ["dunya"], dm=h)
    for ad, v in _d.get('BESIN', {}).items(): BESIN.setdefault(ad, tuple(v))
for _dosya, _bayrak in [('cocuk.py', 'cocuk'), ('sporcu.py', 'sporcu'), ('diyet.py', 'diyet'), ('sef.py', 'sef')]:
    _d = _ek(_dosya)
    if not _d: continue
    for ad in _d['REF']: OZEL_REF.setdefault(ad, set()).add(_bayrak)
    for e in _d['YENI']: _ekle(e, [_bayrak, "ozelmenu"])
    for ad, v in _d.get('BESIN', {}).items(): BESIN.setdefault(ad, tuple(v))
# ---- Aralık 2026 genişlemesi: vejetaryen, beslenme, kahvaltı, makarna, zeytinyağlı, ara öğün ----
# YENI satırı: (kat, ad, mevsim, tür, süre, ağırlık, not, [bayraklar], [bölgeler])
BOLGE_EK = {}  # ad -> bölgeler
for _dosya in EK_ARALIK:
    _d = _ek(_dosya)
    if not _d: continue
    for e in _d['YENI']:
        f = list(e[7]) if len(e) > 7 and e[7] else ["genel"]
        if _dosya == "vej_ikame.py": f = ["vejozel" if x == "genel" else x for x in f]
        w = 0.6 if "genel" in f else 1
        _ekle(e, f, w=w)
        if len(e) > 8 and e[8]: BOLGE_EK[e[1]] = list(e[8])
    for ad in _d.get('REF', {}) if isinstance(_d.get('REF'), dict) else []:
        OZEL_REF.setdefault(ad, set()).update(_d['REF'][ad])
    for ad, v in _d.get('BESIN', {}).items(): BESIN.setdefault(ad, tuple(v))

json.dump(R, open('/tmp/yemek/satirlar.json','w'), ensure_ascii=False)
from collections import Counter
print(len(R), Counter(r[0] for r in R))
