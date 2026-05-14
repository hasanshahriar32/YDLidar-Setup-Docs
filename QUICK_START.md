# YDLidar Quick Start Guide

**For:** YDLidar TX TRIANGLE Single-Channel Model on CP2102 USB Bridge  
**Status:** ✅ Ready to Use

---

## 🚀 Quick Start (5 Minutes)

### 1. Verify Permissions
```bash
groups | grep uucp
# If uucp doesn't appear, run:
sudo usermod -aG uucp $USER
newgrp uucp
```

### 2. Test Scanning (Command Line)
```bash
cd /home/hs32/Documents/Projects/YDLidar-SDK
sg uucp -c "/usr/bin/python3 sweep_triangle_115200.py"
```

**Expected Output:**
```
=== triangle_115200_freq 8.0 ===
initialize = True
turnOn = True
iter 0 ok True npoints 330 scanFreq 8.0
first point 0.0 1.234
[YDLIDAR] Create thread
...
Successed to check the lidar, elapsed time 787 ms
Lidar has started!
```

✅ If you see this, LIDAR is working!

---

### 3. Run Visualization UI
```bash
sg uucp -c "/usr/bin/python3 python/examples/plot_ydlidar_test.py"
```

**Expected:** Matplotlib window appears with real-time polar plot rotating

---

## 📋 Copy-Paste Ready Code

### Minimal Example (Get Scan Data)
```python
#!/usr/bin/env python3
import sys
import time

# Add SDK path
sys.path.insert(0, '/home/hs32/Documents/Projects/YDLidar-SDK')
import ydlidar

# Create and configure LIDAR
laser = ydlidar.CYdLidar()
laser.setlidaropt(ydlidar.LidarPropSerialPort, '/dev/ttyUSB0')
laser.setlidaropt(ydlidar.LidarPropSerialBaudrate, 115200)
laser.setlidaropt(ydlidar.LidarPropLidarType, ydlidar.TYPE_TRIANGLE)
laser.setlidaropt(ydlidar.LidarPropDeviceType, ydlidar.YDLIDAR_TYPE_SERIAL)
laser.setlidaropt(ydlidar.LidarPropSampleRate, 3)
laser.setlidaropt(ydlidar.LidarPropSingleChannel, True)
laser.setlidaropt(ydlidar.LidarPropSupportMotorDtrCtrl, True)
laser.setlidaropt(ydlidar.LidarPropScanFrequency, 8.0)

# Connect
if not laser.initialize():
    print("Failed to initialize")
    sys.exit(1)

if not laser.turnOn():
    print("Failed to turn on motor")
    laser.disconnecting()
    sys.exit(1)

# Get scans
scan = ydlidar.LaserScan()

try:
    for i in range(10):
        if laser.doProcessSimple(scan):
            print(f"Scan {i}: {scan.points.size()} points")
            # Access first point
            if scan.points.size() > 0:
                p = scan.points[0]
                print(f"  Point 0: angle={p.angle:.1f}°, range={p.range:.3f}m")
        time.sleep(0.1)
finally:
    laser.turnOff()
    laser.disconnecting()
```

**Run it:**
```bash
sg uucp -c "/usr/bin/python3 your_script.py"
```

---

### Full Loop with Error Handling
```python
#!/usr/bin/env python3
import sys
import time

sys.path.insert(0, '/home/hs32/Documents/Projects/YDLidar-SDK')
import ydlidar

def setup_lidar():
    """Configure LIDAR with working parameters"""
    laser = ydlidar.CYdLidar()
    
    config = {
        ydlidar.LidarPropSerialPort: '/dev/ttyUSB0',
        ydlidar.LidarPropSerialBaudrate: 115200,
        ydlidar.LidarPropLidarType: ydlidar.TYPE_TRIANGLE,
        ydlidar.LidarPropDeviceType: ydlidar.YDLIDAR_TYPE_SERIAL,
        ydlidar.LidarPropSampleRate: 3,
        ydlidar.LidarPropSingleChannel: True,
        ydlidar.LidarPropSupportMotorDtrCtrl: True,
        ydlidar.LidarPropScanFrequency: 8.0,
        ydlidar.LidarPropIntenstiy: True,
        ydlidar.LidarPropAutoReconnect: True,
        ydlidar.LidarPropMaxAngle: 180.0,
        ydlidar.LidarPropMinAngle: -180.0,
        ydlidar.LidarPropMaxRange: 64.0,
        ydlidar.LidarPropMinRange: 0.05,
    }
    
    for prop, value in config.items():
        laser.setlidaropt(prop, value)
    
    return laser

def main():
    laser = setup_lidar()
    
    # Initialize and start
    if not laser.initialize():
        print(f"Init failed: {laser.DescribeError()}")
        return False
    
    if not laser.turnOn():
        print(f"Start failed: {laser.DescribeError()}")
        laser.disconnecting()
        return False
    
    print("✅ LIDAR running")
    
    # Scan loop
    scan = ydlidar.LaserScan()
    scan_count = 0
    
    try:
        while True:
            if laser.doProcessSimple(scan):
                scan_count += 1
                points = scan.points.size()
                print(f"Scan #{scan_count}: {points} points, freq={scan.scanFreq:.1f}Hz")
                
                # Optional: process points
                if points > 0:
                    min_range = min(p.range for p in scan.points)
                    max_range = max(p.range for p in scan.points)
                    print(f"  Range: {min_range:.2f}m - {max_range:.2f}m")
            
            time.sleep(0.05)  # 20 Hz processing
    
    except KeyboardInterrupt:
        print("\n✋ Stopping...")
    
    finally:
        laser.turnOff()
        laser.disconnecting()
        print("✅ LIDAR stopped")
    
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
```

