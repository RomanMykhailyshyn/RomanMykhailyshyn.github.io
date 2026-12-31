---
title: "Research of Energy Efficiency of Manipulation of Dimensional Objects With the Use of Pneumatic Gripping Devices"
collection: talks
type: "Conference Proceedings Talk"
permalink: /talks/2019-Research of Energy Efficiency of Manipulation of Dimensional Objects With the Use of Pneumatic Gripping Devices
venue: "IEEE 2nd Ukraine Conference on Electrical and Computer Engineering UKRCON-2019"
date: 2019-07-02
location: "Lviv, Ukraine"
citation: 'R. Mykhailyshyn, V. Savkiv, F. Duchon, R. Trembach, I. Diahovchenko, (2019). &quot;Research of Energy Efficiency of Manipulation of Dimensional Objects With the Use of Pneumatic Gripping Devices.&quot; <i>2019 IEEE 2nd Ukraine Conference on Electrical and Computer Engineering (UKRCON)</i>. 527-532. https://doi.org/10.1109/UKRCON.2019.8879957.'
cite_key: mykhailyshyn2019research
kind: conference paper
authors: ["Roman Mykhailyshyn", "Volodymyr Savkiv", "Frantisek Duchon", "Rostyslav Trembach", "Illia M. Diahovchenko"]
topics: [orientation]
takeaway: "Turning the gripper to the best angle saved 69% of the energy with Bernoulli, 62% with vortex and 25% with vacuum grippers in simulation."
question: "Does the best orientation save energy with vacuum, vortex and Bernoulli grippers alike?"
answer: "The best orientation saves energy with all three. For an object of 4 kg it lowered the energy of the robot and the grippers together by 69% with Bernoulli grippers, 62% with vortex grippers and 25% with vacuum pads."
tested: "Simulation of an ABB IRB 1600 robot in RobotStudio, with three grippers on one frame and an object of 4 kg."
limits: "The results come from simulation."
basis: full text
key_points:
  - "Vacuum pads used the least energy, but they are not suitable for every object, for example for porous, thin or fragile ones."
  - "Turning the gripper costs the robot itself 43% more energy, but the grippers save much more than that."
  - "On the horizontal part of the path, the lifting force needed fell from 186 N to below zero, because the movement presses the object against the grippers."
figures:
  - src: /images/papers/mykhailyshyn2019research-1.webp
    alt: "Line chart: the vacuum pad needs the least power per kilogram, the vortex gripper the most"
    caption: "Power that each kind of gripper needs per kilogram of load (C-factor) at different supply pressures."
    source: "Fig. 4 of the paper, © 2019 IEEE"
    size: 978x1000
  - src: /images/papers/mykhailyshyn2019research-2.webp
    alt: "Line chart: with all three kinds of grippers the energy is lower with the best orientation"
    caption: "Energy of the robot and the grippers with and without the best orientation: Bernoulli (BGD) and vortex (VG) on the left scale, vacuum (VP) on the right scale."
    source: "Fig. 8 of the paper, © 2019 IEEE"
    size: 806x1000
related_works:
  - key: savkiv2017energy
    why: "the energy saved with a Bernoulli gripper"
  - key: mykhailyshyn2022systematic
    why: "a review of all pneumatic grippers"
---
<br/><img src='/images/UKRCON-2019_1.jpg' alt='Roman Mykhailyshyn at the UKRCON-2019 conference in Lviv and next to the conference poster' width='500' height='355'>
<br />
Abstract: The process of manipulation of dimensional objects without optimization and with orientation of optimization gripping systems is investigated. The comparative analysis of energy efficiency of transportation of dimensional objects with orientation optimization gripping systems on the basis of vacuum, vortex and Bernoulli gripping devices is carried out. The efficiency of use of a method of optimization of orientation gripping systems on the basis of pneumatic gripping devices is proved.
