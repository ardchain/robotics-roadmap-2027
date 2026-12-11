# stage 2: programming (python and c++)

what to learn: python for prototyping, plotting and data. c++ for anything that runs in a fixed-time loop, and it is one of the two languages ros 2 supports (python is the other). add the command line, git and ssh now, you will use them every day.

free resources:
1. cs50's introduction to programming with python, harvard: https://cs50.harvard.edu/python/
2. learncpp, c++ from scratch: https://www.learncpp.com/
3. the missing semester of your cs education, mit (shell, git, editors): https://missing.csail.mit.edu/
4. the official python tutorial: https://docs.python.org/3/tutorial/

project: write a pid controller class in both python and c++, with unit tests. run both against a simulated motor and plot the step response. you will reuse this class in stage 7, and port it to plain c if you close a loop on the pico in stage 5. parts: $0.

time: about 6 weeks. already comfortable in python? cut it to 3 and spend the time on c++.

done when:
- [ ] the same pid class exists in python and c++ with unit tests that pass
- [ ] you have a step response plot for each, from the same simulated motor
- [ ] your code is in a git repo with a readme

---
[previous: stage 1](01-math-essentials.md) | [all stages](../README.md#the-11-stages) | [next: stage 3](03-electronics-and-sensors.md)
