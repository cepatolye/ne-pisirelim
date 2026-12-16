// ---------- 💰 fiyat ve besin tablosu (yaklaşık, 1 kg için) ----------
// [market adı deseni, TL/kg, kcal/100 g, protein g/100 g, 1 adet gramı]
// Fiyatlar Aralık 2026 zincir market ortalamalarına göre yaklaşık; besin değerleri genel gıda tablolarından.
const FB_TARIH = 'Aralık 2026';
const FB = [
  // et, tavuk, balık
  [/kuzu|koyun|kuyruk yağı/, 1000, 280, 17],
  [/ciğer|işkembe|şırdan|kelle|paça|böbrek|dalak|mumbar/, 550, 140, 18],
  [/soya kıyma/, 280, 330, 48], [/tofu/, 450, 80, 8],
  [/tavuk kıyma|hindi kıyma/, 420, 160, 19],
  [/kıyma/, 900, 250, 18],
  [/bonfile|lokum/, 2200, 200, 23], [/antrikot|biftek|pirzola/, 1500, 220, 22],
  [/tavuk göğs|hindi göğs|tavuk göğüs/, 300, 120, 23, 250],
  [/didiklenmiş tavuk|haşlanmış tavuk/, 320, 165, 30],
  [/tavuk kanat/, 230, 200, 18],
  [/tavuk but|baget|tavuk|piliç|hindi(?!stan)/, 210, 190, 18, 200],
  [/sucuk/, 900, 450, 18, 400], [/pastırma/, 2200, 250, 30], [/salam|sosis|füme|kolot|jambon/, 650, 280, 13],
  [/kemikli|incik|kaburga/, 800, 200, 17],
  [/dana|\bet\b|eti$|kuşbaşı|\bkaz\b|ördek/, 1000, 220, 21],
  [/ton balığı/, 1000, 130, 25, 160], [/somon/, 1100, 200, 20], [/midye/, 420, 86, 12, 25], [/karides|kalamar|ahtapot|deniz(?! börülce)/, 850, 90, 18],
  [/hamsi|sardalya|istavrit|mezgit|barbun(?!ya)/, 260, 130, 18],
  [/levrek|çipura|alabalık|lüfer|palamut|uskumru|kefal|kalkan|balık|fileto/, 450, 150, 20, 350],
  // süt ürünleri ve yumurta
  [/yumurta/, 125, 145, 12.5, 55],
  [/labne/, 380, 240, 6], [/süzme yoğurt|süzme/, 260, 120, 9], [/yoğurt/, 95, 60, 3.5], [/ayran|kefir/, 60, 40, 2],
  [/süt tozu/, 600, 500, 30], [/kondens|koyulaştırılmış/, 420, 320, 8], [/hindistan cevizi sütü/, 320, 190, 2, 400],
  [/tereyağ|margarin/, 750, 720, 1], [/krem şanti|şanti/, 350, 330, 2.5], [/krema|kaymak/, 320, 300, 2.5, 200],
  [/kaşar|mozzarella|parmesan|hellim|künefe peyniri|çerkez|gravyer|cheddar/, 560, 350, 25], [/lor|çökelek|kurut/, 170, 100, 12],
  [/beşamel/, 150, 130, 4], [/dondurma/, 300, 200, 3.5, 60],
  [/peynir/, 420, 280, 17],
  [/süt\b|^süt$/, 45, 62, 3.2],
  // tahıl, bakliyat, hamur
  [/pirinç unu/, 130, 360, 6], [/pişmiş pirinç|pirinç pilavı/, 40, 130, 2.7], [/basmati|yasemin|pirinç/, 105, 355, 7],
  [/kinoa|karabuğday|chia/, 420, 360, 14], [/yulaf/, 120, 380, 13],
  [/mısır unu|nohut unu|mısır yarması/, 90, 360, 9], [/galeta/, 110, 390, 12], [/nişasta/, 110, 360, 0], [/irmik/, 60, 360, 12],
  [/tarhana/, 220, 330, 12], [/hazır mantı|^mantı/, 320, 250, 10],
  [/bulgur|firik|dövme|buğday|keşkek|aşurelik|arpa(?! şehriye)/, 60, 345, 12],
  [/makarna|spagetti|penne|fettuccine|şehriye|erişte|kuskus|lazanya|noodle|cannelloni|kelebek|burgu/, 62, 355, 12],
  [/taze fasulye|taze börülce|taze barbunya|taze bakla/, 100, 31, 2],
  [/\(haşlanmış\/konserve\)/, 120, 130, 8],
  [/kırmızı mercimek/, 85, 340, 24], [/mercimek/, 100, 340, 24], [/nohut/, 110, 360, 19],
  [/fasulye(?!.*taze)|barbunya|börülce|bakla/, 145, 330, 22],
  [/^un$|buğday unu|tam buğday unu|\bun$/, 35, 360, 10],
  [/yufka|baklavalık/, 140, 300, 9, 125], [/milföy/, 220, 400, 6, 75], [/kadayıf|güllaç/, 160, 350, 8],
  [/tortilla|lavaş/, 160, 290, 9, 60], [/hamburger ekmeği|sandviç ekmeği/, 160, 270, 9, 70],
  [/pide|ekmek|baget|somun|simit|francala/, 60, 260, 9, 250],
  [/bisküvi|kraker|gevreği|gofret/, 220, 450, 7],
  // yağ, şeker, sos
  [/zeytinyağ/, 390, 884, 0], [/kızartma|sıvı yağ|ayçiçek|mısırözü|kanola|susam yağı|ceviz yağı|yağı$/, 95, 884, 0],
  [/salça/, 160, 80, 4], [/domates (konserve|püre|sos)|domates konservesi|domates sosu/, 110, 30, 1.5, 400],
  [/pudra şekeri|şeker|şurup/, 52, 400, 0], [/^bal$|\bbal\b(?! kabağı)/, 600, 304, 0], [/pekmez/, 260, 290, 0], [/reçel|marmelat/, 220, 250, 0],
  [/fıstık ezmesi/, 450, 590, 25], [/tahin/, 360, 600, 18], [/fındık kreması|kakaolu krema/, 450, 540, 6],
  [/ceviz/, 700, 650, 15, 4], [/fındık/, 900, 630, 15, 1.5], [/antep|çam fıstığı|dolmalık fıstık|kaju/, 1800, 570, 20, 0.8], [/badem/, 900, 580, 21, 1.2],
  [/yer fıstığı/, 320, 570, 25], [/susam/, 320, 570, 18], [/çekirdeği içi|çekirdek/, 320, 580, 20], [/hindistan cevizi/, 420, 650, 7],
  [/kuru üzüm|kuş üzümü|kuru kayısı|kuru incir|kuru erik|hurma|zereşk|kuru dut/, 300, 290, 3, 8],
  [/kakao/, 500, 230, 20], [/çikolata/, 600, 540, 6],
  [/zeytin/, 260, 150, 1, 5],
  [/turşu|kornişon|kapari/, 130, 20, 1],
  [/mayonez/, 220, 680, 1], [/soya sosu|ketçap|hardal|sos$|sirke|ekşisi|istiridye sosu|guacamole/, 200, 120, 2],
  [/maya/, 450, 300, 40, 10], [/kabartma|karbonat|vanilya|vanilin/, 600, 200, 0, 10], [/jelatin/, 900, 340, 85, 10],
  [/asma yaprağı|kiraz yaprağı/, 220, 90, 5],
  // sebze ve meyve
  [/yeşil soğan/, 200, 30, 2, 20], [/kuru soğan|mor soğan|arpacık|soğan/, 30, 40, 1.1, 130],
  [/sarımsak/, 320, 150, 6, 40],
  [/tatlı patates/, 120, 86, 1.6, 250], [/patates/, 30, 77, 2, 170],
  [/çeri domates/, 150, 18, 1, 15], [/domates/, 60, 18, 1, 150],
  [/sivri|acı biber|çarliston/, 90, 28, 1, 25], [/dolmalık biber/, 90, 28, 1, 100], [/biber/, 100, 30, 1, 120],
  [/patlıcan/, 90, 25, 1, 250], [/bal ?kabağı/, 40, 26, 1], [/kabak çiçeği/, 400, 15, 1, 5], [/kabak/, 70, 17, 1.2, 200],
  [/havuç/, 35, 41, 0.9, 90],
  [/ıspanak|pazı|madımak|radika|semizotu|karalahana|ebegümeci|ısırgan|karışık ot|şevketi|deniz börülcesi/, 70, 23, 2.9],
  [/brüksel/, 250, 43, 3.4, 20], [/lahana/, 30, 25, 1.3, 1500], [/marul|roka|göbek|kıvırcık|tere\b/, 110, 15, 1.4, 400],
  [/maydanoz|dereotu|nane|kişniş|fesleğen|kekik|biberiye/, 220, 36, 3],
  [/salatalık/, 50, 15, 0.7, 150], [/mantar/, 160, 22, 3],
  [/bezelye/, 120, 81, 5.4], [/mısır/, 200, 86, 3.3, 250], [/bamya/, 250, 33, 2],
  [/pırasa/, 45, 61, 1.5, 250], [/karnabahar/, 50, 25, 2, 900], [/brokoli/, 100, 34, 2.8, 450], [/enginar/, 150, 47, 3.3, 200], [/kereviz/, 60, 42, 1.5, 400],
  [/pancar|turp/, 50, 43, 1.6, 200], [/kestane/, 300, 200, 2, 10], [/karışık sebze/, 110, 60, 3],
  [/limon/, 45, 29, 1, 120], [/zencefil/, 300, 80, 2, 30], [/avokado/, 400, 160, 2, 200], [/mango/, 300, 60, 1, 300],
  [/elma|armut|ayva/, 45, 52, 0.3, 180], [/portakal|mandalina|greyfurt/, 40, 47, 0.9, 180], [/muz/, 90, 89, 1.1, 120],
  [/çilek|vişne|kiraz|üzüm|şeftali|kivi|nar$|nar taneleri|meyve|kavun|karpuz|incir|erik|kayısı/, 120, 50, 0.8, 150],
];
const FB_AD = new Map();
function fbBul(ad) { if (!FB_AD.has(ad)) FB_AD.set(ad, FB.find((r) => r[0].test(ad)) || null); return FB_AD.get(ad); }
const BIRIM_G = { 'diş': 5, 'demet': 80, 'dal': 4, 'yaprak': 1, 'avuç': 30, 'dilim': 25, 'tutam': 0.5, 'top': 60, 'parça': 20, 'koçan': 250, 'somun': 350, 'kavanoz': 400, 'çubuk': 3, 'damla': 0.1 };
// miktarı yazılmamış yağlar: tencereye konan ortalama
const VARSAYILAN_G = [[/sıvı yağ|zeytinyağı|^yağ$/, 30], [/tereyağı/, 20], [/maydanoz|dereotu|nane$|kişniş/, 15], [/limon/, 40]];
function gramHesap(ad, miktar, r) {
  const m = (miktar || '').match(/^(\d+[¼½¾]|\d+(?:[.,]\d+)?|\d+\/\d+|yarım|½|¼|¾)(?:\s*-\s*(\d+(?:[.,]\d+)?))?\s*(.*)$/i);
  if (!m) { const v = VARSAYILAN_G.find(([x]) => x.test(ad)); return v ? v[1] : 0; }
  let n = m[2] ? (sayiOku(m[1].toLocaleLowerCase('tr')) + sayiOku(m[2])) / 2 : sayiOku(m[1].toLocaleLowerCase('tr'));
  if (!isFinite(n)) return 0;
  const b = (m[3] || '').trim().toLocaleLowerCase('tr');
  const yagMi = /yağ/.test(ad) && !/yağsız|yağlı/.test(ad);
  if (b === 'kg') return n * 1000;
  if (/^(g|gr|gram)$/.test(b)) return n;
  if (M_HACIM[b] != null) {
    const ml = n * M_HACIM[b];
    const yog = yagMi ? 0.92 : M_SIVI.test(ad) ? 1.03 : (M_YOGUN.find(([x]) => x.test(ad))?.[1] ?? 0.7);
    return ml * yog;
  }
  const ag = (r && r[4]) || M_ADET_G[ad] || 100;
  if (b === '' || b === 'adet' || b === 'tane') return n * ag;
  if (b === 'paket') return n * (/kabartma|vanilya|vanilin|maya|jelatin/.test(ad) ? 10 : /yufka|baklavalık/.test(ad) ? 500 : /milföy/.test(ad) ? 500 : /bisküvi/.test(ad) ? 150 : 250);
  if (b === 'kutu') return n * (/krema|kaymak/.test(ad) ? 200 : /ton balığı/.test(ad) ? 160 : 400);
  if (b === 'baş') return n * (/sarımsak/.test(ad) ? 50 : ag);
  if (b === 'dilim') return n * (/ekmek/.test(ad) ? 30 : /sucuk|salam/.test(ad) ? 8 : 25);
  return n * (BIRIM_G[b] ?? 30);
}
// yemeğin 1 kişilik yaklaşık maliyeti ve besin değeri (tarifler 5 kişilik)
const BES = new Map();
function besin(y) {
  if (!y || !y.tarif || !y.tarif.m || bayrak(y, 'yok')) return null;
  if (BES.has(y.id)) return BES.get(y.id);
  const eskiC = carpanOver; carpanOver = 1;
  let tl = 0, tlEvde = 0, kcal = 0, pr = 0, gTop = 0; const kalem = [];
  try {
    for (const { ad, miktar } of malzemeler(y)) {
      const a = marketAd(ad); if (!a) continue;
      if (M_BAHARAT.test(a) || /^(tuz|karabiber|kaya tuzu|iri tuz|zerdeçal|çemen|çemen otu|kuru çemen otu|damla sakızı|reyhan|biryani baharatı)$/.test(a)) continue;
      const r = fbBul(a); let g = gramHesap(a, miktar, r);
      if (!g || !r) { if (!r && g) kalem.push({ a, g, tl: 0, bilinmiyor: 1 }); continue; }
      const kizartma = /kızartma/.test(ad + ' ' + a) || (/sıvı yağ/.test(a) && g >= 400);
      const evde = EVDE_VAR.test(a) || /^(sıvı yağ|tuz|şeker|toz şeker|un|salça|domates salçası|biber salçası|sirke|elma sirkesi|üzüm sirkesi|kabartma tozu|vanilya|vanilin|karbonat|nişasta)$/.test(a);
      const tutar = g * r[1] / 1000 * (kizartma ? 0.3 : 1);
      const gy = kizartma ? g * 0.12 : g;
      kcal += gy * r[2] / 100; pr += gy * r[3] / 100; gTop += g;
      if (evde) tlEvde += tutar; else tl += tutar;
      kalem.push({ a, g, tl: tutar, evde });
    }
  } finally { carpanOver = eskiC; }
  const k = y.k === 'tatli' && /kurabiye|kek\b|kek$|pasta|baklava|börek|revani|şekerpare|basbousa|şambali|tart|turta|çörek|poğaça|kadayıf|tulumba|lokma|brownie|cheesecake|rulo|browni|muffin|halka|lokum/i.test(y.ad + ' ' + (y.tur || '')) ? 10 : TEMEL_KISI;
  const sonuc = { tl: tl / k, tlEvde: tlEvde / k, kcal: Math.round(kcal / k), pr: Math.round(pr / k), kalem, porsiyon: k };
  BES.set(y.id, sonuc);
  return sonuc;
}
// gösterilecek kalori/protein: elle girilmiş değer varsa o, yoksa hesap
function kcalPr(y) {
  if (!y || bayrak(y, 'yok')) return null;
  if (y.kc) return { kcal: y.kc, pr: y.pr };
  const b = besin(y); return b && b.kcal >= 15 ? { kcal: Math.round(b.kcal / 5) * 5, pr: b.pr } : null;
}
const tlYaz = (n) => Math.round(n).toLocaleString('tr-TR') + ' TL';

