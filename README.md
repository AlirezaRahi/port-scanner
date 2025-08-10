# Multi-threaded Port Scanner with OS Detection

This Python script performs a multi-threaded port scan on a given target and attempts to detect the target's operating system using TTL and TCP window size.

## Features
- Multi-threaded port scanning (1-1024)
- Banner grabbing (if available)
- Basic OS detection using TTL and TCP window size

## Requirements
Install the required packages:

pip install scapy
Usage
Run the script:
python port_scanner.py

Enter the target IP or domain when prompted:
Enter target IP or domain: example.com

Example Output
TTL: 128, Window Size: 64240
Possible OS: Windows
[+] Port 80 is open - Apache/2.4.41 (Ubuntu)
Scanning completed.

Disclaimer
This script is intended for educational and legal purposes only. Do not use it on systems you do not own or have permission to test.

