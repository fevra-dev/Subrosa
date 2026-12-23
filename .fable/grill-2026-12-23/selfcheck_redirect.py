# does the provider key follow a cross-origin redirect? local servers only
import sys, threading, http.server
from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"tools")); import selfcheck as s
got={}
class B(http.server.BaseHTTPRequestHandler):
    def do_GET(self): got.update(self.headers); self.send_response(200); self.end_headers(); self.wfile.write(b'{"choices":[{"message":{"content":"x"}}]}')
    def log_message(self,*a): pass
b=http.server.HTTPServer(("127.0.0.1",0),B)
class A(B):
    def do_POST(self): self.rfile.read(int(self.headers["content-length"])); self.send_response(302); self.send_header("location",f"http://localhost:{b.server_port}/"); self.end_headers()
a=http.server.HTTPServer(("127.0.0.1",0),A)
for x in (a,b): threading.Thread(target=x.serve_forever,daemon=True).start()
import os; os.environ["FAKEK"]="fake-key-123"
s.call_openai({"model":"m","base_url":f"http://127.0.0.1:{a.server_port}","key_env":"FAKEK"},"hi")
print("== K redirected to another host; key received there:", {k:v for k,v in got.items() if k.lower()=="authorization"})
