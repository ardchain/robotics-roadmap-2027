# robotics engineer roadmap 2027

a free, hardware-first path to becoming a robotics engineer. 11 stages, one build per stage, about 47 weeks at 8 hours a week (roughly 380 hours) if you start from zero.

carnegie mellon charges $52,000 a year in tuition (2026-27) for its master's in robotics, a two-year program. the six core electronic parts for this roadmap cost $51.70, before shipping, a breadboard, wires, a battery pack and basic tools.

this is not a replacement for a degree. a master's buys you a research lab, advisors and a recruiting pipeline, and this does not. it will not give you a diploma. it gives you a cheap way to start building, and something to show at the end: a robot you built, wired, debugged and can explain.

every link was opened and every price read from the vendor page on 2026-12-11. prices are in usd, before shipping and tax. they will drift, so check the vendor page before you buy.

## why hardware first

most robotics roadmaps start with math and end with ai. this one puts hardware first, and you can start touching parts in week one. in a sample of four robot companies, hardware titles outnumber ai titles. on 2026-12-11 i read the public job boards of four robot companies (figure, 1x, agility and apptronik): 376 open roles. 65 of the engineering titles name a hardware specialty (mechanical, electrical, firmware, embedded, pcb, actuators and similar). 26 name ai, machine learning or research. that is a title count of four companies, not a hiring forecast. the method, the pay ranges and the full list are in [jobs/](jobs/README.md).

## the 11 stages

work through them in order. already write code? skip ahead. want hardware sooner? do stage 3 in week one and the math alongside it.

| stage | what you learn | what you build | parts cost | time |
| --- | --- | --- | --- | --- |
| [1. math essentials](stages/01-math-essentials.md) | vectors, rotations, jacobians, probability | a transform toolkit in python | $0 | about 4 weeks |
| [2. programming (python and c++)](stages/02-programming.md) | python, c++, git, the command line | a pid class in python and c++, with tests | $0 | about 6 weeks |
| [3. electronics and sensors](stages/03-electronics-and-sensors.md) | voltage, i2c, spi, datasheets, noise | pico 2 + imu + distance sensor, live tilt plot | about $33 | about 4 weeks |
| [4. motors and actuators](stages/04-motors-and-actuators.md) | pwm, drivers, gearing, stall, brushless basics | a motor test rig | about $13 | about 3 weeks |
| [5. embedded and microcontrollers](stages/05-embedded-and-microcontrollers.md) | timers, interrupts, fixed-rate loops, rtos | a 200 hz control loop in c on the pico sdk | $0 (optional second pico, $5) | about 5 weeks |
| [6. ros 2 and simulation](stages/06-ros-2-and-simulation.md) | nodes, topics, tf2, urdf, gazebo | a simulated differential-drive rover | $0 | about 5 weeks |
| [7. kinematics and control](stages/07-kinematics-and-control.md) | kinematics, pid, state space | a self-leveling platform | $5.95 | about 5 weeks |
| [8. perception](stages/08-perception.md) | cameras, calibration, tracking, slam concepts | a marker follower | $0 with a laptop webcam | about 4 weeks |
| [9. robot learning and ai](stages/09-robot-learning-and-ai.md) | imitation learning, rl basics | a policy in simulation, or the so-101 arm | $0 in simulation, $121.94 for one so-101 arm per its repo bom | about 5 weeks |
| [10. building and portfolio projects](stages/10-building-and-portfolio-projects.md) | finishing, documenting | the capstone rover, with bom, wiring diagram and video | a plate chassis on top of earlier parts | about 6 weeks |
| [11. getting hired](stages/11-getting-hired.md) | reading postings, picking a role | one repo that proves one role | $0 | about 4 weeks, in parallel with stage 10 |

the stage weeks add up to 47 for stages 1 to 10. stage 11 runs alongside.

## the core parts list

one set of parts carries you from stage 3 through the stage 10 capstone, so you buy once. full table with links and dates: [parts/README.md](parts/README.md) and [parts/bom.csv](parts/bom.csv).

| part | price | first used in stage |
| --- | --- | --- |
| raspberry pi pico 2 | $5 | 3 |
| adafruit mpu-6050 imu breakout | $12.95 | 3 |
| adafruit vl53l0x time-of-flight sensor | $14.95 | 3 |
| adafruit tb6612 motor driver breakout | $6.95 | 4 |
| two tt gearbox motors | $5.90 ($2.95 each) | 4 |
| tower pro sg92r micro servo | $5.95 | 7 |
| **total** | **$51.70** | |

not priced here: a breadboard, jumper wires, a 4 x aa battery holder with batteries, a multimeter, soldering supplies and something to mount things on. check your local shop.

## also in this repo

- [CHECKLIST.md](CHECKLIST.md): one checkbox list for all 11 stages
- [sensors/15-sensors.md](sensors/15-sensors.md): 15 sensors every robotics engineer should know, with a real part, a real number and a vendor link for each
- [jobs/README.md](jobs/README.md): what the job market says, with pay ranges taken from the postings and the method for the title count
- [SOURCES.md](SOURCES.md): where every number came from

## corrections

found a dead link, a wrong price or a wrong number? open an issue with the url and what you saw. i would rather fix it than leave it.

## license

content is released under [cc by 4.0](LICENSE). use it, copy it, adapt it, with attribution.
