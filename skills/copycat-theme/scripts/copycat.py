#!/usr/bin/env python3
"""Đo và chụp giao diện website bằng Chrome có sẵn trên máy. Chỉ cần Python 3.9+, không cài thêm gì.

  copycat.py thong-so URL                      phông, màu, khung, khoảng cách, hiệu ứng, danh sách khối của trang mẫu
  copycat.py do   GỐC --trang / /lien-he/      tràn ngang, nút nhỏ, chữ nhỏ, chữ mờ, ảnh hỏng, lệch khung
  copycat.py chup GỐC --trang / /lien-he/      ảnh chụp các trang đặt cạnh nhau ở đúng bề rộng

Trang được mở trong iframe đúng bề rộng cần thử, vì cửa sổ Chrome không thu nhỏ được dưới khoảng 500px.
Một proxy tạm trên 127.0.0.1 làm cho iframe cùng nguồn với trang đo, nên không phải ghi file nào vào website.
Proxy chỉ chuyển GET và HEAD, nên trang đang đo không gửi được biểu mẫu về website qua proxy.
"""
import argparse, html, http.client, json, os, pathlib, re, shutil, ssl, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

# Không gọi mã đo lường, để lượt đo không bị tính là khách vào web và trang không bị treo vì chúng
CHAN = ",".join(f"MAP {t} ~NOTFOUND" for m in ("googletagmanager.com", "google-analytics.com", "analytics.google.com", "doubleclick.net",
        "googlesyndication.com", "googleadservices.com", "connect.facebook.net", "facebook.com", "clarity.ms", "hotjar.com", "analytics.tiktok.com") for t in (m, "*." + m))
CHU = re.compile(r"text/|javascript|json|xml|svg")
BO = {"connection", "transfer-encoding", "content-length", "content-encoding", "content-security-policy",
      "content-security-policy-report-only", "x-frame-options", "strict-transport-security", "keep-alive",
      "cross-origin-opener-policy", "cross-origin-embedder-policy", "cross-origin-resource-policy", "set-cookie", "alt-svc"}


