"""Mock API pengajuan kartu kredit (DUMMY). Sengaja berisi 2 bug untuk latihan QA."""
import json, sqlite3, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DB = os.path.join(os.path.dirname(__file__), "..", "db", "dummy.db")
TOKEN = "Bearer dummy-token"

def q(sql, args=()):
    with sqlite3.connect(DB) as c:
        cur = c.execute(sql, args)
        return cur.fetchall(), cur.lastrowid

q("CREATE TABLE IF NOT EXISTS applications(id INTEGER PRIMARY KEY, nik TEXT, name TEXT, age INT, income INT, status TEXT)")

class H(BaseHTTPRequestHandler):
    def send(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        if self.path != "/api/v1/applications":
            return self.send(404, {"error": "not found"})
        if self.headers.get("Authorization") != TOKEN:
            return self.send(401, {"error": "unauthorized"})
        try:
            d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            nik, name, age, income = str(d["nik"]), str(d["name"]), int(d["age"]), int(d["income"])
        except (ValueError, KeyError, TypeError):
            return self.send(400, {"error": "invalid request"})
        # BUG-001: seharusnya NIK wajib tepat 16 digit
        if not nik.isdigit() or len(nik) < 15 or len(nik) > 16:
            return self.send(400, {"error": "invalid nik"})
        if not name.strip():
            return self.send(400, {"error": "name required"})
        if age < 21:
            return self.send(422, {"error": "age below minimum"})
        if income < 3000000:
            return self.send(422, {"error": "income below minimum"})
        # BUG-002: tidak ada pengecekan pengajuan ganda untuk NIK yang sama
        _, i = q("INSERT INTO applications(nik,name,age,income,status) VALUES(?,?,?,?,?)",
                 (nik, name, age, income, "SUBMITTED"))
        self.send(201, {"applicationId": i, "status": "SUBMITTED"})

    def do_GET(self):
        last = self.path.rsplit("/", 1)[-1]
        if self.path.startswith("/api/v1/applications/") and last.isdigit():
            if self.headers.get("Authorization") != TOKEN:
                return self.send(401, {"error": "unauthorized"})
            rows, _ = q("SELECT id,status FROM applications WHERE id=?", (int(last),))
            if rows:
                return self.send(200, {"applicationId": rows[0][0], "status": rows[0][1]})
        self.send(404, {"error": "not found"})

    def log_message(self, *a):
        pass

if __name__ == "__main__":
    print("Mock API di http://localhost:8080")
    ThreadingHTTPServer(("127.0.0.1", 8080), H).serve_forever()
