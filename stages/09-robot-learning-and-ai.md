# stage 9: robot learning and ai

what to learn: imitation learning from demonstrations, reinforcement learning basics, and what policies need to work on a real arm. this part of the field changes quickly, so expect the tools below to change, and it comes last, because a policy is only as good as the hardware and control under it.

free resources:
1. lerobot from hugging face, open-source robot learning code and models: https://github.com/huggingface/lerobot
2. the hugging face robotics course: https://huggingface.co/learn/robotics-course/unit0/1
3. reinforcement learning: an introduction, sutton and barto, free book: http://incompleteideas.net/book/the-book-2nd.html
4. cs 285 deep reinforcement learning, uc berkeley: https://rail.eecs.berkeley.edu/deeprlcourse/

project, free version: train and evaluate a policy in simulation with lerobot, which supports simulated benchmarks. project, hardware version: build the open-source so-101 arm. the repo's own bill of materials is $121.94 for one arm and $229.88 for a leader and follower pair, before 3d printed parts, and prices vary by region: https://github.com/TheRobotStudio/SO-ARM100

time: about 5 weeks.

done when:
- [ ] a policy is trained and evaluated in simulation with lerobot
- [ ] you can describe what data the policy was trained on and how you evaluated it
- [ ] hardware path only: the so-101 arm moves and you have recorded the real cost of your build

---
[previous: stage 8](08-perception.md) | [all stages](../README.md#the-11-stages) | [next: stage 10](10-building-and-portfolio-projects.md)
