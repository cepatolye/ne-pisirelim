import json
T=list(range(1,13))
L=[]
def e(k, ad, tur="", not_=""):
    L.append({"id": 3000+len(L), "k": k, "ad": ad, "ay": T, "tur": tur, "not": not_, "w": 1, "f": []})
# SAHUR: tok tutan, susatmayan sıcak
for a in [
 ("Menemen", "Yumurta"), ("Peynirli omlet", "Yumurta"), ("Mantarlı omlet", "Yumurta"),
 ("Patatesli yumurta", "Yumurta"), ("Kıymalı yumurta", "Yumurta"), ("Sucuklu yumurta (az sucuk)", "Yumurta", "Sucuk susatır, az koyun"),
 ("Çılbır", "Yumurta"), ("Kaşarlı tost", "Hamur"), ("Peynirli bazlama", "Hamur"), ("Pişi", "Hamur"),
 ("Sütlü yulaf lapası (muzlu, cevizli)", "Tahıl"), ("Mercimek çorbası ve peynir", "Çorba", "Sahurda çorba tok tutar"),
 ("Yayla çorbası ve haşlanmış yumurta", "Çorba"), ("Sütlü pirinç lapası (tarçınlı)", "Tahıl"),
]: e("sahur", *a)
# SAHUR YANINA
for a in [
 ("Beyaz peynir, zeytin, domates, salatalık", "Peynir"), ("Lor peyniri ve ceviz", "Peynir"),
 ("Kaşar peyniri ve yeşillik", "Peynir"), ("Tahin-pekmez", "Tatlı"), ("Bal ve kaymak", "Tatlı"),
 ("Haşlanmış yumurta ve söğüş sebze", "Yumurta"), ("Kuru kayısı ve ceviz", "Kuruyemiş"),
]: e("sahuryan", *a)
# SAHUR İÇECEK
for a in [
 ("Ayran", "Süt"), ("Bir bardak süt", "Süt"), ("Kefir", "Süt"), ("Ihlamur", "Bitki çayı"), ("Bol su (en az 2-3 bardak)", "Su"),
]: e("sahuricecek", *a)
# İFTARİYELİK
for a in [
 ("Hurma, zeytin, beyaz peynir, Ramazan pidesi", ""), ("Hurma, kaşar, domates-salatalık, Ramazan pidesi", ""),
 ("Hurma, sucuk-pastırma tabağı, Ramazan pidesi", ""), ("Hurma, ceviz, lor peyniri, Ramazan pidesi", ""),
 ("Hurma, zeytin ezmesi, tulum peyniri, Ramazan pidesi", ""),
]: e("iftariye", *a)
json.dump(L, open('ramazan.json','w'), ensure_ascii=False)
print(len(L))
