# YDLidar Working Setup - Complete Documentation Index

**Project:** YDLidar SDK Integration  
**Date Completed:** May 14, 2026  
**Status:** ✅ **FULLY WORKING AND DOCUMENTED**

---

## 📦 What You Have

### Hardware
- **Device:** YDLidar TX TRIANGLE (Single-Channel MEMS-based LIDAR)
- **Interface:** CP2102 USB-to-UART bridge on `/dev/ttyUSB0`
- **Connection:** Serial @ 115200 baud
- **Output:** 330+ points per scan @ 8.0 Hz

### Software
- **SDK:** YDLidar v1.2.20
- **Language Binding:** Python via SWIG
- **Build System:** CMake
- **Python Version:** 3.14.3 (system default)

### Status
✅ **Hardware Connected**  
✅ **Permissions Fixed**  
✅ **Configuration Tested**  
✅ **Scan Data Verified**  
✅ **Visualization Running**  
✅ **Documentation Complete**

---

## 📍 Key Files Location

### Documentation (READ THESE FIRST)
| File | Purpose | Audience | Time |
|------|---------|----------|------|
| **[QUICK_START.md](QUICK_START.md)** | Get running in 5 minutes | Everyone | 5 min |
| **[WORKING_CONFIGURATION.md](WORKING_CONFIGURATION.md)** | Complete reference guide | Developers | 15 min |
| **[TROUBLESHOOTING_GUIDE.md](TROUBLESHOOTING_GUIDE.md)** | What was tested & why | Engineers | 20 min |

### Code (USE THESE)
| File | Purpose | Status |
|------|---------|--------|
| [sweep_triangle_115200.py](sweep_triangle_115200.py) | **Reference implementation** | ✅ **USE THIS** |
| [python/examples/plot_ydlidar_test.py](python/examples/plot_ydlidar_test.py) | **Real-time visualization UI** | ✅ **UPDATED & RUNNING** |

### Test Scripts (ARCHIVE - Diagnostics Only)
| File | Purpose | Can Delete |
|------|---------|-----------|
| check_lidar_connection.py | Initial permission check | Yes |
| check_baud_sweep.py | Baud rate testing | Yes |
| deep_lidar_sweep.py | Type/config sweep | Yes |
| scan_after_turnon.py | Post-startup verification | Yes |
| sweep_tmini_triangle.py | Tmini config test | Yes |
| sweep_tof_single.py | TOF mode test | Yes |

---

## ⚡ Quick Reference

### The Working Formula
```
Port: /dev/ttyUSB0
Baud: 115200 bps
Type: TYPE_TRIANGLE
SingleChannel: True ← CRITICAL
MotorDTR: True ← ESSENTIAL
SampleRate: 3 (4.5 KHz)
ScanFrequency: 8.0 Hz
Group: uucp
```

### Get Data Right Now
```bash
cd /home/hs32/Documents/Projects/YDLidar-SDK
sg uucp -c "/usr/bin/python3 sweep_triangle_115200.py"
```

### Run Visualization Now
```bash
cd /home/hs32/Documents/Projects/YDLidar-SDK
sg uucp -c "/usr/bin/python3 python/examples/plot_ydlidar_test.py"
```

---

## 🧠 What Was Learned (Why This Works)

### Root Cause Analysis: The Journey

#### **Problem #1: Permission Errors**
- ❌ Issue: `/dev/ttyUSB0` owned by `root:uucp`
- ✅ Solution: Added user to `uucp` group
- 💡 Key: Must use `sg uucp -c` wrapper for all LIDAR scripts

#### **Problem #2: Connection Timeouts**
- ❌ Issue: 230400 baud caused motor not to spin
- ✅ Solution: Changed to 115200 baud (device native speed)
- 💡 Key: Hardware baud rate matching is critical for this USB bridge

#### **Problem #3: No Scan Data**
- ❌ Issue: `doProcessSimple()` returned False with `SingleChannel=False`
- ✅ Solution: Set `SingleChannel=True` (hardware constraint)
- 💡 Key: This LIDAR has one laser/mirror, not an array; flag must match

#### **Problem #4: Motor Won't Start**
- ❌ Issue: `turnOn()` failed with `MotorDTRCtrl=False`
- ✅ Solution: Enabled `MotorDTRCtrl=True`
- 💡 Key: CP2102 DTR signal controls motor relay; firmware requires it

#### **Problem #5: Wrong Device Type**
- ❌ Issue: TYPE_TOF didn't connect at any baud rate
- ✅ Solution: Used TYPE_TRIANGLE
- 💡 Key: Device firmware identifies as TRIANGLE; protocol mismatch otherwise

---

## 📊 Performance Verified

```
Component          Status      Value
─────────────────────────────────────
Connection Time    ✅          2 ms
Startup Time       ✅          1042 ms
Points per Scan    ✅          330 (typical)
Scan Rate          ✅          8.0 Hz
Point Range        ✅          0.05 - 64.0 m
Angular Resolution ✅          ~1.1° (330 points/360°)
Health Status      ✅          Good
Motor Spindle      ✅          Spinning
Data Flow          ✅          Continuous
Checksum Errors    ⚠️          Benign (auto-recovery)
```

