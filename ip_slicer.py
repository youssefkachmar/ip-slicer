import sys
import ipaddress
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

def ip_to_binary(ip_obj):
    # Converts an IPv4Address object into a formatted binary string separated by dots
    binary_str = f"{int(ip_obj):032b}"
    return ".".join([binary_str[i:i+8] for i in range(0, 32, 8)])

def analyze_subnet(cidr_input):
    try:
        # Parse the user input (e.g., 192.168.1.50/26)
        interface = ipaddress.IPv4Interface(cidr_input)
        network = interface.network
        
        # Calculate key network details
        netmask = interface.netmask
        wildcard = interface.with_netmask.split('/')[1] # Placeholder logic to grab mask
        wildcard_obj = ipaddress.IPv4Address(int(netmask) ^ 0xFFFFFFFF)
        
        network_address = network.network_address
        broadcast_address = network.broadcast_address
        num_hosts = network.num_addresses - 2 if network.num_addresses > 2 else network.num_addresses
        
        first_usable = network_address + 1 if num_hosts > 0 else network_address
        last_usable = broadcast_address - 1 if num_hosts > 0 else broadcast_address

        # Build visual console output
        table = Table(title=f"[bold green]Subnet Analysis: {cidr_input}[/bold green]", show_header=True, header_style="bold blue")
        table.add_column("Property", style="cyan")
        table.add_column("Value", style="magenta")
        table.add_column("Binary Representation", style="yellow")

        table.add_row("IP Address", str(interface.ip), ip_to_binary(interface.ip))
        table.add_row("Network Mask", str(netmask), ip_to_binary(netmask))
        table.add_row("Wildcard Mask", str(wildcard_obj), ip_to_binary(wildcard_obj))
        table.add_row("Network Address", str(network_address), ip_to_binary(network_address))
        table.add_row("Broadcast Address", str(broadcast_address), ip_to_binary(broadcast_address))
        
        if num_hosts > 0:
            usable_range = f"{first_usable} - {last_usable}"
        else:
            usable_range = "N/A"
            
        table.add_row("Usable IP Range", usable_range, "-")
        table.add_row("Total Usable Hosts", f"{num_hosts:,}", "-")

        console.print(table)
        
        # Explanatory visual representation
        binary_ip = ip_to_binary(interface.ip)
        prefix_len = interface.network.prefixlen
        
        # Calculate visual boundary for network vs host bits
        raw_binary_ip = binary_ip.replace(".", "")
        net_part = raw_binary_ip[:prefix_len]
        host_part = raw_binary_ip[prefix_len:]
        
        # Format network bits as Green and host bits as Red
        formatted_binary = (
            f"[green]{'.'.join([net_part[i:i+8] for i in range(0, len(net_part), 8)])}[/green]"
            f"[red]{'.'.join([host_part[i:i+8] for i in range(0, len(host_part), 8)])}[/red]"
        )
        
        explanation = (
            f"Prefix Length: [bold cyan]/{prefix_len}[/bold cyan]\n"
            f"The first [green]{prefix_len}[/green] bits represent the Network portion.\n"
            f"The remaining [red]{32 - prefix_len}[/red] bits represent the Host portion.\n\n"
            f"Binary Boundary: {formatted_binary}"
        )
        
        console.print(Panel(explanation, title="Binary Subnet Boundary Guide", expand=False))

    except ValueError as e:
        console.print(f"[bold red]Error parsing input:[/bold red] {e}")
        console.print("[yellow]Please use standard CIDR format, e.g., 10.0.0.1/24 or 192.168.1.50/26[/yellow]")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        target = console.input("[bold white]Enter IP/CIDR (e.g. 192.168.1.50/26): [/bold white]")
    
    analyze_subnet(target)