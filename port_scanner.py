import socket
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

    # Scan ports
    for port in range(port_range[0], port_range[1] + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            if s.connect_ex((ip, port)) == 0:
                open_ports.append(port)

    # Verbose mode output string
    if verbose:
        try:
            hostname = socket.gethostbyaddr(ip)[0]
        except socket.herror:
            hostname = target


        output = f"Open ports for {hostname} ({ip})\nPORT     SERVICE\n"
        for ports, service in common_ports.ports_and_services.items():
            if ports in open_ports:
                output += (f"{ports}   {service}\n")
        return output.strip()
        
    return open_ports