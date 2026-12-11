# stage 6: ros 2 and simulation

what to learn: nodes, topics, services, actions, tf2 transforms, urdf robot descriptions and launch files. pick a long-term support release. jazzy jalisco (may 2024) is supported until may 2029. lyrical luth (released may 22, 2026) is supported until may 2031. all of it runs on a laptop with a simulator, so this stage costs nothing.

free resources:
1. ros 2 jazzy tutorials: https://docs.ros.org/en/jazzy/Tutorials.html
2. articulated robotics, ros 2 and robot building tutorials: https://articulatedrobotics.xyz/tutorials/
3. gazebo simulator documentation: https://gazebosim.org/docs/latest/getstarted/
4. nav2, the ros 2 navigation stack: https://docs.nav2.org/

project: a differential-drive rover in gazebo, described in a urdf with the real wheel size and track width of the chassis you plan to build. drive it with the keyboard, then make it avoid a wall using a simulated distance sensor. parts: $0.

time: about 5 weeks.

done when:
- [ ] the rover drives in gazebo from the keyboard
- [ ] the urdf uses the wheel size and track width of the chassis you plan to build
- [ ] the simulated rover stops before the wall using the simulated distance sensor

---
[previous: stage 5](05-embedded-and-microcontrollers.md) | [all stages](../README.md#the-11-stages) | [next: stage 7](07-kinematics-and-control.md)
