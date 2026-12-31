---
title: "Improving Imitation Learning Efficiency for Manipulation through Geometric Prior Pretraining"
collection: publications
permalink: /publication/2026-Geometric-Prior
excerpt: ''
date: 2026-09-11
last_modified_at: 2026-12-31
venue: 'arXiv preprint'
paperurl: 'https://doi.org/10.48550/arXiv.2609.12721'
citation: 'Shogo Iwakata, Tomohiro Motoda, Ryosuke Yamada, Koshi Makihara, Ryoichi Nakajo, Keitaro Tanaka, Masaki Murooka, Roman Mykhailyshyn, Hirokatsu Kataoka, Shigeo Morishima, and Yukiyasu Domae, (2026). &quot;Improving Imitation Learning Efficiency for Manipulation through Geometric Prior Pretraining.&quot; <i>arXiv preprint</i>. https://doi.org/10.48550/arXiv.2609.12721.'
cite_key: iwakata2026improving
kind: preprint
status: "Under review for SII 2027"
preprint: "https://arxiv.org/abs/2609.12721"
authors: ["Shogo Iwakata", "Tomohiro Motoda", "Ryosuke Yamada", "Koshi Makihara", "Ryoichi Nakajo", "Keitaro Tanaka", "Masaki Murooka", "Roman Mykhailyshyn", "Hirokatsu Kataoka", "Shigeo Morishima", "Yukiyasu Domae"]
topics: [learning]
takeaway: "Very simple generated scenes with a plane, an object and a hand help a robot learn new tasks from 20 to 30 demonstrations."
question: "Can very simple, automatically generated scenes prepare a robot for new tasks?"
answer: "Yes, for many tasks. The robot policy is first trained on scenes that contain only a plane, an object and a cube in place of the hand. In simulation, the mean of the best success rates was then 8.3 to 10.3 points higher on three robots than with training from scratch."
tested: "Five simulated tasks on three robots (UR5e, xArm7 and Kinova Gen3) with 20 demonstrations per task, and three tasks on a real UR robot with 30."
limits: "Not every task improved, for example pushing with two of the robots. Only one type of policy (ACT) was tested."
basis: preprint
related_works:
  - key: buenaventura2026flexible
    why: "learning flexible manipulation"
  - key: shirai2026toast
    why: "another way to learn from few demonstrations"
---
[Download paper here](https://arxiv.org/abs/2609.12721)

Applying an imitation learning policy to a new manipulation task usually requires collecting new demonstrations and retraining the model, which makes sample efficiency a practical concern. Pretraining on large-scale robot datasets is effective in this respect, but such datasets are costly to collect and train on, while data augmentation techniques typically require a new round of data generation and retraining for each task. A complementary question is what useful prior can be provided to a policy at negligible cost before any task-specific data are collected. In this study, we construct a geometric visual pretraining dataset in which each scene contains only a plane, an object, and a hand, and trajectories are generated automatically. The scenes contain neither textures nor backgrounds; pretraining primarily exposes the policy to the geometric relationship between the hand and the object. Furthermore, representing the hand as a cube avoids tailoring the dataset to a specific robot morphology. We evaluate this geometric prior using ACT on three simulated robots across five manipulation tasks each, as well as on three real-world robot tasks. Across many of these robot-task combinations, fine-tuning from the geometric prior achieves higher success rates in the early stages of training than training from scratch while using only a small number of task demonstrations. These results suggest that even highly simplified geometric scenes can provide a useful initialization that transfers across robots and to real-world tasks when task data are limited.
