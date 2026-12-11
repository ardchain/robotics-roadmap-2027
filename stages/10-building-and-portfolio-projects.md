# stage 10: building and portfolio projects

what to learn: finishing. a demo that works once is a start. a project that works reliably enough to demo, with a bill of materials, a wiring diagram, code in a repo and a 60 second video, is something another engineer can judge.

free resources:
1. so-arm100 repo, a model of how to document an open robot: https://github.com/TheRobotStudio/SO-ARM100
2. hackaday.io, where builders publish project logs: https://hackaday.io/
3. first robotics, mentor or compete: https://www.firstinspires.org/
4. robocup, an international robot competition: https://www.robocup.org/

project: the capstone. build the rover from the parts in stages 3 to 7 on a plate chassis and run the stage 5 firmware on the pico, extended with a usb serial interface for drive commands, the distance reading and telemetry. ros 2 runs on your laptop (or a raspberry pi) and talks to the pico over that serial link, or through micro-ros (https://micro.ros.org/), where you should first check that it supports your board and sdk version. then add the stage 8 marker follower. publish the repo, the bom with real prices, the wiring diagram and one honest video, including the failures. parts: everything you already bought, plus a plate chassis, and a battery pack if you do not already have one.

time: about 6 weeks.

done when:
- [ ] the capstone rover runs your extended stage 5 firmware and a ros 2 stack on your laptop or a raspberry pi
- [ ] the repo has a bom with real prices, a wiring diagram and a 60 second video that includes the failures
- [ ] someone who has never seen the robot can rebuild it from the repo

---
[previous: stage 9](09-robot-learning-and-ai.md) | [all stages](../README.md#the-11-stages) | [next: stage 11](11-getting-hired.md)
