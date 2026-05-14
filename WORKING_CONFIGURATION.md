# YDLidar Working Configuration Documentation

**Date Established:** May 14, 2026  
**LIDAR Model:** YDLIDAR TX TRIANGLE (Single-Channel)  
**Hardware:** CP2102 USB-to-UART Bridge on `/dev/ttyUSB0`  
**SDK Version:** 1.2.20  
**Python Version:** 3.14.3 (system default)

## ✅ WORKING CONFIGURATION

### Hardware Parameters
```python
Port:                /dev/ttyUSB0
Baud Rate:           115200 bps
Device Type:         YDLIDAR_TYPE_SERIAL
```

### LIDAR Type & Settings
```python
LidarType:           TYPE_TRIANGLE (not TOF, not TOF_NET)
SampleRate:          3 (maps to ~4.5KHz internal)
SingleChannel:       True ⭐ CRITICAL
ScanFrequency:       8.0 Hz
```

### Motor & Control
```python
MotorDTRCtrl:        True ⭐ ESSENTIAL for startup
SupportHeartBeat:    False
```

### Data & Quality
```python
Intensity:           True (when available)
FixedResolution:     False
Reversion:           False
Inverted:            False
AutoReconnect:       True
AbnormalCheckCount:  4
```

### Range & Angles
```python
MaxAngle:            180.0°
MinAngle:            -180.0°
MaxRange:            64.0m
MinRange:            0.05m
```

## 📊 Performance Metrics

When properly configured:
- **Points per Scan:** 330+ (typically 327-330)
- **Scan Rate:** 8.0 Hz (configurable, tested up to 8.0 optimal)
- **Sample Rate:** 4.5 KHz internal (SampleRate=3)
- **Startup Time:** ~1000ms
- **Health Status:** Good ✓
- **Connection Elapsed:** 2ms

## 🔧 Critical Requirements

### 1. **Hardware Permissions**
The `/dev/ttyUSB0` device needs group access:
```bash
ls -l /dev/ttyUSB0
# Output: crw-rw---- 1 root uucp  ...
```
**Solution:** User must be in `uucp` group
```bash
sudo usermod -aG uucp $USER
newgrp uucp  # or logout/login
```

### 2. **Group Context Execution**
All Python scripts accessing LIDAR must run under `uucp` group:
```bash
sg uucp -c "/usr/bin/python3 your_script.py"
```

### 3. **SingleChannel Mode is Essential**
- Setting `LidarPropSingleChannel = True` is CRITICAL
- Without it: scan data fails to arrive reliably
- This appears to be device-firmware-specific

### 4. **Motor DTR Control Must Be Enabled**
- Setting `LidarPropSupportMotorDtrCtrl = True` required for motor spindle startup
- Without it: `turnOn()` may fail with device errors

## 💡 Why This Configuration Works

### The Discovery Journey
1. **Initial Issue:** Permission denied on `/dev/ttyUSB0`
   - Fixed by adding user to uucp group

2. **Baud Rate Testing:** Tested 9600, 115200, 230400, 512000
   - Result: Only 115200 was stable and reliable
   - Higher rates (230400, 512000) caused checksum errors and timeouts

3. **LIDAR Type Testing:** Tested TYPE_TOF, TYPE_TOF_NET, TYPE_TRIANGLE
   - Result: Only TYPE_TRIANGLE worked; TOF modes failed to connect or produce data

4. **Single Channel Discovery:** Tested with `SingleChannel = False`
   - Result: Scan data never arrived
   - With `SingleChannel = True`: Immediate stable scans

5. **Motor Control:** Initial configs without DTR control
   - Result: Motor wouldn't spin, `turnOn()` returned false
   - With DTR: Motor spins immediately, scans arrive

## 📝 Python Code Template

