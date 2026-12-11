# sources and verification log

checked 2026-12-11.

method: every link in this repo was opened on 2026-12-11. some sites refuse command-line clients (bls.gov, raspberrypi.com, slamtec.com, incompleteideas.net) and were opened with a normal page fetch instead. prices were read from the vendor product pages.

## hook numbers
- cmu tuition 2026-27, scs ph.d. rate $52,000 per academic year ($26,000 per semester): https://www.cmu.edu/sfs/tuition/graduate/scs.html (the page also shows scs master's rate $62,200, which the ms in robotics does not use)
- the ms in robotics follows the scs ph.d. tuition rate, no scholarships or fellowships from the robotics institute: https://www.ri.cmu.edu/education/graduate/msr/tuition
- program length, typically two full academic years: https://www.ri.cmu.edu/education/graduate/msr/
- "core electronics about $52" = $51.70, vendor pages dec 11 2026, before shipping:
  - raspberry pi pico 2, "available now from $5": https://www.raspberrypi.com/products/raspberry-pi-pico-2/ 
  - adafruit mpu-6050 $12.95: https://www.adafruit.com/product/3886
  - adafruit vl53l0x $14.95: https://www.adafruit.com/product/3317
  - adafruit tb6612 $6.95: https://www.adafruit.com/product/2448
  - adafruit tt gearbox motor $2.95 x2 = $5.90: https://www.adafruit.com/product/3777
  - adafruit sg92r micro servo $5.95: https://www.adafruit.com/product/169
- optional parts: pololu 50:1 micro metal gearmotor hp 6v with extended motor shaft $24.95, stall 1.6 a at 6 v https://www.pololu.com/product/2213 (the non-extended version, product 998, is $23.95 but the encoder kit needs the extended back shaft) ; pololu magnetic encoder pair kit $9.95 https://www.pololu.com/product/3081 ; adafruit ina219 $9.95 https://www.adafruit.com/product/904
- so-101 arm: repo bom $229.88 for leader and follower, $121.94 for one arm, prices vary by region, 3d printed parts not in the table: https://github.com/TheRobotStudio/SO-ARM100 (readme tables "parts for two arms" and "parts for one arm")

## electrical specs quoted in the stage text
- tb6612: 1.2 a per channel, motor voltage from 4.5 v up to 13.5 v, does not work well for 3 v motors: https://www.adafruit.com/product/2448
- tt gearbox motor 3 to 6 vdc: https://www.adafruit.com/product/3777
- pololu encoder kit needs the extended back shaft version: https://www.pololu.com/product/3081
- micro-ros: https://micro.ros.org/

## job market
- bls ooh, electrical and electronics engineers: median pay 2025 $125,040; electrical engineers $120,630; electronics engineers except computer $130,220; 297,900 jobs in 2025; 8% growth 2025 to 2035; bachelor's degree typical, employers value internships: https://www.bls.gov/ooh/architecture-and-engineering/electrical-and-electronics-engineers.htm
- bls has no separate robotics engineer occupation. o*net 17-2199.08 robotics engineers uses "engineers, all other" data: median wage 2025 $122,930, employment 166,700: https://www.onetonline.org/link/summary/17-2199.08
- company job boards pulled 2026-12-11 via their public json apis:
  - figure (greenhouse, board figureai): 111 postings, https://job-boards.greenhouse.io/figureai
  - agility (greenhouse): 60 postings, https://www.agilityrobotics.com/careers
  - apptronik (greenhouse): 77 postings, https://apptronik.com/careers/job-listings
  - 1x (ashby): 128 postings, https://jobs.ashbyhq.com/1x
  - total 376. counts and titles are in jobs/postings.csv, rules in jobs/count_titles.py
  - 65 hardware-specialty engineering titles, 26 ai/ml/research titles. phd mentioned anywhere in the posting text: 10 of 65 hardware, 14 of 26 ai. (a mention is not a requirement, most are "or", "preferred" or "plus")
- pay ranges quoted in jobs/README.md, each from the posting itself:
  - figure electrical engineer, torso $120,000 to $250,000: https://job-boards.greenhouse.io/figureai/jobs/4313470006
  - figure firmware engineering intern winter 2027 $40 to $45 an hour: https://job-boards.greenhouse.io/figureai/jobs/4601309006
  - figure helix ai engineer, video pretraining $200,000 to $400,000: https://job-boards.greenhouse.io/figureai/jobs/4671703006
  - agility senior electrical engineer $174,000 to $226,000: https://www.agilityrobotics.com/about/job-post?gh_jid=6103178004
  - agility staff firmware engineer $205,000 to $265,000: https://www.agilityrobotics.com/about/job-post?gh_jid=5789714004
  - apptronik senior embedded linux engineer $210,000 to $235,000: https://boards.greenhouse.io/apptronik/jobs/6216214004?gh_jid=6216214004
  - 1x mechanical engineer $145,250 to $175,950: https://jobs.ashbyhq.com/1x/3398e992-b02a-4d39-aabe-f4ac2bb6591d
  - 1x senior motor control engineer $180,000 to $230,000: https://jobs.ashbyhq.com/1x/7e9120d6-87d0-458b-b0ec-3b6ea5ea9dc7
  - 1x ai researcher $250,000 to $350,000: https://jobs.ashbyhq.com/1x/2d0f6eec-6e64-403f-baf7-330fe81b1473

