import http.server, json, os, socket
from urllib.parse import urlparse, parse_qs
ESTADO={}
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        u=urlparse(self.path)
        if u.path=='/tecla':
            q=parse_qs(u.query); ESTADO[q.get('k',[''])[0]]=q.get('v',['0'])[0]
            self.send_response(200); self.end_headers(); self.wfile.write(b'ok'); return
        if u.path=='/estado':
            body=json.dumps(ESTADO).encode(); self.send_response(200)
            self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(body); return
        if self.path == '/roms.json':
            roms = sorted(f for f in os.listdir('roms') if f.lower().endswith(('.smc','.sfc','.zip')))
            body = json.dumps(roms).encode()
            self.send_response(200); self.send_header('Content-Type','application/json')
            self.send_header('Content-Length',str(len(body))); self.end_headers()
            self.wfile.write(body); return
        return super().do_GET()
ip = socket.gethostbyname(socket.gethostname())
print(f'\n  TV Jogos no ar! Na TV abra:  http://{ip}:8000\n')
http.server.HTTPServer(('0.0.0.0',8000), H).serve_forever()
