# Aralık 2026 genişlemesi — ajan görevi

ÖNCE `kaynak/ek/BRIEF.md` dosyasını oku: tarif biçimi, dil, ölçüler ve yasaklar oradaki kurallarla aynı.
Mevcut BÜTÜN yemek adları: `kaynak/ek/tum-adlar.txt` (kat<TAB>ad<TAB>dünya mutfağı). Yeni yemeğin adı buradakilerle
AYNI ya da çok benzer olmasın (ör. "Etsiz kuru fasulye" varsa "Zeytinyağlı kuru fasulye" yazma). Örnek tarifler için
`kaynak/ek/cocuk.py` ve `kaynak/tarif/corba.py` dosyalarına bak.

## Dosya biçimi (SADECE sana verilen dosyayı yaz)
```python
TY = "Tüm yıl"; KS = "Kış, Sonbahar"; IY = "İlkbahar, Yaz"; Y = "Yaz"
YENI = [
  # (kat, ad, mevsim, tür, süre_dk, ağırlık, not, [bayraklar], [bölgeler])
  ("Ana yemek", "Patatesli yumurta graten", TY, "Yumurta", 40, "Orta", "", ["genel", "vej"], []),
]
T = {
  "Patatesli yumurta graten": ("MALZEMELER", "adım / adım / adım", "PÜF NOKTASI"),
}
BESIN = {}  # sadece istenirse: ad -> (kcal, protein_gram) 1 porsiyon tahmini
```
- `kat`: "Çorba" | "Ana yemek" | "Yanında" | "Salata / meze" | "Tatlı" | "Kahvaltı" | "Kahvaltılık" | "Ara öğün" | "Beslenme"
- `bölgeler`: yöresel yemekse içinden: "Marmara","Ege","Akdeniz","İç Anadolu","Karadeniz","Doğu Anadolu","Güneydoğu"; değilse [].
- Bayraklar (görevinde hangisinin kullanılacağı yazıyor):
  - "genel": normal akşam menüsüne (Bugün/Yarın/Hafta) girer.
  - "vej": VEJETARYEN (aşağıdaki tanım). Vejetaryen olan HER yemeğe koy.
  - "misafirana": misafir sofrasında ana yemek olacak kadar gösterişli/doyurucu.
  - "cocuk" + "ozelmenu": sadece Çocuk menüsünde çıkar (beslenme ve çocuk kahvaltısı için).
  - "sporcu" + "ozelmenu": sadece Sporcu menüsünde çıkar (ara öğün için; BESIN zorunlu).
  - "ozelmenu" tek başına: normal akşam menüsüne girmez (kahvaltı/kahvaltılık için kullan).
- Ana yemekte pilav/makarna/bulgur kendi içinde varsa ya da hamur işiyse `not`a "Pilav gelmez" yaz.
- Islatma gerekiyorsa `not`a "... akşamdan ıslatılır" yaz (içinde "ıslat" geçsin).

## VEJETARYEN tanımı (çok önemli)
Et, tavuk, hindi, balık, deniz ürünü, sucuk, pastırma, salam, sosis, kavurma, sakatat YOK.
Et suyu, tavuk suyu, kemik suyu, jelatin, balık sosu, ançüez YOK (su ya da sebze suyu kullan).
Süt, yoğurt, peynir, tereyağı, yumurta, bal SERBEST (lakto-ovo vejetaryen).
Vejetaryen ana yemek DOYURUCU olmalı: bakliyat, yumurta, peynir, mantar, bulgur, nohut, mercimek, ceviz gibi protein kaynağı içersin.
"Etsiz" diye yazılmış klasik etli yemek değil, kendi başına lezzetli yemek olsun.

## Bitirince
`cd /home/claude/np-repo/kaynak && python3 -c "exec(open('ek/DOSYAN.py').read()); print(len(YENI), len(T)); assert all(r[1] in T for r in YENI)"`
komutunu çalıştır, hata yoksa bitir. Son mesajında sadece dosya adını ve kaç yemek yazdığını söyle.
Git komutu çalıştırma, başka dosyaya dokunma.
