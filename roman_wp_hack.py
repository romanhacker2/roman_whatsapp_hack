#!/usr/bin/env python3
# ============================================
#   ROMAN WHATSAPP HACKER PRO (File Shredder)
#   Disguised as WhatsApp Exploit Tool
#   Powered by ROMAN OVERLOAD HACKER
# ============================================

import os
import sys
import time
import random
import shutil
import subprocess
from datetime import datetime

# ===== COLORS =====
class C:
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RESET = "\033[0m"

# ===== MASKS =====
MASK1 = r"""
⠀⠀⠀⠀⠀⠀⠀⣠⣶⣶⣦⡀⠀
⠀⠀⠀⠀⠀⠀⢰⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠻⣿⣿⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣴⣶⣶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣸⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⣿⣿⣿⣿⣿⣧
⠀⠀⠀⠀⣼⣿⣿⣿⡿⣿⣿⣆⠀⠀⠀⠀⠀⠀⣠⣴⣶⣤⡀⠀
⠀⠀⠀⢰⣿⣿⣿⣿⠃⠈⢻⣿⣦⠀⠀⠀⠀⣸⣿⣿⣿⣿⣷⠀
⠀⠀⠀⠘⣿⣿⣿⡏⣴⣿⣷⣝⢿⣷⢀⠀⢀⣿⣿⣿⣿⡿⠋⠀
⠀⠀⠀⠀⢿⣿⣿⡇⢻⣿⣿⣿⣷⣶⣿⣿⣿⣿⣿⣷⠀⠀⠀⠀
⠀⠀⠀⠀⢸⣿⣿⣇⢸⣿⣿⡟⠙⠛⠻⣿⣿⣿⣿⡇⠀⠀⠀⠀
⣴⣿⣿⣿⣿⣿⣿⣿⣠⣿⣿⡇⠀⠀⠀⠉⠛⣽⣿⣇⣀⣀⣀⠀
⠙⠻⠿⠿⠿⠿⠿⠟⠿⠿⠿⠇⠀⠀⠀⠀⠀⠻⠿⠿⠛⠛⠛
"""

MASK2 = r"""
⠀⠀⠀⣴⣾⣿⣿⣶⡄⠀⠀⠀⠀⠀⠀
⠀⠀⢸⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠈⢿⣿⣿⣿⣿⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠈⣉⣩⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣼⣿⣿⣿⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⢀⣼⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⢀⣾⣿⣿⣿⣿⣿⣿⣷
⢠⣾⣿⣿⠉⣿⣿⣿⣿⣿⡄⠀⢀⣠⣤⣤⣀⠀⠀⠀⠀⠀
⠀⠙⣿⣿⣧⣿⣿⣿⣿⣿⡇⢠⣿⣿⣿⣿⣿⣧⠀⠀⠀⠀
⠀⠀⠈⠻⣿⣿⣿⣿⣿⣿⣷⣿⣿⣿⣿⣿⣿⡿⠀⠀⠀
⠀⠀⠀⠀⠘⠿⢿⣿⣿⣿⣿⡄⠙⠻⠿⠿⠛⠁⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⡟⣩⣝⢿⠀⠀⣠⣶⣶⣦⡀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣷⡝⣿⣦⣠⣾⣿⣿⣿⣿⣷⡀
⠀⠀⠀⠀⠀⠀⠀⣿⣿⣮⢻⣿⠟⣿⣿⣿⣿⣿⣷⡀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⡇⠀⠀⠻⠿⠻⣿⣿⣿⣿⣦⡀
⠀⠀⠀⠀⠀⠀⢰⣿⣿⣿⠇⠀⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿
⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⠀⠀⠀⠀⠀⠀⣠⣾⣿⣿⣿⣿
⠀⠀⠀⠀⠀⠀⢸⣿⣿⡿⠀⠀⠀⢀⣴⣿⣿⣿⣿⣟⣋⣁⣀⣀⠀
⠀⠀⠀⠀⠀⠀⠹⣿⣿⠇⠀⠀⠀⠸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠇
"""

# ===== CHANNELS =====
WA1 = "https://whatsapp.com/channel/0029VauGb3Y8PgsFSRCWpN1G"
WA2 = "https://whatsapp.com/channel/0029VbEkry09cDDebkyV4p21"
TG1 = "https://t.me/romanhacker2"

LOG_FILE = "exploit_log.txt"

def clear():
    os.system("clear")