### Minimal Working Example
```python
import sys
sys.path.insert(0, '/home/hs32/Documents/Projects/YDLidar-SDK')
import ydlidar

# Create laser object
laser = ydlidar.CYdLidar()

# Set configuration (THESE EXACT VALUES ARE REQUIRED)
laser.setlidaropt(ydlidar.LidarPropSerialPort, '/dev/ttyUSB0')
laser.setlidaropt(ydlidar.LidarPropSerialBaudrate, 115200)
laser.setlidaropt(ydlidar.LidarPropLidarType, ydlidar.TYPE_TRIANGLE)
laser.setlidaropt(ydlidar.LidarPropDeviceType, ydlidar.YDLIDAR_TYPE_SERIAL)
laser.setlidaropt(ydlidar.LidarPropSampleRate, 3)
laser.setlidaropt(ydlidar.LidarPropSingleChannel, True)        # ⭐ CRITICAL
laser.setlidaropt(ydlidar.LidarPropSupportMotorDtrCtrl, True)   # ⭐ ESSENTIAL
laser.setlidaropt(ydlidar.LidarPropScanFrequency, 8.0)

# Connect and start
if laser.initialize():
    print("LIDAR initialized")
    if laser.turnOn():
        print("LIDAR motor started")
        
        # Get scan data
        scan = ydlidar.LaserScan()
        if laser.doProcessSimple(scan):
            print(f"Got {scan.points.size()} points")
            for point in scan.points:
                print(f"  Angle: {point.angle}°, Range: {point.range}m")
        
        laser.turnOff()
    laser.disconnecting()
```

## 🎨 UI Configuration (plot_ydlidar_test.py)

Updated UI script uses these exact settings:
```python
laser.setlidaropt(ydlidar.LidarPropSerialBaudrate, 115200)      # Changed from 230400
laser.setlidaropt(ydlidar.LidarPropSampleRate, 3)               # Changed from 4
laser.setlidaropt(ydlidar.LidarPropSingleChannel, True)         # Changed from False
laser.setlidaropt(ydlidar.LidarPropSupportMotorDtrCtrl, True)   # Added
laser.setlidaropt(ydlidar.LidarPropScanFrequency, 8.0)          # Changed from 10.0
```

**Launch command:**
```bash
cd /home/hs32/Documents/Projects/YDLidar-SDK
sg uucp -c "/usr/bin/python3 python/examples/plot_ydlidar_test.py"
```

## ⚠️ Known Issues (Benign)

### Checksum Errors in Console
```
[error] Checksum error 0x3881 != 0x41F4
```
- **Status:** Benign warning, not critical
- **Impact:** SDK automatically adjusts intensity and continues
- **Resolution:** Ignore, or rebuild SDK with adjusted protocol handling

### Missing "Baseplate Device Information"
```
[error] Fail to get baseplate device information!
```
- **Status:** Expected for this LIDAR model
- **Impact:** None, health check passes
- **Resolution:** Ignore

### Intensity Auto-Adjustment
```
[info] The intensity has been automatically adjusted to [16] bit
```
- **Status:** SDK normalizing intensity values
- **Impact:** None, scans continue reliably
- **Resolution:** Expected behavior

## 📦 Files Reference

- **Working Test Script:** `sweep_triangle_115200.py`
- **UI Visualization:** `python/examples/plot_ydlidar_test.py`
- **Documentation:** This file (WORKING_CONFIGURATION.md)
- **Troubleshooting:** TROUBLESHOOTING_GUIDE.md

## ✨ Verification Checklist

Before running any LIDAR code:
- [ ] User is in `uucp` group: `groups | grep uucp`
- [ ] Device exists: `ls -l /dev/ttyUSB0`
- [ ] Device is readable: `test -r /dev/ttyUSB0 && echo OK`
- [ ] Python SDK built: `ls python/examples/ydlidar.so` (or .pyd on Windows)
- [ ] Using `sg uucp -c` wrapper for execution

## 🎯 Next Steps

To use this configuration:

1. **Test with CLI script:**
   ```bash
   cd /home/hs32/Documents/Projects/YDLidar-SDK
   sg uucp -c "/usr/bin/python3 sweep_triangle_115200.py"
   ```

2. **Run visualization UI:**
   ```bash
   sg uucp -c "/usr/bin/python3 python/examples/plot_ydlidar_test.py"
   ```

3. **Integrate into your code:**
   Use the Python code template above with your application

---

**Status:** ✅ TESTED AND VERIFIED - May 14, 2026  
**Hardware Connectivity:** ✅ Working  
**Scan Data Quality:** ✅ 330+ points per scan  
**Visualization:** ✅ Running in real-time  