// ---------- 💰 bütçeli hafta planlayıcısı ----------
// Kahvaltı tabağı (1 kişi, gram): her sabah sıcak bir kahvaltılığın yanında
const KAH_TABAK = [['beyaz peynir', 30], ['siyah zeytin', 20], ['domates', 70], ['salatalık', 50], ['tereyağı', 8], ['bal', 10]];
const EKMEK_G = 150; // kişi başı günlük ekmek
const BT_VARSAYILAN = { tl: 2000, k: 1, o: 1, a: 1, ogle: 'artan', tatli: 0, gl: 0, ty: 1, evde: [] };
const TEREYAG = /^(tereyağı|margarin)$/;
// tereyağı yerine ayçiçek yağı seçiliyse yemeğin kişi başı tutarından tereyağı düşer (sıvı yağ evde var sayılır)
function btTl(y) { const b = besin(y); if (!b) return 0; if (!btAyar().ty) return b.tl; return b.tl - b.kalem.filter((k) => TEREYAG.test(k.a) && !k.evde).reduce((t, k) => t + k.tl, 0) / b.porsiyon; }
function btAyar() { if (!D.bt) D.bt = {}; for (const [k, x] of Object.entries(BT_VARSAYILAN)) if (D.bt[k] == null) D.bt[k] = Array.isArray(x) ? [] : x; return D.bt; }
const btKisi = () => D.kisi || 4;
function btTabakTl() {
  const v = btAyar(); let tl = 0;
  for (const [a, g] of KAH_TABAK) { if (v.evde.includes(a) || (v.ty && TEREYAG.test(a))) continue; const r = fbBul(a); if (r) tl += g * r[1] / 1000; }
  return tl;
}
// bir günün yemekleri: [{y, kat, carpan}] carpan = kaç kişilik porsiyon (1 kişi için 1)
function btGunYemek(p, i) {
  const v = btAyar(), g = p.gunler[i], out = [];
  if (v.k && g.k) out.push({ y: yemek(g.k), ogun: 'k' });
  if (v.o) {
    const kaynak = v.ogle === 'artan' && i > 0 ? p.gunler[i - 1].a : null;
    if (kaynak && v.a) { for (const kat of ['ana', 'yan']) if (kaynak[kat]) out.push({ y: yemek(kaynak[kat]), ogun: 'o' }); }
    else if (g.o) out.push({ y: yemek(g.o), ogun: 'o' });
  }
  if (v.a) for (const kat of ['corba', 'ana', 'yan', 'salata', 'tatli']) { if (kat === 'tatli' && !g.tatli) continue; if (g.a[kat]) out.push({ y: yemek(g.a[kat]), ogun: 'a' }); }
  return out.filter((x) => x.y && !bayrak(x.y, 'yok'));
}
// hızlı tahmin (plan seçerken): kişi başı yemek maliyetleri toplamı
function btHizliTl(p) {
  const v = btAyar(); let tl = 0;
  for (let i = 0; i < 7; i++) {
    for (const { y } of btGunYemek(p, i)) tl += btTl(y);
    tl += EKMEK_G * 60 / 1000 + (v.k ? btTabakTl() : 0);
  }
  return tl * btKisi();
}
const BT_REF = { ana: 80, corba: 24, yan: 22, salata: 28, tatli: 28, kahvalti: 30 };
// haftalık et/tavuk/balık sınırı: dar bütçede haftada 1-2 et/balık, bütçe büyüdükçe serbest
const ET_RX = /kıyma(?!sı)|dana|kuzu|koyun|kuşbaşı|bonfile|antrikot|biftek|sucuk|pastırma|kemikli|incik|kaburga|ciğer|^et$|eti$/;
const BALIK_RX = /balık|hamsi|sardalya|istavrit|mezgit|levrek|çipura|alabalık|lüfer|palamut|uskumru|kefal|kalkan|barbun(?!ya)|somon|ton balığı|karides|kalamar|midye|ahtapot/;
const TAVUK_RX = /tavuk|piliç|hindi(?!stan)/;
function etTuru(y) { const b = besin(y); if (!b) return null; const a = b.kalem.map((k) => k.a).filter((x) => !/soya/.test(x)); if (a.some((x) => ET_RX.test(x)) || a.some((x) => BALIK_RX.test(x))) return 'et'; if (a.some((x) => TAVUK_RX.test(x))) return 'tavuk'; return null; }
function btSinir() { const g = btAyar().tl / (btKisi() * 7); return g < 300 ? { et: 2, tavuk: 2, doyur: 1, gunEt: [2], gunTavuk: [5] } : g < 600 ? { et: 3, tavuk: 3, doyur: 0, gunEt: [1, 4], gunTavuk: [6] } : { et: 99, tavuk: 99, doyur: 0, gunEt: [], gunTavuk: [] }; }
function btHaftaKur(bas, haric) {
  const v = btAyar(), p = { bas: gunAnahtari(bas), gunler: [] };
  const eskiGun = gun, ef = EK_FILTRE, ogleler = new Set(); gun = 'bt'; GECICI_DEPO = {};
  const sn = btSinir(), say = { et: 0, tavuk: 0 }; let zorla = null;
  // aynı malzemeyi hafta içinde tekrar kullanan yemekler öne çıksın (yarım paket çöpe gitmesin, bütçe tutsun)
  const ae = AGIRLIK_EK, malz = new Set();
  AGIRLIK_EK = (y) => { let w = ae ? ae(y) : 1; const b = besin(y); if (b && malz.size) { let o = 0; for (const k of b.kalem) if (malz.has(k.a) && !/tuz|soğan|sarımsak|^domates$|yağ|salça|limon|maydanoz/.test(k.a)) o++; w *= Math.min(4, 1 + 0.6 * o); } return w; };
  const malzEkle = (id) => { const b = besin(yemek(id)); if (b) for (const k of b.kalem) malz.add(k.a); };
  EK_FILTRE = (y) => {
    if (ef && !ef(y)) return false;
    if (y.k !== 'ana' || bayrak(y, 'yok')) return true;
    if (ogleler.has(y.id)) return false;
    const tur = etTuru(y); if (tur && say[tur] >= sn[tur]) return false;
    if (zorla && tur !== zorla) return false;
    if (sn.doyur) { const kp = kcalPr(y); if (kp && kp.kcal < 330) return false; }
    return true;
  };
  const sayac2 = (id) => { const t = etTuru(yemek(id)); if (t) say[t]++; malzEkle(id); };
  try {
    const kullanilan = new Set();
    for (let i = 0; i < 7; i++) {
      const t = gunEkle(bas, i), g = {};
      if (v.a) {
        zorla = sn.gunEt.includes(i) ? 'et' : sn.gunTavuk.includes(i) ? 'tavuk' : null;
        let m = menuKur(t); zorla = null; if (!m.ana) m = menuKur(t); GECICI_DEPO[gunAnahtari(t)] = m;
        g.a = { corba: m.corba, ana: m.ana, yan: m.yan, salata: m.salata, tatli: m.tatli };
        kullanilan.add(m.ana); sayac2(m.ana);
      } else g.a = {};
      g.tatli = v.tatli && (i === 2 || i === 5) ? 1 : 0;
      if (v.k) { const hs = haftaSonu(t); const l = tumYemekler().filter((y) => y.k === 'kahvalti' && !SAGLIKLI.includes(y) && !bayrak(y, 'cocuk') && !bayrak(y, 'sporcu') && !bayrak(y, 'karadeniz') && !bayrak(y, 'dunya') && mevsimde(y, t) && !yenmez(y) && !D.yasakli.includes(y.id) && (!EK_FILTRE || EK_FILTRE(y)) && besin(y)); const lh = l.filter((y) => hs || (y.sure || 0) <= 25); if (lh.length) l.splice(0, l.length, ...lh); const once = p.gunler.slice(-3).map((x) => x.k); const l2 = l.filter((y) => !once.includes(y.id)); g.k = agirlikliSec(l2.length ? l2 : l, temelAgirlik)?.id; }
      if (v.o && (v.ogle !== 'artan' || i === 0 || !v.a)) {
        const l = aday('ana', t, [...haric, ...kullanilan]).filter((y) => !zahmetliMi(y) && (y.sure || 0) <= 40 && !bayrak(y, 'yok'));
        g.o = agirlikliSec(l, temelAgirlik)?.id; if (g.o) { kullanilan.add(g.o); ogleler.add(g.o); sayac2(g.o); }
      }
      p.gunler.push(g);
    }
  } finally { gun = eskiGun; GECICI_DEPO = null; EK_FILTRE = ef; AGIRLIK_EK = ae; }
  return p;
}
// bütçeye göre tavan: kişi başı günlük paya göre pahalı yemekler hiç gelmez (az bütçeye bonfile yok)
const BT_PAY = { ana: 0.42, corba: 0.13, yan: 0.13, salata: 0.13, tatli: 0.16, kahvalti: 0.22 };
const BT_TABAN = { ana: 22, corba: 10, yan: 9, salata: 10, tatli: 10, kahvalti: 14 };
const BT_LUKS = /bonfile|antrikot|biftek|pirzola|kuzu|somon|karides|kalamar|ahtapot|levrek|çipura|kaburga/;
function btFiltre(v) {
  const gunluk = v.tl / (btKisi() * 7);
  return (y) => {
    if (v.gl && !(bayrak(y, 'glutensiz') || bayrak(y, 'yok') || bayrak(y, 'meyve'))) return false;
    if (y.k === 'kahvalti' && bayrak(y, 'dunya')) return false;
    if (bayrak(y, 'yok') || bayrak(y, 'meyve')) return true;
    const b = besin(y); if (!b) return true;
    const tl = btTl(y);
    const tavan = Math.max(BT_TABAN[y.k] || 10, gunluk * (BT_PAY[y.k] || 0.15));
    if (tl > tavan) return false;
    if (gunluk < 450 && b.kalem.some((k) => BT_LUKS.test(k.a))) return false;
    return true;
  };
}
function btPlanla() {
  const v = btAyar(), butce = v.tl, bas = bugun();
  const haric = (v.onceki || []).slice(-30);
  EK_FILTRE = btFiltre(v);
  const sikisik = v.tl / (btKisi() * 7) < 300;
  let enUcuz = null, sec = null;
  try {
    for (const lam of sikisik ? [0.9, 1.6, 2.6, 4, 6, 9, 14] : [0, 0.4, 0.9, 1.6, 2.6, 4, 6, 9]) {
      AGIRLIK_EK = lam ? (y) => { if (!besin(y)) return 1; const r = BT_REF[y.k] || 30; return Math.min(30, Math.max(0.01, Math.exp(-lam * (btTl(y) / r - 1)))); } : null;
      const uygun = [];
      for (let n = 0; n < 14; n++) {
        const p = btHaftaKur(bas, haric); p.tahmin = btToplam(btListe(p));
        if (!enUcuz || p.tahmin < enUcuz.tahmin) enUcuz = p;
        if (p.tahmin <= butce) uygun.push(p);
      }
      if (uygun.length) { sec = uygun.sort((a, b) => b.tahmin - a.tahmin)[0]; break; }
    }
  } finally { AGIRLIK_EK = null; EK_FILTRE = null; }
  const p = sec || enUcuz; p.yetmez = !sec; p.surum = BT_SURUM;
  v.plan = p; v.onceki = [...new Set([...(v.onceki || []), ...p.gunler.map((g) => g.a?.ana).filter(Boolean)])].slice(-40);
  kaydet();
  return p;
}
// alışveriş listesi: bütün haftanın malzemeleri, n kişilik
function btListe(p) {
  const v = btAyar(), n = btKisi(), top = new Map();
  const ekle = (a, g, ner) => { if (!g) return; const x = top.get(a) || { a, g: 0, y: new Set() }; x.g += g; if (ner) x.y.add(ner); top.set(a, x); };
  for (let i = 0; i < 7; i++) {
    for (const { y } of btGunYemek(p, i)) {
      const b = besin(y); if (!b) continue;
      const kat = n / b.porsiyon;
      for (const k of b.kalem) if (!k.bilinmiyor) ekle(v.ty && TEREYAG.test(k.a) ? 'sıvı yağ' : k.a, k.g * kat * (v.ty && TEREYAG.test(k.a) ? 0.8 : 1), y.ad);
    }
    if (v.k) for (const [a, g] of KAH_TABAK) if (!(v.ty && TEREYAG.test(a))) ekle(a, g * n, 'Kahvaltı');
    ekle('ekmek', EKMEK_G * n, 'Her gün');
  }
  const L = [];
  for (const x of top.values()) {
    const r = fbBul(x.a); const evdeOto = EVDE_VAR.test(x.a) || /^(sıvı yağ|tuz|şeker|toz şeker|un|salça|domates salçası|biber salçası|sirke|elma sirkesi|üzüm sirkesi|kabartma tozu|vanilya|vanilin|karbonat|nişasta)$/.test(x.a);
    const evde = v.evde.includes(x.a) || (evdeOto && !(v.evdeDegil || []).includes(x.a));
    const odeme = r ? alim(x.a, x.g).tl : 0, kiler = KILER.test(x.a) && !/taze/.test(x.a);
    // kuru gıdanın kalanı kilerde kalır: haftanın maliyetine kullanılan kısmı yazılır, markete ödenen ayrıca gösterilir
    L.push({ ad: x.a, g: x.g, tl: kiler && r ? Math.min(odeme, x.g * r[1] / 1000) : odeme, odeme, kiler, evde, evdeOto, reyon: reyon(x.a), yemek: [...x.y] });
  }
  return L.sort((a, b) => a.ad.localeCompare(b.ad, 'tr'));
}
const KILER = /pirinç|bulgur|firik|dövme|mercimek|nohut|fasulye|barbunya|börülce|bakla|makarna|spagetti|penne|şehriye|erişte|kuskus|irmik|\bun$|nişasta|şeker|^bal$|pekmez|tahin|ceviz|fındık|badem|fıstık|susam|üzüm|zeytinyağı|sıvı yağ|salça|sirke|ekşisi|tarhana|yulaf|kakao|sos|ketçap|mayonez|hardal|zeytin|turşu|galeta|maya|kabartma|vanilya|konserve|haşlanmış|reçel|arpa/;
const btToplam = (L) => L.filter((x) => !x.evde).reduce((s, x) => s + x.tl, 0);
const btOdeme = (L) => L.filter((x) => !x.evde).reduce((s, x) => s + x.odeme, 0);
// markette ne alınır, kaç para ödenir: kullanılan miktar değil, alınan paket/demet/adet
const DEMET_TL = 26, DEMET_G = 80;
function alim(ad, g) {
  const r = fbBul(ad), tlKg = r ? r[1] : 0;
  if (/maydanoz|dereotu|nane|kişniş|fesleğen|roka|tere\b|yeşil soğan|semizotu|taze kekik/.test(ad) && !/kuru|tozu/.test(ad)) { const n = Math.max(1, Math.ceil(g / DEMET_G - 0.15)); return { metin: n + ' demet', tl: n * DEMET_TL }; }
  if (r && r[4] && r[4] >= 50 && /yumurta|limon|marul|lahana|karnabahar|brokoli|avokado|ayva|kereviz|enginar/.test(ad) && !/brüksel|kırmızı lahana/.test(ad)) { const n = Math.max(1, Math.ceil(g / r[4] - 0.1)); return { metin: n + ' adet', tl: n * r[4] * tlKg / 1000 }; }
  if (/sarımsak/.test(ad)) { const n = Math.max(1, Math.ceil(g / 50 - 0.1)); return { metin: n + ' baş', tl: n * 50 * tlKg / 1000 }; }
  if (/ekmek/.test(ad)) { const n = Math.ceil(g / 250 - 0.1); return { metin: n + ' ekmek', tl: n * 250 * tlKg / 1000 }; }
  let al;
  if (/makarna|spagetti|penne|şehriye|erişte|kuskus|lazanya|noodle/.test(ad)) al = Math.ceil(g / 500 - 0.05) * 500;
  else if (/pirinç|bulgur|mercimek|nohut|fasulye|barbunya|börülce|\bun$|irmik|şeker/.test(ad) && !/haşlanmış|taze/.test(ad)) al = Math.ceil(g / 1000 - 0.05) * 1000;
  else if (g <= 100) al = 100; else if (g <= 250) al = 250; else if (g <= 500) al = 500; else if (g <= 750) al = 750; else al = Math.ceil(g / 500) * 500;
  const sivi = M_SIVI.test(ad) && !/tereyağı|margarin/.test(ad);
  return { metin: al >= 1000 ? (al / 1000).toLocaleString('tr-TR') + (sivi ? ' litre' : ' kg') : al + (sivi ? ' ml' : ' g'), tl: al * tlKg / 1000 };
}
const gYaz = (g, ad) => alim(ad, g).metin;
const BT_SURUM = 5; // hesap mantığı değişince eski planlar kendiliğinden yenilenir
let BT_SAYILDI = 0;
function cizButce() {
  if (!BT_SAYILDI) { BT_SAYILDI = 1; sayac('butce-ac'); }
  const v = btAyar(), n = btKisi();
  if (v.plan && v.plan.surum !== BT_SURUM) btPlanla();
  const kutu = (k, ad) => `<button class="cip${v[k] ? ' secili' : ''}" data-btac="${k}">${ad}</button>`;
  let h = `<p class="soz">💰 Haftalık bütçeni ve öğünlerini seç; 7 günlük menüyü, market listesini ve tahmini tutarı çıkarayım. Yemediklerin ⚙️ Ayarlar'dan.</p>
  <div class="kart" style="padding:12px 14px">
    <label class="alan">Haftalık market bütçesi: <b id="btTlYaz">${tlYaz(v.tl)}</b><input type="range" id="btTl" min="500" max="15000" step="100" value="${v.tl}" style="width:100%"></label>
    <label class="alan">Kaç kişisiniz?<select id="btKisi">${[1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((x) => `<option ${x === n ? 'selected' : ''}>${x}</option>`).join('')}</select></label>
    <div class="alan">Hangi öğünler?</div><div class="cipler">${kutu('k', '🍳 Kahvaltı')}${kutu('o', '🥪 Öğle')}${kutu('a', '🌙 Akşam')}</div>
    ${v.o ? `<div class="alan">Öğle yemeği</div><div class="cipler"><button class="cip${v.ogle === 'artan' ? ' secili' : ''}" data-btogle="artan">Akşamdan artan</button><button class="cip${v.ogle === 'ayri' ? ' secili' : ''}" data-btogle="ayri">Ayrı pişsin</button></div>` : ''}
    <div class="alan">Ekstra</div><div class="cipler">${kutu('ty', '🌻 Tereyağı yerine ayçiçek yağı')}${kutu('tatli', '🍰 Haftada 2 tatlı')}${kutu('gl', '🌾 Glutensiz')}</div>
    <div class="dugmeler"><button class="buyuk birincil" id="btYap">${v.plan ? 'Yeni plan oluştur' : 'Planı oluştur'}</button></div>
  </div>`;
  const p = v.plan;
  if (p) {
    const L = btListe(p), top = btToplam(L);
    const eski = gunEkle(bugun(), -6) > new Date(p.bas + 'T12:00:00');
    if (eski) h += `<div class="uyari">Bu plan geçen haftadan kaldı. Yeni hafta için "Yeni plan oluştur"a dokun.</div>`;
    const ok = top <= v.tl;
    h += `<div class="${ok ? 'pisti' : 'uyari'}" style="margin-top:12px;font-size:15px">${ok ? '✅' : '⚠️'} Bu hafta yaklaşık <b>${tlYaz(top)}</b> · bütçen ${tlYaz(v.tl)}<br><small>${n} kişi · kişi başı günlük ≈ ${tlYaz(top / n / 7)} · markete ödenecek ≈ ${tlYaz(btOdeme(L))} (kuru gıdanın kalanı kilerde)</small>
      ${!ok ? `<br><small>Bu bütçeyle ${n} kişiye ${[v.k && 'kahvaltı', v.o && 'öğle', v.a && 'akşam'].filter(Boolean).join(', ')} çıkmıyor. En ucuz plan bu. Bütçeyi artır ya da bir öğünü çıkar.</small>` : ''}</div>`;
    for (let i = 0; i < 7; i++) {
      const t = new Date(p.bas + 'T12:00:00'); t.setDate(t.getDate() + i);
      const Y = btGunYemek(p, i); let kc = 0, pr = 0, tl = 0;
      for (const { y } of Y) { const x = kcalPr(y); if (x) { kc += x.kcal; pr += x.pr; } tl += btTl(y); }
      if (v.k) tl += btTabakTl(); tl = (tl + EKMEK_G * 60 / 1000) * n;
      const sat = (ogun, ikon, ad) => { const L2 = Y.filter((x) => x.ogun === ogun); if (!L2.length) return ''; return `<div style="margin:6px 0 0"><span class="soluk" style="font-size:13px">${ikon} ${ad}</span><div>${L2.map(({ y }, j) => `<span${y.tarif ? ` data-tarif="${y.id}" style="text-decoration:underline dotted;cursor:pointer"` : ''}${j === (ogun === 'a' && Y.some((x) => x.ogun === 'a' && x.y.k === 'corba') ? 1 : 0) && ogun !== 'k' ? ' data-k="1"' : ''}>${esc(y.ad)}</span>`).join(' · ')}${ogun === 'k' ? ' <span class="soluk">+ peynir, zeytin, domates, salatalık</span>' : ''}${ogun === 'o' && v.ogle === 'artan' && i > 0 ? ' <span class="soluk">(dünden)</span>' : ''}</div></div>`; };
      h += `<div class="kart" style="padding:12px 14px;margin-top:10px"><div style="display:flex;align-items:center;gap:8px"><b style="flex:1">${i === 0 ? 'Bugün' : GUNLER[t.getDay()]} · ${t.getDate()} ${AYLAR[t.getMonth()]}</b><span class="soluk" style="font-size:14px">≈ ${tlYaz(tl)}</span>${v.a ? `<button class="kucuk-btn" data-btdegis="${i}" aria-label="Akşam yemeğini değiştir">${ic('yenile')}</button>` : ''}</div>
        ${sat('k', '🍳', 'Kahvaltı')}${sat('o', '🥪', 'Öğle')}${sat('a', '🌙', 'Akşam')}
        ${kc ? `<div class="soluk" style="font-size:13px;margin-top:6px">🔥 1 kişi ≈ ${Math.round(kc / 10) * 10} kcal · ${pr} g protein (ekmek hariç)</div>` : ''}</div>`;
    }
    h += `<div class="dugmeler"><button class="buyuk birincil" data-gun="btl">${ic('liste')}Market listesi · ${tlYaz(top)}</button><button class="buyuk wa" id="btWa">${ic('gonder')}Haftalık menüyü gönder</button></div>`;
  }
  h += `<p class="soluk" style="font-size:12px;margin:12px 4px 0">Fiyatlar ${FB_TARIH} zincir market ortalamalarına göre yaklaşıktır; şehre, markete ve markaya göre değişir. Kalori ve protein 1 porsiyon için tahminidir. Yağ, tuz, salça, un, şeker ve baharatlar evde var sayılır.${v.ty ? ' Tariflerde tereyağı yazan yerde ayçiçek yağı kullan.' : ''}</p>`;
  $('#ana').innerHTML = h;
  const r = $('#btTl'); if (r) r.oninput = () => { $('#btTlYaz').textContent = tlYaz(+r.value); }; if (r) r.onchange = () => { v.tl = +r.value; kaydet(); };
  const ks = $('#btKisi'); if (ks) ks.onchange = () => { D.kisi = +ks.value; kaydet(); const y = window.scrollY; ciz(); window.scrollTo(0, y); };
}
function cizButceListe() {
  const v = btAyar(), p = v.plan;
  if (!p) { gun = 'bt'; ciz(); return; }
  const L = btListe(p), top = btToplam(L);
  let h = `<p class="soz">🛒 ${btKisi()} kişilik haftalık liste. Evde olanlara dokun, tutardan düşsün.</p><div class="${top <= v.tl ? 'pisti' : 'uyari'}" style="font-size:15px">${top <= v.tl ? '✅' : '⚠️'} Markete ödenecek ≈ <b>${tlYaz(btOdeme(L))}</b><br><small>Bu haftaya düşen ≈ ${tlYaz(top)} · bütçen ${tlYaz(v.tl)} · pirinç, bakliyat gibi kuru gıdanın kalanı kilerde kalır</small></div>`;
  for (const [rk, rad] of REYONLAR) {
    const L2 = L.filter((x) => x.reyon === rk && !M_BAHARAT.test(x.ad)); if (!L2.length) continue;
    h += `<div class="alt" style="margin:12px 4px 6px;font-weight:700">${rad}</div><div class="kart">${L2.sort((a, b) => a.evde - b.evde || b.tl - a.tl).map((x) => `<button class="alis${x.evde ? ' tamam' : ''}" data-btevde="${esc(x.ad)}" style="width:100%;text-align:left;display:flex;gap:10px;align-items:center;background:none;border:0;border-bottom:1px solid var(--cizgi);padding:10px 12px">
      <div style="flex:1"><span class="ad2">${esc(buyukHarf(x.ad))}</span> <b style="font-weight:600;color:var(--vurgu)">${esc(gYaz(x.g, x.ad))}</b><small style="display:block" class="soluk">${x.evde ? 'Evde var' : esc(x.yemek.slice(0, 3).join(' · ') + (x.yemek.length > 3 ? ' …' : ''))}</small></div>
      <span style="white-space:nowrap${x.evde ? ';text-decoration:line-through;opacity:.5' : ''}">${x.odeme >= 1 ? tlYaz(x.odeme) : ''}</span></button>`).join('')}</div>`;
  }
  h += `<div class="dugmeler"><button class="buyuk wa" id="btListeWa">${ic('gonder')}Listeyi gönder</button><button class="buyuk ikincil" data-gun="bt">‹ Menüye dön</button></div>
  <p class="soluk" style="font-size:12px;margin:12px 4px 0">Fiyatlar ${FB_TARIH} market ortalamalarına göre yaklaşıktır. Miktarlar markette alınacak pakete, demete ve adede yuvarlandı; tutar da bu miktara göre.</p>`;
  $('#ana').innerHTML = h;
}
function btTikla(b) {
  const v = btAyar();
  if (b.dataset.btac) { const k = b.dataset.btac; v[k] = v[k] ? 0 : 1; if (!v.k && !v.o && !v.a) { v[k] = 1; bildir('En az bir öğün seçili olmalı.'); } kaydet(); const y = window.scrollY; ciz(); window.scrollTo(0, y); return true; }
  if (b.dataset.btogle) { v.ogle = b.dataset.btogle; kaydet(); const y = window.scrollY; ciz(); window.scrollTo(0, y); return true; }
  if (b.id === 'btYap') { b.disabled = true; b.textContent = 'Hesaplıyorum…'; setTimeout(() => { const p = btPlanla(); sayac('butce-plan'); ciz(); const k = document.querySelector('.pisti,.uyari'); if (k) k.scrollIntoView({ behavior: 'smooth', block: 'center' }); if (p.yetmez) bildir('Bütçe bu öğünlere yetmiyor; en ucuz planı gösterdim.', null, 4000); }, 30); return true; }
  if (b.dataset.btdegis != null) {
    const i = +b.dataset.btdegis, p = v.plan; const t = new Date(p.bas + 'T12:00:00'); t.setDate(t.getDate() + i);
    const eskiGun = gun; gun = 'bt'; GECICI_DEPO = {}; EK_FILTRE = btFiltre(v);
    AGIRLIK_EK = (y) => { if (!besin(y)) return 1; return Math.min(30, Math.max(0.01, Math.exp(-1.2 * (btTl(y) / (BT_REF[y.k] || 30) - 1)))); };
    try {
      p.gunler.forEach((g, j) => { if (j !== i && g.a?.ana) { const tj = new Date(p.bas + 'T12:00:00'); tj.setDate(tj.getDate() + j); GECICI_DEPO[gunAnahtari(tj)] = g.a; } });
      const ana = anaSec(t, p.gunler.map((g) => g.a?.ana).filter(Boolean)); const corba = corbaSec(t, ana); const yan = yanSec(t, ana, [], corba); const salata = salataSec(t, ana, corba, [], yan);
      p.gunler[i].a = { ...p.gunler[i].a, ana: ana?.id, corba: corba?.id, yan: yan?.id, salata: salata?.id };
    } finally { gun = eskiGun; GECICI_DEPO = null; AGIRLIK_EK = null; EK_FILTRE = null; }
    kaydet(); const y = window.scrollY; ciz(); window.scrollTo(0, y); return true;
  }
  if (b.dataset.btevde != null) {
    const a = b.dataset.btevde; const x = btListe(v.plan).find((z) => z.ad === a);
    if (x && x.evde) { v.evde = v.evde.filter((z) => z !== a); if (x.evdeOto) v.evdeDegil = [...new Set([...(v.evdeDegil || []), a])]; }
    else { v.evde = [...new Set([...v.evde, a])]; v.evdeDegil = (v.evdeDegil || []).filter((z) => z !== a); }
    kaydet(); const y = window.scrollY; ciz(); window.scrollTo(0, y); return true;
  }
  if (b.id === 'btWa' || b.id === 'btListeWa') {
    sayac(b.id === 'btWa' ? 'butce-menu-wa' : 'butce-liste-wa');
    const p = v.plan; let metin;
    if (b.id === 'btWa') metin = `🗓️ Bu haftanın menüsü (${btKisi()} kişi, ≈ ${tlYaz(btToplam(btListe(p)))})\n\n` + p.gunler.map((g, i) => { const t = new Date(p.bas + 'T12:00:00'); t.setDate(t.getDate() + i); const Y = btGunYemek(p, i);
      return `*${GUNLER[t.getDay()]} ${t.getDate()} ${AYLAR[t.getMonth()]}*\n` + [['k', '🍳'], ['o', '🥪'], ['a', '🌙']].map(([o, ik]) => { const L2 = Y.filter((x) => x.ogun === o); return L2.length ? ik + ' ' + L2.map((x) => x.y.ad).join(' · ') : ''; }).filter(Boolean).join('\n'); }).join('\n\n');
    else { const L = btListe(p).filter((x) => !x.evde && !M_BAHARAT.test(x.ad)); metin = `🛒 Haftalık market listesi (≈ ${tlYaz(btToplam(btListe(p)))})\n` + REYONLAR.map(([rk, rad]) => { const L2 = L.filter((x) => x.reyon === rk); return L2.length ? '\n*' + rad + '*\n' + L2.map((x) => '▫️ ' + buyukHarf(x.ad) + ' — ' + gYaz(x.g, x.ad)).join('\n') : ''; }).join('\n'); }
    window.open('https://wa.me/?text=' + encodeURIComponent(metin + '\n\n🍲 Ne Pişirelim? ile hazırlandı: https://cepatolye.github.io/ne-pisirelim/'), '_blank');
    return true;
  }
  return false;
}
