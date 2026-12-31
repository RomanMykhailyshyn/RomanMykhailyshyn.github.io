---
title: "Control of a Small Quadrotor for Swarm Operation"
collection: publications
permalink: /publication/2019-Control of a small quadrotor for swarm operation
excerpt: ''
date: 2019-02-01
last_modified_at: 2026-12-31
venue: 'Journal of Electrical Engineering'
paperurl: ''
citation: 'A. Trizuljak, F. Duchoň, J. Rodina, A. Babinec, M. Dekan, R. Mykhailyshyn, (2019). &quot;Control of a Small Quadrotor for Swarm Operation.&quot; <i>Journal of Electrical Engineering</i>. 70(1). 3 - 15. https://doi.org/10.2478/jee-2019-0001.'
cite_key: trizuljak2019control
kind: journal article
online: 2019-03-02
authors: ["Adam Trizuljak", "František Duchoň", "Jozef Rodina", "Andrej Babinec", "Martin Dekan", "Roman Mykhailyshyn"]
topics: [motion]
takeaway: "Control and infrastructure for a swarm of very small quadrotors, which also detects landings and collisions from an estimate of the outside force."
question: "How can an external computer control a swarm of very small quadrotors?"
answer: "The paper builds the infrastructure on the Crazyflie quadcopter: tracking with a motion capture system, a quaternion-based attitude controller and a position controller. An observer estimates the outside force on the quadrotor, and this estimate is used to detect landings and collisions in flight."
tested: "Hover flight, manual control, step response, and detection of collisions and landing."
limits: "The authors name the position control and the tuning of its gains as the main points to improve."
basis: full text
related_works:
  - key: psotka2023global
    why: "path planning for ground robots"
---
[Download paper here](https://doi.org/10.2478/jee-2019-0001)

Small quadrotors, or so-called nanoquads, are widely available, typically have small take-off mass (between 12-50 g), and a flight time of about 5-10 minutes. The aim of this article is the proposal of control and development of the basic infrastructure for controlling a swarm nanoquads from an external computer and obtaining measurements from an onboard sensor. Control of nanoquad attitude and position is proposed and control allocation problem is addressed. Additionally, landing and collision detection is implemented using external disturbance force estimation. Results of the proposed control methods are verified in 4 scenarios: hover flight, manual control, step response, and collision and landing detection.