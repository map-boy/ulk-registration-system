#!/usr/bin/env python3
"""
ULK Registration Web Server
Serves the HTML form and saves student submissions to CSV.
Run this from the web/ folder:
    python server.py
"""
import http.server
import os
import csv
import socket
from datetime import datetime
from urllib.parse import parse_qs, unquote_plus

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'web_submissions.csv')
WEB_DIR   = os.path.dirname(os.path.abspath(__file__))
PORT      = 8080

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split('?')[0]
        if path in ('/', '/register.html'):
            self.serve(os.path.join(WEB_DIR, 'register.html'), 'text/html')
        elif path == '/success.html':
            self.serve(os.path.join(WEB_DIR, 'success.html'), 'text/html')
        else:
            self.send_error(404)

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body   = self.rfile.read(length).decode('utf-8')
        data   = parse_qs(body)
        self.save(data)
        self.send_response(303)
        self.send_header('Location', '/success.html')
        self.end_headers()

    def save(self, data):
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        exists = os.path.isfile(DATA_FILE) and os.path.getsize(DATA_FILE) > 0
        with open(DATA_FILE, 'a', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            if not exists:
                w.writerow(['FirstName','LastName','Email','Phone','Program','Year','Courses','SubmissionDate'])
            def g(k): return unquote_plus(data.get(k,[''])[0])
            courses = '|'.join([unquote_plus(c) for c in data.get('courses',[])])
            w.writerow([g('firstName'), g('lastName'), g('email'), g('phone'),
                        g('program'), g('year'), courses,
                        datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
        print(f"  [+] Saved: {g('firstName')} {g('lastName')}")

    def serve(self, path, ctype):
        try:
            with open(path, 'rb') as f: content = f.read()
            self.send_response(200)
            self.send_header('Content-Type', f'{ctype}; charset=utf-8')
            self.end_headers()
            self.wfile.write(content)
        except FileNotFoundError:
            self.send_error(404)

    def log_message(self, fmt, *args):
        print(f"  [{datetime.now().strftime('%H:%M:%S')}] {fmt % args}")

if __name__ == '__main__':
    try:
        ip = socket.gethostbyname(socket.gethostname())
    except Exception:
        ip = '127.0.0.1'

    server = http.server.HTTPServer(('0.0.0.0', PORT), Handler)
    print(f"\n  {'='*48}")
    print(f"  ULK Registration Server Running!")
    print(f"  Local:   http://localhost:{PORT}")
    print(f"  Network: http://{ip}:{PORT}  <-- use this for QR")
    print(f"  {'='*48}")
    print(f"  Submissions saved to: data/web_submissions.csv")
    print(f"  Press Ctrl+C to stop.\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server stopped.")
