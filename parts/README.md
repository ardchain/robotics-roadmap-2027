# parts

one set of parts carries you from stage 3 through the stage 10 capstone, so you buy once. prices are from the vendor pages on 2026-12-11, in usd, before shipping and tax. the same data is in [bom.csv](bom.csv).

## core parts

| part | price | qty | first used in stage | link |
| --- | --- | --- | --- | --- |
| raspberry pi pico 2 | $5 | 1 | 3 | [raspberrypi.com](https://www.raspberrypi.com/products/raspberry-pi-pico-2/) |
| adafruit mpu-6050 imu breakout | $12.95 | 1 | 3 | [adafruit](https://www.adafruit.com/product/3886) |
| adafruit vl53l0x time-of-flight sensor | $14.95 | 1 | 3 | [adafruit](https://www.adafruit.com/product/3317) |
| adafruit tb6612 motor driver breakout | $6.95 | 1 | 4 | [adafruit](https://www.adafruit.com/product/2448) |
| tt gearbox motor, 3 to 6 v | $2.95 | 2 | 4 | [adafruit](https://www.adafruit.com/product/3777) |
| tower pro sg92r micro servo | $5.95 | 1 | 7 | [adafruit](https://www.adafruit.com/product/169) |
| **total** | **$51.70** | | | |

the parts are reused in later stages (the pico and imu in stages 5 and 7, the distance sensor in stage 8, everything in the stage 10 capstone).

notes:

- the pico 2 base board has no header pins. the adafruit breakouts come with header pins you solder on yourself, and adafruit says the tb6612 needs light soldering. plan on that, or buy a pico 2 with headers and pre-soldered breakouts.
- the tb6612 needs at least 4.5 v for the motors and does not work well with 3 v. a 4 x aa battery holder with batteries covers it.
- the tb6612 is rated 1.2 a per channel. do not hold a stalled motor for more than a moment.

## not priced here

a breadboard, jumper wires, a 4 x aa battery holder with batteries, a multimeter, soldering supplies, and something to mount everything on (a plate chassis for the stage 10 rover). prices differ by country, so check your local shop.

## optional upgrades

| part | price | for | link |
| --- | --- | --- | --- |
| pololu 50:1 micro metal gearmotor hp 6v with extended motor shaft | $24.95 each | closed-loop speed in stage 4, the self-balancing stretch goal in stage 7. the encoder kit below needs the extended shaft version. stall current is listed at 1.6 a at 6 v, above the tb6612's 1.2 a rating | [pololu](https://www.pololu.com/product/2213) |
| pololu magnetic encoder pair kit, 12 cpr | $9.95 | wheel speed feedback, stage 4 upgrade and the stage 7 stretch goal; needs gearmotors with an extended back shaft | [pololu](https://www.pololu.com/product/3081) |
| adafruit ina219 current sensor | $9.95 | measuring motor current in stage 4 instead of using a meter | [adafruit](https://www.adafruit.com/product/904) |
| second raspberry pi pico 2 | $5 | debug probe for stage 5 | [raspberrypi.com](https://www.raspberrypi.com/products/raspberry-pi-pico-2/) |
| so-101 arm, one arm | $121.94 | stage 9 hardware path | [so-arm100 repo](https://github.com/TheRobotStudio/SO-ARM100) |

the so-101 figure is the repo's own bill of materials: $121.94 for one arm and $229.88 for a leader and follower pair. 3d printed parts are not in that table, and prices vary by region.

if you later want vision on the robot itself, use a raspberry pi single-board computer, which is a different board from the pico. the camera module 3 (12 megapixels, autofocus) starts at $25 ([raspberrypi.com](https://www.raspberrypi.com/products/camera-module-3/)). this repo does not price a raspberry pi 5, because the current 2 gb and 4 gb prices could not be confirmed.