def tim_chrome():
    ung = [os.environ.get("CHROME", "")]
    for goc in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        if os.environ.get(goc):
            ung += [os.path.join(os.environ[goc], p) for p in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe")]
    ung += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    ung += [shutil.which(t) or "" for t in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge")]
    for u in ung:
        if u and os.path.isfile(u):
            return u
    sys.exit("Không tìm thấy Chrome. Đặt biến môi trường CHROME trỏ tới file chạy của Chrome.")


class Proxy(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, goc, ip, luong):
        u = urlsplit(goc)
        if u.scheme not in ("http", "https") or not u.hostname:
            sys.exit("Địa chỉ phải bắt đầu bằng http:// hoặc https://")
        self.u, self.ip, self.trang, self.ma, self.nhan, self.kq, self.chup = u, ip, "", {}, None, "", False
        self.khoa = threading.Semaphore(luong)
        super().__init__(("127.0.0.1", 0), Xu)
        self.cong = f"127.0.0.1:{self.server_address[1]}"
        self.doi = re.compile(rb"(?:https?:)?(\\?/\\?/)" + re.escape(u.netloc.encode()) + rb"(?![\w.:-])")

    def noi(self):
        may, cong = self.u.hostname, self.u.port
        if self.u.scheme == "http":
            return http.client.HTTPConnection(self.ip or may, cong or 80, timeout=60)
        rieng = may in ("localhost", "127.0.0.1") or may.endswith((".local", ".test", ".localhost"))
        ctx = ssl._create_unverified_context() if rieng else ssl.create_default_context()
        return http.client.HTTPSConnection(may, cong or 443, timeout=60, context=ctx)

    def sua(self, b):
        return self.doi.sub(lambda m: b"http:" + m[1] + self.cong.encode(), b)


class Xu(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def tra(self, ma, kieu, b, them=()):
        try:
            self.send_response(ma)
            self.send_header("Content-Type", kieu)
            self.send_header("Content-Length", str(len(b)))
            for k, v in them:
                self.send_header(k, v)
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(b)
        except OSError:
            pass

    def do_GET(self):
        s = self.server
        if self.path == "/__copycat__":
            return self.tra(200, "text/html; charset=utf-8", s.trang.encode())
        try:
            with s.khoa:
                c = s.noi()
                c.request(self.command, self.path, headers={
                    "Host": s.u.netloc, "User-Agent": self.headers.get("User-Agent", "copycat-theme"),
                    "Accept": self.headers.get("Accept", "*/*"), "Accept-Encoding": "identity"})
                r = c.getresponse()
                b = r.read()
                c.close()
        except (OSError, http.client.HTTPException) as e:
            s.ma[self.path] = f"lỗi {type(e).__name__}"
            return self.tra(502, "text/plain; charset=utf-8", str(e).encode())
        s.ma[self.path] = r.status
        kieu = r.getheader("Content-Type", "application/octet-stream")
        if CHU.search(kieu):
            b = s.sua(b)
        if s.chup and "text/html" in kieu:
            b = re.sub(rb"<head[^>]*>", lambda m: m[0] + QUAN_SAT, b, count=1, flags=re.I)
        them = [(k, s.sua(v.encode("latin-1", "replace")).decode("latin-1") if k.lower() == "location" else v)
                for k, v in r.getheaders() if k.lower() not in BO and k.lower() != "content-type"]
        self.tra(r.status, kieu, b, them)

    do_HEAD = do_GET

    def do_POST(self):
        s = self.server
        if self.path == "/__copycat__" and s.nhan is not None:
            s.kq = self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode("utf8", "replace")
            self.tra(200, "text/plain", b"ok")
            return s.nhan.set()
        self.tra(403, "text/plain; charset=utf-8", "copycat: không gửi dữ liệu khi đang đo".encode())


# Lúc chụp, Chrome chạy thời gian ảo và hay bỏ sót IntersectionObserver, làm khối hiện dần bị trống. Bản thay thế này hỏi vị trí theo nhịp.
QUAN_SAT = b"""<script>window.IntersectionObserver=class{constructor(f,o){this.f=f;this.m=new Map;this.t=setInterval(()=>this.k(),60);this.root=o&&o.root||null;this.rootMargin='0px';this.thresholds=[0]}
k(){const l=[];this.m.forEach((c,e)=>{const r=e.getBoundingClientRect(),v=r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth;if(v!==c){this.m.set(e,v);l.push({target:e,isIntersecting:v,intersectionRatio:v?1:0,boundingClientRect:r,intersectionRect:r,rootBounds:null,time:performance.now()})}});if(l.length)this.f(l,this)}
observe(e){this.m.has(e)||this.m.set(e,null)}unobserve(e){this.m.delete(e)}disconnect(){this.m.clear()}takeRecords(){return[]}}</script>"""

CHO = """
const ngu=t=>new Promise(r=>setTimeout(r,t)),F=[...document.querySelectorAll('iframe')];
const san=f=>new Promise(r=>{let n=0;const t=setInterval(()=>{let d;try{d=f.contentDocument}catch(e){}
 if((d&&d.readyState=='complete'&&d.body&&f.contentWindow.location.href!='about:blank')||++n>125||(n>60&&d&&d.readyState=='interactive')){clearInterval(t);setTimeout(r,800)}},200)});
const chen=(f,c)=>{try{const s=f.contentDocument.createElement('style');s.textContent=c;f.contentDocument.head.append(s)}catch(e){}};
// Điện thoại và tablet có thanh cuộn nổi, không chiếm chỗ
const nhuMay=()=>{F.forEach(f=>f.clientWidth<=1024&&chen(f,'html{scrollbar-gutter:auto!important;scrollbar-width:none!important}::-webkit-scrollbar{display:none!important}'));return ngu(150)};
const hien=(w,e)=>{const r=e.getBoundingClientRect(),c=w.getComputedStyle(e);return r.width>1&&r.height>1&&c.visibility!='hidden'&&+c.opacity>0&&!e.closest('dialog:not([open]),[hidden],[inert]')};
const ten=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className=='string'&&e.className.trim()?'.'+e.className.trim().split(/\\s+/).slice(0,2).join('.'):'');
const gon=(s,n)=>(s||'').replace(/\\s+/g,' ').trim().slice(0,n),chuR=e=>[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim());
const xong=o=>CHO_ANH?0:fetch('/__copycat__',{method:'POST',body:JSON.stringify(o)});
"""

DO = CHO + """
const so=c=>{const m=/^rgba?\\(([^)]+)\\)/.exec(c);if(!m)return null;const v=m[1].split(/[ ,/]+/).map(Number);return v.length<4?[...v,1]:v};
const sang=c=>{const[a,b,d]=c.map(v=>(v/=255)<=.03928?v/12.92:((v+.055)/1.055)**2.4);return .2126*a+.7152*b+.0722*d};
const nen=(w,e)=>{for(;e;e=e.parentElement){const c=w.getComputedStyle(e);if(c.backgroundImage!='none'||+c.opacity<1)return null;const m=so(c.backgroundColor);if(!m)return null;if(m[3]==1)return m;if(m[3]>0)return null}return[255,255,255,1]};
Promise.all(F.map(san)).then(nhuMay).then(()=>{const o=[];for(const f of F){const k={t:f.name};o.push(k);try{
const d=f.contentDocument,w=f.contentWindow,W=f.clientWidth,A=[...d.querySelectorAll('body *')];
k.rong=d.documentElement.scrollWidth;k.h1=d.querySelectorAll('h1').length;
k.tran=A.filter(e=>{const r=e.getBoundingClientRect();if(r.right<=W+1||!hien(w,e))return false;if(w.getComputedStyle(e).position=='fixed'&&r.left>=W)return false;
 for(let p=e.parentElement;p&&p!==d.body;p=p.parentElement)if(/auto|scroll|hidden|clip/.test(w.getComputedStyle(p).overflowX)||(w.getComputedStyle(p).position=='fixed'&&p.getBoundingClientRect().left>=W))return false;return true})
 .slice(0,4).map(e=>ten(e)+' tới '+Math.round(e.getBoundingClientRect().right)+'px');
k.nut=[...new Set([...d.querySelectorAll('a,button,input:not([type=hidden]),select,summary,[role=button]')].filter(e=>hien(w,e)&&!e.closest('label')&&w.getComputedStyle(e).display!='inline')
 .map(e=>[e,e.getBoundingClientRect()]).filter(([e,r])=>Math.min(r.width,r.height)<NUT).map(([e,r])=>ten(e)+' "'+gon(e.textContent||e.getAttribute('aria-label'),20)+'" '+Math.round(r.width)+'x'+Math.round(r.height)))];
const T=A.filter(e=>chuR(e)&&hien(w,e));
k.chu=[...new Set(T.filter(e=>parseFloat(w.getComputedStyle(e).fontSize)<CHU).map(e=>ten(e)+' '+w.getComputedStyle(e).fontSize))];
k.mo=[...new Set(T.map(e=>{const c=w.getComputedStyle(e),a=so(c.color),b=nen(w,e);if(!a||!b||a[3]<1||e.closest(':disabled'))return'';const x=sang(a),y=sang(b),t=(Math.max(x,y)+.05)/(Math.min(x,y)+.05),z=parseFloat(c.fontSize),to=z>=24||(z>=18.66&&+c.fontWeight>=700);return t<(to?3:4.5)?ten(e)+' '+t.toFixed(1)+':1':''}).filter(Boolean))];
k.anh=[...d.images].filter(i=>i.complete&&!i.naturalWidth&&(i.currentSrc||i.src)).map(i=>gon((i.currentSrc||i.src).split('/').pop(),50));
if(KHUNG){const g={};d.querySelectorAll(KHUNG).forEach(e=>{if(!hien(w,e))return;const r=e.getBoundingClientRect(),c=w.getComputedStyle(e),m=Math.round(r.left+parseFloat(c.paddingLeft))+' đến '+Math.round(r.right-parseFloat(c.paddingRight));(g[m]=g[m]||[]).push(ten(e.id||!e.parentElement?e:e.parentElement))});k.khung=Object.entries(g).sort((a,b)=>b[1].length-a[1].length).map(([m,l])=>m+' ('+l.length+'): '+[...new Set(l)].slice(0,3).join(', '))}
}catch(e){k.loi=String(e)}}xong(o)});
"""

THONG = CHO + """
const dem=(m,k,n=1)=>k&&(m[k]=(m[k]||0)+n),dau=(m,n)=>Object.entries(m).sort((a,b)=>b[1]-a[1]).slice(0,n).map(x=>x[0]+' ×'+Math.round(x[1]));
Promise.all(F.map(san)).then(nhuMay).then(()=>{const o=[];for(const f of F){const k={rong:f.clientWidth};o.push(k);try{
const d=f.contentDocument,w=f.contentWindow,W=f.clientWidth,A=[...d.querySelectorAll('body *')].filter(e=>hien(w,e));k.tieuDe=gon(d.title,80);k.cao=d.documentElement.scrollHeight;
const kieu=q=>{const l=[...d.querySelectorAll(q)].filter(e=>e.getBoundingClientRect().width>1),e=q=='p'?l.sort((a,b)=>b.textContent.length-a.textContent.length)[0]:l[0];if(!e)return;const c=w.getComputedStyle(e);return[c.fontFamily.split(',')[0],c.fontSize+'/'+c.lineHeight,c.fontWeight,c.color].join(' ')};
k.chu={};for(const q of['body','h1','h2','h3','p','nav a','button'])k.chu[q]=kieu(q);
const nen={},chu={},bo={},bong={},rong={},dong={},hu={};for(const e of A){const c=w.getComputedStyle(e),r=e.getBoundingClientRect();
if(!/, 0\\)$|transparent/.test(c.backgroundColor))dem(nen,c.backgroundColor,r.width*r.height/1e4);if(chuR(e))dem(chu,c.color);if(c.borderRadius!='0px')dem(bo,c.borderRadius);if(c.boxShadow!='none')dem(bong,c.boxShadow);
if(W>900&&r.width<W-20&&r.width>W*.6&&Math.abs(r.left+r.right-W)<24)dem(rong,Math.round(r.width)+'px, đệm '+c.paddingLeft);
if(c.transitionDuration.split(',').some(x=>parseFloat(x)>0))dem(dong,gon(c.transitionProperty+' '+c.transitionDuration,60));if(c.animationName!='none')dem(hu,c.animationName+' '+c.animationDuration)}
k.nenTheoDienTich=dau(nen,8);k.mauChu=dau(chu,6);k.boGoc=dau(bo,5);k.bong=dau(bong,3);k.khungNoiDung=dau(rong,4);k.chuyenDong=dau(dong,5);k.hoatHinh=dau(hu,6);
k.dungYenHoacNoi=A.filter(e=>/fixed|sticky/.test(w.getComputedStyle(e).position)).slice(0,10).map(e=>w.getComputedStyle(e).position+' '+ten(e));
let g=d.querySelector('main')||d.body;const con=e=>[...e.children].filter(x=>hien(w,x)&&x.getBoundingClientRect().height>60);while(con(g).length==1)g=con(g)[0];
k.khoi=con(g).slice(0,30).map(e=>{const c=w.getComputedStyle(e),r=e.getBoundingClientRect(),h=e.querySelector('h1,h2,h3'),l=[...e.querySelectorAll('*')].map(x=>w.getComputedStyle(x)).filter(x=>x.display=='grid').map(x=>x.gridTemplateColumns.split(' ').length);
return ten(e)+' | cao '+Math.round(r.height)+' | đệm '+c.paddingTop+' '+c.paddingBottom+' | '+(h?h.tagName+' '+gon(h.textContent,50):'không tiêu đề')+(l.length?' | lưới '+Math.max(...l)+' cột':'')+' | '+e.querySelectorAll('img').length+' ảnh'});
}catch(e){k.loi=String(e)}}xong(o)});
"""

CHUP = CHO + "Promise.all(F.map(san)).then(nhuMay).then(async()=>{const khung=()=>Promise.race([new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))),ngu(400)]);F.forEach(f=>chen(f,'*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}'));for(const f of F)try{const w=f.contentWindow;for(let y=0;y<CUON;y+=300){w.scrollTo(0,y);await khung();await ngu(80)}w.scrollTo(0,CUON);await khung()}catch(e){}await ngu(1500);await khung();xong([])});"


def mo(chrome, p, khung, js, cua, ra=None, cho=75):
    """Mở trang đo trong Chrome chạy ngầm. Trả kết quả JSON; nếu có ra thì chụp vào file PNG đó và trả True."""
    p.trang = ('<!doctype html><meta charset=utf-8><body style="margin:0;display:flex;gap:16px;align-items:flex-start;background:#888">'
               + "".join(f'<iframe name="{html.escape(t)}" src="{html.escape(t)}" scrolling=no style="flex:none;border:0;background:#fff;width:{w}px;height:{h}px"></iframe>' for t, w, h in khung)
               + "<script>" + js.replace("CHO_ANH", "1" if ra else "0") + "</script>")
    p.nhan, p.kq, p.chup = threading.Event(), "", bool(ra)
    lenh = [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--mute-audio", "--no-first-run",
            f"--host-resolver-rules={CHAN}", f"--window-size={cua[0]},{cua[1]}"]
    if ra:
        lenh += ["--virtual-time-budget=60000", f"--screenshot={ra}"]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        c = subprocess.Popen(lenh + [f"--user-data-dir={d}", f"http://{p.cong}/__copycat__"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            if ra:
                c.wait(cho)
                return ra.is_file()
            return json.loads(p.kq) if p.nhan.wait(cho) else None
        except subprocess.TimeoutExpired:
            return False
        finally:
            p.nhan = None
            if c.poll() is None:
                c.terminate()
                try:
                    c.wait(10)
                except subprocess.TimeoutExpired:
                    c.kill()


def duong(t):
    # Git Bash trên Windows đổi "/lien-he/" thành "C:/Program Files/Git/lien-he/"
    t = re.sub(r"^[A-Za-z]:/.*?/Git(?=/)", "", t)
    if re.match(r"^[A-Za-z]:|^https?:", t):
        sys.exit(f"--trang cần đường dẫn trong website, ví dụ lien-he/ (nhận được: {t})")
    return "/" + t.lstrip("/") if t != "." else "/"


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf8")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    con = a.add_subparsers(dest="lenh", required=True)
    for t in ("thong-so", "do", "chup"):
        c = con.add_parser(t)
        c.add_argument("goc", metavar="URL", help="địa chỉ website, ví dụ http://web.local")
        c.add_argument("--rong", nargs="+", type=int, default=[1440, 390] if t != "do" else [1440, 1024, 768, 390, 360])
        c.add_argument("--cao", type=int, default=900)
        c.add_argument("--ip", help="nối thẳng tới IP này (chỉ http), ví dụ 127.0.0.1 khi tên miền .local phân giải chậm")
        c.add_argument("--luong", type=int, default=4, help="số yêu cầu cùng lúc tới website (mặc định 4)")
        if t != "thong-so":
            c.add_argument("--trang", nargs="+", default=["/"], help='đường dẫn các trang; "." là trang chủ')
        if t == "do":
            c.add_argument("--khung", default="", help='bộ chọn CSS của khung nội dung, ví dụ ".container"')
            c.add_argument("--nut", type=int, default=36, help="cạnh nhỏ nhất của nút, px")
            c.add_argument("--chu", type=float, default=13, help="cỡ chữ nhỏ nhất, px")
        if t == "chup":
            c.add_argument("--ra", default="anh-chup", help="thư mục lưu ảnh")
            c.add_argument("--cuon", type=int, default=0, help="cuộn xuống bao nhiêu px trước khi chụp")
    o = a.parse_args()
    if o.ip and not o.goc.startswith("http://"):
        a.error("--ip chỉ dùng được với http://")
    chrome, p = tim_chrome(), Proxy(o.goc, o.ip, max(1, o.luong))
    threading.Thread(target=p.serve_forever, daemon=True).start()
    loi = 0
    if o.lenh == "thong-so":
        u = urlsplit(o.goc)
        t = (u.path or "/") + (f"?{u.query}" if u.query else "")
        r = mo(chrome, p, [(t, w, o.cao) for w in o.rong], THONG, (1600, 1000))
        if p.ma.get(t) != 200:
            print(f"Lưu ý: {t} trả về {p.ma.get(t, 'không có phản hồi')}, số đo có thể là của trang lỗi hoặc trang chuyển hướng.")
        print(json.dumps(r, ensure_ascii=False, indent=1) if r else "Không đo được trang.")
        sys.exit(0 if r else 2)
    T = [duong(t) for t in o.trang]
    for w in o.rong:
        p.ma.clear()
        khung = [(t, w, o.cao) for t in T]
        if o.lenh == "chup":
            ra = pathlib.Path(o.ra).resolve()
            ra.mkdir(parents=True, exist_ok=True)
            f = ra / f"rong-{w}{f'-cuon-{o.cuon}' if o.cuon else ''}.png"
            f.unlink(missing_ok=True)
            r = mo(chrome, p, khung, CHUP.replace("CUON", str(o.cuon)), (max(520, len(T) * (w + 16)), o.cao + 100), f)
            loi += not r
            print(f if r else f"Không chụp được ở {w}px", "|", ", ".join(f"{t} {p.ma.get(t, 'chưa tải')}" for t in T))
            continue
        js = DO.replace("KHUNG", json.dumps(o.khung).replace("</", "<\\/")).replace("NUT", str(o.nut)).replace("<CHU", f"<{o.chu}")
        r = mo(chrome, p, khung, js, (1600, 1000))
        print(f"\n## {w}px")
        if r is None:
            loi += 1
            print("KHÔNG ĐO ĐƯỢC (Chrome không trả kết quả)")
            continue
        for k in r:
            ma = p.ma.get(k["t"], "chưa tải")
            print(f"{k['t']}  mã {ma}  h1={k.get('h1', '?')}")
            if k.get("loi") or not isinstance(ma, int):
                loi += 1
                print("   KHÔNG ĐO ĐƯỢC:", k.get("loi", ma))
                continue
            if ma >= 500:
                loi += 1
            if k["rong"] > w or k["tran"]:
                loi += 1
                print(f"   TRÀN NGANG: trang rộng {k['rong']}px;", "; ".join(k["tran"]))
            for nhan, x in (("ảnh hỏng", k["anh"]), ("nút nhỏ", k["nut"]), ("chữ nhỏ", k["chu"]), ("chữ thiếu tương phản", k["mo"])):
                if x:
                    print(f"   {nhan} ({len(x)}):", "; ".join(x[:6]))
            loi += bool(k["anh"])
            if len(k.get("khung", [])) > 1:
                print("   khung lệch nhau:", " | ".join(k["khung"][:5]))
    sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()