---

## ⚙️ Configuration Quick Reference

**These values MUST be used:**

```python
# Hardware
port = '/dev/ttyUSB0'
baud = 115200

# Device Type
type_lidar = ydlidar.TYPE_TRIANGLE
type_device = ydlidar.YDLIDAR_TYPE_SERIAL

# Critical Flags
single_channel = True           # NON-NEGOTIABLE
motor_dtr = True                # NON-NEGOTIABLE

# Sampling
sample_rate = 3                 # Maps to 4.5 KHz
scan_freq = 8.0                 # Hz

# Limits (default working values)
max_angle = 180.0               # degrees
min_angle = -180.0              # degrees
max_range = 64.0                # meters
min_range = 0.05                # meters
```

---

## 🧪 Verify It's Working

**Check 1: Motor Spins**
```bash
sg uucp -c "python3 -c \"
import sys
sys.path.insert(0, '/home/hs32/Documents/Projects/YDLidar-SDK')
import ydlidar, time
l = ydlidar.CYdLidar()
l.setlidaropt(ydlidar.LidarPropSerialPort, '/dev/ttyUSB0')
l.setlidaropt(ydlidar.LidarPropSerialBaudrate, 115200)
l.setlidaropt(ydlidar.LidarPropLidarType, ydlidar.TYPE_TRIANGLE)
l.setlidaropt(ydlidar.LidarPropSingleChannel, True)
l.setlidaropt(ydlidar.LidarPropSupportMotorDtrCtrl, True)
if l.initialize() and l.turnOn():
    time.sleep(2)
    print('✅ Motor spinning!')
    l.turnOff()
l.disconnecting()
\""
```

**Check 2: Getting Scans**
```bash
sg uucp -c "python3 sweep_triangle_115200.py 2>&1 | head -20"
```

Should show points > 0 within first 5 seconds

---

## ❌ Common Issues & Fixes

| Issue | Solution |
|-------|----------|
| "Permission denied" | `sudo usermod -aG uucp $USER && newgrp uucp` |
| "initialize() returns False" | Check `/dev/ttyUSB0` exists: `ls -l /dev/ttyUSB0` |
| "turnOn() returns False" | Baud mismatch; must use 115200 |
| "doProcessSimple() always False" | Check `SingleChannel = True` |
| "No points received" | Verify `MotorDTRCtrl = True` |
| TypeError: points access fails | Use `.size()` method: `scan.points.size()` |

---

## 📚 Documentation

- **Full Details:** [WORKING_CONFIGURATION.md](WORKING_CONFIGURATION.md)
- **Troubleshooting:** [TROUBLESHOOTING_GUIDE.md](TROUBLESHOOTING_GUIDE.md)
- **Reference Script:** [sweep_triangle_115200.py](sweep_triangle_115200.py)
- **UI Example:** [python/examples/plot_ydlidar_test.py](python/examples/plot_ydlidar_test.py)

---

## 🎯 In One Command

### Just test it works:
```bash
cd /home/hs32/Documents/Projects/YDLidar-SDK && \
sg uucp -c "/usr/bin/python3 sweep_triangle_115200.py" && \
echo "✅ LIDAR is working!"
```

### Run the visualization:
```bash
cd /home/hs32/Documents/Projects/YDLidar-SDK && \
sg uucp -c "/usr/bin/python3 python/examples/plot_ydlidar_test.py"
```

---

**Version:** 1.0  
**Date:** May 14, 2026  
**Status:** ✅ Tested on YDLidar TX TRIANGLE model
