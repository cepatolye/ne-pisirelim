import segno
from PIL import Image, ImageDraw, ImageFont
URL = "https://cepatolye.github.io/ne-pisirelim/"
P = "/usr/share/fonts/truetype/google-fonts/Poppins-"
F = lambda w, s: ImageFont.truetype(P + w + ".ttf", s)
KREM, KAH, TURUNCU, YESIL, SOLUK = (253, 246, 236), (122, 58, 16), (214, 110, 40), (30, 140, 80), (120, 100, 85)

def qr(boyut):
    segno.make(URL, error='m').save('qr.png', scale=20, border=2, dark=(122, 58, 16), light=(255, 255, 255))
    return Image.open('qr.png').convert('RGB').resize((boyut, boyut), Image.NEAREST)

def ortala(d, y, metin, font, renk, W):
    w = d.textlength(metin, font=font); d.text(((W - w) / 2, y), metin, font=font, fill=renk)

def kart(W, H, dosya, hikaye=False):
    im = Image.new('RGB', (W, H), KREM); d = ImageDraw.Draw(im)
    # üst şerit
    d.rectangle([0, 0, W, 18], fill=TURUNCU)
    y = 55 if not hikaye else 160
    ikon = Image.open('/home/claude/np-repo/ikon-512.png').convert('RGBA').resize((150, 150))
    im.paste(ikon, ((W - 150) // 2, y), ikon); y += 175
    ortala(d, y, "Ne Pişirelim?", F("Bold", 92), KAH, W); y += 120
    ortala(d, y, "“Bugün ne pişirsem?” derdine son.", F("Medium", 40), TURUNCU, W); y += 80 if not hikaye else 110
    maddeler = ["Her akşama çorba, ana yemek, pilav, salata, tatlı",
                "Yemeğe dokun, basit tarifi açılsın",
                "Dolapta ne varsa ona göre öneri",
                "Gün / çay saati ve kahvaltı menüleri",
                "Haftalık menü + hazır alışveriş listesi",
                "Bölgesel, Osmanlı, Ramazan, Dünya mutfağı"]
    fm = F("Regular", 34) if not hikaye else F("Regular", 36)
    x0 = 120
    for m in maddeler:
        d.ellipse([x0 - 38, y + 16, x0 - 18, y + 36], fill=YESIL)
        d.text((x0, y), m, font=fm, fill=(60, 45, 35)); y += 54 if not hikaye else 72
    y += 30 if not hikaye else 80
    qs = 240 if not hikaye else 380
    # QR kutusu
    kx = (W - qs - 40) // 2
    d.rounded_rectangle([kx, y, kx + qs + 40, y + qs + 40], radius=28, fill=(255, 255, 255), outline=(235, 220, 200), width=3)
    im.paste(qr(qs), (kx + 20, y + 20)); y += qs + 60
    ortala(d, y, "Kameranla okut ya da linke dokun", F("Medium", 32), SOLUK, W); y += 52
    ortala(d, y, "cepatolye.github.io/ne-pisirelim", F("Bold", 40), KAH, W); y += 75 if not hikaye else 110
    # alt bant
    d.rounded_rectangle([60, y, W - 60, y + 90], radius=45, fill=YESIL)
    ortala(d, y + 22, "Ücretsiz · Üyelik yok · Android ve iPhone", F("Bold", 34), (255, 255, 255), W)
    d.rectangle([0, H - 18, W, H], fill=TURUNCU)
    im.save(dosya, quality=95)

kart(1080, 1350, 'ne-pisirelim-kart.png')
kart(1080, 1920, 'ne-pisirelim-hikaye.png', hikaye=True)
