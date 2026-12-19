# Personal Android Device Manager

## ⚠️ CRITICAL LEGAL AND ETHICAL NOTICE ⚠️

**READ THIS CAREFULLY BEFORE USING THIS TOOL**

### Legal Requirements and Restrictions

This tool is designed **EXCLUSIVELY** for managing **YOUR OWN** personal Android devices. By using this software, you agree to the following terms:

1. ✅ **ONLY** use this tool on Android devices that you **personally own** and have **full legal authority** to access and manage
2. ✅ You **MUST** have **physical access** to the device for initial setup
3. ✅ The device owner **MUST** explicitly enable Developer Options and USB/Wireless Debugging
4. ✅ All operations require explicit permission prompts on the Android device itself
5. ❌ **NEVER** use this tool on any device without the owner's explicit knowledge and consent
6. ❌ Using this tool to access, monitor, or control devices you do not own is **ILLEGAL** and may constitute:
   - Unauthorized computer access
   - Wiretapping
   - Privacy violations
   - Other criminal offenses

### Legal Disclaimer

**THE AUTHORS AND CONTRIBUTORS OF THIS SOFTWARE ARE NOT RESPONSIBLE FOR ANY MISUSE.**

Unauthorized access to computer systems and mobile devices is a serious crime in virtually all jurisdictions. Penalties may include:
- Heavy fines
- Criminal prosecution
- Imprisonment
- Civil liability

**This tool does NOT bypass any Android security measures and requires explicit user interaction on the target device for all sensitive operations.**

---

## What This Tool Does

Personal Android Device Manager is an **educational** command-line interface (CLI) tool that provides a convenient menu-driven interface for common Android Debug Bridge (ADB) operations. It helps device owners:

- Connect to their Android devices over USB or Wi-Fi
- View device information (model, Android version, battery status)
- Take screenshots (with user permission)
- Mirror the device screen (using scrcpy)
- Pull photos and files (with file access permission)
- Manage apps and processes
- Run safe debugging commands

**All features use official Android debugging protocols and require proper Android permissions.**

---

## Features

### Connection Management
- ✅ List all ADB-connected devices
- ✅ Enable wireless ADB connection (Android 11+)
- ✅ Connect to device via IP address
- ✅ Generate QR code for wireless debugging pairing

### Device Information
- ✅ Display device model, manufacturer, Android version
- ✅ Show battery level and charging status
- ✅ Display storage information
- ✅ Show network information

### Screen & Media
- ✅ Take screenshot (requires user approval on device)
- ✅ Screen mirroring via scrcpy (requires scrcpy installation)
- ✅ Record screen (requires user approval)
- ✅ Pull photos from DCIM folder

### Device Management
- ✅ List installed apps
- ✅ List running processes
- ✅ Reboot device (with confirmation)
- ✅ Run custom ADB shell commands (advanced users)

---

## Prerequisites

### On Your Computer

1. **Python 3.9 or higher**
   ```bash
   python3 --version
   ```

