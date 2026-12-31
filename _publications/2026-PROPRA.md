---
title: "Self-Supervised Anchoring of Fingertip Sensing to Proprioception and Proactive Actions for Robot Imitation Learning"
collection: publications
permalink: /publication/2026-PROPRA
excerpt: ''
date: 2026-09-24
last_modified_at: 2026-12-31
venue: 'arXiv preprint'
paperurl: 'https://doi.org/10.48550/arXiv.2609.29822'
citation: 'Tomohiro Motoda, Masaki Murooka, Keisuke Shirai, Hanbit Oh, Ryoichi Nakajo, Shotaro Miwa, Roman Mykhailyshyn, Hugo Duarte, and Yukiyasu Domae, (2026). &quot;Self-Supervised Anchoring of Fingertip Sensing to Proprioception and Proactive Actions for Robot Imitation Learning.&quot; <i>arXiv preprint</i>. https://doi.org/10.48550/arXiv.2609.29822.'
cite_key: motoda2026selfsupervised
kind: preprint
status: "Under review for ICRA 2027"
preprint: "https://arxiv.org/abs/2609.29822"
authors: ["Tomohiro Motoda", "Masaki Murooka", "Keisuke Shirai", "Hanbit Oh", "Ryoichi Nakajo", "Shotaro Miwa", "Roman Mykhailyshyn", "Hugo Duarte", "Yukiyasu Domae"]
topics: [learning, sensing]
takeaway: "Touch and proximity sensors in the fingertips help a robot learn from few demonstrations, if they are pretrained with its own movements."
question: "How can a robot learn to use touch and proximity sensors in its fingertips from a few demonstrations?"
answer: "Simply adding the sensors helped in two tasks and did harm in two others. The proposed method, PROPRA, first links every sensor signal to the robot's own state and its next movements. The mean success rate was then 75.0%, compared with 40.4% without this step and 30.4% with cameras only."
tested: "Four tasks on a UR5e robot, with 50 demonstrations per task and 60 trials for each method and task."
limits: "Pretraining with camera images came close (about 72%), and the differences in single tasks are within the variation between the runs."
basis: preprint
related_works:
  - key: kovac2026investigation
    why: "a sensor that detects slipping"
  - key: shirai2026toast
    why: "another way to learn from few demonstrations"
---
[Project page](https://tomohiromotoda.github.io/nia.propra/)
[Download paper here](https://arxiv.org/abs/2609.29822)

Robotic imitation learning often relies on external cameras, yet local interaction cues such as object proximity, contact onset, and grasp state are difficult to observe near the fingertips because of occlusion and limited temporal resolution. We study how to effectively incorporate complementary fingertip sensing into imitation learning using pressure-sensitive tactile and reflective proximity sensors, along with pretrained sensor encoders. The two modalities provide information at different manipulation phases: proximity sensing is informative before contact, whereas tactile sensing becomes informative after contact. However, naively adding these signals to a policy does not consistently improve performance and can even underperform vision-only policies, suggesting that sparse, phase-dependent sensor signals are difficult to exploit from limited demonstrations. We therefore propose a proprioception-anchored pretraining method, PROprioceptive-and-PRoactive Anchoring (PROPRA), which independently aligns each fingertip sensor history with proprioceptive and action segments. This provides a continuously available sensorimotor reference, allowing each sensor to be aligned independently during its informative phases. Experiments on real-world manipulation tasks show that our pretraining method improves average success rates over vision-only policies and image-anchored pretraining baselines. Representation analysis further shows that it preserves richer information about pre-contact states, enabling more effective use of complementary fingertip sensing.
