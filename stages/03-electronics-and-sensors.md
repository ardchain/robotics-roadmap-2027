# stage 3: electronics and sensors

what to learn: voltage, current, resistance, pull-ups, i2c, spi, logic levels, and how to read a datasheet. learn to use a multimeter before you need it. every sensor reading is a noisy measurement with a datasheet, so learn to ask how noisy.

free resources:
1. falstad circuit simulator, runs in the browser: https://www.falstad.com/circuit/
2. all about circuits, free textbook: https://www.allaboutcircuits.com/textbook/
3. adafruit guide to the mpu-6050 imu: https://learn.adafruit.com/mpu6050-6-dof-accelerometer-and-gyro
4. wokwi documentation, simulate microcontroller projects in the browser before you wire them: https://docs.wokwi.com/

project: pico 2 + mpu-6050 + vl53l0x on a breadboard. stream accelerometer, gyro and distance over usb serial, and plot tilt angle live in python with your stage 1 toolkit and a complementary or kalman filter. parts: pico 2 $5, mpu-6050 $12.95, vl53l0x $14.95, about $33 plus the breadboard and wires.

time: about 4 weeks.

done when:
- [ ] accelerometer, gyro and distance stream over usb serial from the pico 2
- [ ] the tilt angle plots live and holds steady when the board sits still
- [ ] you can read the noise figure for one sensor off its datasheet and compare it with what you measured

---
[previous: stage 2](02-programming.md) | [all stages](../README.md#the-11-stages) | [next: stage 4](04-motors-and-actuators.md)
