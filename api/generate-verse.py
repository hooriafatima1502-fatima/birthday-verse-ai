import json
import os
from http.server import BaseHTTPRequestHandler
from google import genai


class handler(BaseHTTPRequestHandler):
    def _set_cors(self, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_OPTIONS(self):
        self._set_cors(204)

    def do_POST(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            self._set_cors(500)
            self.wfile.write(json.dumps({"detail": "GEMINI_API_KEY missing"}).encode())
            return

        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length) or b"{}")
        name = body.get("name", "Friend")
        relation = body.get("relation", "friend")
        tone = body.get("tone", "warm")

        try:
            client = genai.Client(api_key=api_key)
            prompt = (
                f"Write a short, heartfelt {tone} birthday verse for {name}, "
                f"who is my {relation}. Keep it 4 to 6 lines."
            )
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            self._set_cors(200)
            self.wfile.write(json.dumps({"verse": response.text}).encode())
        except Exception as e:
            self._set_cors(500)
            self.wfile.write(json.dumps({"detail": str(e)}).encode())
