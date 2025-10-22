import socket,errno
import common_ports

def get_open_ports(target, port_range, verbose=False):
    open_ports = []

    # Handle invalid hostname or IP
    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        if all(c.isdigit() or c == '.' for c in target):
            return "Error: Invalid IP address"
        else:
            return "Error: Invalid hostname"

    start, end = port_range[0], port_range[1]
    # Scan ports
    for port in range(start, end + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
             s.settimeout(0.5)
             rc = s.connect_ex((ip, port))
             if rc == 0:
                open_ports.append(port)

    # Verbose mode output string
    
    if verbose:
        try:
            hostname = socket.gethostbyaddr(ip)[0]
        except socket.herror:
            hostname = None

# If the caller passed a hostname (contains letters), show that hostname with the IP.
# Otherwise (caller passed an IP), prefer the reverse-lookup hostname if available.
        if not target.replace('.', '').isdigit():
            output = f"Open ports for {target} ({ip})\nPORT     SERVICE\n"
        elif hostname and hostname != ip:
            output = f"Open ports for {hostname} ({ip})\nPORT     SERVICE\n"
        else:
            output = f"Open ports for {ip}\nPORT     SERVICE\n"

        for ports, service in common_ports.ports_and_services.items():
            if ports in open_ports:
                output += (f"{ports:<9}{service}\n")
        return output.strip()
        
    return open_ports



