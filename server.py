#!/usr/bin/env python3
"""
=============================================================================
             BIRTHDAY SURPRISE LOCAL WI-FI SERVER & QR GENERATOR
=============================================================================
Description: Hosts the web surprise on your local network and creates a 
             scannable QR Code image (birthday_qr.png) for Chandana.
=============================================================================
"""

import os
import sys
import socket
import http.server
import socketserver
import urllib.request
import urllib.parse

PORT = 8000

def get_local_ip():
    """Returns the local IP address on Wi-Fi."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def create_qr_code(target_url, filename="birthday_qr.png"):
    """Downloads scannable PNG QR code."""
    encoded_url = urllib.parse.quote(target_url)
    api_url = f"https://api.qrserver.com/v1/create-qr-code/?size=400x400&data={encoded_url}"
    try:
        urllib.request.urlretrieve(api_url, filename)
        return True
    except Exception:
        return False

def main():
    local_ip = get_local_ip()
    target_url = f"http://{local_ip}:{PORT}"
    
    print("\n" + "═"*68)
    print("      🎂 BIRTHDAY SURPRISE LOCAL WI-FI HOST & QR SERVER 🎂")
    print("═"*68)
    
    saved = create_qr_code(target_url, "birthday_qr.png")
    
    print(f"\n  [OK] Web App Hosted At : \033[96m\033[1m{target_url}\033[0m")
    if saved:
        print(f"  [OK] QR Code Image Saved : \033[93m\033[1m{os.path.abspath('birthday_qr.png')}\033[0m")
    
    print("\n" + "─"*68)
    print("  HOW CHANDANA CAN SCAN IT:")
    print("  1. Connect Chandana's phone to the same Wi-Fi network.")
    print(f"  2. Open phone camera and scan 'birthday_qr.png' or open: {target_url}")
    print("  3. (Optional) You can also upload index.html to GitHub Pages, Vercel, or Netlify")
    print("     and generate a permanent QR code for any global link!")
    print("─"*68 + "\n")
    print(f"  Serving http://{local_ip}:{PORT} ... (Press Ctrl+C to stop server)\n")

    Handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n  [!] Server stopped.")

if __name__ == "__main__":
    main()
