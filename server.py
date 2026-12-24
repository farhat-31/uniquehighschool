"""Unique High School website server.

Serves the static site and a small admin API used by /admin.
Run:  python server.py            (http://localhost:8765)
      python server.py --port 9000
Change the admin password:  python server.py --set-password "NewPassword"
"""
import base64, hashlib, hmac, http.server, json, os, re, secrets, sys, threading, time
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data", "sections.json")
SECRET = os.path.join(ROOT, ".admin.json")
UPLOADS = os.path.join(ROOT, "images", "uploads")
KEYS = ("pre-primary", "primary", "high-school")
MAX_UPLOAD = 8 * 1024 * 1024
SESSION_TTL = 8 * 3600
sessions = {}
lock = threading.Lock()


def hash_pw(pw, salt):
    return hashlib.pbkdf2_hmac("sha256", pw.encode(), bytes.fromhex(salt), 200_000).hex()


def set_password(pw):
    salt = secrets.token_hex(16)
    with open(SECRET, "w") as f:
        json.dump({"salt": salt, "hash": hash_pw(pw, salt)}, f)


def check_password(pw):
    try:
        c = json.load(open(SECRET))
    except OSError:
        return False
    return hmac.compare_digest(hash_pw(pw, c["salt"]), c["hash"])


def clean_str(v, n=4000):
    return str(v if v is not None else "")[:n]


def clean_img(v):
    v = clean_str(v, 300)
    return v if re.fullmatch(r"images/[\w./-]+\.(jpe?g|png|webp|gif)", v, re.I) and ".." not in v else ""


def validate(data):
    out = {}
    for k in KEYS:
        s = data.get(k) or {}
        out[k] = {
            "name": clean_str(s.get("name"), 80),
            "grades": clean_str(s.get("grades"), 120),
            "classes": [clean_str(c, 40) for c in (s.get("classes") or [])][:20],
            "tagline": clean_str(s.get("tagline"), 200),
            "description": clean_str(s.get("description")),
            "highlights": [clean_str(h, 400) for h in (s.get("highlights") or []) if str(h).strip()][:30],
            "timings": clean_str(s.get("timings"), 200),
            "image": clean_img(s.get("image")),
            "photos": [p for p in (clean_img(p) for p in (s.get("photos") or [])) if p][:200],
            "updates": [{
                "id": clean_str(u.get("id"), 40) or secrets.token_hex(4),
                "title": clean_str(u.get("title"), 200),
                "date": clean_str(u.get("date"), 20),
                "text": clean_str(u.get("text")),
                "image": clean_img(u.get("image")),
            } for u in (s.get("updates") or [])][:200],
        }
    return out


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def end_headers(self):
        if self.path.startswith(("/data/", "/api/")):
            self.send_header("Cache-Control", "no-store")
        super().end_headers()

    # block private files
    def send_head(self):
        p = urlparse(self.path).path
        if any(seg.startswith(".") for seg in p.split("/")) or p.endswith(".py") or p.startswith("/__pycache__"):
            self.send_error(404)
            return None
        if p == "/admin":
            self.send_response(301); self.send_header("Location", "/admin/"); self.end_headers(); return None
        return super().send_head()

    def json(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def body(self, limit):
        n = int(self.headers.get("Content-Length") or 0)
        if n > limit:
            raise ValueError("too large")
        return json.loads(self.rfile.read(n) or b"{}")

    def authed(self):
        tok = (self.headers.get("Authorization") or "").removeprefix("Bearer ").strip()
        exp = sessions.get(tok)
        if exp and exp > time.time():
            return True
        sessions.pop(tok, None)
        return False

    def do_POST(self):
        p = urlparse(self.path).path
        try:
            if p == "/api/login":
                d = self.body(10_000)
                time.sleep(0.4)  # slow down guessing
                if check_password(str(d.get("password", ""))):
                    tok = secrets.token_urlsafe(32)
                    sessions[tok] = time.time() + SESSION_TTL
                    return self.json(200, {"token": tok})
                return self.json(401, {"error": "Wrong password"})
            if not self.authed():
                return self.json(401, {"error": "Not logged in"})
            if p == "/api/logout":
                sessions.pop((self.headers.get("Authorization") or "")[7:], None)
                return self.json(200, {"ok": True})
            if p == "/api/sections":
                data = validate(self.body(2_000_000))
                with lock:
                    tmp = DATA + ".tmp"
                    with open(tmp, "w", encoding="utf-8") as f:
                        json.dump(data, f, ensure_ascii=False, indent=2)
                    os.replace(tmp, DATA)
                return self.json(200, {"ok": True})
            if p == "/api/upload":
                from urllib.parse import parse_qs
                name = (parse_qs(urlparse(self.path).query).get("name") or [""])[0]
                ext = name.rsplit(".", 1)[-1].lower()
                if ext not in ("jpg", "jpeg", "png", "webp", "gif"):
                    return self.json(400, {"error": "Only JPG, PNG, WEBP or GIF images"})
                n = int(self.headers.get("Content-Length") or 0)
                if n > MAX_UPLOAD:
                    return self.json(400, {"error": "Image larger than 8 MB"})
                raw = self.rfile.read(n)
                os.makedirs(UPLOADS, exist_ok=True)
                fn = time.strftime("%Y%m%d-%H%M%S-") + secrets.token_hex(3) + "." + ext
                with open(os.path.join(UPLOADS, fn), "wb") as f:
                    f.write(raw)
                return self.json(200, {"path": "images/uploads/" + fn})
            return self.json(404, {"error": "Not found"})
        except (ValueError, json.JSONDecodeError) as e:
            return self.json(400, {"error": str(e)})

    def do_GET(self):
        if urlparse(self.path).path == "/api/check":
            return self.json(200 if self.authed() else 401, {})
        return super().do_GET()


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--set-password"] and len(args) > 1:
        set_password(args[1]); print("Admin password updated."); sys.exit()
    port = int(args[args.index("--port") + 1]) if "--port" in args else 8765
    if not os.path.exists(SECRET):
        pw = secrets.token_urlsafe(9)
        set_password(pw)
        print(f"Created admin password: {pw}  (change with: python server.py --set-password NEW)")
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Site:  http://localhost:{port}/\nAdmin: http://localhost:{port}/admin")
    srv.serve_forever()
