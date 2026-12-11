# stage 1: math essentials

what to learn: the math you actually write in code. vectors and matrices, rotation matrices and transforms, derivatives and jacobians, and probability (gaussians, bayes rule, noise). skip proofs. turn every idea into ten lines of python with numpy.

free resources:
1. essence of linear algebra, 3blue1brown: https://www.3blue1brown.com/topics/linear-algebra
2. mit 18.06 linear algebra, gilbert strang, full lectures: https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/
3. mathematics for machine learning, free book: https://mml-book.github.io/
4. kalman and bayesian filters in python, a free book as notebooks: https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python

project: a small transform toolkit. compose 3d rotations, draw a coordinate frame, and move a point through three frames. in stage 3 you will feed it real gyro readings, which are rotation rates you have to integrate. parts: $0.

time: about 4 weeks.

done when:
- [ ] you can compose two 3d rotations and show the result matches a rotation you did by hand
- [ ] your toolkit moves a point through three frames and draws the frames
- [ ] you can say in one sentence why a gyro reading must be integrated to give an angle

---
[all stages](../README.md#the-11-stages) | [next: stage 2](02-programming.md)
