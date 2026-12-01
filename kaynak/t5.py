from playwright.sync_api import sync_playwright
import http.server, threading, functools, collections
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8796),functools.partial(Q,directory='/home/claude/np-repo')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto('http://127.0.0.1:8796/index.html'); pg.wait_for_timeout(300)
    for bol in ['Ege','Akdeniz','Doğu Anadolu','Güneydoğu']:
        r=pg.evaluate(f"""()=>{{gun='b';D.bolge='{bol}';const out=[];const t0=bugun();for(let i=0;i<120;i++){{const t=gunEkle(t0,i);const m=menuAl(t);for(const k of ['corba','ana','yan','salata','tatli'])if(!yemek(m[k]))out.push(k+':'+(t.getMonth()+1)+':'+(yemek(m.ana)||{{}}).ad);}}gun=0;return out;}}""")
        print(bol, collections.Counter(x.split(':')[0]+':'+x.split(':')[1] for x in r).most_common(6), r[:3])
    b.close()
srv.shutdown()
