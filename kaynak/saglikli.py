import json
T=list(range(1,13)); K=[12,1,2]; I=[3,4,5]; Y=[6,7,8]; S=[9,10,11]
def u(*a): return sorted(sum(a,[]))
L=[]
def e(k, ad, ay=T, tur="", not_=""):
    L.append({"id": 2000+len(L), "k": k, "ad": ad, "ay": ay, "tur": tur, "not": not_, "w": 1, "f": []})
# KAHVALTI
for a in [
 ("Haşlanmış yumurta, beyaz peynir, domates-salatalık, tam buğday ekmeği", T, "Yumurta"),
 ("Az yağlı menemen, bir dilim tam buğday ekmeği", u(Y,S), "Yumurta"),
 ("Sütlü yulaf lapası, üstüne tarçın ve ceviz", T, "Tahıl"),
 ("Yoğurt, yulaf ve mevsim meyvesi kasesi", T, "Süt"),
 ("Sebzeli omlet (biber, mantar, domates)", T, "Yumurta"),
 ("Ispanaklı yumurta, yanında yoğurt", u(K,I), "Yumurta"),
 ("Lor peynirli omlet ve yeşillik", T, "Yumurta"),
 ("Beyaz peynir, zeytin, ceviz, tam buğday ekmeği", T, "Peynir"),
 ("Az yağlı çılbır, tam buğday ekmeği", T, "Yumurta"),
 ("Lor peyniri, domates, salatalık, tam tahıllı ekmek", T, "Peynir"),
 ("Tam buğday ekmeğiyle kaşarlı tost ve salatalık", T, "Peynir"),
 ("Haşlanmış yumurta, bir avuç ceviz, mevsim meyvesi", T, "Yumurta"),
]: e("kahvalti", *a)
# ARA ÖĞÜN
for a in [
 ("Bir avuç çiğ badem ve bir mevsim meyvesi", T, "Kuruyemiş"),
 ("Bir kase yoğurt, üstüne tarçın", T, "Süt"),
 ("Bir bardak ayran ve bir avuç leblebi", T, "Süt"),
 ("Elma dilimleri ve bir tatlı kaşığı fıstık ezmesi", u(S,K), "Meyve+protein"),
 ("Haşlanmış yumurta", T, "Yumurta"),
 ("Bir dilim beyaz peynir ve 2 tam buğday kraker", T, "Peynir"),
 ("Bir bardak kefir", T, "Süt"),
 ("3-4 kuru kayısı ve 2 ceviz", T, "Kuruyemiş"),
 ("Havuç ve salatalık çubukları, 2 kaşık humus", T, "Sebze+protein"),
 ("Yarım muz ve bir bardak süt", T, "Meyve+protein"),
 ("2 kuru incir ve 2 ceviz", u(S,K), "Kuruyemiş"),
 ("Lor peyniri ve çeri domates", T, "Peynir"),
 ("Bir avuç leblebi ve bir mandalina", u(K,S), "Kuruyemiş"),
 ("Bir bardak süt ve 2 hurma", T, "Süt"),
 ("Mevsim meyvesi ve bir avuç çiğ fındık", T, "Kuruyemiş"),
 ("Bir kase yoğurt ve birkaç çilek", u(I,Y), "Süt"),
 ("Bir dilim karpuz ve bir dilim beyaz peynir", Y, "Peynir"),
]: e("ara", *a)
# ÖĞLE
for a in [
 ("Mercimek çorbası, yoğurt, bir dilim tam buğday ekmeği", T, "Bakliyat"),
 ("Tavuklu yeşil salata (haşlanmış göğüs, nohut, yeşillik)", T, "Tavuk"),
 ("Ton balıklı salata (yeşillik, mısır, limon)", T, "Balık"),
 ("Bulgur pilavı, cacık ve çoban salatası", u(Y,S), "Tahıl"),
 ("Yeşil mercimek salatası ve yoğurt", T, "Bakliyat"),
 ("Tam buğday lavaşta tavuk dürüm, yeşillik", T, "Tavuk"),
 ("Mercimekli bulgur pilavı ve cacık", T, "Bakliyat"),
 ("Ispanak yemeği ve yoğurt, tam buğday ekmeği", u(K,I), "Sebze"),
 ("Semizotu salatası (yoğurtlu) ve bulgur pilavı", u(I,Y), "Sebze"),
 ("Yayla çorbası ve peynirli tam buğday sandviç", T, "Süt"),
 ("Haşlanmış yumurtalı patates salatası (az yağlı)", T, "Yumurta"),
 ("Nohutlu ıspanak ve yoğurt", u(K,I), "Bakliyat"),
 ("Fırında sebzeli tavuk (biber, domates, patates)", T, "Tavuk"),
 ("Ayran aşı ve bir dilim tam buğday ekmeği", T, "Süt"),
]: e("ogle", *a)
# AKŞAM
for a in [
 ("Izgara tavuk göğsü, bulgur pilavı, mevsim salatası", T, "Tavuk"),
 ("Fırında levrek veya çipura, roka salatası", T, "Balık"),
 ("Fırında hamsi, soğan salatası", u(S,K), "Balık"),
 ("Fırında inci kefali, yeşil salata", u(S,K,[3,8]), "Balık", "Av yasağı 15 Nisan–15 Temmuz"),
 ("Az yağlı etli kuru fasulye, bulgur pilavı, turşu", u(S,K), "Bakliyat"),
 ("Bol sebzeli tavuk sote, yoğurt", T, "Tavuk"),
 ("Az yağlı dana sote, mevsim salatası", T, "Et"),
 ("Kıymalı ıspanak ve yoğurt", u(K,I), "Et"),
 ("Kıymalı yeşil mercimek yemeği ve yoğurt", u(K,S), "Bakliyat"),
 ("Etli nohut (az yağlı) ve salata", u(K,S), "Bakliyat"),
 ("Derisiz fırında tavuk but, yeşil salata", T, "Tavuk"),
 ("Mercimek çorbası ve sebzeli omlet", T, "Yumurta"),
 ("Etli bezelye ve yoğurt", I, "Et"),
 ("Etli bamya ve bulgur pilavı", Y, "Et"),
 ("Etli taze fasulye (az yağlı) ve yoğurt", Y, "Et"),
 ("Fırında patlıcan kebabı (az yağlı), cacık", Y, "Et"),
 ("Sebzeli dana haşlama", K, "Et"),
 ("Tas kebabı (az yağlı), bulgur pilavı", T, "Et"),
]: e("aksam", *a)
# ÖĞLE — zeytinyağlılar ve yöresi farklı sağlıklı yemekler
for a in [
 ("Zeytinyağlı taze fasulye, yoğurt, tam buğday ekmeği", Y, "Zeytinyağlı"),
 ("Zeytinyağlı barbunya ve yeşil salata", Y, "Zeytinyağlı"),
 ("Zeytinyağlı bezelye ve yoğurt", I, "Zeytinyağlı"),
 ("Zeytinyağlı yaprak sarma ve cacık", T, "Zeytinyağlı"),
 ("Zeytinyağlı biber dolması ve yoğurt", Y, "Zeytinyağlı"),
 ("Zeytinyağlı lahana sarması ve yoğurt", K, "Zeytinyağlı"),
 ("Börülce salatası ve haşlanmış yumurta", u(Y,S), "Bakliyat"),
 ("Kısır ve yeşillik, yanında ayran", T, "Tahıl"),
 ("Piyaz ve haşlanmış yumurta", T, "Bakliyat"),
 ("Nohutlu kinoa salatası (yeşillik, domates, limon)", T, "Bakliyat"),
 ("Mercimek köftesi, marul yaprağı ve ayran", T, "Bakliyat"),
 ("Közlenmiş biber ve patlıcan salatası, peynir, tam buğday ekmeği", Y, "Sebze"),
 ("Ton balıklı kuru fasulye salatası", T, "Balık"),
]: e("ogle", *a)
# AKŞAM — ek
for a in [
 ("Fırında somon, fırın sebze (biber, havuç, patates)", T, "Balık"),
 ("Tavuklu sebze çorbası ve yeşil salata", u(K,S,I), "Tavuk"),
 ("Zeytinyağlı taze fasulye ve ızgara tavuk", Y, "Tavuk"),
 ("Zeytinyağlı yaprak sarma, yoğurt ve haşlanmış yumurta", T, "Zeytinyağlı"),
 ("Izgara köfte (az yağlı), közlenmiş biber, salata", T, "Et"),
 ("Fırında sebzeli balık (levrek, domates, biber)", T, "Balık"),
]: e("aksam", *a)
json.dump(L, open('/home/claude/np-repo/kaynak/saglikli.json','w'), ensure_ascii=False)
from collections import Counter; print(len(L), Counter(x['k'] for x in L))
