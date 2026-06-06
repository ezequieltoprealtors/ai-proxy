import os, json
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.request

class Handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin','*')
        self.send_header('Access-Control-Allow-Methods','POST,OPTIONS')
        self.send_header('Access-Control-Allow-Headers','Content-Type')
        self.end_headers()
    def do_POST(self):
        length = int(self.headers['Content-Length'])
        body = self.rfile.read(length)
        req = urllib.request.Request(
            'https://api.anthropic.com/v1/messages',
            data=body,
            headers={'Content-Type':'application/json','x-api-key':os.environ['ANTHROPIC_API_KEY'],'anthropic-version':'2023-06-01'}
        )
        try:
            with urllib.request.urlopen(req) as r:
                resp = r.read()
            self.send_response(200)
            self.send_header('Content-Type','application/json')
            self.send_header('Access-Control-Allow-Origin','*')
            self.end_headers()
            self.wfile.write(resp)
        except Exception as e:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(str(e).encode())

port = int(os.environ.get('PORT', 8080))
HTTPServer(('0.0.0.0', port), Handler).serve_forever()
