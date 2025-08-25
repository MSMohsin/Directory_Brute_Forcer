# Directory Brute Force Tool

A simple Python-based tool to discover directories and files on a web server by brute forcing common paths.

## Requirements
- Python 3.x
- `requests` library (install with `pip install requests`)

## Usage
Run the tool from the command line:
```bash
python3 dir_bruter.py <target_url> <path_to_wordlist>
example:
python3 dir_bruter.py http://testphp.vulnweb.com /usr/share/seclists/Discovery/Web-Content/common.txt