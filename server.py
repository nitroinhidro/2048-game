#!/usr/bin/env python3
import http.server
import socketserver
import os

os.chdir('/opt/data/public/2048')

PORT = 8080
Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving 2048 at http://0.0.0.0:{PORT}")
    httpd.serve_forever()
