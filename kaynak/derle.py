# Tüm veriyi üretir, tarifleri ekler, index.html'i kurar
import json, subprocess, sys
for s in ['veri2.py','saglikli.py','ramazan.py','gun.py']: subprocess.run([sys.executable, s], check=True, stdout=subprocess.DEVNULL)
GT={}; exec(open('gun.py').read().split('json.dump')[0], GT)
T={k:v for k,v in GT['TARIF'].items() if v[1]}
for f in ['corba','ana1','ana2','yan_salata','tatli','saglikli','bolge','bolge2','dunya1','dunya2','ev2']:
    d={}; exec(open(f'tarif/{f}.py').read(), d)
    for k in d['T']: assert k not in T, k
    T.update(d['T'])
# Ek menü dosyalarının tarifleri (ek/*.py); aynı ad zaten varsa mevcut tarif kalır
import os
for f in ['turk_ek','dunya_ek2','tatli_ek','cocuk','sporcu','diyet','sef','sebze_ek','vej_ev','vej_ozel','beslenme_kahvalti','makarna_zy_ara','vej_ikame','kis_hasta']:
    if not os.path.exists(f'ek/{f}.py') or f+'.py' in os.environ.get('EKSKIP',''): continue
    d={}; exec(open(f'ek/{f}.py').read(), d)
    for k,v in d['T'].items():
        if k not in T: T[k]=v
# Detaylı tarifler (tarif/detay/*.py) varsa kısa tarifin yerine geçer
import os
for f in sorted(os.listdir('tarif/detay')) if os.path.isdir('tarif/detay') else []:
    if not f.endswith('.py'): continue
    d={}; exec(open('tarif/detay/'+f).read(), d)
    for k,v in d['T'].items():
        if k in T and v[1]: T[k]=v
kullanilan=set()
def ekle(dosya, zorunlu):
    L=json.load(open(dosya))
    for y in L:
        t=T.get(y['ad'])
        if t and t[1]:
            y['tarif']={'m':t[0],'y':[a.strip() for a in t[1].split(' / ')]}
            if len(t)>2 and t[2]: y['tarif']['p']=t[2]
            kullanilan.add(y['ad'])
        elif t: kullanilan.add(y['ad'])
        elif zorunlu(y): raise SystemExit('tarif eksik: '+y['ad'])
    return L
Y=ekle('yemekler.json', lambda y: True)
S=ekle('saglikli.json', lambda y: y['k']!='ara')
R=ekle('ramazan.json', lambda y: y['k']=='sahur')
G=ekle('gun.json', lambda y: y['k']!='sahuryan')
DN={}; exec(open('ek/denetim.py').read(), DN)
_hepsi={y['id']:y for L in (Y,S,R,G) for y in L}
for i,L in DN['DUZELT'].items():
    t=_hepsi[i]['tarif']
    for eski,yeni in L:
        yer=[('y',n) for n,a in enumerate(t['y']) if eski in a]+[('p',None)]*(eski in (t.get('p') or ''))+[('m',None)]*(eski in t['m'])
        assert len(yer)==1, (i, _hepsi[i]['ad'], eski, yer)
        k,n=yer[0]
        if k=='y': t['y'][n]=t['y'][n].replace(eski,yeni)
        else: t[k]=t[k].replace(eski,yeni)
for i,v in DN['SURE'].items(): _hepsi[i]['sure']=v
for i,v in DN['BEK'].items(): _hepsi[i]['bek']=v
for i,j in DN['TEKRAR'].items():
    a=_hepsi[i]; b=_hepsi[j]; assert a in Y and b in Y, (i,j)
    b['ay']=sorted(set(b['ay'])|set(a['ay']))
    b['f']=sorted(set(b.get('f',[]))|set(a.get('f',[])))
    if a.get('b'): b['b']=list(dict.fromkeys((b.get('b') or [])+a['b']))
    Y.remove(a)
