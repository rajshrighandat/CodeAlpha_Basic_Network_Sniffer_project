#!/usr/bin/env python3
"""Basic Network Sniffer - Educational Internship Project."""

import sys
import argparse
from datetime import datetime

try:
    from scapy.all import sniff, conf
except ImportError as import_error:
    print("[ERROR] Missing required packages.")
    print("Install dependencies with: pip install -r requirements.txt")
    print(f"Details: {import_error}")
    sys.exit(1)

from packet_handler import PacketProcessor
from utils.color_utils import ColorFormatter
from utils.logger import setup_logger

PROJECT_NAME = "Basic Network Sniffer"


def parse_arguments():
    """Parse command line arguments for the sniffer."""
    parser = argparse.ArgumentParser(
        description="Capture live packets from a local network interface for educational use.",
        epilog="Run with administrator/root privileges on Windows/Linux/macOS."
    )
    parser.add_argument(
        "-i", "--interface",
        help="Network interface name to capture packets from.",
        default=None
    )
    parser.add_argument(
        "-c", "--count",
        help="Maximum number of packets to capture (0 for unlimited).",
        type=int,
        default=0
    )
    return parser.parse_args()


def list_interfaces():
    """Return a list of available network interface names."""
    conf.verb = 0
    interfaces = []
    for name, iface in conf.ifaces.items():
        description = iface.description if hasattr(iface, 'description') else iface.name
        interfaces.append((name, description))
    return interfaces


class NetworkSniffer:
    """Main sniffer object responsible for capturing and displaying packets."""

    def __init__(self, interface: str = None, packet_limit: int = 0):
        self.interface = interface
        self.packet_limit = packet_limit
        self.packet_count = 0
        self.processor = PacketProcessor()
        self.formatter = ColorFormatter()
        self.logger = setup_logger()

    def header(self):
        """Print the project header and usage reminders."""
        print(self.formatter.header(f"\n=== {PROJECT_NAME} ==="))
        print(self.formatter.warning("⚠️  EDUCATIONAL USE ONLY: Use only on authorized systems. ⚠️\n"))
        print(self.formatter.info("Summary: Capture packet metadata with Scapy and print it in a clean format."))
        print(self.formatter.info(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"))

    def display_interfaces(self):
        """Show available interfaces to help the user choose a valid capture device."""
        interfaces = list_interfaces()
        print(self.formatter.info("Available network interfaces:"))
        if not interfaces:
            print(self.formatter.error("No interfaces detected. Check your network drivers and permissions."))
            return
        for name, description in interfaces:
            print(self.formatter.success(f"  - {name}: {description}"))
        print("")

    def packet_callback(self, packet):
        """Callback executed for every captured packet."""
        self.packet_count += 1
        packet_info = self.processor.process_packet(packet, self.packet_count)
        self.display_packet(packet_info)
        self.logger.info(
            f"#{packet_info['number']} {packet_info['timestamp']} "
            f"{packet_info['src_ip']} -> {packet_info['dst_ip']} {packet_info['protocol']}"
        )

    def display_packet(self, packet_info: dict):
        """Print packet data in a readable format."""
        print(self.formatter.warning("\n" + "=" * 80))
        print(self.formatter.header(f"[PACKET #{packet_info['number']}]"))
        print(self.formatter.info(f"Timestamp      : {packet_info['timestamp']}"))
        print(self.formatter.success(f"Source IP      : {packet_info['src_ip'] or 'N/A'}"))
        print(self.formatter.success(f"Destination IP : {packet_info['dst_ip'] or 'N/A'}"))
        print(self.formatter.info(f"Protocol       : {packet_info['protocol']}"))
        print(self.formatter.info(f"Source Port    : {packet_info['src_port'] or 'N/A'}"))
        print(self.formatter.info(f"Destination Port: {packet_info['dst_port'] or 'N/A'}"))
        print(self.formatter.info(f"Packet Length  : {packet_info['length']} bytes"))
        if packet_info['payload']:
            print(self.formatter.debug(f"Payload        : {packet_info['payload']}"))
        print(self.formatter.warning("=" * 80))

    def print_summary(self):
        """Print a capture summary when the program ends."""
        protocol_stats = self.processor.get_stats()
        print(self.formatter.header("\n=== CAPTURE SUMMARY ==="))
        print(self.formatter.success(f"Total packets captured: {self.packet_count}"))
        for protocol, count in protocol_stats.items():
            print(self.formatter.info(f"  {protocol:<7}: {count}"))
        print("")

    def start(self):
        """Start packet capture and handle user-friendly errors."""
        self.header()
        self.display_interfaces()

        if self.interface:
            print(self.formatter.info(f"Selected interface: {self.interface}"))
        else:
            print(self.formatter.info("Interface not specified. Sniffing on the default interface."))

        try:
            sniff(
                iface=self.interface,
                prn=self.packet_callback,
                store=False,
                count=self.packet_limit,
                timeout=None
            )
        except PermissionError:
            print(self.formatter.error("\n[ERROR] Administrator/root privileges are required to sniff packets."))
            print(self.formatter.info("On Windows, run the script as Administrator. On Linux/macOS, use sudo or root."))
        except OSError as os_error:
            print(self.formatter.error(f"\n[ERROR] Interface error: {os_error}"))
            self.display_interfaces()
        except KeyboardInterrupt:
            print(self.formatter.warning("\n[INFO] Capture stopped by user."))
        except Exception as error:
            print(self.formatter.error(f"\n[ERROR] Unexpected error: {error}"))
        finally:
            self.print_summary()


def main():
    args = parse_arguments()
    sniffer = NetworkSniffer(interface=args.interface, packet_limit=args.count)
    sniffer.start()


if __name__ == "__main__":
    main()