---

## 🎯 Use Cases

### Case 1: Just Get Scan Data
**Use:** `sweep_triangle_115200.py`

```bash
sg uucp -c "/usr/bin/python3 sweep_triangle_115200.py"
```
- Simple diagnostics
- Get 15 scan iterations
- Print point data to console

---

### Case 2: Real-Time Visualization
**Use:** `python/examples/plot_ydlidar_test.py`

```bash
sg uucp -c "/usr/bin/python3 python/examples/plot_ydlidar_test.py"
```
- Matplotlib window
- Polar plot of scan data
- Real-time updates (20 FPS)
- Color-coded intensity values

---

### Case 3: Integrate into Your Application
**Use:** Template code from QUICK_START.md

```python
import sys
sys.path.insert(0, '/home/hs32/Documents/Projects/YDLidar-SDK')
import ydlidar

laser = ydlidar.CYdLidar()
# ... set options (see QUICK_START.md)
# ... initialize and get scans
```

Then run:
```bash
sg uucp -c "/usr/bin/python3 your_app.py"
```

---

## ✅ Checklist Before Using

- [ ] User is in `uucp` group: `groups | grep uucp`
- [ ] Device file exists: `ls /dev/ttyUSB0`
- [ ] Device readable: `test -r /dev/ttyUSB0 && echo OK`
- [ ] SDK built: `ls python/examples/ydlidar*.so`
- [ ] Using `sg uucp -c` wrapper
- [ ] Configuration matches WORKING_CONFIGURATION.md

---

## 📚 Documentation Structure

```
YDLidar-SDK/
│
├── 📄 QUICK_START.md                    ← Start here (5 min)
│   └─ Copy-paste ready code & commands
│
├── 📄 WORKING_CONFIGURATION.md          ← Complete reference
│   ├─ All working parameters documented
│   ├─ Performance metrics
│   ├─ Python code template
│   └─ Verification checklist
│
├── 📄 TROUBLESHOOTING_GUIDE.md          ← Why things work/don't
│   ├─ Each issue & solution explained
│   ├─ What was tested & results
│   ├─ Lessons learned
│   └─ Configuration version history
│
├── 🐍 sweep_triangle_115200.py          ← REFERENCE SCRIPT (✅ use)
│   └─ Verified working configuration
│
├── 🎨 python/examples/plot_ydlidar_test.py  ← UPDATED UI (✅ running)
│   └─ Real-time visualization with correct config
│
└── 📋 DIAGNOSTIC_SCRIPTS/               ← Archive
    ├── check_lidar_connection.py
    ├── check_baud_sweep.py
    ├── deep_lidar_sweep.py
    ├── scan_after_turnon.py
    ├── sweep_tmini_triangle.py
    └── sweep_tof_single.py
```

---

## 🚀 Three-Line Summary

1. **LIDAR is connected** on `/dev/ttyUSB0` @ 115200 baud, TYPE_TRIANGLE
2. **Must use `sg uucp`** to access the device (permission requirement)
3. **Use QUICK_START.md** to copy-paste working code immediately

---

## 🔗 Quick Links

- 🚀 **Get Started:** [QUICK_START.md](QUICK_START.md)
- 📖 **Full Reference:** [WORKING_CONFIGURATION.md](WORKING_CONFIGURATION.md)
- 🔧 **Deep Dive:** [TROUBLESHOOTING_GUIDE.md](TROUBLESHOOTING_GUIDE.md)
- 💾 **Working Code:** [sweep_triangle_115200.py](sweep_triangle_115200.py)
- 🎨 **Visualization:** Running on screen now!

---

## 📞 Support References

**SDK Version:** 1.2.20  
**Device:** YDLidar TX TRIANGLE  
**Bridge:** Silicon Labs CP2102  
**Python:** 3.14.3 (system default)  
**OS:** Linux Athena (Arch-based)

**Tested:** May 14, 2026 ✅  
**Status:** Production Ready ✅

---

## 📝 Next Steps

### For New Users:
1. Read [QUICK_START.md](QUICK_START.md) (5 min)
2. Run one of the commands to verify setup works
3. Integrate code from templates

### For Integration:
1. Copy working code from QUICK_START.md
2. Adjust parameters if needed (keep critical flags!)
3. Run under `sg uucp -c`

### For Troubleshooting:
1. Check [TROUBLESHOOTING_GUIDE.md](TROUBLESHOOTING_GUIDE.md)
2. Verify all parameters match WORKING_CONFIGURATION.md
3. Ensure `sg uucp -c` wrapper is used

---

**Created:** May 14, 2026  
**Last Updated:** May 14, 2026  
**Maintenance:** Ensure `sg uucp` is used in all scripts  
**Status:** ✅ **PRODUCTION READY**
