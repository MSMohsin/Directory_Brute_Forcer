#!/usr/bin/env python3
"""
ITSOLERA Internship - Mini Security Tool POC
Basic Directory/File Brute Forcer
"""

import requests
import sys
from urllib.parse import urljoin

def brute_force_urls(base_url, wordlist_path):
    """
    Attempts to discover directories/files on a target web server.
    """
    try:
        with open(wordlist_path, 'r') as file:
            words = file.read().splitlines()
    except FileNotFoundError:
        print(f"[!] Error: Wordlist file '{wordlist_path}' not found.")
        return

    discovered_paths = []

    for word in words:
        # Construct the full URL
        full_url = urljoin(base_url, word)
        try:
            response = requests.get(full_url, timeout=5)
            if response.status_code == 200:
                print(f"[+] Discovered: {full_url} (Status: {response.status_code})")
                discovered_paths.append(full_url)
            # Often, 403 Forbidden is also interesting
            elif response.status_code == 403:
                print(f"[!] Forbidden (Interesting?): {full_url} (Status: {response.status_code})")
            # You can add more status codes to display, or leave it quiet for others
            # else:
            #    print(f"[-] Trying: {full_url} -> Status: {response.status_code}")

        except requests.exceptions.ConnectionError:
            print(f"[!] Connection error for {full_url}. Skipping.")
        except requests.exceptions.RequestException as e:
            print(f"[!] An error occurred with {full_url}: {e}")

    print("\n--- Scan Complete ---")
    if discovered_paths:
        print("Discovered paths:")
        for path in discovered_paths:
            print(path)
    else:
        print("No paths discovered with status 200.")

if __name__ == "__main__":
    # Simple argument handling
    if len(sys.argv) != 3:
        print("Usage: python3 dir_bruter.py <target_url> <path_to_wordlist>")
        print("Example: python3 dir_bruter.py http://example.com ./wordlist.txt")
        sys.exit(1)

    target_url = sys.argv[1]
    wordlist_path = sys.argv[2]

    # Ensure the target URL ends with a slash for urljoin to work correctly
    if not target_url.endswith('/'):
        target_url += '/'

    print(f"[*] Starting brute force attack against: {target_url}")
    print(f"[*] Using wordlist: {wordlist_path}\n")
    brute_force_urls(target_url, wordlist_path)