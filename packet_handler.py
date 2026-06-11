"""Packet handler for Basic Network Sniffer."""

from datetime import datetime

from scapy.all import IP, IPv6, TCP, UDP, ICMP, ICMPv6EchoRequest, ARP, Raw


class PacketProcessor:
    """Extracts packet metadata and counts protocol types."""

    def __init__(self):
        self.protocol_stats = {
            'TCP': 0,
            'UDP': 0,
            'ICMP': 0,
            'ARP': 0,
            'IPv6': 0,
            'Other': 0
        }

    def get_protocol(self, packet):
        """Detect the highest-layer protocol for a packet."""
        if packet.haslayer(TCP):
            return 'TCP'
        if packet.haslayer(UDP):
            return 'UDP'
        if packet.haslayer(ICMP) or packet.haslayer(ICMPv6EchoRequest):
            return 'ICMP'
        if packet.haslayer(ARP):
            return 'ARP'
        if packet.haslayer(IPv6):
            return 'IPv6'
        if packet.haslayer(IP):
            return 'IPv4'
        return 'Other'

    def get_ports(self, packet):
        """Extract source and destination ports when available."""
        if packet.haslayer(TCP):
            tcp_layer = packet[TCP]
            return tcp_layer.sport, tcp_layer.dport
        if packet.haslayer(UDP):
            udp_layer = packet[UDP]
            return udp_layer.sport, udp_layer.dport
        return None, None

    def extract_payload(self, packet):
        """Read packet payload and format a short preview."""
        if not packet.haslayer(Raw):
            return None

        raw_data = bytes(packet[Raw].load)
        if not raw_data:
            return None

        preview_length = 120
        try:
            text = raw_data.decode('utf-8', errors='replace')
            if all(32 <= b < 127 for b in raw_data[:64]):
                return text[:preview_length] + ('...' if len(text) > preview_length else '')
        except Exception:
            pass

        hex_value = raw_data.hex()
        return hex_value[:preview_length] + ('...' if len(hex_value) > preview_length else '')

    def process_packet(self, packet, packet_number):
        """Build a normalized packet dictionary for display."""
        packet_info = {
            'number': packet_number,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')[:-3],
            'src_ip': None,
            'dst_ip': None,
            'protocol': 'Unknown',
            'src_port': None,
            'dst_port': None,
            'length': len(packet),
            'payload': None
        }

        if packet.haslayer(IP):
            ip_layer = packet[IP]
            packet_info['src_ip'] = ip_layer.src
            packet_info['dst_ip'] = ip_layer.dst
        elif packet.haslayer(IPv6):
            ipv6_layer = packet[IPv6]
            packet_info['src_ip'] = ipv6_layer.src
            packet_info['dst_ip'] = ipv6_layer.dst
        elif packet.haslayer(ARP):
            arp_layer = packet[ARP]
            packet_info['src_ip'] = arp_layer.psrc
            packet_info['dst_ip'] = arp_layer.pdst

        packet_info['protocol'] = self.get_protocol(packet)
        packet_info['src_port'], packet_info['dst_port'] = self.get_ports(packet)
        packet_info['payload'] = self.extract_payload(packet)

        if packet_info['protocol'] in self.protocol_stats:
            self.protocol_stats[packet_info['protocol']] += 1
        else:
            self.protocol_stats['Other'] += 1

        return packet_info

    def get_stats(self):
        """Return protocol counts for the summary."""
        return self.protocol_stats
