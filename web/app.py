"""FILE: web/app.py - SERVER WEB KECIL (http.server bawaan Python).
Endpoint: GET / (halaman), POST /api/ask, POST /api/ingest, GET /api/proposals, POST /api/proposals/<id>/approve|reject.
Tampilan ada di web/index.html. Jalankan: python main.py serve.
"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from brain import ask as askmod, llm, update

PAGE = open(__file__.replace("app.py", "index.html"), encoding="utf-8").read()


class H(BaseHTTPRequestHandler):
    # Kirim balasan HTTP (JSON atau HTML).
    def _send(self, obj, code=200, ctype="application/json"):
        body = obj.encode() if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code); self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

    # Tangani GET: halaman, daftar usulan, daftar model.
    def do_GET(self):
        if self.path == "/":
            self._send(PAGE, ctype="text/html")
        elif self.path == "/api/proposals":
            self._send(update.load_proposals())
        elif self.path == "/api/models":
            self._send([m["name"] for m in llm.load_config()["models"]])
        else:
            self._send({"error": "not found"}, 404)

    # Tangani POST: tanya, proses chat, approve/reject.
    def do_POST(self):
        b = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or "{}")
        cfg = llm.load_config()
        try:
            if self.path == "/api/ask":
                self._send(askmod.ask(b["question"], llm.get_model(cfg, b.get("model", "murah")), cfg, b.get("as_of") or None))
            elif self.path == "/api/ingest":
                self._send(update.ingest("data/chat_2026-12-12.txt", llm.get_model(cfg, b.get("model", "kuat")), cfg))
            elif self.path == "/api/reset":
                update.reset()
                self._send({"ok": True})
            elif self.path.startswith("/api/proposals/"):
                _, _, _, pid, act = self.path.split("/")
                if act not in ("approve", "reject"):
                    return self._send({"error": "aksi tidak dikenal"}, 400)
                self._send(getattr(update, act)(pid, b.get("by", "web")))
            else:
                self._send({"error": "not found"}, 404)
        except SystemExit as e:  # error terukur dari brain/* (key kosong, usulan sudah diproses, dst.)
            self._send({"error": str(e)}, 400)


# Nyalakan server web di localhost.
def serve(port=8000):
    print(f"http://localhost:{port}")
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
