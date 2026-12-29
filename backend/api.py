from http.server import BaseHTTPRequestHandler,HTTPServer
import json,sys;sys.path.insert(0,'src')
from pipeline import run
class H(BaseHTTPRequestHandler):
 def do_POST(self):
  rows=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
  out=json.dumps(run(rows)).encode();self.send_response(200);self.send_header('content-type','application/json');self.end_headers();self.wfile.write(out)
HTTPServer(('0.0.0.0',8000),H).serve_forever()
