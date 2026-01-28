import http.server
import socketserver
import os
import urllib.request
import json

PORT = 8002 # Moved to 8002 to avoid TIME_WAIT on 8001

# Robustly find the frontend path relative to this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIRECTORY = os.path.join(BASE_DIR, "../frontend/src")

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_POST(self):
        if self.path == '/api/proxy':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            try:
                data = json.loads(post_data)
                if "messages" in data:
                    target_url = "http://localhost:11434/api/chat"
                else:
                    target_url = "http://localhost:11434/api/generate"
            except:
                target_url = "http://localhost:11434/api/generate"

            print(f"[PROXY] Forwarding request to {target_url}...")

            try:
                req = urllib.request.Request(
                    target_url, 
                    data=post_data, 
                    method="POST"
                )
                req.add_header('Content-Type', 'application/json')
                
                with urllib.request.urlopen(req) as response:
                    self.send_response(response.status)
                    self.send_header('Content-Type', 'application/json')
                    self.end_headers()
                    
                    while True:
                        chunk = response.read(1024)
                        if not chunk:
                            break
                        self.wfile.write(chunk)
                        
            except urllib.error.HTTPError as e:
                print(f"[ERROR] Proxy HTTP Error: {e.code} - {e.reason}")
                self.send_response(e.code)
                self.end_headers()
                self.wfile.write(e.read())
                
            except Exception as e:
                print(f"[ERROR] Proxy Failed: {e}")
                self.send_response(500)
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e)}).encode())
        else:
            self.send_response(404)
            self.end_headers()

    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        http.server.SimpleHTTPRequestHandler.end_headers(self)

def run_server():
    if not os.path.exists(DIRECTORY):
        print(f"[ERROR] Directory not found: {DIRECTORY}")
        return
        
    print(f"[INFO] Protocol 2: API/Link Layer Active.")
    print(f"[INFO] Serving UI from: {DIRECTORY}")
    print(f"[INFO] Host: http://localhost:{PORT}")
    
    socketserver.TCPServer.allow_reuse_address = True
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n[INFO] Server Stopping...")
            httpd.server_close()

if __name__ == "__main__":
    run_server()