GUNSALATA = set("Kısır|Patates salatası|Rus salatası|Mercimek köftesi|Çerkez tavuğu|Humus|Haydari|Zeytinyağlı yaprak sarma|Babagannuş|Piyaz|Fava|Muhammara|Sigara böreği|Atom (yoğurtlu acı biber)|Girit ezmesi|Tabule|Yoğurtlu havuç|Gavurdağı salatası|Şakşuka (kabaksız)|Zeytinyağlı biber dolması|Tarator (cevizli)".split("|"))
for y in Y:
    if y['ad'] in GUNSALATA: y['f'] = y['f'] + ['gunsalata']
assert len([y for y in Y if 'gunsalata' in y['f']]) == len(GUNSALATA)
import re
# ---- Bizim ev (kısıtlı) yemiyor: Kasım 2026 sonrası eklenen yemeklerde tariften otomatik işaretlenir ----
ESKI475 = {l.split('\t')[1] for l in open('ek/mevcut-adlar.txt') if '\t' in l}
AILE = re.compile(r"(?<!bal)(?<!bal )kabak(?!sız)(?! tatlısı)(?! çekirdeğ)|(?<!bal)(?<!bal )kabağ(?!ı tatlısı)|pırasa|karnabahar|brokoli|enginar|kereviz|\bkuzu(?!kulağı| kulağı)|koyun|ciğer|işkembe|sakatat|böbrek|dalak|kelle|\bpaça\b")
# ---- Glutensiz: tarifte buğday/arpa/çavdar/yulaf kaynaklı malzeme yoksa ----
GLUTEN = re.compile(r"(?<!mısır )(?<!pirinç )(?<!nohut )(?<!badem )(?<!karabuğday )\bun\b|(?<!mısır )(?<!pirinç )(?<!nohut )(?<!badem )\bunu\b|unlu|buğday|bulgur|irmik|makarna|spagetti|penne|fettuccine|lazanya|şehriye|erişte|yufka|ekmek|galeta|\bpide|lavaş|tortilla|bisküvi|kadayıf|\barpa|çavdar|yulaf|tarhana|firik|dövme|keşkek|kuskus|mantı|milföy|soya sosu|kraker|simit|noodle|gnocchi|kek\b|hamur|bira|malt|seitan|kruton|tel şehriye|nişasta \(buğday|güllaç|kemalpaşa|börek|poğaça|kurabiye|turta|\btart\b|\bpasta\b|gözleme|bazlama|çörek|\baçma|pizza|lokma|tulumba|revani|şekerpare|baklava|katmer|bisküvi|gofret")
def glutensiz(y):
    t=y.get('tarif')
    if not t: return False
    metin=(y['ad']+' '+t['m']).lower()
    return not GLUTEN.search(metin)


# ---- Dolapta ne var: tariflerden ana malzemeleri çıkar ----
import re
MALZ = [
 ("kuzu", r"kuzu|koyun"), ("sakatat", r"ciğer(?!siz)|işkembe|kelle|paça|şırdan|böbrek|dalak"), ("salatalik", r"salatalık"), ("kiyma", r"kıyma"), ("dana", r"dana (eti|bonfile|antrikot|but|incik)|kuşbaşı dana|kemikli dana|dana eti|bonfile|antrikot"), ("tavuk", r"tavuk(?! suyu| veya et suyu)"),
 ("balik", r"levrek|çipura|hamsi|sardalya|palamut|mezgit|alabalık|lüfer|çinekop|uskumru|somon|kefali|balık|ton balığı"),
 ("yumurta", r"yumurta"), ("patates", r"patates"), ("patlican", r"patlıcan"),
 ("biber", r"(?<!pul )(?<!toz )(?<!kara)\bbiber(?!\s*salça)"), ("domates", r"domates(?!\s*salça)"),
 ("ispanak", r"ıspanak|pazı|semizotu|ebegümeci|karalahana|kara lahana"), ("lahana", r"lahana"), ("bezelye", r"bezelye"), ("fasulye", r"taze fasulye|barbunya(?! \(veya)"),
 ("bamya", r"bamya"), ("havuc", r"havuç"), ("mantar", r"mantar"),
 ("pirinc", r"pirinç(?! unu)"), ("bulgur", r"bulgur|firik|dövme|keşkeklik"), ("makarna", r"makarna|spagetti|şehriye|erişte|kuskus|mantı"),
 ("mercimek", r"mercimek"), ("nohut", r"nohut"), ("kurufasulye", r"kuru fasulye|kuru barbunya|börülce"),
 ("yufka", r"yufka|milföy|lavaş|\bpide"), ("peynir", r"peynir|kaşar|lor\b|hellim"),
 ("yogurt", r"yoğurt"), ("sut", r"\bsüt\b|süt\s|\bsütle"), ("ceviz", r"ceviz|badem|fındık|fıstık"), ("irmik", r"irmik"),
]
def malzemeler(t):
    if not t: return []
    m = t["m"].lower()
    return [k for k, rx in MALZ if re.search(rx, m)]
