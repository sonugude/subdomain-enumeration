import requests
import threading

domain = 'google.com'

with open('subdomains.txt') as file:
    subdomains = file.read().splitlines()

discovered_subdomains = []
lock = threading.Lock()

def check_subdomain(subdomain):
    url = f'https://{subdomain}.{domain}'
    headers = {
        'User-Agent': 'Mozilla/5.0 (compatible; SubdomainScanner/1.0)'
    }
    try:
        response = requests.get(url, timeout=3, headers=headers)
        if response.status_code < 400:
            print("[+] Discovered subdomain:", url)
            with lock:
                discovered_subdomains.append(url)
    except requests.RequestException:
        pass

threads = []

for subdomain in subdomains:
    thread = threading.Thread(target=check_subdomain, args=(subdomain,))
    thread.start()
    threads.append(thread)

for thread in threads:
    thread.join()

with open("discovered_subdomains.txt", 'w') as f:
    for subdomain in discovered_subdomains:
        print(subdomain, file=f)
