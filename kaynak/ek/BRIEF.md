# Ne Pişirelim? — ajan brifi (ORTAK KURALLAR)

Uygulama: Türk kadınları için ücretsiz akşam yemeği menüsü öneren PWA (https://cepatolye.github.io/ne-pisirelim/).
Repo: /home/claude/np-repo. Kaynak: /home/claude/np-repo/kaynak. Mevcut yemek adları: kaynak/ek/mevcut-adlar.txt (kat<TAB>ad<TAB>dünya mutfağı).
Örnek tarif dosyası: kaynak/tarif/corba.py · Örnek liste: kaynak/veri.py, kaynak/dunya_ek.py.

## ÇOK ÖNEMLİ
- MEVCUT DOSYALARI DEĞİŞTİRME. Sadece sana verilen YENİ dosya(lar)ı yaz. Git komutu çalıştırma (commit/push yok).
- Dosyan `python3 -c "exec(open('DOSYA').read())"` ile hatasız çalışmalı. Bitince bunu kendin dene.
- Dil: Türkçe, sade, ev kadınının anlayacağı dil. Ölçüler ev ölçüsü: su bardağı, yemek kaşığı, tatlı kaşığı, çay kaşığı, gram, adet, litre.

## Tarif biçimi (detaylı standart)
Python dict: T = { "Yemek adı": ("MALZEMELER", "adım / adım / adım", "PÜF NOKTASI"), ... }
- Tarifler 5 KİŞİLİK (kişi sayısına göre uygulama ölçekler; o yüzden miktarlar rakamla yazılsın: "2 su bardağı", "1,5 yemek kaşığı", "500 gr dana kıyma").
- MALZEMELER: virgülle ayrılmış. Bölüm gerekiyorsa "Hamuru için: a, b, c. Sosu için: d, e" (bölüm adı + iki nokta, bölümler arasında ". " ve büyük harf).
  Malzeme içinde virgül KULLANMA (parantez içinde bile). Tuz, karabiber gibi miktarsızlar sona.
- ADIMLAR: " / " ile ayrılmış, 5–9 adım. Her adım somut: ateş seviyesi (kısık/orta/yüksek), süre (dakika), görsel işaret ("soğanlar pembeleşince", "kenarları kızarınca"), kap türü. Fırın varsa derece + raf ("180 derece, orta raf, 35-40 dakika").
  Adım içinde " / " karakterini başka amaçla kullanma.
- PÜF NOKTASI: 1–2 cümle; en sık yapılan hata ya da lezzet sırrı (ör. "Mercimeği kavurmadan eklerseniz çorba bulanık olmaz.").

## Liste satırı biçimi
(kat, ad, mevsim, tür, süre_dk, ağırlık, not)
- kat: "Çorba" | "Ana yemek" | "Yanında" | "Salata / meze" | "Tatlı" | "Kahvaltı" | "Ara öğün"
- mevsim: "Tüm yıl" ya da virgüllü "Kış, Sonbahar" / "Yaz" / "İlkbahar, Yaz" (ay adları da olur: "Haziran, Temmuz")
- tür (serbest kısa etiket): "Bakliyat","Et","Kıyma","Tavuk","Balık","Sebze","Hamur","Tahıl","Yoğurtlu","Sütlü","Şerbetli","Meyveli","Meze","Yumurta","Peynir"...
- ağırlık: "Hafif" | "Orta" | "Ağır"
- not: kısa bilgi. Ana yemekte pilav/makarna kendi içinde varsa "Pilav gelmez" yaz. Islatma/marine gerekiyorsa yaz ("Nohut akşamdan ıslatılır").
- Yemek adı mevcut-adlar.txt'de VARSA aynı adı aynen kullan (yeni satır/tarif yazma; sadece REF listesine koy). Yeni yemeğin adı mevcutla çakışmasın.
- Domuz eti/alkol YOK. Kuzu yerine tercihen dana. Ulaşılması zor malzeme verme; Türkiye marketinde bulunanla yaz (alternatif parantezle).
