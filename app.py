from http.server import HTTPServer, BaseHTTPRequestHandler

class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        # --- START OF PACKET LOGGER ---
        # 1. Capture the data
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        client_ip = self.client_address[0]
        requested_path = self.path
        user_agent = self.headers.get('User-Agent')

        # 2. Format the log entry
        log_entry = f"[{timestamp}] IP: {client_ip} | Path: {requested_path} | Agent: {user_agent}\n"

        # 3. Write to a physical file (Data Persistence)
        with open("packet_logs.txt", "a") as log_file:
            log_file.write(log_entry)
        
        # 4. Print to console for real-time monitoring
        print(f"DEBUG: Incoming Packet from {client_ip} for {requested_path}")
        # --- END OF PACKET LOGGER ---

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        # This is what the user sees
        self.wfile.write(bytes("<html><head><title>Mini Server</title></head>", "utf-8"))
        self.wfile.write(bytes("<body style='background:#0d0221; color:#00f2ff; font-family:sans-serif;'>", "utf-8"))
        self.wfile.write(bytes("<h1>NEON MINI-SERVER: ONLINE</h1>", "utf-8"))
        self.wfile.write(bytes("<p>Status: Listening on Port 8080</p>", "utf-8"))
        self.wfile.write(bytes("</body></html>", "utf-8"))
        

# Define the Host and Port
# Use only ONE set of double quotes
hostName = "127.0.0.1" 
serverPort = 8080

webServer = HTTPServer((hostName, serverPort), MyServer)
print(f"Server started at http://{hostName}:{serverPort}")

try:
    webServer.serve_forever()
except KeyboardInterrupt:
    pass
