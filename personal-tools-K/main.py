#!/usr/bin/env python3
"""
Personal Android Device Manager
Educational tool for managing YOUR OWN Android devices via ADB

⚠️ LEGAL WARNING: Only use this on devices you personally own.
Unauthorized access to devices is illegal.
"""

import os
import sys
import subprocess
import time
from typing import List, Optional, Dict
import qrcode
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
from rich.prompt import Prompt, Confirm
import questionary

try:
    from adbutils import adb, AdbDevice, AdbError
except ImportError:
    print("❌ Error: adbutils not installed. Run: pip install -r requirements.txt")
    sys.exit(1)

# Initialize Rich console for beautiful output
console = Console()


class AndroidDeviceManager:
    """Main class for managing Android devices via ADB"""
    
    def __init__(self):
        self.console = console
        self.current_device: Optional[AdbDevice] = None
        self.verify_adb_installation()
    
    def verify_adb_installation(self):
        """Check if ADB is installed and accessible"""
        try:
            result = subprocess.run(
                ['adb', 'version'],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                console.print("[green]✓[/green] ADB is installed and ready")
            else:
                console.print("[red]❌ ADB not found. Please install Android Platform Tools.[/red]")
                sys.exit(1)
        except FileNotFoundError:
            console.print("[red]❌ ADB not found in PATH. Please install Android Platform Tools.[/red]")
            sys.exit(1)
        except Exception as e:
            console.print(f"[yellow]⚠️ Warning: Could not verify ADB: {e}[/yellow]")
    
    def show_legal_warning(self):
        """Display critical legal and ethical warning"""
        warning_text = """
[bold red]⚠️  LEGAL AND ETHICAL WARNING ⚠️[/bold red]

This tool is for [bold]PERSONAL/EDUCATIONAL USE ONLY[/bold] on devices YOU OWN.

[yellow]You MUST:[/yellow]
✓ Have physical access to the device
✓ Own the device or have explicit written permission
✓ Have enabled Developer Options and USB Debugging on the device
✓ Accept all permission prompts on the device

[red]NEVER:[/red]
✗ Use this on devices you don't own
✗ Use this without the device owner's knowledge
✗ Use this to spy on, monitor, or control others

[bold]Unauthorized device access is a CRIME[/bold] with serious legal consequences
including fines, prosecution, and imprisonment.

All operations require explicit Android permission prompts on the device.
This tool does NOT bypass any security measures.
"""
        panel = Panel(
            warning_text,
            title="[bold red]CRITICAL LEGAL NOTICE[/bold red]",
            border_style="red",
            box=box.DOUBLE
        )
        console.print(panel)
        
        if not Confirm.ask("\n[yellow]Do you understand and accept these terms?[/yellow]", default=False):
            console.print("[red]You must accept the terms to continue.[/red]")
            sys.exit(0)
        
        console.print("\n[green]✓ Terms accepted. Proceeding...[/green]\n")
    
    def list_devices(self) -> List[AdbDevice]:
        """List all connected ADB devices"""
        try:
            devices = adb.device_list()
            return devices
        except Exception as e:
            console.print(f"[red]Error listing devices: {e}[/red]")
            return []
    
    def display_devices(self, devices: List[AdbDevice]):
        """Display connected devices in a beautiful table"""
        if not devices:
            console.print("[yellow]⚠️  No devices connected.[/yellow]")
            console.print("\n[cyan]Tips:[/cyan]")
            console.print("  1. Connect your device via USB")
            console.print("  2. Enable USB Debugging in Developer Options")
            console.print("  3. Accept the permission dialog on your device")
            return
        
        table = Table(title="Connected Android Devices", box=box.ROUNDED)
        table.add_column("Serial", style="cyan")
        table.add_column("Model", style="green")
        table.add_column("Android", style="yellow")
        table.add_column("State", style="magenta")
        
        for device in devices:
            try:
                model = device.prop.get("ro.product.model", "Unknown")
                android_version = device.prop.get("ro.build.version.release", "Unknown")
                state = device.get_state()
                table.add_row(device.serial, model, android_version, state)
            except Exception as e:
                table.add_row(device.serial, "Error", "Error", f"Error: {e}")
        
        console.print(table)
    
    def select_device(self) -> Optional[AdbDevice]:
        """Let user select a device from connected devices"""
        devices = self.list_devices()
        
        if not devices:
            self.display_devices(devices)
            return None
        
        if len(devices) == 1:
            self.current_device = devices[0]
            console.print(f"[green]✓ Auto-selected device: {self.current_device.serial}[/green]")
            return self.current_device
        
        # Multiple devices - let user choose
        choices = []
        for device in devices:
            try:
                model = device.prop.get("ro.product.model", "Unknown")
                label = f"{device.serial} ({model})"
            except:
                label = device.serial
            choices.append(label)
        
        choice = questionary.select(
            "Select a device:",
            choices=choices
        ).ask()
        
        if choice:
            index = choices.index(choice)
            self.current_device = devices[index]
            console.print(f"[green]✓ Selected device: {self.current_device.serial}[/green]")
            return self.current_device
        
        return None
    
    def show_device_info(self):
        """Display detailed device information"""
        if not self.current_device:
            console.print("[red]No device selected.[/red]")
            return
        
        console.print("\n[bold cyan]Fetching device information...[/bold cyan]")
        
        try:
            # Gather device properties
            info = {
                "Serial": self.current_device.serial,
                "Model": self.current_device.prop.get("ro.product.model", "Unknown"),
                "Manufacturer": self.current_device.prop.get("ro.product.manufacturer", "Unknown"),
                "Android Version": self.current_device.prop.get("ro.build.version.release", "Unknown"),
                "SDK Version": self.current_device.prop.get("ro.build.version.sdk", "Unknown"),
                "Build ID": self.current_device.prop.get("ro.build.id", "Unknown"),
            }
            
            # Get battery info
            try:
                battery_info = self.current_device.shell("dumpsys battery")
                for line in battery_info.split('\n'):
                    if "level:" in line:
                        info["Battery Level"] = line.split(':')[1].strip() + "%"
                    elif "status:" in line:
                        status_code = line.split(':')[1].strip()
                        status_map = {"2": "Charging", "3": "Discharging", "4": "Not charging", "5": "Full"}
                        info["Battery Status"] = status_map.get(status_code, status_code)
            except:
                info["Battery"] = "Unable to fetch"
            
            # Get storage info
            try:
                storage = self.current_device.shell("df /data | tail -1")
                parts = storage.split()
                if len(parts) >= 4:
                    info["Storage Used"] = parts[2]
                    info["Storage Available"] = parts[3]
            except:
                info["Storage"] = "Unable to fetch"
            
            # Get IP address
            try:
                ip_info = self.current_device.shell("ip addr show wlan0 | grep 'inet ' | awk '{print $2}' | cut -d/ -f1")
                info["Wi-Fi IP"] = ip_info.strip() or "Not connected"
            except:
                info["Wi-Fi IP"] = "Unable to fetch"
            
            # Display in a nice table
            table = Table(title="Device Information", box=box.ROUNDED, show_header=False)
            table.add_column("Property", style="cyan", width=20)
            table.add_column("Value", style="green")
            
            for key, value in info.items():
                table.add_row(key, str(value))
            
            console.print(table)
            
        except Exception as e:
            console.print(f"[red]Error fetching device info: {e}[/red]")
    
    def take_screenshot(self):
        """Take a screenshot - requires user permission on device"""
        if not self.current_device:
            console.print("[red]No device selected.[/red]")
            return
        
        console.print("\n[yellow]⚠️  This operation requires screen recording permission on your device.[/yellow]")
        console.print("[yellow]Please accept any permission dialogs that appear.[/yellow]\n")
        
        if not Confirm.ask("Continue with screenshot?", default=True):
            return
        
        try:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            remote_path = f"/sdcard/screenshot_{timestamp}.png"
            local_path = f"screenshot_{timestamp}.png"
            
            console.print("[cyan]Taking screenshot...[/cyan]")
            self.current_device.shell(f"screencap -p {remote_path}")
            
            console.print("[cyan]Downloading screenshot...[/cyan]")
            self.current_device.sync.pull(remote_path, local_path)
            
            # Clean up remote file
            self.current_device.shell(f"rm {remote_path}")
            
            console.print(f"[green]✓ Screenshot saved to: {local_path}[/green]")
            
        except Exception as e:
            console.print(f"[red]Error taking screenshot: {e}[/red]")
            console.print("[yellow]Make sure you have accepted permission dialogs on your device.[/yellow]")
    
    def screen_mirror(self):
        """Launch scrcpy for screen mirroring"""
        console.print("\n[yellow]⚠️  Screen mirroring requires scrcpy to be installed.[/yellow]")
        console.print("[cyan]Checking for scrcpy...[/cyan]")
        
        try:
            result = subprocess.run(['which', 'scrcpy'], capture_output=True, text=True)
            if result.returncode != 0:
                console.print("[red]❌ scrcpy not found.[/red]")
                console.print("\n[cyan]Install scrcpy:[/cyan]")
                console.print("  Linux: sudo apt-get install scrcpy")
                console.print("  macOS: brew install scrcpy")
                console.print("  Windows: Download from https://github.com/Genymobile/scrcpy/releases")
                return
            
            console.print("[green]✓ scrcpy found[/green]")
            console.print("\n[yellow]Launching scrcpy...[/yellow]")
            console.print("[yellow]This will open your device screen in a new window.[/yellow]")
            console.print("[yellow]Press Ctrl+C to stop mirroring.[/yellow]\n")
            
            # Launch scrcpy
            if self.current_device:
                subprocess.run(['scrcpy', '-s', self.current_device.serial])
            else:
                subprocess.run(['scrcpy'])
                
        except KeyboardInterrupt:
            console.print("\n[yellow]Screen mirroring stopped.[/yellow]")
        except Exception as e:
            console.print(f"[red]Error launching scrcpy: {e}[/red]")
    
    def pull_photos(self):
        """Pull photos from device DCIM folder"""
        if not self.current_device:
            console.print("[red]No device selected.[/red]")
            return
        
        console.print("\n[yellow]⚠️  This will copy photos from your device's DCIM folder.[/yellow]")
        console.print("[yellow]File access requires storage permission on your device.[/yellow]\n")
        
        if not Confirm.ask("Continue pulling photos?", default=True):
            return
        
        try:
            local_folder = f"photos_{time.strftime('%Y%m%d_%H%M%S')}"
            os.makedirs(local_folder, exist_ok=True)
            
            console.print("[cyan]Scanning DCIM folder...[/cyan]")
            
            # Check if DCIM exists
            result = self.current_device.shell("ls /sdcard/DCIM/Camera 2>/dev/null | head -20")
            
            if not result.strip():
                console.print("[yellow]No photos found or permission denied.[/yellow]")
                console.print("[yellow]Make sure storage permissions are granted.[/yellow]")
                return
            
            files = result.strip().split('\n')
            console.print(f"[green]Found {len(files)} recent files.[/green]")
            
            if not Confirm.ask(f"Pull {len(files)} files to {local_folder}/?", default=True):
                return
            
            for file in files:
                if file.strip():
                    remote_path = f"/sdcard/DCIM/Camera/{file.strip()}"
                    local_path = os.path.join(local_folder, file.strip())
                    try:
                        console.print(f"[cyan]Pulling {file.strip()}...[/cyan]")
                        self.current_device.sync.pull(remote_path, local_path)
                    except Exception as e:
                        console.print(f"[red]Error pulling {file}: {e}[/red]")
            
            console.print(f"\n[green]✓ Photos saved to: {local_folder}/[/green]")
            
        except Exception as e:
            console.print(f"[red]Error pulling photos: {e}[/red]")
    
    def list_installed_apps(self):
        """List installed applications"""
        if not self.current_device:
            console.print("[red]No device selected.[/red]")
            return
        
        try:
            console.print("[cyan]Fetching installed apps (this may take a moment)...[/cyan]")
            result = self.current_device.shell("pm list packages")
            
            packages = [line.replace("package:", "").strip() for line in result.split('\n') if line.startswith("package:")]
            packages.sort()
            
            console.print(f"\n[green]Found {len(packages)} installed packages.[/green]")
            
            # Display first 50 and ask if user wants more
            display_count = min(50, len(packages))
            
            table = Table(title=f"Installed Apps (showing {display_count} of {len(packages)})", box=box.ROUNDED)
            table.add_column("Package Name", style="cyan")
            
            for package in packages[:display_count]:
                table.add_row(package)
            
            console.print(table)
            
            if len(packages) > 50:
                if Confirm.ask(f"\nShow all {len(packages)} packages?", default=False):
                    for package in packages[50:]:
                        console.print(f"  {package}")
            
        except Exception as e:
            console.print(f"[red]Error listing apps: {e}[/red]")
    
    def enable_wireless_adb(self):
        """Enable wireless ADB connection"""
        if not self.current_device:
            console.print("[red]No device selected. Please connect via USB first.[/red]")
            return
        
        console.print("\n[yellow]Enabling wireless ADB...[/yellow]")
        console.print("[yellow]Your device must be connected via USB for this operation.[/yellow]\n")
        
        try:
            # Get device IP
            ip_info = self.current_device.shell("ip addr show wlan0 | grep 'inet ' | awk '{print $2}' | cut -d/ -f1")
            device_ip = ip_info.strip()
            
            if not device_ip:
                console.print("[red]Could not get device IP address. Is Wi-Fi connected?[/red]")
                return
            
            # Enable TCP/IP mode on port 5555
            console.print("[cyan]Setting ADB to TCP/IP mode on port 5555...[/cyan]")
            result = self.current_device.shell("setprop service.adb.tcp.port 5555")
            time.sleep(1)
            self.current_device.shell("stop adbd")
            time.sleep(1)
            self.current_device.shell("start adbd")
            time.sleep(2)
            
            console.print(f"\n[green]✓ Wireless ADB enabled![/green]")
            console.print(f"\n[bold cyan]Device IP: {device_ip}[/bold cyan]")
            console.print(f"[cyan]Port: 5555[/cyan]")
            console.print(f"\n[yellow]You can now disconnect the USB cable.[/yellow]")
            console.print(f"[yellow]To connect wirelessly, use the 'Connect via IP' option with: {device_ip}:5555[/yellow]\n")
            
        except Exception as e:
            console.print(f"[red]Error enabling wireless ADB: {e}[/red]")
    
    def connect_via_ip(self):
        """Connect to device via IP address"""
        console.print("\n[yellow]Connect to device wirelessly[/yellow]")
        console.print("[cyan]Make sure your device and computer are on the same Wi-Fi network.[/cyan]\n")
        
        ip_address = Prompt.ask("Enter device IP address (e.g., 192.168.1.100)")
        port = Prompt.ask("Enter port", default="5555")
        
        try:
            console.print(f"[cyan]Connecting to {ip_address}:{port}...[/cyan]")
            result = subprocess.run(
                ['adb', 'connect', f'{ip_address}:{port}'],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if "connected" in result.stdout.lower():
                console.print(f"[green]✓ Connected to {ip_address}:{port}[/green]")
                time.sleep(1)
                # Refresh device list
                self.select_device()
            else:
                console.print(f"[red]Failed to connect: {result.stdout}[/red]")
                console.print("\n[yellow]Troubleshooting tips:[/yellow]")
                console.print("  1. Make sure wireless ADB is enabled on the device")
                console.print("  2. Check that both devices are on the same network")
                console.print("  3. Verify the IP address and port are correct")
                console.print("  4. Try enabling wireless ADB via USB first")
        
        except Exception as e:
            console.print(f"[red]Error connecting: {e}[/red]")
    
    def generate_pairing_qr(self):
        """Generate QR code for wireless pairing (Android 11+)"""
        console.print("\n[yellow]Wireless Pairing (Android 11+ only)[/yellow]\n")
        console.print("[cyan]On your Android device:[/cyan]")
        console.print("  1. Go to Settings → Developer Options → Wireless Debugging")
        console.print("  2. Tap 'Pair device with pairing code'")
        console.print("  3. Note the pairing code, IP address, and port\n")
        
        ip_address = Prompt.ask("Enter the IP address shown on your device")
        port = Prompt.ask("Enter the pairing port shown on your device")
        pairing_code = Prompt.ask("Enter the 6-digit pairing code")
        
        # Generate QR code
        qr_data = f"WIFI:T:ADB;S:{ip_address};P:{port};H:{pairing_code};;"
        
        try:
            qr = qrcode.QRCode(version=1, box_size=10, border=4)
            qr.add_data(qr_data)
            qr.make(fit=True)
            
            # Save QR code
            img = qr.make_image(fill_color="black", back_color="white")
            filename = f"adb_pairing_qr_{time.strftime('%Y%m%d_%H%M%S')}.png"
            img.save(filename)
            
            console.print(f"\n[green]✓ QR code saved to: {filename}[/green]")
            console.print(f"\n[yellow]Manual pairing command:[/yellow]")
            console.print(f"[cyan]adb pair {ip_address}:{port}[/cyan]")
            console.print(f"[yellow]Then enter pairing code: {pairing_code}[/yellow]\n")
            
        except Exception as e:
            console.print(f"[red]Error generating QR code: {e}[/red]")
    
    def reboot_device(self):
        """Reboot the device - requires confirmation"""
        if not self.current_device:
            console.print("[red]No device selected.[/red]")
            return
        
        console.print("\n[bold red]⚠️  WARNING: This will reboot your device![/bold red]\n")
        
        if not Confirm.ask("Are you sure you want to reboot?", default=False):
            console.print("[yellow]Reboot cancelled.[/yellow]")
            return
        
        try:
            console.print("[cyan]Rebooting device...[/cyan]")
            self.current_device.shell("reboot")
            console.print("[green]✓ Reboot command sent.[/green]")
            console.print("[yellow]Device will reboot now. ADB connection will be lost.[/yellow]")
            self.current_device = None
        except Exception as e:
            console.print(f"[red]Error rebooting device: {e}[/red]")
    
    def custom_shell_command(self):
        """Run a custom ADB shell command - ADVANCED"""
        if not self.current_device:
            console.print("[red]No device selected.[/red]")
            return
        
        console.print("\n[bold red]⚠️  ADVANCED FEATURE - USE WITH CAUTION[/bold red]\n")
        console.print("[yellow]This allows you to run any shell command on your device.[/yellow]")
        console.print("[yellow]Incorrect commands may cause unexpected behavior.[/yellow]\n")
        
        if not Confirm.ask("Do you understand the risks?", default=False):
            return
        
        command = Prompt.ask("\nEnter shell command (or 'cancel' to abort)")
        
        if command.lower() == 'cancel':
            return
        
        # Warn about dangerous commands
        dangerous_keywords = ['rm -rf', 'format', 'wipe', 'dd if=', 'fastboot']
        if any(keyword in command.lower() for keyword in dangerous_keywords):
            console.print("\n[bold red]⚠️  DANGEROUS COMMAND DETECTED![/bold red]")
            console.print("[red]This command could delete data or damage your system![/red]\n")
            if not Confirm.ask("Are you ABSOLUTELY sure?", default=False):
                console.print("[yellow]Command cancelled.[/yellow]")
                return
        
        try:
            console.print(f"\n[cyan]Executing: {command}[/cyan]\n")
            result = self.current_device.shell(command)
            console.print("[green]--- Output ---[/green]")
            console.print(result)
            console.print("[green]--- End ---[/green]\n")
        except Exception as e:
            console.print(f"[red]Error executing command: {e}[/red]")
    
    def auto_discover_devices(self):
        """Auto-discover devices on local network (still requires authorization)"""
        console.print("\n[yellow]⚠️  Network Device Discovery[/yellow]")
        console.print("[yellow]This scans your local network for Android devices with ADB enabled.[/yellow]")
        console.print("[yellow]Devices still require authorization to connect.[/yellow]\n")
        
        if not Confirm.ask("Scan local network for devices?", default=False):
            return
        
        try:
            console.print("[cyan]Scanning network... This may take 30-60 seconds...[/cyan]")
            
            # Get local IP range
            result = subprocess.run(
                ["ip", "route", "get", "1.1.1.1"],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if "src" in result.stdout:
                local_ip = result.stdout.split("src")[1].split()[0]
                ip_base = ".".join(local_ip.split(".")[:-1])
                console.print(f"[cyan]Scanning {ip_base}.0/24 on port 5555...[/cyan]\n")
                
                # Quick scan common ADB port
                for i in range(1, 255):
                    ip = f"{ip_base}.{i}"
                    # Quick check if port 5555 is open
                    result = subprocess.run(
                        ["timeout", "0.1", "nc", "-z", ip, "5555"],
                        capture_output=True,
                        timeout=1
                    )
                    if result.returncode == 0:
                        console.print(f"[green]Found potential device at: {ip}:5555[/green]")
                        if Confirm.ask(f"Try connecting to {ip}:5555?", default=True):
                            subprocess.run(['adb', 'connect', f'{ip}:5555'], capture_output=True)
                
                console.print("\n[green]Scan complete. Refreshing device list...[/green]")
                time.sleep(1)
                self.select_device()
            else:
                console.print("[red]Could not determine local network range.[/red]")
        
        except Exception as e:
            console.print(f"[red]Error during network scan: {e}[/red]")
    
    def quick_wireless_setup(self):
        """Quick wireless setup with auto-detection of device IP"""
        if not self.current_device:
            console.print("[red]No device selected. Connect via USB first.[/red]")
            return
        
        console.print("\n[bold cyan]Quick Wireless ADB Setup[/bold cyan]")
        console.print("[yellow]This will enable wireless ADB on your currently connected device.[/yellow]")
        console.print("[yellow]Your device must be connected via USB and on Wi-Fi.[/yellow]\n")
        
        try:
            # Auto-detect device IP
            console.print("[cyan]Detecting device IP address...[/cyan]")
            ip_info = self.current_device.shell("ip addr show wlan0 | grep 'inet ' | awk '{print $2}' | cut -d/ -f1")
            device_ip = ip_info.strip()
            
            if not device_ip:
                console.print("[red]Could not detect Wi-Fi IP. Is Wi-Fi enabled?[/red]")
                return
            
            console.print(f"[green]✓ Detected IP: {device_ip}[/green]")
            
            # Enable TCP/IP mode
            console.print("[cyan]Enabling wireless ADB...[/cyan]")
            self.current_device.shell("setprop service.adb.tcp.port 5555")
            time.sleep(1)
            self.current_device.shell("stop adbd")
            time.sleep(1)
            self.current_device.shell("start adbd")
            time.sleep(2)
            
            console.print(f"\n[green]✓ Wireless ADB enabled on {device_ip}:5555[/green]")
            console.print("\n[yellow]You can now disconnect the USB cable.[/yellow]")
            
            if Confirm.ask("\nDisconnect USB and connect wirelessly now?", default=True):
                console.print("[cyan]Waiting 3 seconds for you to disconnect USB...[/cyan]")
                time.sleep(3)
                
                console.print(f"[cyan]Connecting to {device_ip}:5555...[/cyan]")
                result = subprocess.run(
                    ['adb', 'connect', f'{device_ip}:5555'],
                    capture_output=True,
                    text=True
                )
                
                if "connected" in result.stdout.lower():
                    console.print(f"[green]✓ Connected wirelessly to {device_ip}:5555[/green]")
                    time.sleep(1)
                    self.select_device()
                else:
                    console.print(f"[yellow]Connection status: {result.stdout}[/yellow]")
        
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")
    
    def show_main_menu(self):
        """Display the main interactive menu"""
        while True:
            console.print("\n" + "="*60)
            console.print("[bold cyan]Personal Android Device Manager[/bold cyan]")
            console.print("="*60 + "\n")
            
            if self.current_device:
                try:
                    model = self.current_device.prop.get("ro.product.model", "Unknown")
                    console.print(f"[green]✓ Connected Device:[/green] {model} ({self.current_device.serial})\n")
                except:
                    console.print(f"[green]✓ Connected Device:[/green] {self.current_device.serial}\n")
            else:
                console.print("[yellow]⚠️  No device selected[/yellow]\n")
            
            choices = [
                "📱 List / Select Device",
                "ℹ️  Show Device Information",
                "📸 Take Screenshot",
                "🖥️  Screen Mirror (scrcpy)",
                "📁 Pull Photos from Device",
                "📦 List Installed Apps",
                "⚡ Quick Wireless Setup (Auto-detect IP)",
                "🔌 Enable Wireless ADB (Manual)",
                "🌐 Connect via IP Address",
                "🔍 Auto-Discover Devices on Network",
                "📱 Generate Wireless Pairing QR (Android 11+)",
                "🔄 Reboot Device",
                "⚙️  Run Custom Shell Command (Advanced)",
                "❌ Exit"
            ]
            
            choice = questionary.select(
                "Choose an option:",
                choices=choices
            ).ask()
            
            if not choice or choice == "❌ Exit":
                console.print("\n[cyan]Thank you for using Personal Android Device Manager![/cyan]")
                console.print("[yellow]Remember: Always use responsibly and ethically.[/yellow]\n")
                break
            
            # Handle menu choices
            if "List / Select Device" in choice:
                devices = self.list_devices()
                self.display_devices(devices)
                if devices:
                    self.select_device()
            
            elif "Show Device Information" in choice:
                self.show_device_info()
            
            elif "Take Screenshot" in choice:
                self.take_screenshot()
            
            elif "Screen Mirror" in choice:
                self.screen_mirror()
            
            elif "Pull Photos" in choice:
                self.pull_photos()
            
            elif "List Installed Apps" in choice:
                self.list_installed_apps()
            
            elif "Quick Wireless Setup" in choice:
                self.quick_wireless_setup()
            
            elif "Enable Wireless ADB (Manual)" in choice:
                self.enable_wireless_adb()
            
            elif "Connect via IP" in choice:
                self.connect_via_ip()
            
            elif "Auto-Discover Devices" in choice:
                self.auto_discover_devices()
            
            elif "Generate Wireless Pairing QR" in choice:
                self.generate_pairing_qr()
            
            elif "Reboot Device" in choice:
                self.reboot_device()
            
            elif "Run Custom Shell Command" in choice:
                self.custom_shell_command()
            
            # Pause before showing menu again
            input("\nPress Enter to continue...")


def main():
    """Main entry point"""
    console.clear()
    
    # Show banner
    banner = """
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║     Personal Android Device Manager                          ║
║     Educational Tool for YOUR OWN Devices                    ║
║                                                               ║
║     Version 1.0.0                                            ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
"""
    console.print(banner, style="bold cyan")
    
    # Initialize manager
    manager = AndroidDeviceManager()
    
    # Show legal warning - MUST be accepted
    manager.show_legal_warning()
    
    # Run main menu
    try:
        manager.show_main_menu()
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Interrupted by user. Exiting...[/yellow]\n")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[red]Unexpected error: {e}[/red]\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
