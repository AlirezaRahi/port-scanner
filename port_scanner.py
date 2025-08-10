import socket
import threading
from queue import Queue
from scapy.all import IP, TCP, sr1

# Get target from user
target = input("Enter target IP or domain: ")
target_ip = socket.gethostbyname(target)

# Port range to scan (1 to 1024)
port_range = range(1, 1025)

# Queue for thread management
q = Queue()

# Function to scan a single port
def scan_port(port):
    try:
        s = socket.socket()
        s.settimeout(1)
        s.connect((target_ip, port))
        try:
            s.send(b"Hello\r\n")
            banner = s.recv(1024).decode(errors="ignore").strip()
        except:
            banner = ""
        print(f"[+] Port {port} is open - {banner}")
        s.close()
    except:
        pass

# Thread worker function
def threader():
    while not q.empty():
        port = q.get()
        scan_port(port)
        q.task_done()

# Detect OS using TTL and TCP Window Size
packet = IP(dst=target_ip) / TCP(dport=80, flags="S")
response = sr1(packet, timeout=2, verbose=0)
if response:
    ttl = response.ttl
    window = response[TCP].window
    print(f"TTL: {ttl}, Window Size: {window}")
    if ttl <= 64:
        print("Possible OS: Linux/Unix")
    elif ttl <= 128:
        print("Possible OS: Windows")
    else:
        print("Possible OS: Unknown")

# Fill the queue with ports
for port in port_range:
    q.put(port)

# Start threads
for _ in range(50):  # 50 threads for faster scanning
    t = threading.Thread(target=threader)
    t.start()

# Wait for all threads to finish
q.join()
print("Scanning completed.")
