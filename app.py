# app.py - Advanced Server

import http.server
import socketserver
import urllib.parse
import os
import json

PORT = 8000
PASSWORD = "1234"

os.system("python main.py")

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # لاگ زنده - وب هر 3 ثانیه این رو میخونه
        if self.path == "/api/logs":
            os.system("python main.py")
            # خواندن دوباره data.js و تبدیل به JSON ساده
            with open("data.js", encoding="utf-8") as f:
                content = f.read()
            # برگردوندن همون فایل به صورت JSON برای سادگی
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            # ما فقط میگیم وب دوباره data.js رو بخونه
            self.wfile.write(b'{"reload": true}')
            return

        if self.path.startswith("/block"):
            query = urllib.parse.urlparse(self.path).query
            ip = urllib.parse.parse_qs(query).get("ip", [""])[0]
            with open("blocked.txt", "a", encoding="utf-8") as f:
                f.write(ip + "\n")
            self.send_response(200)
            self.end_headers()
            self.wfile.write(f"Blocked {ip}".encode())
            return

        if self.path.startswith("/login"):
            query = urllib.parse.urlparse(self.path).query
            pw = urllib.parse.parse_qs(query).get("pw", [""])[0]
            ok = "true" if pw == PASSWORD else "false"
            self.send_response(200)
            self.end_headers()
            self.wfile.write(ok.encode())
            return

        if self.path == "/report.txt":
            return super().do_GET()

        return super().do_GET()

print("Open: http://localhost:8000/log.html")
print("Password: 1234")

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    httpd.serve_forever()