2. **ADB (Android Debug Bridge)**
   - **Linux/Ubuntu:**
     ```bash
     sudo apt-get update
     sudo apt-get install android-tools-adb android-tools-fastboot
     ```
   - **macOS:**
     ```bash
     brew install android-platform-tools
     ```
   - **Windows:**
     Download from [Android SDK Platform Tools](https://developer.android.com/studio/releases/platform-tools)

3. **scrcpy (Optional, for screen mirroring)**
   - **Linux/Ubuntu:**
     ```bash
     sudo apt-get install scrcpy
     ```
   - **macOS:**
     ```bash
     brew install scrcpy
     ```
   - **Windows:**
     Download from [scrcpy releases](https://github.com/Genymobile/scrcpy/releases)

4. Verify ADB installation:
   ```bash
   adb version
   ```

### On Your Android Device

1. **Enable Developer Options:**
   - Go to Settings → About Phone
   - Tap "Build Number" 7 times
   - You'll see a message: "You are now a developer!"

2. **Enable USB Debugging:**
   - Go to Settings → System → Developer Options
   - Enable "USB Debugging"
   - **Important:** You will see a permission prompt on your device - accept it

3. **For Wireless Connection (Optional):**
   - Android 11+: Enable "Wireless Debugging" in Developer Options
   - Android 10 and below: Must connect via USB first, then enable TCP/IP mode

---

## Installation

1. Clone or download this repository:
   ```bash
   git clone <repository-url>
   cd personal-tools-K
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Verify ADB is in your PATH:
   ```bash
   adb devices
   ```

---

## Usage

### First Time Setup (USB Connection)

1. Connect your Android device to your computer via USB cable

2. On your Android device, you will see a permission dialog:
   ```
   Allow USB debugging?
   The computer's RSA key fingerprint is:
   XX:XX:XX:XX:XX:...
   ```
   ✅ **Check "Always allow from this computer"**
   ✅ **Tap "Allow"**

3. Run the tool:
   ```bash
   python main.py
   ```

4. You should see your device listed

### Wireless Connection (Android 11+)

1. Ensure your Android device and computer are on the same Wi-Fi network

2. On your Android device:
   - Go to Settings → Developer Options → Wireless Debugging
   - Tap "Wireless Debugging" to enable it
   - Tap "Pair device with pairing code"
   - Note the IP address, port, and pairing code

3. Run the tool and choose the wireless pairing option

4. Enter the pairing code when prompted

### Wireless Connection (Android 10 and below)

1. Connect via USB first (see First Time Setup)

2. Run the tool and choose "Enable Wireless ADB"

3. Note the device's IP address (shown in the tool)

4. Disconnect USB cable

5. Run the tool again and choose "Connect to Device via IP"

---

## Important Security Notes

### What This Tool Does NOT Do

- ❌ Does NOT bypass Android lock screens
- ❌ Does NOT install apps silently (all app installations show Android's install prompt)
- ❌ Does NOT hide its presence
- ❌ Does NOT intercept calls, SMS, or messages without explicit user action
- ❌ Does NOT access camera/microphone without Android's permission dialogs
- ❌ Does NOT extract passwords or credentials
- ❌ Does NOT persist after device reboot without re-authorization

### What Android Security Measures Remain Active

- ✅ All Android permission dialogs still appear for sensitive operations
- ✅ Device PIN/password/fingerprint still required for locked devices
- ✅ USB debugging authorization required (with RSA key verification)
- ✅ File access permissions enforced by Android
- ✅ App installation requires user confirmation
- ✅ ADB connection requires physical device interaction for initial setup

### When to Be Suspicious

If someone asks you to:
- Enable USB/Wireless debugging and then leave your phone with them
- Install this tool and give them your device IP address
- Keep developer options enabled after they "fix" your phone
- Grant them remote access "for troubleshooting"

**🚨 They may be attempting unauthorized access. Never enable debugging features at someone else's request unless you fully trust them and understand why.**

---

## Troubleshooting

### Device Not Detected

1. Ensure USB debugging is enabled on the device
2. Check the USB cable (try a different one, some cables are charge-only)
3. Try a different USB port on your computer
4. Check for permission dialog on the device
5. Run: `adb kill-server && adb start-server`

### Wireless Connection Issues

1. Ensure both devices are on the same Wi-Fi network
2. Check that Wireless Debugging is enabled on the Android device
3. Some routers block device-to-device communication (check router settings)
4. Try disabling and re-enabling Wireless Debugging on the device
5. Firewall or antivirus software may block ADB connections

### Permission Denied Errors

- Most operations require specific Android permissions
- Accept all permission dialogs that appear on your device
- Some features require enabling permissions in Settings → Apps → Permissions

---

## Educational Purpose

This project is intended to help users:
- Learn about Android debugging tools
- Understand Android security model
- Practice Python programming
- Explore device management automation
- Understand the importance of security permissions

**Educational use includes:**
- Testing on your own devices
- Learning about ADB protocol
- Understanding mobile security
- Creating personal backup solutions
- Developing automation scripts for your workflow

**This tool is NOT intended for:**
- Monitoring other people
- Parental control (use proper parental control apps instead)
- Employee monitoring (illegal without consent in most jurisdictions)
- Relationship surveillance (illegal and unethical)
- Any form of unauthorized access

---

## Contributing

Contributions are welcome! However, all contributions must:
1. Maintain ethical guidelines
2. Not add features designed to hide the tool's presence
3. Not bypass Android security measures
4. Include appropriate warnings for sensitive operations
5. Be transparent about their functionality

---

## License

This project is licensed under the MIT License with additional ethical use restrictions.

**Additional Ethical Use Clause:**

By using, copying, modifying, or distributing this software, you explicitly agree:
- To use this software ONLY on devices you legally own or have explicit written authorization to access
- That you will NOT use this software for any illegal purpose
- That you understand unauthorized access to computer systems is a crime
- That the authors bear no responsibility for your misuse of this software

Violation of these terms may result in legal action and will be considered a violation of the software license.

---

## Acknowledgments

- Android Debug Bridge (ADB) - Google/Android Open Source Project
- scrcpy - Genymobile
- Python adbutils library
- Rich library for beautiful CLI interfaces

---

## Contact & Reporting Abuse

If you become aware of someone misusing this tool, please:
1. Contact local law enforcement
2. Report to the repository maintainers
3. Document evidence of misuse

**Remember: Unauthorized access to devices is a crime. Use this tool responsibly and ethically.**

---

## Version History

- **v1.0.0** - Initial release with core ADB functionality and strong ethical guidelines

---

**By proceeding to use this software, you acknowledge that you have read, understood, and agree to abide by all warnings, restrictions, and legal requirements stated in this document.**