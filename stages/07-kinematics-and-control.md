# stage 7: kinematics and control

what to learn: forward and inverse kinematics, jacobians, pid, then state space and a little optimal control. you already wrote a pid in stage 2, now you learn when it breaks.

free resources:
1. modern robotics, lynch and park, book, videos and code: https://hades.mech.northwestern.edu/index.php/Modern_Robotics
2. classical control theory, brian douglas: https://www.youtube.com/playlist?list=PLUMWjy5jgHK1NC52DXXrriwihVrYZKqjk
3. control bootcamp, steve brunton: https://www.youtube.com/playlist?list=PLMrJAkhIeNNR20Mz-VpzgfQs5zrYi085m
4. underactuated robotics, russ tedrake, mit: https://underactuated.csail.mit.edu/

project: a self-leveling platform. mount the mpu-6050 on a plate held by an sg92r servo, and use your pid on the measured tilt to correct the servo angle, so the plate stays flat while you tilt the base. a hobby servo has its own position loop and some backlash, so expect to tune and to learn why. log step responses until it stops oscillating. parts: sg92r servo $5.95, everything else reused. stretch goal: a two-wheel self-balancing robot, which needs the geared motors with encoders from the stage 4 upgrade, not the plain tt motors.

time: about 5 weeks.

done when:
- [ ] the plate stays flat while the base is tilted by hand
- [ ] you have logged step responses and can point at the one where it stopped oscillating
- [ ] you can explain one thing the servo's own position loop and backlash did to your tuning

---
[previous: stage 6](06-ros-2-and-simulation.md) | [all stages](../README.md#the-11-stages) | [next: stage 8](08-perception.md)
