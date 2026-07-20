#!/usr/bin/env python3
"""
=============================================================================
             EASY QR CODE FIX & PUBLIC WEB HOSTING GUIDE
=============================================================================
"""

import os
import sys
import urllib.parse
import urllib.request
import subprocess

def create_qr(url, filename="birthday_qr.png"):
    encoded_url = urllib.parse.quote(url)
    api_url = f"https://api.qrserver.com/v1/create-qr-code/?size=500x500&data={encoded_url}"
    try:
        urllib.request.urlretrieve(api_url, filename)
        print(f"[OK] New QR Code generated for: {url}")
        print(f"[OK] Saved to: {os.path.abspath(filename)}")
        
        if sys.platform == "win32":
            os.system(f'start "" "{filename}"')
    except Exception as e:
        print(f"[!] Error creating QR Code: {e}")

def main():
    if len(sys.argv) > 1:
        target_url = sys.argv[1]
        create_qr(target_url)
    else:
        print("\n" + "="*65)
        print("          WHY THE LOCAL QR CODE DIDN'T OPEN & EASY FIX")
        print("="*65)
        print("""
1. WHY LOCAL SCANNING FAILED:
   When scanning a local IP (e.g. http://192.168.1.x:8000), Windows 
   Firewall blocks incoming network connections to Python by default.

2. THE 100% RELIABLE SOLUTION (Take 10 Seconds):
   Host your `index.html` on a free HTTPS website so ANY phone camera 
   can scan and open it from anywhere (even on mobile 4G/5G data)!

   EASY FREE HOSTING OPTIONS:
   -----------------------------------------------------------------
   Option A (Netlify Drop - No Coding Needed):
   1. Open: https://app.netlify.com/drop in your browser.
   2. Drag & Drop the file `index.html` from this folder onto the page.
   3. Copy your new site link (e.g., https://chandana-birthday.netlify.app).
   4. Run this command in terminal to update your QR Code:
      python generate_qr.py https://your-netlify-link.netlify.app

   Option B (GitHub Pages / Vercel):
   Upload `index.html` to GitHub / Vercel and generate the QR code!
   -----------------------------------------------------------------
""")

if __name__ == "__main__":
    main()
