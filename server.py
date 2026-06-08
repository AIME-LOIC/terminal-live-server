import http.server
import socketserver
import os
import webbrowser

html_file = input("HTML file path: ").strip()
port = int(input("Port: "))

if not os.path.exists(html_file):
    print("File not found!")
    exit()

folder = os.path.dirname(os.path.abspath(html_file))
filename = os.path.basename(html_file)

os.chdir(folder)

webbrowser.open(f"http://localhost:{port}/{filename}")

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", port), Handler) as httpd:
    print(f"Serving: {html_file}")
    print(f"URL: http://localhost:{port}/{filename}")
    httpd.serve_forever()
