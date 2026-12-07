from http.server import BaseHTTPRequestHandler, HTTPServer
import socket

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        
        container_id = socket.gethostname()
        message = f"Barev Arctic Fox! Patasxanum e container-y: {container_id}\n"
        self.wfile.write(message.encode("utf-8"))

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 5000), SimpleHandler)
    print("Server started on port 5000...")
    server.serve_forever()
