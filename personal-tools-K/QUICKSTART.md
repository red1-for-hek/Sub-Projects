# Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### Step 1: Install Dependencies

```bash
# Install Python dependencies
pip install -r requirements.txt

# Verify ADB is installed
adb version
```

If ADB is not installed:
- **Linux**: `sudo apt-get install android-tools-adb`
- **macOS**: `brew install android-platform-tools`
- **Windows**: Download from [Android Developers](https://developer.android.com/studio/releases/platform-tools)

### Step 2: Prepare Your Android Device

1. **Enable Developer Options:**
   - Go to Settings → About Phone
   - Tap "Build Number" 7 times rapidly
   - You'll see: "You are now a developer!"

2. **Enable USB Debugging:**
   - Go to Settings → System → Developer Options
   - Toggle "USB Debugging" ON
   - Keep the Developer Options screen open

### Step 3: Connect Your Device

```bash
# Connect your Android device via USB cable
# On your device, accept the "Allow USB debugging?" prompt
# Check "Always allow from this computer" ✓

# Verify connection
adb devices
```

You should see your device listed!

### Step 4: Run the Tool

```bash
python main.py
```

**Important:** You MUST accept the legal terms to proceed.

### Step 5: Explore Features

Use the interactive menu to:
- 📱 View device information
- 📸 Take screenshots
- 📁 Pull photos
- 🖥️ Mirror your screen
- And more!

---

## 📶 Wireless Connection (No USB Cable)

### Method 1: Android 11+ (Recommended)

1. On your Android:
   - Settings → Developer Options → Wireless Debugging
   - Enable "Wireless Debugging"
   - Tap "Pair device with pairing code"

2. Run the tool:
   ```bash
   python main.py
   ```
   - Choose "Generate Wireless Pairing QR"
   - Enter the pairing information shown on your device

3. Done! Your device is now connected wirelessly.

### Method 2: Android 10 and Below

1. First, connect via USB
2. Run the tool and choose "Enable Wireless ADB"
3. Note your device's IP address (shown in the tool)
4. Disconnect USB cable
5. Choose "Connect via IP Address"
6. Enter the IP address

---

## 🎯 Common Use Cases

### Take a Screenshot
```
1. Run main.py
2. Select your device
3. Choose "📸 Take Screenshot"
4. Screenshot saved locally!
```

### Mirror Your Screen
```
1. Install scrcpy: sudo apt-get install scrcpy
2. Run main.py
3. Choose "🖥️ Screen Mirror (scrcpy)"
4. Your phone screen appears in a window!
```

### Backup Photos
```
1. Run main.py
2. Choose "📁 Pull Photos from Device"
3. Photos copied to local folder
```

---

## ⚠️ Remember

- ✅ Only use on YOUR OWN devices
- ✅ Accept permission dialogs on your phone
- ✅ Keep physical access to your device
- ❌ Never use on devices you don't own
- ❌ Never enable debugging for strangers

---

## 🆘 Troubleshooting

**"Device not found"**
- Check USB cable (try a different one)
- Accept permission dialog on device
- Run: `adb kill-server && adb start-server`

**"Permission denied"**
- Accept permission prompts on your Android device
- Check Settings → Apps → Permissions

**"Wireless connection fails"**
- Ensure same Wi-Fi network
- Check router allows device-to-device communication
- Try disabling/enabling Wireless Debugging

---

## 🔒 Security Tips

1. **Disable USB Debugging** when not using this tool
2. **Never** leave debugging enabled on public Wi-Fi
3. **Don't** give your device to others with debugging enabled
4. **Always** revoke wireless debugging after use
5. **Check** authorized computers in Developer Options

To disable:
- Settings → Developer Options → USB Debugging (OFF)
- Settings → Developer Options → Wireless Debugging (OFF)

---

## 📚 Learn More

- [Android ADB Documentation](https://developer.android.com/studio/command-line/adb)
- [scrcpy GitHub](https://github.com/Genymobile/scrcpy)
- [Android Security Tips](https://developer.android.com/privacy-and-security)

---

**Ready to start? Run `python main.py` now! 🚀**
