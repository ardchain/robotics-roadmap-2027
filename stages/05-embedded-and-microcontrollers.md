# stage 5: embedded and microcontrollers

what to learn: how firmware differs from a program. timers and interrupts, pwm and adc, uart, i2c and spi, direct memory access, and an rtos at the level of tasks and queues. then the habit that separates hobby code from robot code: a control loop that runs at a fixed rate, and a way to prove it does.

free resources:
1. embedded systems: shape the world, a free textbook from ut austin: https://users.ece.utexas.edu/~valvano/Volume1/E-Book/
2. getting started with raspberry pi pico, c/c++ (official pdf): https://datasheets.raspberrypi.com/pico/getting-started-with-pico.pdf
3. esp-idf getting started, if you use an esp32: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/get-started/index.html
4. freertos documentation: https://docs.freertos.org/

project: rewrite stage 3 in c with the pico sdk. run a 200 hz loop paced by a hardware timer: the timer interrupt only sets a flag, and the main loop reads the imu, updates your filter and sets motor pwm from the tilt, so the wheels turn when you tilt the board by hand. keep blocking i2c reads out of the interrupt. prove the rate without disturbing it: store the time between iterations in a buffer in ram and print it after the run, or toggle a gpio pin every iteration and watch it on a scope or logic analyzer. read the vl53l0x at its own slower rate, not inside the 200 hz loop. a second pico 2 ($5) can act as a debug probe, the pico documentation shows how.

time: about 5 weeks.

done when:
- [ ] a 200 hz loop runs from a hardware timer, with the interrupt only setting a flag
- [ ] the log shows the time between iterations and you can state its worst case
- [ ] the wheels turn when you tilt the board by hand

---
[previous: stage 4](04-motors-and-actuators.md) | [all stages](../README.md#the-11-stages) | [next: stage 6](06-ros-2-and-simulation.md)
