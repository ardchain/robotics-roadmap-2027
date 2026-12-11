# stage 4: motors and actuators

what to learn: how a brushed dc motor turns pwm (an average voltage) and load into speed, why a driver board exists, what gear reduction trades away, stall current, and why wheels slip. then brushless motors and field oriented control, which many modern robot joints use.

free resources:
1. simplefoc documentation, brushless motor control: https://docs.simplefoc.com/
2. odrive documentation, a real open motor controller: https://docs.odriverobotics.com/v/latest/index.html
3. open dynamic robot initiative, an open torque-controlled actuator and robot design: https://open-dynamic-robot-initiative.github.io/
4. pololu micro metal gearmotors, good for reading specs and stall figures: https://www.pololu.com/category/22/motors-and-gearboxes

project: a motor test rig. drive two tt motors with the tb6612 from the pico on a 4 x aa pack, and sweep pwm from 0 to 100%. measure speed by filming a marked wheel in slow motion on your phone and counting turns, and measure current with a multimeter in series. the tb6612 is rated 1.2 a per channel, so do not hold a stalled motor for more than a moment. measure current with the meter's high-current jack, because the small-current jack is fused and a motor can blow it. parts: two tt motors $5.90, tb6612 $6.95, about $13 plus the battery holder. for closed-loop speed, swap in pololu 50:1 micro metal gearmotors hp 6v with extended motor shaft ($24.95 each) and the pololu magnetic encoder kit ($9.95), which needs the extended back shaft version. pololu lists the stall current of that motor at 1.6 a at 6 v, above the 1.2 a the tb6612 handles, so use a driver rated for it or never stall it.

time: about 3 weeks.

done when:
- [ ] pwm from 0 to 100% is swept and you have a table of speed and current for each step
- [ ] you can explain why the motor draws the most current at stall
- [ ] the rig is documented with a wiring photo or diagram

---
[previous: stage 3](03-electronics-and-sensors.md) | [all stages](../README.md#the-11-stages) | [next: stage 5](05-embedded-and-microcontrollers.md)
