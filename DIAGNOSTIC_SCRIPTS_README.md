# Diagnostic Test Scripts - Archive

**Purpose:** These scripts were created during troubleshooting to identify the correct LIDAR configuration.

**Status:** ✅ Testing complete - diagnosis found working configuration

**Recommendation:** Can be archived or deleted (diagnostic use only)

---

## Test Scripts Summary

### check_lidar_connection.py
- **Date:** Early troubleshooting phase
- **Purpose:** Initial connection test and permission diagnosis
- **Result:** Identified `/dev/ttyUSB0` permission issue with uucp group
- **Status:** ✅ Used (helped identify permission fix)

### check_baud_sweep.py
- **Date:** Early phase
- **Purpose:** Tested 4 different baud rates (9600, 115200, 230400, 512000)
- **Result:** 115200 was only stable rate
- **Status:** ✅ Used (identified correct baud rate)

### deep_lidar_sweep.py
- **Date:** Middle phase
- **Purpose:** Tested combination of lidar types with various motor/heartbeat flags
- **Result:** Helped narrow down that TYPE_TRIANGLE + motor DTR control needed
- **Status:** ✅ Used (contributed to configuration discovery)

### scan_after_turnon.py
- **Date:** Middle phase
- **Purpose:** Verified scan loop after successful turnOn
- **Result:** Confirmed scans arrive with correct settings
- **Status:** ✅ Used (verification step)

### sweep_tmini_triangle.py
- **Date:** Late phase
- **Purpose:** Tested Tmini-style configurations
- **Result:** Not applicable to TX TRIANGLE model
- **Status:** ⚠️ Alternative tested (kept for reference)

### sweep_tof_single.py
- **Date:** Late phase
- **Purpose:** Last attempt with TYPE_TOF at 512k baud
- **Result:** Failed - wrong device type
- **Status:** ⚠️ Dead-end configuration (kept for reference)

### sweep_triangle_115200.py
- **Date:** Final phase
- **Purpose:** **FINAL SUCCESSFUL CONFIGURATION TEST**
- **Result:** ✅ **THE WORKING FORMULA**
- **Status:** ✅ KEEP THIS - Use as reference implementation

---

## Archive Recommendation

### Keep:
- ✅ `sweep_triangle_115200.py` - Reference implementation

### Can Archive/Delete:
- `check_lidar_connection.py` - Diagnostic only
- `check_baud_sweep.py` - Diagnostic only
- `deep_lidar_sweep.py` - Diagnostic only
- `scan_after_turnon.py` - Diagnostic only
- `sweep_tmini_triangle.py` - Tested alternative
- `sweep_tof_single.py` - Tested dead-end

---

## What We Learned From Testing

| Script | Key Finding |
|--------|-------------|
| check_lidar_connection.py | Permission issue: `/dev/ttyUSB0` needs uucp group |
| check_baud_sweep.py | Baud rate critical: 115200 only stable |
| deep_lidar_sweep.py | Motor DTR control essential for startup |
| scan_after_turnon.py | Scans verify working when config correct |
| sweep_tmini_triangle.py | Tmini settings not applicable here |
| sweep_tof_single.py | TOF device type doesn't work on this hardware |
| **sweep_triangle_115200.py** | **✅ WORKING: 115200 + TYPE_TRIANGLE + SingleChannel + DTR** |

---

## If You Need to Debug

Use `sweep_triangle_115200.py` as the reference:
```bash
cd /home/hs32/Documents/Projects/YDLidar-SDK
sg uucp -c "/usr/bin/python3 sweep_triangle_115200.py"
```

If this works, your system is configured correctly.

---

**Testing Complete:** May 14, 2026  
**Final Configuration:** ✅ FOUND AND DOCUMENTED  
**Status:** Ready for production use