for y in Y:
    y["mz"] = malzemeler(y.get("tarif"))
    # dolap listesinde düğmesi olmayan malzemeler ("Hepsi var" yanlış çıkmasın); evde var sayılanları uygulama ayıklar
    dg = []
    for p in re.split(r",\s+|\.\s+(?=[A-ZÇĞİÖŞÜ])", re.sub(r"\([^)]*\)", lambda m: " (isteğe bağlı)" if "isteğe" in m[0] else "", (y.get("tarif") or {}).get("m", ""))):
        p = re.sub(r"^[^:,]{2,25}:\s*", "", p).strip().rstrip(".")
        l = p.replace("İ", "i").replace("I", "ı").lower()
        if not l or "isteğe" in l or any(re.search(rx, l) for _, rx in MALZ): continue
        if re.search(r"\b(tuz|karabiber|pul biber|su|salça\w*|salçası|sıvı yağ|soğan\w*|sarımsak|un|şeker|kimyon|kekik|kuru nane|sirke)$", l): continue
        dg.append(p)
    if dg: y["dg"] = dg

# ---- yemediklerimiz etiketleri (ilk açılış kurulumu) ----
YEMEZ = [
 ("kuzu", r"kuzu|koyun"), ("sakatat", r"ciğer(?!siz)|işkembe|kelle|paça|şırdan|böbrek|mumbar|dalak"),
 ("balik", r"balık|levrek|çipura|hamsi|sardalya|palamut|mezgit|alabalık|lüfer|çinekop|uskumru|somon|kefal|ton balığı|midye|ahtapot|karides|kalamar|lakerda"),
 ("patlican", r"patlıcan|karnıyarık|ali nazik|babagannuş|mutabbel|beğendi"), ("mantar", r"mantar"), ("bamya", r"bamya"),
 ("pirasa", r"pırasa"), ("karnabahar", r"karnabahar|gobi"), ("brokoli", r"brokoli"), ("kabak", r"\bkabak(?!sız| tatlı)|mücver"),
 ("enginar", r"enginar"), ("kereviz", r"kereviz"), ("zeytinyagli", r"^zeytinyağlı"),
]
def yemez(y):
    ad = y["ad"].lower(); m = (y.get("tarif") or {}).get("m", "").lower()
    out = []
    for k, rx in YEMEZ:
        if k == "zeytinyagli":
            if re.search(rx, ad): out.append(k)
        elif re.search(rx, ad + " | " + m): out.append(k)
    return out
