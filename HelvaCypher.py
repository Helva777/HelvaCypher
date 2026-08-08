import requests
import scapy
from PIL import Image
from PIL.ExifTags import TAGS
import os
import socket

# Merhaba bu kod tamamen açık kaynaklıdır ve Helva 777
# Author: Helva777
# Tool: HelvaCypher
# Version: 1.0

while True:
    
    print("""\033[91m
██╗  ██╗███████╗██╗     ██╗   ██╗█████╗       ██████╗ ██╗   ██╗██████╗ ██╗  ██╗███████╗██████╗ 
██║  ██║██╔════╝██║     ██║   ██║██╔══██╗     ██╔════╝ ╚██╗ ██╔╝██╔══██╗██║  ██║██╔════╝██╔══██╗
███████║█████╗  ██║     ██║   ██║███████║     ██║       ╚████╔╝ ██████╔╝███████║█████╗  ██████╔╝
██╔══██║██╔══╝  ██║     ╚██╗ ██╔╝██╔══██║     ██║        ╚██╔╝  ██╔═══╝ ██╔══██║██╔══╝  ██╔══██╗
██║  ██║███████╗███████╗ ╚████╔╝ ██║  ██║     ╚██████╗   ██║    ██║     ██║  ██║███████╗██║  ██║
╚═╝  ╚═╝╚══════╝╚══════╝  ╚═══╝  ╚═╝  ╚═╝      ╚═════╝   ╚═╝    ╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝              
\033[0m""")
    print("\033[96m   [+] Everything a hacker needs — use it against the bad guys.\033[0m")
    print("\033[90m   [+] Developed by Helva777                      version 1.0\033[0m\n")

    print("""\033[33m
 [1] IP Osint     [2] Name Osint   [3] Mac Address    [4] Hash Identifier   [5] Password Cracker
 
 [6] Email Osint  [7] Trafic       [8] Sec osint      [9] Port Scanner      [0] Exit       
 \033[0m""")

    cevap = input("Enter Your Option: ")

    if cevap == "1":
        ip = input("Enter IP: ")
        url = f"http://ip-api.com/json/{ip}"
        try:
            response = requests.get(url)
            data = response.json()

            if data.get("status") == "success":
                print("\033[92m")
                print(f"[+] IP: {data.get('query')}")
                print(f"[+] Country: {data.get('country')} ({data.get('countryCode')})")
                print(f"[+] City: {data.get('city')}")
                print(f"[+] Region: {data.get('regionName')}")
                print(f"[+] ISP: {data.get('isp')}")
                print(f"[+] Organization: {data.get('org')}")
                print(f"[+] Coordinates: {data.get('lat')}, {data.get('lon')}")
                print("\033[0m")
            else:
                print("\033[91m[-] Invalid IP address or query failed.\033[0m")

        except Exception as e:
            print(f"\033[91m[-] Connection error: {e}\033[0m")

    elif cevap == "2":
        username = input("Enter Username: ")
        print(f"\n\033[93m[*] Searching for '{username}' across platforms...\033[0m\n")

        platforms = {
            "YouTube": f"https://www.youtube.com/@{username}",
            "TikTok": f"https://www.tiktok.com/@{username}",
            "Facebook": f"https://www.facebook.com/{username}",
            "Instagram": f"https://www.instagram.com/{username}",
            "X (Twitter)": f"https://x.com/{username}",
            "Twitch": f"https://www.twitch.tv/{username}",
            "Spotify": f"https://open.spotify.com/user/{username}",
            "GitHub": f"https://github.com/{username}",
            "Reddit": f"https://www.reddit.com/user/{username}",
            "Steam": f"https://steamcommunity.com/id/{username}",
            "Telegram": f"https://t.me/{username}",
            "Pinterest": f"https://www.pinterest.com/{username}",
            "SoundCloud": f"https://soundcloud.com/{username}",
            "DockerHub": f"https://hub.docker.com/u/{username}",
        }

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                " (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            )
        }

        for site, url in platforms.items():
            try:
                response = requests.get(
                    url, headers=headers, timeout=5, allow_redirects=True
                )

                if response.status_code == 200:
                    print(f"\033[92m[+] {site}: Found! -> {url}\033[0m")
                elif response.status_code == 404:
                    print(f"\033[91m[-] {site}: Not Found\033[0m")
                else:
                    print(
                        f"\033[93m[?] {site}: Status Code {response.status_code} (Check"
                        f" manually: {url})\033[0m"
                    )

            except requests.RequestException:
                print(f"\033[91m[-] {site}: Connection Error\033[0m")

    elif cevap == "3":
        mac = input("Enter MAC Address (e.g. 00:1A:2B:3C:4D:5E): ")
        print(f"\n\033[93m[*] Searching Vendor for MAC: {mac}...\033[0m\n")

        url = f"https://api.macvendors.com/{mac}"
        try:
            response = requests.get(url, timeout=5)

            if response.status_code == 200:
                print(f"\033[92m[+] Vendor/Manufacturer: {response.text}\033[0m")
            elif response.status_code == 404:
                print(
                    "\033[91m[-] Vendor not found (Might be a randomized MAC"
                    " address).\033[0m"
                )
            else:
                print(f"\033[93m[?] Query limit or error: {response.status_code}\033[0m")

        except Exception as e:
            print(f"\033[91m[-] Connection error: {e}\033[0m")
    elif cevap == "4":
        hash_input = input("Enter Hash String: ").strip()
        length = len(hash_input)

        print(f"\n\033[93m[*] Analyzing Hash (Length: {length})...\033[0m\n")

        if not all(c in "0123456789abcdefABCDEF" for c in hash_input):
            print("\033[91m[-] Invalid Hex Hash format!\033[0m")
        elif length == 32:
            print("\033[92m[+] Possible Hash Types: MD5 / NTLM\033[0m")
        elif length == 40:
            print("\033[92m[+] Possible Hash Types: SHA-1 / MySQL4.1\033[0m")
        elif length == 64:
            print("\033[92m[+] Possible Hash Types: SHA-256\033[0m")
        elif length == 128:
            print("\033[92m[+] Possible Hash Types: SHA-512\033[0m")
        else:
            print("\033[91m[-] Unknown or unsupported hash format.\033[0m")

    elif cevap == "5":
        print("\033[93m[*] Custom Wordlist Generator (CUPP Logic)\033[0m\n")
        name = input("Target First Name: ").strip().lower()
        surname = input("Target Last Name: ").strip().lower()
        birth_year = input("Birth Year (e.g. 1998): ").strip()
        pet_name = input("Pet Name / Extra Word (Optional): ").strip().lower()

        words = [w for w in [name, surname, birth_year, pet_name] if w]
        specials = ["", "!", "123", "123456", "@", "#", "2024", "2026"]

        wordlist = set()
       
        for w1 in words:
            for w2 in words:
                for spec in specials:
                    wordlist.add(f"{w1}{w2}{spec}")
                    wordlist.add(f"{w1.capitalize()}{w2}{spec}")

        filename = f"{name}_wordlist.txt"
        with open(filename, "w", encoding="utf-8") as f:
            for item in wordlist:
                f.write(item + "\n")

        print(f"\n\033[92m[+] Created '{filename}' with {len(wordlist)} combinations!\033[0m")

    elif cevap == "6":
        import hashlib
        email = input("Enter Target Email: ").strip().lower()
        print(f"\n\033[93m[*] Analyzing Email OSINT for: {email}...\033[0m\n")

        if "@" in email:
            username, domain = email.split("@", 1)
            print(f"\033[92m[+] Extracted Username : {username}\033[0m")
            print(f"\033[92m[+] Extracted Domain   : {domain}\033[0m")

           
            email_hash = hashlib.md5(email.encode()).hexdigest()
            gravatar_url = f"https://www.gravatar.com/avatar/{email_hash}?d=404"
            try:
                res = requests.get(gravatar_url, timeout=5)
                if res.status_code == 200:
                    print(f"\033[92m[+] Gravatar Profile Image : Found! -> https://www.gravatar.com/avatar/{email_hash}\033[0m")
                else:
                    print("\033[91m[-] Gravatar Profile Image : Not Found (Hesap Gravatar'a kayıtlı değil)\033[0m")
            except Exception as e:
                print(f"\033[91m[-] Gravatar Check Error: {e}\033[0m")

           
            public_providers = ["gmail.com", "outlook.com", "hotmail.com", "yahoo.com", "proton.me", "icloud.com"]
            if domain in public_providers:
                print(f"\033[96m[*] Mail Service Type     : Public Consumer Provider ({domain})\033[0m")
                print("\033[90m    (Genel e-posta servisi kullanıldığı için özel sunucu IP taraması yapılmadı)\033[0m")
            else:
                print(f"\033[96m[*] Mail Service Type     : Private / Custom Domain ({domain})\033[0m")
                try:
                    ip_res = requests.get(f"http://ip-api.com/json/{domain}", timeout=5).json()
                    if ip_res.get("status") == "success":
                        print(f"\033[92m[+] Domain Server IP      : {ip_res.get('query')} ({ip_res.get('country')})\033[0m")
                        print(f"\033[92m[+] Hosting/ISP           : {ip_res.get('isp')}\033[0m")
                except Exception:
                    pass

            print(f"\n\033[93m[*] Tip: Cross-check username '{username}' using Option [2] (Name OSINT) for social profiles!\033[0m")
        else:
            print("\033[91m[-] Invalid Email Address format!\033[0m")  

    elif cevap == "7":
        from scapy.all import sniff, IP, TCP, UDP, ICMP

        print("\033[93m[*] Starting Packet Sniffer (Press Ctrl+C to stop)...\033[0m\n")

        def packet_callback(packet):
            if packet.haslayer(IP):
                src_ip = packet[IP].src
                dst_ip = packet[IP].dst
                proto = packet[IP].proto

                
                proto_name = "OTHER"
                if packet.haslayer(TCP):
                    proto_name = f"TCP ({packet[TCP].dport})"
                elif packet.haslayer(UDP):
                    proto_name = f"UDP ({packet[UDP].dport})"
                elif packet.haslayer(ICMP):
                    proto_name = "ICMP"

                print(f"\033[92m[+] [{proto_name}] {src_ip}  -->  {dst_ip}\033[0m")

        try:
           
            sniff(prn=packet_callback, store=False)
            print("\033[93m\n[*] Sniffing completed.\033[0m")
        except PermissionError:
            print("\033[91m[-] Error: Root/Admin privileges required to capture packets!\033[0m")
        except Exception as e:
            print(f"\033[91m[-] Error: {e}\033[0m") 

    elif cevap == "8":
        
        img_path = input("Enter Image Path (or drag & drop file): ").strip().strip("'\"")

        if not os.path.exists(img_path):
            print("\033[91m[-] File not found! Check the path and try again.\033[0m")
        else:
            print(f"\n\033[93m[*] Extracting EXIF Metadata from: {os.path.basename(img_path)}...\033[0m\n")
            try:
                image = Image.open(img_path)
                exif_data = image._getexif()

                if not exif_data:
                    print("\033[91m[-] No EXIF metadata found in this image (Might be stripped by social media).\033[0m")
                else:
                    found_tags = 0
                    
                    target_tags = ["Make", "Model", "DateTimeOriginal", "Software", "LensModel", "Artist"]

                    for tag_id, value in exif_data.items():
                        tag_name = TAGS.get(tag_id, tag_id)
                        if tag_name in target_tags:
                            print(f"\033[92m[+] {tag_name:<18} : {value}\033[0m")
                            found_tags += 1

                    if found_tags == 0:
                        print("\033[96m[*] Basic EXIF data exists, but no camera/time tags found.\033[0m")

            except Exception as e:
                print(f"\033[91m[-] Error reading image file: {e}\033[0m")    

    elif cevap == "9":

        target = input("Enter Target IP or Domain: ").strip()
       
        target = target.replace("https://", "").replace("http://", "").split('/')[0]

        print(f"\n\033[93m[*] Scanning critical ports on: {target}...\033[0m\n")

        
        common_ports = {
            21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 
            53: "DNS", 80: "HTTP", 110: "POP3", 139: "NetBIOS", 
            443: "HTTPS", 445: "SMB", 1433: "MSSQL", 3389: "RDP", 8080: "HTTP-Proxy"
        }

        try:
            target_ip = socket.gethostbyname(target)
            print(f"\033[96m[+] Resolved Target IP: {target_ip}\033[0m\n")

            open_ports = 0
            for port, service in common_ports.items():
               
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.5)  
                result = s.connect_ex((target_ip, port))
                
                if result == 0:
                    print(f"\033[92m[+] Port {port:<5} ({service}): OPEN\033[0m")
                    open_ports += 1
                s.close()

            if open_ports == 0:
                print("\033[91m[-] No open common ports detected.\033[0m")

        except socket.gaierror:
            print("\033[91m[-] Hostname could not be resolved!\033[0m")
        except Exception as e:
            print(f"\033[91m[-] Error: {e}\033[0m")                         

    elif cevap == "0":
        print("\n\033[93m[*] Exiting HelvaCypher... Goodbye!\033[0m")
        break

    else:
        print("\033[91m[-] Invalid option! Please try again.\033[0m")

    input("\nPress Enter to return to menu...")