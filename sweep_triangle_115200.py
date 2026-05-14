#!/usr/bin/env python3
import sys
import time
sys.path.insert(0, '/home/hs32/Documents/Projects/YDLidar-SDK')
import ydlidar

PORT = '/dev/ttyUSB0'

freqs = [4.0, 5.0, 6.0, 7.0, 8.0]

for freq in freqs:
    print('\n=== triangle_115200_freq', freq, '===')
    laser = ydlidar.CYdLidar()
    laser.setlidaropt(ydlidar.LidarPropSerialPort, PORT)
    laser.setlidaropt(ydlidar.LidarPropSerialBaudrate, 115200)
    laser.setlidaropt(ydlidar.LidarPropLidarType, ydlidar.TYPE_TRIANGLE)
    laser.setlidaropt(ydlidar.LidarPropDeviceType, ydlidar.YDLIDAR_TYPE_SERIAL)
    laser.setlidaropt(ydlidar.LidarPropSampleRate, 3)
    laser.setlidaropt(ydlidar.LidarPropAbnormalCheckCount, 4)
    laser.setlidaropt(ydlidar.LidarPropFixedResolution, False)
    laser.setlidaropt(ydlidar.LidarPropReversion, False)
    laser.setlidaropt(ydlidar.LidarPropInverted, False)
    laser.setlidaropt(ydlidar.LidarPropAutoReconnect, True)
    laser.setlidaropt(ydlidar.LidarPropSingleChannel, True)
    laser.setlidaropt(ydlidar.LidarPropIntenstiy, False)
    laser.setlidaropt(ydlidar.LidarPropSupportMotorDtrCtrl, True)
    laser.setlidaropt(ydlidar.LidarPropSupportHeartBeat, False)
    laser.setlidaropt(ydlidar.LidarPropMaxAngle, 180.0)
    laser.setlidaropt(ydlidar.LidarPropMinAngle, -180.0)
    laser.setlidaropt(ydlidar.LidarPropMaxRange, 64.0)
    laser.setlidaropt(ydlidar.LidarPropMinRange, 0.05)
    laser.setlidaropt(ydlidar.LidarPropScanFrequency, freq)

    ok = laser.initialize()
    print('initialize =', ok)
    if ok:
        on = laser.turnOn()
        print('turnOn =', on)
        if on:
            scan = ydlidar.LaserScan()
            time.sleep(1.0)
            for i in range(15):
                got = laser.doProcessSimple(scan)
                print('iter', i, 'ok', got, 'npoints', getattr(scan, 'npoints', None), 'scanFreq', getattr(scan, 'scanFreq', None))
                if got and getattr(scan, 'npoints', 0):
                    print('first point', scan.points[0].angle, scan.points[0].range)
                    break
                time.sleep(0.1)
            laser.turnOff()
    laser.disconnecting()
