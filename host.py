import http.server
import socketserver
import os
import webbrowser

PORT = 8000

# Your project folder path 
PROJECT_DIR = r"C:\Users\aksha\OneDrive\Desktop\project1-main-20251116T165109Z-1-001\project1-main"

os.chdir(PROJECT_DIR)

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    url = f"http://localhost:{PORT}"
    print(f"Server running at: {url}")
    webbrowser.open(url)
    httpd.serve_forever()