## ros 2 releases
- lyrical luth released may 22, 2026, eol may 2031; jazzy jalisco released may 23, 2024, eol may 2029; kilted kaiju eol nov 30, 2026: https://docs.ros.org/en/rolling/Releases.html

## sensor facts for sensors/15-sensors.md (vendor pages)
- mpu-6050 triple-axis accelerometer plus gyro, $12.95: https://www.adafruit.com/product/3886
- bno085 9-dof orientation fusion, $29.50: https://www.adafruit.com/product/4754
- pololu magnetic encoder 12 cpr, $9.95: https://www.pololu.com/product/3081
- as5600 magnetic angle sensor, absolute position over 360 degrees, $5.95: https://www.adafruit.com/product/6357
- hc-sr04 about 2 cm to 400 cm, $3.95: https://www.adafruit.com/product/3942
- vl53l0x about 30 to 1000 mm, $14.95: https://www.adafruit.com/product/3317
- vl53l5cx 8x8 zones, up to 4 m, $19.95: https://www.adafruit.com/product/6503
- rplidar a1, more than 8000 samples per second, scan rate 2 to 10 hz: https://www.slamtec.com/en/Lidar/A1 
- raspberry pi camera module 3, 12 mp, autofocus, 1080p50, from $25: https://www.raspberrypi.com/products/camera-module-3/ 
- mlx90640 768 temperature readings, $74.95: https://www.adafruit.com/product/4407
- ina219 26 v, plus or minus 3.2 a, 0.8 ma resolution at that range, $9.95: https://www.adafruit.com/product/904
- round fsr 0.3 to 10 newtons: https://www.adafruit.com/product/166 (the page said out of stock, so the list leaves out a price)
- sparkfun neo-m9n 1.5 m horizontal accuracy, 25 hz max update with four concurrent gnss: https://www.sparkfun.com/products/15733
- bitcraze flow deck v2, pmw3901 optical flow measures movement relative to the ground: https://www.bitcraze.io/products/flow-deck-v2/
- bmp581 relative accuracy plus or minus 0.4 pa, about 3.3 cm of altitude, $9.95: https://www.adafruit.com/product/6407

## free resources (all returned 200; youtube items checked for the real title)
math: 3blue1brown linear algebra topic page; mit ocw 18.06 spring 2010; mml-book.github.io; github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python
programming: cs50.harvard.edu/python; learncpp.com; missing.csail.mit.edu; docs.python.org/3/tutorial
electronics: falstad.com/circuit; allaboutcircuits.com/textbook; learn.adafruit.com/mpu6050-6-dof-accelerometer-and-gyro; docs.wokwi.com
motors: docs.simplefoc.com; docs.odriverobotics.com; open-dynamic-robot-initiative.github.io; pololu.com/category/22/motors-and-gearboxes
embedded: users.ece.utexas.edu/~valvano/Volume1/E-Book (title: "Embedded Systems - Shape The World"); datasheets.raspberrypi.com/pico/getting-started-with-pico.pdf; docs.espressif.com esp-idf get-started; docs.freertos.org
ros 2: docs.ros.org/en/jazzy/Tutorials.html; articulatedrobotics.xyz/tutorials; gazebosim.org/docs/latest/getstarted; docs.nav2.org
control: hades.mech.northwestern.edu/index.php/Modern_Robotics; youtube playlist PLUMWjy5jgHK1NC52DXXrriwihVrYZKqjk = "Classical Control Theory" by Brian Douglas; playlist PLMrJAkhIeNNR20Mz-VpzgfQs5zrYi085m = "Control Bootcamp" by Steve Brunton; underactuated.csail.mit.edu
perception: fpcv.cs.columbia.edu; docs.opencv.org/4.x/d9/df8/tutorial_root.html; youtube.com/@CyrillStachniss; szeliski.org/Book
learning: github.com/huggingface/lerobot (readme mentions simulated benchmarks LIBERO and MetaWorld); huggingface.co/learn/robotics-course/unit0/1; incompleteideas.net/book/the-book-2nd.html ; rail.eecs.berkeley.edu/deeprlcourse
portfolio: github.com/TheRobotStudio/SO-ARM100; hackaday.io; firstinspires.org; robocup.org
hiring: discourse.openrobotics.org/c/jobs/15; the four company boards above

## not used

- tesla optimus careers: the page could not be read, so no postings or pay were taken from it.
- boston dynamics open-role counts and pay: their job api rate-limited the request, so it was not pushed.
- a raspberry pi 5 price: the current 2 gb and 4 gb prices could not be confirmed, so this repo does not price a pi 5.
- a "robotics engineer" line from bls: it does not exist, so the closest category plus the o*net mapping is used instead.
- "most hardware jobs are x%" style claims: only counts that can be reproduced from jobs/postings.csv are used.
