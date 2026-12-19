#!/usr/bin/env python3
"""
Installation Verification Script
Checks if all prerequisites are properly installed
"""

import sys
import subprocess
import os
from typing import Tuple, List

# ANSI color codes
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
CYAN = '\033[96m'
RESET = '\033[0m'
BOLD = '\033[1m'

def print_header(text: str):
    """Print a formatted header"""
    print(f"\n{BOLD}{CYAN}{'='*60}{RESET}")
    print(f"{BOLD}{CYAN}{text:^60}{RESET}")
    print(f"{BOLD}{CYAN}{'='*60}{RESET}\n")

def print_check(name: str, passed: bool, details: str = ""):
    """Print a check result"""
    status = f"{GREEN}✓{RESET}" if passed else f"{RED}✗{RESET}"
    print(f"{status} {name:.<50} {details}")

def check_python() -> Tuple[bool, str]:
    """Check Python version"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        return True, f"Python {version.major}.{version.minor}.{version.micro}"
    return False, f"Python {version.major}.{version.minor}.{version.micro} (requires 3.9+)"

def check_command(cmd: str, version_arg: str = "--version") -> Tuple[bool, str]:
    """Check if a command exists and get its version"""
    try:
        result = subprocess.run(
            [cmd, version_arg],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            # Get first line of output
            version = result.stdout.split('\n')[0] if result.stdout else result.stderr.split('\n')[0]
            return True, version[:50]  # Limit length
        return False, "Not working properly"
    except FileNotFoundError:
        return False, "Not installed"
    except Exception as e:
        return False, f"Error: {str(e)[:30]}"

def check_python_package(package: str) -> Tuple[bool, str]:
    """Check if a Python package is installed"""
    try:
        # Try importing the package
        result = subprocess.run(
            [sys.executable, "-c", f"import {package}"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            # Try to get version
            version_result = subprocess.run(
                [sys.executable, "-c", 
                 f"import {package}; print(getattr({package}, '__version__', 'installed'))"],
                capture_output=True,
                text=True,
                timeout=5
            )
            version = version_result.stdout.strip() if version_result.returncode == 0 else "installed"
            return True, f"{version}" if version != "installed" else "Installed"
        return False, "Not installed"
    except Exception as e:
        return False, f"Error: {str(e)[:20]}"

def check_file(filepath: str) -> Tuple[bool, str]:
    """Check if a file exists"""
    if os.path.isfile(filepath):
        size = os.path.getsize(filepath)
        return True, f"{size} bytes"
    return False, "Missing"

def main():
    """Run all checks"""
    print_header("Personal Android Device Manager")
    print_header("Installation Verification")
    
    checks_passed = 0
    checks_total = 0
    
    # Check Python
    print(f"\n{BOLD}Python Environment{RESET}")
    checks_total += 1
    passed, details = check_python()
    checks_passed += passed
    print_check("Python Version", passed, details)
    
    # Check Python packages
    print(f"\n{BOLD}Python Dependencies{RESET}")
    packages = {
        'rich': 'Rich CLI',
        'adbutils': 'ADB Utils',
        'qrcode': 'QR Code',
        'PIL': 'Pillow (PIL)',
        'questionary': 'Questionary',
        'requests': 'Requests',
        'tabulate': 'Tabulate'
    }
    
    for pkg, name in packages.items():
        checks_total += 1
        passed, details = check_python_package(pkg)
        checks_passed += passed
        print_check(name, passed, details)
    
    # Check external tools
    print(f"\n{BOLD}External Tools{RESET}")
    checks_total += 1
    passed, details = check_command('adb', 'version')
    checks_passed += passed
    print_check("ADB (Android Debug Bridge)", passed, details)
    if not passed:
        print(f"  {YELLOW}→ Install: sudo apt-get install android-tools-adb{RESET}")
    
    checks_total += 1
    passed, details = check_command('scrcpy', '--version')
    checks_passed += passed
    status = "Installed" if passed else "Optional"
    print_check(f"scrcpy (Screen Mirror) [{status}]", True, details if passed else "Not installed")
    if not passed:
        print(f"  {CYAN}→ Optional: sudo apt-get install scrcpy{RESET}")
    
    # Check project files
    print(f"\n{BOLD}Project Files{RESET}")
    files = [
        ('main.py', 'Main Application'),
        ('requirements.txt', 'Requirements'),
        ('README.md', 'Documentation'),
        ('LICENSE', 'License'),
        ('setup.sh', 'Setup Script')
    ]
    
    for filepath, name in files:
        checks_total += 1
        passed, details = check_file(filepath)
        checks_passed += passed
        print_check(name, passed, details)
    
    # Summary
    print(f"\n{BOLD}Summary{RESET}")
    percentage = (checks_passed / checks_total) * 100
    print(f"  Checks Passed: {checks_passed}/{checks_total} ({percentage:.1f}%)")
    
    if checks_passed == checks_total:
        print(f"\n{GREEN}{BOLD}✓ All checks passed! You're ready to use the tool.{RESET}")
        print(f"\n{CYAN}Next steps:{RESET}")
        print(f"  1. Connect your Android device via USB")
        print(f"  2. Enable Developer Options and USB Debugging")
        print(f"  3. Run: {BOLD}python3 main.py{RESET}")
        return 0
    elif checks_passed >= checks_total - 2:
        print(f"\n{YELLOW}{BOLD}⚠ Almost ready! Please install missing components.{RESET}")
        return 1
    else:
        print(f"\n{RED}{BOLD}✗ Several components are missing. Please run setup.sh or install manually.{RESET}")
        return 2

if __name__ == "__main__":
    try:
        exit_code = main()
        print()  # Extra line for readability
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print(f"\n\n{YELLOW}Interrupted by user.{RESET}\n")
        sys.exit(130)
    except Exception as e:
        print(f"\n{RED}Error: {e}{RESET}\n")
        sys.exit(1)