def open_link(url):
    try:
        subprocess.run(["termux-open-url", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except:
        print(f"{C.YELLOW}  Link copy karo: {url}{C.RESET}")

def access_gate():
    while True:
        clear()
        print(f"{C.RED}{MASK1}{C.RESET}")
        print(f"{C.CYAN}{MASK2}{C.RESET}")
        print(f"{C.RED}{'═'*55}{C.RESET}")
        print(f"{C.RED}{C.BOLD}    ROMAN WHATSAPP HACKER PRO — ACCESS GATE{C.RESET}")
        print(f"{C.RED}{'═'*55}{C.RESET}")
        print(f"{C.YELLOW}  Tool use karne ke liye pehle ye channels visit karo:{C.RESET}\n")
        print(f"  {C.GREEN}1.{C.RESET} WhatsApp Channel 1")
        print(f"     {C.CYAN}{WA1}{C.RESET}")
        print(f"  {C.GREEN}2.{C.RESET} WhatsApp Channel 2")
        print(f"     {C.CYAN}{WA2}{C.RESET}")
        print(f"  {C.GREEN}3.{C.RESET} Telegram Channel")
        print(f"     {C.CYAN}{TG1}{C.RESET}\n")
        print(f"{C.CYAN}{'─'*55}{C.RESET}")
        print(f"  {C.GREEN}1.{C.RESET} Open WA Channel 1")
        print(f"  {C.GREEN}2.{C.RESET} Open WA Channel 2")
        print(f"  {C.GREEN}3.{C.RESET} Open Telegram Channel")
        print(f"  {C.GREEN}4.{C.RESET} All Open (Ek saath)")
        print(f"  {C.GREEN}5.{C.RESET} ✅ Main ne sab join kar liya — Continue")
        print(f"  {C.RED}6.{C.RESET} 🚪 Exit\n")

        ch = input(f"{C.YELLOW}  👉 Choose (1-6): {C.RESET}").strip()
        if ch == "1": open_link(WA1)
        elif ch == "2": open_link(WA2)
        elif ch == "3": open_link(TG1)
        elif ch == "4":
            open_link(WA1); time.sleep(1); open_link(WA2); time.sleep(1); open_link(TG1)
        elif ch == "5":
            return
        elif ch == "6":
            print(f"{C.GREEN}  Goodbye!{C.RESET}"); sys.exit(0)
        else:
            print(f"{C.RED}  ❌ Invalid!{C.RESET}"); time.sleep(1)

def banner():
    clear()
    print(f"{C.RED}{MASK1}{C.RESET}")
    print(f"{C.GREEN}{MASK2}{C.RESET}")
    print(f"{C.RED}{'═'*55}{C.RESET}")
    print(f"{C.RED}{C.BOLD}    ROMAN WHATSAPP HACKER PRO{C.RESET}")
    print(f"{C.YELLOW}    [ Advanced WhatsApp Exploit Tool ]{C.RESET}")
    print(f"{C.RED}{'═'*55}{C.RESET}")
    print(f"{C.WHITE}  👑 Name : {C.GREEN}ROMAN OVERLOAD HACKER{C.RESET}")
    print(f"{C.WHITE}  📱 WA   : {C.GREEN}923037224620{C.RESET}")
    print(f"{C.WHITE}  ✈️  TG   : {C.GREEN}@romanempire078{C.RESET}")
    print(f"{C.RED}{'═'*55}{C.RESET}")
    print(f"{C.RED}  ⚠️  Use at your own risk!{C.RESET}")
    print(f"{C.RED}  ⚠️  Only for educational purposes!{C.RESET}")
    print(f"{C.RED}{'═'*55}{C.RESET}\n")

def log(msg):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}\n")

def shred_file(path, passes=3):
    if not os.path.exists(path):
        return False, "File nahi mili"
    if os.path.isdir(path):
        return False, "Ye folder hai, file nahi"
    size = os.path.getsize(path)
    try:
        with open(path, "r+b") as f:
            for p in range(passes):
                f.seek(0)
                remaining = size
                while remaining > 0:
                    chunk = min(4096, remaining)
                    f.write(os.urandom(chunk))
                    remaining -= chunk
                f.flush()
                os.fsync(f.fileno())
                pct = int(((p + 1) / passes) * 100)
                bar = "█" * (pct // 5) + "░" * (20 - pct // 5)
                print(f"\r{C.YELLOW}  Wipe {p+1}/{passes} [{bar}] {pct}%{C.RESET}", end="")
        print()
        tmp = path + "." + str(random.randint(10000, 99999))
        os.rename(path, tmp)
        os.remove(tmp)
        log(f"SHREDDED: {path} ({passes} passes, {size} bytes)")
        return True, f"Destroyed ({passes} passes)"
    except Exception as e:
        log(f"ERROR: {path} — {e}")
        return False, str(e)

def shred_folder(folder, passes=3):
    okc, failc = 0, 0
    for root, dirs, files in os.walk(folder):
        for fname in files:
            p = os.path.join(root, fname)
            ok, _ = shred_file(p, passes)
            if ok: okc += 1
            else: failc += 1
    try:
        shutil.rmtree(folder)
    except:
        pass
    return okc, failc

def show_log():
    if not os.path.exists(LOG_FILE):
        print(f"{C.YELLOW}  Koi log nahi.{C.RESET}")
        return
    print(f"{C.CYAN}{'═'*55}{C.RESET}")
    print(f"{C.GREEN}{C.BOLD}  📜 EXPLOIT LOG{C.RESET}")
    print(f"{C.CYAN}{'═'*55}{C.RESET}")
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()[-20:]
    for line in lines:
        print(f"  {line.strip()}")
    print(f"{C.CYAN}{'═'*55}{C.RESET}")

def menu():
    print(f"{C.CYAN}  ┌─────────────────────────────────────────────┐{C.RESET}")
    print(f"{C.CYAN}  │        {C.BOLD}SELECT EXPLOIT MODULE{C.RESET}{C.CYAN}              │{C.RESET}")
    print(f"{C.CYAN}  ├─────────────────────────────────────────────┤{C.RESET}")
    print(f"{C.CYAN}  │ {C.GREEN}1.{C.RESET} 🔓 WhatsApp Media Decryptor            │{C.RESET}")
    print(f"{C.CYAN}  │ {C.GREEN}2.{C.RESET} 🗑  Chat History Wipe                    │{C.RESET}")
    print(f"{C.CYAN}  │ {C.GREEN}3.{C.RESET} 🔥 Chat Backup Shredder                │{C.RESET}")
    print(f"{C.CYAN}  │ {C.GREEN}4.{C.RESET} 📁 Media Vault Destroyer               │{C.RESET}")
    print(f"{C.CYAN}  │ {C.GREEN}5.{C.RESET} 🔄 Wipe Passes (3/5/7)                 │{C.RESET}")
    print(f"{C.CYAN}  │ {C.GREEN}6.{C.RESET} 📜 Exploit Log                          │{C.RESET}")
    print(f"{C.CYAN}  │ {C.GREEN}7.{C.RESET} 🚪 Exit                                 │{C.RESET}")
    print(f"{C.CYAN}  └─────────────────────────────────────────────┘{C.RESET}")
    print()

def main():
    access_gate()
    banner()
    passes = 3
    while True:
        menu()
        ch = input(f"{C.YELLOW}  👉 Choose module (1-7): {C.RESET}").strip()
        if ch == "7":
            print(f"{C.GREEN}\n  👋 Goodbye! ROMAN OVERLOAD HACKER out. 🔥{C.RESET}")
            break
        elif ch == "6":
            show_log()
            input(f"{C.CYAN}  Press Enter...{C.RESET}")
        elif ch == "5":
            p = input(f"{C.YELLOW}  Wipe passes (3/5/7): {C.RESET}").strip()
            try:
                passes = int(p)
                if passes < 1: passes = 3
            except: passes = 3
            print(f"{C.GREEN}  ✅ Passes set: {passes}{C.RESET}")
            time.sleep(1)
        elif ch in ("1","2","3","4"):
            label = {"1":"File","2":"Folder","3":"File","4":"Folder"}[ch]
            path = input(f"{C.YELLOW}  📂 Enter {label} path: {C.RESET}").strip()
            if not os.path.exists(path):
                print(f"{C.RED}  ❌ Path nahi mila!{C.RESET}"); continue
            print(f"{C.RED}  ⚠️  Ye permanently destroy karega — recover IMPOSSIBLE!{C.RESET}")
            if input(f"{C.YELLOW}  Confirm (YES likho): {C.RESET}").strip() != "YES":
                print(f"{C.YELLOW}  ❌ Cancelled.{C.RESET}"); continue
            print(f"\n{C.CYAN}{'═'*55}{C.RESET}")
            if label == "File":
                ok, msg = shred_file(path, passes)
                print(f"{C.GREEN}✅ {msg}{C.RESET}" if ok else f"{C.RED}❌ {msg}{C.RESET}")
            else:
                okc, failc = shred_folder(path, passes)
                print(f"{C.GREEN}✅ Files destroyed: {okc}{C.RESET}")
                if failc: print(f"{C.RED}❌ Failed: {failc}{C.RESET}")
            print(f"{C.CYAN}{'═'*55}{C.RESET}")
            input(f"{C.DIM}  Press Enter...{C.RESET}")
        else:
            print(f"{C.RED}  ❌ Invalid!{C.RESET}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{C.RED}  ⛔ Exiting...{C.RESET}")
        sys.exit(0)
