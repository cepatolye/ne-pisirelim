import json, re
exec(open('/home/claude/np-repo/kaynak/veri.py').read().split("json.dump")[0])
OLMAZ = set("""Ezogelin çorbası|Nohut çorbası|Toyga çorbası|Tarhana çorbası|Terbiyeli tavuk çorbası|Düğün çorbası (dana etiyle)|Un çorbası (tereyağlı)|Bulgur çorbası (domatesli)|Patates çorbası|Havuç çorbası|Mantar çorbası|Mısır çorbası|Kapuska (kıymalı lahana)|Fırında köfte patates|Izgara / tava köfte|Cızbız köfte|Ekşili köfte|Kıymalı fırın makarna|Etli kuru barbunya|Tavuk şiş (fırın / tava)|Tavuk köfte|Tavuklu bezelye|Tavuk güveç (sebzeli, kabaksız)|Tavuklu patates yemeği|Tavuk kapama (pilavlı)|Palamut (tava / ızgara)|Mezgit tava|Alabalık (tava / fırın)|Fırın makarna (beşamelli)|Firik pilavı|Piyaz|Kısır|Mercimek köftesi|Yoğurtlu havuç|Zeytinyağlı taze fasulye|Zeytinyağlı barbunya|Zeytinyağlı bezelye|Zeytinyağlı biber dolması|Zeytinyağlı yaprak sarma|Zeytinyağlı lahana sarması|Muhallebi|Keşkül|Ekmek kadayıfı|Güllaç|Fırında tarçınlı elma""".split("|"))
ARADA = set("Yeşil mercimek çorbası|Domates çorbası|Tavuk suyu şehriye çorbası|Sebze çorbası (havuç, patates, bezelye)|Patates musakka|Ali Nazik|Mantı|Fırında tavuk but ve patates|Fırın patates|Haydari|Yoğurtlu patlıcan|Ev pudingi (kakaolu / vanilyalı)|Ayva tatlısı".split("|"))
AY = {"Kış":[12,1,2],"İlkbahar":[3,4,5],"Yaz":[6,7,8],"Sonbahar":[9,10,11]}
for _i, _a in enumerate("Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split()): AY[_a] = [_i + 1]
# Bilerek listeden çıkarılan (birleştirilen / başka sekmeye taşınan) yemekler: eski-id kontrolünden muaf
KALDIRILAN = set("Düğün çorbası (dana)|Mango lassi|Erzurum ketesi|Mıhlama (kuymak)|Huevos rancheros|Hamsili kaygana|Tavuklu güveç".split("|"))
KAT = {"Çorba":"corba","Ana yemek":"ana","Yanında":"yan","Salata / meze":"salata","Tatlı":"tatli","Kahvaltı":"kahvalti","Ara öğün":"araogun","Beslenme":"beslenme","Kahvaltılık":"kahvaltilik"}
out=[]; seen=set()
ESKI = {x["ad"]: x["id"] for x in json.load(open('/home/claude/np-repo/kaynak/yemekler-eski-idler.json'))}
_yeni = [max([500] + list(ESKI.values()))]
def YENI_ID():
    _yeni[0] += 1; return _yeni[0]
BOLGE = {k: set(x.split("|")) for k, x in {
 "Marmara": "Hünkar beğendi (dana)|Kadınbudu köfte|Ev usulü İskender (dana)|Islama köfte|İnegöl köfte|Tekirdağ köftesi|Lüfer / çinekop ızgara|Kağıtta levrek|Uskumru dolması|Talaş böreği (dana)|Su böreği|Hasanpaşa köfte|Paşa köftesi|Beykoz kebabı (dana)|İç pilav (ciğersiz)|Düğün çorbası (dana etiyle)|Terbiyeli tavuk çorbası|Sultan çorbası (sebzeli, terbiyeli)|Höşmerim|Kemalpaşa tatlısı|Peynir helvası|Tavuk göğsü (tatlı)|Kazandibi|Saray lokması|Sütlaç|Tarator (cevizli)|Çerkez tavuğu|Haydari|Patlıcan beğendi meze|Mezgit tava|Fırında levrek / çipura|Kestaneli pilav|Trileçe",
 "Ege": "İzmir köfte|Çökertme kebabı (dana)|Fırında balık buğulama|Sardalya tava|Tavuklu keşkek|Fırında levrek / çipura|Alabalık (tava / fırın)|Zeytinyağlı taze fasulye|Zeytinyağlı barbunya|Zeytinyağlı biber dolması|Zeytinyağlı yaprak sarma|Zeytinyağlı enginar|Zeytinyağlı pırasa|Mücver|Fava|Atom (yoğurtlu acı biber)|Semizotu salatası (yoğurtlu)|Tarhana çorbası|Domates çorbası|Lor tatlısı|İrmik helvası|Revani|Şekerpare|Lokma|Kabak dolması (kıymalı)|Sebze çorbası (havuç, patates, bezelye)",
 "Akdeniz": "Ev usulü Adana kebap (dana)|Patlıcan kebabı (fırın)|Etli bamya|Tavuklu bamya|Tantuni (dana)|Tepsi kebabı (dana kıyma)|Maklube (tavuklu)|Künefe (hazır kadayıfla)|Humus|Piyaz|Babagannuş|Şakşuka (kabaksız)|Acılı ezme|Etsiz çiğ köfte|İnci kefali tava|Fırında levrek / çipura|Mercimek çorbası|Ezogelin çorbası|Kabak tatlısı|Tel kadayıf (cevizli)|Muhammara|Patlıcan salatası (köz)|Kısır",
 "İç Anadolu": "Etli ekmek|Kayseri yağlaması|Mantı|Ankara tava (dana)|Tirit (dana)|Testi kebabı (dana)|Etli kuru fasulye|Etli nohut|Arabaşı çorbası (tavuklu)|Yüksük çorbası|Sütlü pirinç çorbası|Toyga çorbası|Yayla çorbası|Kıymalı tepsi böreği|Peynirli gözleme|Patates musakka|Etli taze fasulye|Kağıt kebabı (dana)|Bulgur pilavı (domatesli)|Şehriyeli pirinç pilavı|Zerde|Sütlü irmik tatlısı|Ayva tatlısı|Un helvası|Aşure|Pancar salatası|Çoban salatası",
 "Karadeniz": "Karalahana çorbası|Hamsili pilav|Karalahana sarması (kıymalı)|Kıymalı karalahana|Hamsi tava|Palamut (tava / ızgara)|Mezgit tava|Mısır ekmeği|Fasulye turşusu kavurması|Laz böreği|Etli kuru barbunya|Turşu (ev turşusu)|Mısır çorbası|Lahana sarması (kıymalı)|Sütlaç|Ayva tatlısı",
 "Doğu Anadolu": "Ayran aşı|Kesme aşı (erişte çorbası)|Tutmaç çorbası|Lebeniye çorbası|Keledoş (dana etiyle)|Ekşili köfte|Hingel|Dana kavurma|Sulu köfte (patatesli)|Kapuska (kıymalı lahana)|Kıymalı ıspanak|Etli bamya|Tas kebabı (dana)|Lahana sarması (kıymalı)|Yaprak sarma (kıymalı)|Mercimekli bulgur pilavı|Biberli bulgur pilavı|Kadayıf dolması|Ekmek kadayıfı|Cacık|Yoğurtlu havuç|Haydari|Un çorbası (tereyağlı)|Mercimek çorbası|Un helvası|Komposto / hoşaf",
 "Güneydoğu": "Ali Nazik|Kuru dolma (patlıcan ve biber)|İçli köfte|Ev lahmacunu|Fırında beyti (dana)|Perde pilavı (tavuklu)|Malhıta çorbası|Alaca çorbası|Firik çorbası|Analı kızlı çorbası (dana kıymalı)|Muhammara|Etsiz çiğ köfte|Baklava (hazır yufkayla)|Kalburabastı|Patlıcan kebabı (fırın)|Firik pilavı|Ekşili mercimek çorbası (sumaklı)|Karnıyarık|Gavurdağı salatası|Acılı ezme|Kısır|Mercimek köftesi|Bulgur pilavı (domatesli)|Künefe (hazır kadayıfla)|Etli kuru fasulye",
}.items()}
for e in EK:
    for b in e[7]: BOLGE[b].add(e[1])
for b, L in ESLE.items(): BOLGE[b].update(L)
for _ad in OZEL:
    _n = next(r[7] or "" for r in R if r[1] == _ad)
    for b in BOLGE:
        if _n.startswith(b): BOLGE[b].add(_ad)
OLMAZ2 = set("İşkembe çorbası|Edirne tava ciğer|Arnavut ciğeri|Kuzu kapama|Denizli kebabı|Kabak çiçeği dolması|Isparta kebabı|Ciğer şiş|Fırın kebabı (Konya)|Niğde tava|Kelle paça çorbası|Büryan|Kaburga dolması|Beyran|Ciğer kebabı (Diyarbakır)|Şırdan dolması".split("|"))
OSMANLI = set("Düğün çorbası (dana etiyle)|Terbiyeli tavuk çorbası|Tarhana çorbası|Yayla çorbası|Arabaşı çorbası (tavuklu)|Tutmaç çorbası|Hünkar beğendi (dana)|Kadınbudu köfte|Tas kebabı (dana)|Elbasan tava (dana etiyle)|Su böreği|Hasanpaşa köfte|Karnıyarık|Yaprak sarma (kıymalı)|Lahana sarması (kıymalı)|Patlıcan musakka|İçli köfte|Kağıt kebabı (dana)|Etli bamya|İç pilav (ciğersiz)|Perde pilavı (tavuklu)|Nohutlu pilav|Sade pirinç pilavı|Şehriyeli pirinç pilavı|Fava|Humus|Haydari|Cacık|Pancar salatası|Patlıcan salatası (köz)|Muhammara|Tavuk göğsü (tatlı)|Kazandibi|Zerde|Aşure|Keşkül|Muhallebi|Güllaç|Ekmek kadayıfı|Revani|Baklava (hazır yufkayla)|Ayva tatlısı|Lokma|Sütlaç|İrmik helvası|Un helvası|Şekerpare".split("|"))
for kat, ad, _, mev, tur, sure, ag, not_ in R:
    assert ad not in seen; seen.add(ad)
    aylar = list(range(1,13)) if mev=="Tüm yıl" else sorted(set(sum([AY[x.strip()] for x in mev.split(",")],[])))
    n = (not_ or "")
    d = {"id": ESKI.get(ad) or YENI_ID(), "k": KAT[kat], "ad": ad, "ay": aylar, "tur": tur, "sure": sure, "ag": ag, "not": n,
         "w": 0.35 if ad in ARADA else 1}
    f=[]
    if "ıslat" in n: f.append("islat")
    if "marine" in n: f.append("marine")
    if "Zahmetli" in n or ad.startswith("İçli") or ad.startswith("Hünkar") or ad.startswith("Keledoş"): f.append("zahmetli")
    if "Pilav gelmez" in n or "pilav var" in n: f.append("pilavyok")
    if re.search(r"patates", ad, re.I): f.append("patates")
    if re.search(r"patlıcan|karnıyarık|ali nazik", ad, re.I): f.append("patlican")
    if kat != "Tatlı" and re.search(r"dolma|sarma|karnıyarık|musakka|ıspanak|mantı|börek|ali nazik|kebab", ad, re.I): f.append("yogurtister")
    if ad in ("Lebeniye çorbası",): f.append("nohut")
    if ad in ("Aşure","Lokma"): f.append("nadir")
    if ad == "Baklava (hazır yufkayla)": f.append("ozel")
    if False and ad.split(" (")[0] in ("Yaprak sarma","Lahana sarması","Et güveç","Dana sote","Tas kebabı","Orman kebabı","Dana kavurma","Hünkar beğendi","İçli köfte","Karnıyarık","Patlıcan kebabı","Biber dolması","Kadınbudu köfte"): f.append("misafir")
    if ad.startswith("İnci kefali"): d["yasak"]=[[4,15],[7,15]]
    if ad.startswith("Hamsi"): d["yasak"]=[[4,15],[9,1]]
    if ad.startswith("Yok"): f.append("yok")
    if ad.startswith("Turşu"): f.append("tursu")
    if ad.startswith("Mevsim meyvesi"): f.append("meyve")
    if ad.startswith("Cacık"): f.append("cacik")
    gi = R.index([kat, ad, _, mev, tur, sure, ag, not_])
    if GENEL_BAS <= gi < SARAY_BAS or SEBZE_BAS <= gi < DUNYA_BAS: f.append("genel"); d["w"] = 0.6
    if gi >= BOLGE_BAS and "Karadeniz" in n: f.append("karadeniz")
    if gi >= OZEL_BAS:
        o = OZEL[ad]; f += o["f"]; d["w"] = o["w"]
        if o["dm"]: d["dm"] = o["dm"]
        if "dunya" in f and re.search(r"kuzu|karnabahar|brokoli", ad, re.I): f.append("olmaz")
    elif gi >= EV2_BAS:
        f.append("genel"); d["w"] = 0.6
    elif gi >= DUNYA_BAS:
        e = DUNYA[gi - DUNYA_BAS]; f.append("dunya"); d["dm"] = e[7]; d["w"] = 1
        if re.search(r"kuzu|karnabahar|gobi|brokoli", ad, re.I): f.append("olmaz")
    elif gi >= BOLGE2_BAS:
        e = EK[gi - BOLGE2_BAS]; f.append("genel"); d["w"] = 0.6
        if e[7] == ["Karadeniz"]: f.append("karadeniz")
        if ad in OLMAZ2: f.append("olmaz")
    if ad in OLMAZ and d["id"] <= 591: f.append("olmaz0")
    b = [k for k, L in BOLGE.items() if ad in L] or BOLGE_EK.get(ad, [])
    if b: d["b"] = b
    if SARAY_BAS <= gi < SEBZE_BAS: f += ["saray", "osmanli"]
    if ad in OSMANLI: f.append("osmanli")
    if ad in OLMAZ or SEBZE_BAS <= gi < BOLGE_BAS: f.append("olmaz"); f.append("olmaz0")
    if "Zahmetli" in n: f.append("zahmetli")
    if "pilav var" in n or "Pilav gelmez" in n: f.append("pilavyok")
    if "marine" in n and "marine" not in f: f.append("marine")
    # misafir: ana yemek = et yemekleri; sarma/dolma/içli köfte/börek = ara sıcak
    if kat == "Ana yemek" and (tur == "Et" or ad.split(" (")[0] in ("Karnıyarık","Patlıcan kebabı","Kadınbudu köfte","Tepsi kebabı","Fırında beyti","Tavuk tandır","Maklube","Perde pilavı")): f.append("misafirana")
    if re.search(r"sarma|dolma|içli köfte|börek|böreğ", ad, re.I): f.append("arasicak")
    if ad.startswith(("Komposto","Ev pudingi","Mevsim meyvesi","Turşu")): f.append("gunluk")
    f += list(OZEL_REF.get(ad, ()))
    if ad in BESIN: d["kc"], d["pr"] = BESIN[ad]
    if ad in TGRUP: d["tg"] = TGRUP[ad]
    d["f"]=sorted(set(f)); out.append(d)
json.dump(out, open('/home/claude/np-repo/kaynak/yemekler.json','w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(x['k'] for x in out)); print('osmanli', Counter(x['k'] for x in out if 'osmanli' in x['f'])); print('olmaz', sum('olmaz' in x['f'] for x in out))
eski=json.load(open('/home/claude/np-repo/kaynak/yemekler-eski-idler.json'))
yeni={x['ad']:x['id'] for x in out}
assert all(yeni[x['ad']]==x['id'] for x in eski if x['ad'] not in KALDIRILAN), 'id değişti'
assert len(set(yeni.values()))==len(out)
assert not (OSMANLI - set(yeni)), OSMANLI - set(yeni)
for k, L in BOLGE.items(): assert not (L - set(yeni)), (k, L - set(yeni))
print('dünya', Counter((x['dm'], x['k']) for x in out if 'dunya' in x['f']))
for k in BOLGE: print(k, Counter(x['k'] for x in out if k in x.get('b', [])))
