# Basic Network Sniffer

A beginner-friendly Python network sniffer project built for educational and internship purposes. It captures live packets using Scapy, displays packet metadata in a clean terminal format, and includes colored output for readability.

## Project Structure

- `network_sniffer.py` - Main entry point and packet capture controller.
- `packet_handler.py` - Packet parsing and protocol extraction.
- `utils/__init__.py` - Package initializer for the utilities.
- `utils/color_utils.py` - Colored terminal output using Colorama.
- `utils/logger.py` - Optional packet capture logging.
- `requirements.txt` - Python dependencies.
- `install.bat` - Windows installation helper.
- `run.bat` - Windows run helper.
- `run.sh` - Linux/macOS run helper.
- `.gitignore` - Git ignore rules.

## Features

- Capture live packets from the selected network interface.
- Display source/destination IP addresses.
- Display protocol type: TCP, UDP, ICMP, ARP, IPv4, IPv6.
- Display source and destination ports when available.
- Show packet length and timestamp.
- Display packet payload preview when available.
- Count packets and show protocol statistics.
- Cross-platform support for Windows, Linux, and macOS.
- User-friendly error handling and colored output.
- Modular and beginner-friendly code organization.

## Installation

### Windows

1. Open the project folder in PowerShell.
2. Run `install.bat`.
3. Install Npcap from https://npcap.com and enable WinPcap API Compatibility mode.

### Linux / macOS

```bash
python3 -m pip install -r requirements.txt
```

## Required Libraries

- `scapy`
- `colorama`

## How to Run

### Windows

```cmd
run.bat
```

Or run directly:

```cmd
python network_sniffer.py
```

### Linux / macOS

```bash
chmod +x run.sh
./run.sh
```

To capture a fixed number of packets and select an interface:

```bash
python network_sniffer.py --interface eth0 --count 50
```

## Sample Output

```text
=== BASIC NETWORK SNIFFER ===
⚠️  EDUCATIONAL USE ONLY: Use only on authorized systems. ⚠️

Available network interfaces:
  - Ethernet0: Ethernet Adapter
  - Wi-Fi: Wireless Adapter

Selected interface: Ethernet0

================================================================================
[PACKET #1]
Timestamp      : 2026-06-10 12:30:05.123
Source IP      : 192.168.1.12
Destination IP : 192.168.1.1
Protocol       : TCP
Source Port    : 52344
Destination Port: 80
Packet Length  : 74 bytes
Payload        : GET / HTTP/1.1\r\nHost: example.com\r\nUser-Agent: curl/7.68.0...
================================================================================

=== CAPTURE SUMMARY ===
Total packets captured: 1
  TCP    : 1
  UDP    : 0
  ICMP   : 0
  ARP    : 0
  IPv6   : 0
  Other  : 0
```

## Screenshots

![Capture Screenshot 1](screenshots/capture-1.png)

![Capture Screenshot 2](screenshots/capture-2.png)

## Networking Protocols Explained

- **TCP (Transmission Control Protocol):** A connection-oriented protocol that ensures reliable data delivery.
- **UDP (User Datagram Protocol):** A connectionless protocol used for fast transmissions where reliability is not guaranteed.
- **ICMP (Internet Control Message Protocol):** A network-layer protocol used for diagnostic messages like ping.
- **ARP (Address Resolution Protocol):** Resolves IPv4 addresses to Ethernet MAC addresses on local networks.
- **IPv4 / IPv6:** Internet Protocol versions that carry packet source and destination addresses.

## Future Enhancements

- Add packet filtering by protocol or port.
- Save captured packets to a PCAP file.
- Add a GUI front end for easier use.
- Support advanced protocol decoding for HTTP, DNS, and TLS.
- Add a search feature for captured packet content.

## Ethical Guidelines

This project is for authorized educational use only. Do not capture traffic on networks where you do not have permission. Always follow cybersecurity ethics and local laws.
# CodeAlpha_Basic_Network_Sniffer_project.
