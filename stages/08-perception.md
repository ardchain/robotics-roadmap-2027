# stage 8: perception

what to learn: how a camera becomes numbers. image formation, calibration, feature detection, color and marker tracking, then depth and slam at the concept level. add range sensors, which are cheap and often all a small robot needs.

free resources:
1. first principles of computer vision, shree nayar, columbia: https://fpcv.cs.columbia.edu/
2. opencv tutorials: https://docs.opencv.org/4.x/d9/df8/tutorial_root.html
3. cyrill stachniss, university of bonn, lectures on slam and mobile robotics: https://www.youtube.com/@CyrillStachniss
4. computer vision: algorithms and applications, richard szeliski, free book: https://szeliski.org/Book/

project: a marker follower. detect a printed marker or a bright colored ball with opencv, and steer your simulated rover toward it. the pico cannot run opencv, so on real hardware the vision code runs on your laptop and talks to the pico over usb serial, while the vl53l0x stops the rover at 20 cm. do it in simulation here, and on the rover you assemble in stage 10. parts: a laptop webcam is enough, $0. if you later want vision on the robot itself, use a raspberry pi single-board computer (a different board from the pico), where the camera module 3 (12 megapixels, autofocus) starts at $25.

time: about 4 weeks.

done when:
- [ ] marker or ball detection runs in opencv at a usable frame rate on your laptop
- [ ] the simulated rover steers toward the target
- [ ] the plan for the real rover is written down: vision on the laptop, steering commands over usb serial, vl53l0x stop at 20 cm (tested in stage 10)

---
[previous: stage 7](07-kinematics-and-control.md) | [all stages](../README.md#the-11-stages) | [next: stage 9](09-robot-learning-and-ai.md)
