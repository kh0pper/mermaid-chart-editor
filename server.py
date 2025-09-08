#!/usr/bin/env python3
"""
Simple HTTP server for Mermaid Chart Editor
"""

import http.server
import socketserver
import os
import webbrowser
import socket
from threading import Timer

DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)
    
    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

def find_free_port(start_port=8080, max_attempts=10):
    """Find an available port starting from start_port"""
    for port in range(start_port, start_port + max_attempts):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(('', port))
                return port
            except OSError:
                continue
    raise OSError(f"Could not find a free port between {start_port} and {start_port + max_attempts}")

if __name__ == "__main__":
    # Find an available port
    PORT = find_free_port()
    
    def open_browser():
        webbrowser.open(f'http://localhost:{PORT}')
    
    # Allow port reuse
    socketserver.TCPServer.allow_reuse_address = True
    
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"🚀 Mermaid Chart Editor Server")
        print(f"📍 Serving at: http://localhost:{PORT}")
        print(f"📂 Directory: {DIRECTORY}")
        print(f"✨ Opening browser...")
        print(f"Press Ctrl+C to stop the server\n")
        
        # Open browser after 1 second
        Timer(1, open_browser).start()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n👋 Server stopped")