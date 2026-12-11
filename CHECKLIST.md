# checklist

tick as you go. one block per stage, taken from the "done when" lines in each stage file. details are in [stages/](stages/).

## [stage 1: math essentials](stages/01-math-essentials.md)

time: about 4 weeks.

- [ ] you can compose two 3d rotations and show the result matches a rotation you did by hand
- [ ] your toolkit moves a point through three frames and draws the frames
- [ ] you can say in one sentence why a gyro reading must be integrated to give an angle

## [stage 2: programming (python and c++)](stages/02-programming.md)

time: about 6 weeks. already comfortable in python? cut it to 3 and spend the time on c++.

- [ ] the same pid class exists in python and c++ with unit tests that pass
- [ ] you have a step response plot for each, from the same simulated motor
- [ ] your code is in a git repo with a readme

## [stage 3: electronics and sensors](stages/03-electronics-and-sensors.md)

time: about 4 weeks.

- [ ] accelerometer, gyro and distance stream over usb serial from the pico 2
- [ ] the tilt angle plots live and holds steady when the board sits still
- [ ] you can read the noise figure for one sensor off its datasheet and compare it with what you measured

## [stage 4: motors and actuators](stages/04-motors-and-actuators.md)

time: about 3 weeks.

- [ ] pwm from 0 to 100% is swept and you have a table of speed and current for each step
- [ ] you can explain why the motor draws the most current at stall
- [ ] the rig is documented with a wiring photo or diagram

## [stage 5: embedded and microcontrollers](stages/05-embedded-and-microcontrollers.md)

time: about 5 weeks.

- [ ] a 200 hz loop runs from a hardware timer, with the interrupt only setting a flag
- [ ] the log shows the time between iterations and you can state its worst case
- [ ] the wheels turn when you tilt the board by hand

## [stage 6: ros 2 and simulation](stages/06-ros-2-and-simulation.md)

time: about 5 weeks.

- [ ] the rover drives in gazebo from the keyboard
- [ ] the urdf uses the wheel size and track width of the chassis you plan to build
- [ ] the simulated rover stops before the wall using the simulated distance sensor

## [stage 7: kinematics and control](stages/07-kinematics-and-control.md)

time: about 5 weeks.

- [ ] the plate stays flat while the base is tilted by hand
- [ ] you have logged step responses and can point at the one where it stopped oscillating
- [ ] you can explain one thing the servo's own position loop and backlash did to your tuning

## [stage 8: perception](stages/08-perception.md)

time: about 4 weeks.

- [ ] marker or ball detection runs in opencv at a usable frame rate on your laptop
- [ ] the simulated rover steers toward the target
- [ ] the plan for the real rover is written down: vision on the laptop, steering commands over usb serial, vl53l0x stop at 20 cm (tested in stage 10)

## [stage 9: robot learning and ai](stages/09-robot-learning-and-ai.md)

time: about 5 weeks.

- [ ] a policy is trained and evaluated in simulation with lerobot
- [ ] you can describe what data the policy was trained on and how you evaluated it
- [ ] hardware path only: the so-101 arm moves and you have recorded the real cost of your build

## [stage 10: building and portfolio projects](stages/10-building-and-portfolio-projects.md)

time: about 6 weeks.

- [ ] the capstone rover runs your extended stage 5 firmware and a ros 2 stack on your laptop or a raspberry pi
- [ ] the repo has a bom with real prices, a wiring diagram and a 60 second video that includes the failures
- [ ] someone who has never seen the robot can rebuild it from the repo

## [stage 11: getting hired](stages/11-getting-hired.md)

time: about 4 weeks, in parallel with stage 10.

- [ ] you have read 20 real postings for the one role you want
- [ ] one repo, one video and one page say what you built
- [ ] your resume points to that repo first

## after stage 10

- [ ] repo, bom with real prices, wiring diagram and a 60 second video are public
- [ ] you can explain, without notes, why every part is on the robot
