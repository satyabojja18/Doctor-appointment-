from http.server import BaseHTTPRequestHandler, HTTPServer
import sqlite3
import urllib.parse
import os

PORT = 5000

# Create database
def init_db():
    conn = sqlite3.connect("appointments.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

init_db()

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/" or self.path == "/Doctor.html":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            with open("Doctor.html", "rb") as file:
                self.wfile.write(file.read())

        elif self.path == "/Doctor.css":
            self.send_response(200)
            self.send_header("Content-type", "text/css")
            self.end_headers()
            with open("Doctor.css", "rb") as file:
                self.wfile.write(file.read())

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = urllib.parse.parse_qs(post_data.decode())

        name = data.get("name", [""])[0]
        email = data.get("email", [""])[0]
        message = data.get("message", [""])[0]

        conn = sqlite3.connect("appointments.db")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO appointments (name, email, message) VALUES (?, ?, ?)",
            (name, email, message)
        )
        conn.commit()
        conn.close()

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"<h2>Appointment Submitted Successfully!</h2>")
        self.wfile.write(b"<br><a href='/'>Go Back</a>")

server = HTTPServer(("localhost", PORT), MyHandler)
print(f"Server running at http://localhost:{PORT}")
server.serve_forever()