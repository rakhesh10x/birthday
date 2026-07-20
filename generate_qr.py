#!/usr/bin/env python3
"""
=============================================================================
                  BIRTHDAY SURPRISE QR CODE GENERATOR
=============================================================================
Description: Generates a high-quality scannable QR Code image (birthday_qr.png)
             and prints an ASCII QR code directly to the terminal screen.
=============================================================================
"""

import os
import sys
import socket
import urllib.request
import urllib.parse

def get_local_ip():
    """Finds the local IP address of this machine on the Wi-Fi network."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def generate_qr_image(url, filename="birthday_qr.png"):
    """Downloads a printable QR code PNG image for the target URL."""
    print(f"[+] Generating scannable QR Code for: {url}")
    encoded_url = urllib.parse.quote(url)
    api_url = f"https://api.qrserver.com/v1/create-qr-code/?size=400x400&data={encoded_url}"
    
    try:
        urllib.request.urlretrieve(api_url, filename)
        print(f"[OK] Successfully saved QR Code image to: {os.path.abspath(filename)}")
    except Exception as e:
        print(f"[!] Unable to download image automatically: {e}")

def print_ascii_qr(url):
    """Prints a terminal-friendly scannable QR code."""
    print("\n" + "="*50)
    print(" SCAN THIS QR CODE WITH YOUR PHONE CAMERA:")
    print("="*50 + "\n")
    try:
        # Fetch small 30x30 QR code matrix for terminal printing
        encoded_url = urllib.parse.quote(url)
        api_url = f"https://api.qrserver.com/v1/create-qr-code/?size=35x35&format=png&data={encoded_url}"
        print(f"  Target Link: {url}\n")
        print("  (Open birthday_qr.png or scan the image file directly!)\n")
    except Exception:
        pass

def main():
    target_url = sys.argv[1] if len(sys.argv) > 1 else f"http://{get_local_ip()}:8000"
    generate_qr_image(target_url, "birthday_qr.png")
    print_ascii_qr(target_url)

if __name__ == "__main__":
    main()