# ---- Vejetaryen: adda ve tarif malzemesinde et/tavuk/balık/deniz ürünü/et suyu/jelatin yoksa ----
ETLI = re.compile(r"\bet\b|\beti\b|\betli\b|etin\b|kıyma(?!sı)|tavuk|piliç|hindi(?!stan|ba)|dana|kuzu(?!kulağı| kulağı)|koyun|biftek|bonfile|antrikot|kuşbaşı|sucuk|pastırma|salam(?!ura)|sosis|jambon|kavurma(?!sı)|ciğer|işkembe|kelle|paça(?!nga)|böbrek|dalak|mumbar|şırdan|balık|levrek|çipura|hamsi|sardalya|palamut|mezgit|alabalık|lüfer|çinekop|uskumru|somon|kefal|barbun(?!ya)|istavrit|kalkan|tekir|zargana|kolyoz|kılıç|orkinos|ringa|morina|ton balığı|midye|ahtapot|karides|kalamar|istiridye|yengeç|ıstakoz|lakerda|ançüez|havyar|et suyu|tavuk suyu|kemik suyu|jelatin|ördek|\bkaz\b|bıldırcın|kemikli|hazır mantı|\bmantı\b(?!.*(patates|mercimek|peynir|ıspanak|nohut|sebze))")
# "su veya et suyu", "... (isteğe bağlı)" gibi atlanabilir et kalemleri vejetaryeni bozmaz
SECMELI = re.compile(r"soya kıyma\w*|soya kıymalı|istiridye mantar\w*|etli ekmek usulü|etsiz|(su|sebze suyu) (veya|ya da) (et|tavuk)( veya tavuk)? suyu|(sıcak |soğuk )?(et|tavuk) suyu (veya|ya da) su|[^,.]*\(isteğe bağlı\)")
VEJ_DEGIL = set("Mantı|Mantı çorbası|Okonomiyaki (lahanalı Japon krepi)|Pajeon (yeşil soğanlı Kore krepi)|Sunomono (Japon salatalık salatası)|Pipirrana (İspanyol doğrama salatası)|Leblebi çorbası (Tunus usulü Lablabi)|Meyveli tart".split("|"))
def vejetaryen(y):
    if y['ad'] in VEJ_DEGIL or y.get('tur') in ('Et', 'Tavuk', 'Balık', 'Kıyma', 'Deniz ürünü', 'Et/Tavuk'): return False
    if not y.get('tarif') and re.search(r'kebab|köfte(?!si)', y['ad'].lower()): return False
    t = y.get('tarif') or {}
    return not ETLI.search(SECMELI.sub('', (y['ad'] + ' | ' + t.get('m', '')).lower()))
def bayrak_var(y, f): return f in (y.get('f') or [])
uyari = []
for L in (Y, S, R, G):
    for y in L:
        v = vejetaryen(y)
        if 'vej' in y['f'] and not v: uyari.append(y['ad'])
        y['f'] = [x for x in y['f'] if x != 'vej'] + (['vej'] if v else [])
if uyari: print('UYARI vej bayraklı ama et içeriyor:', uyari)
for L in (Y, S, R, G):
    for y in L:
        z = yemez(y)
        if 'vej' not in y['f']: z = z + ['et']
        if z: y["yz"] = z
        if glutensiz(y): y['f'] = y['f'] + ['glutensiz']
        if y['ad'] not in ESKI475 and 'olmaz' not in y['f'] and AILE.search((y['ad']+' '+(y.get('tarif') or {}).get('m','')).lower()): y['f'] = y['f'] + ['olmaz']
fazla=set(T)-kullanilan
assert not fazla, fazla
s=open('sablon.html').read()
s=s.replace('/*BUTCE*/',open('butce.js').read())
s=s.replace('/*VERI*/[]',json.dumps(Y,ensure_ascii=False)).replace('/*SAGLIKLI*/[]',json.dumps(S,ensure_ascii=False)).replace('/*RAMAZAN*/[]',json.dumps(R,ensure_ascii=False)).replace('/*TASINAN*/{}',json.dumps({str(k):v for k,v in DN['TEKRAR'].items()})).replace('/*GUN*/[]',json.dumps(G,ensure_ascii=False))
open('../index.html','w').write(s)
import shutil; shutil.copy('yemekler.json','yemekler-eski-idler.json')
print('yemek',len(Y),'sağlıklı',len(S),'ramazan',len(R),'gün',len(G),'tarif',sum('tarif' in x for x in Y+S+R),'boyut',len(s.encode())//1024,'KB')
