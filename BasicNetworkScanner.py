from scapy.all import ARP, Ether, srp

def network_scan(ip_range):
    arp_request = ARP(pdst=ip_range)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether/arp_request
    result = srp(packet, timeout=2, verbose=False)[0]

    print("IP Address\t\tMAC Address")
    print("-" * 40)
    
    for sent, received in result:
        print(f"{received.psrc}\t\t{received.hwsrc}")

# network_scan("192.168.0.1/24")
network_scan("192.168.102.1/24")
