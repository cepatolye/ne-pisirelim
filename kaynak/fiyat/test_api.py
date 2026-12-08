# marketfiyati.org.tr erişim testi (tek seferlik)
import json, urllib.request
URL = "https://api.marketfiyati.org.tr/api/v2/search"
for kelime in ["dana kıyma", "pirinç", "kuru soğan"]:
    veri = json.dumps({"keywords": kelime, "latitude": 41.0082, "longitude": 28.9784, "distance": 5,
                       "page": 0, "size": 10}).encode()
    req = urllib.request.Request(URL, data=veri, headers={"Content-Type": "application/json",
        "Origin": "https://marketfiyati.org.tr", "Referer": "https://marketfiyati.org.tr/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.loads(r.read().decode())
        print("==", kelime, "OK", list(d.keys())[:10])
        print(json.dumps(d, ensure_ascii=False)[:1500])
    except Exception as e:
        print("==", kelime, "HATA", type(e).__name__, e)
