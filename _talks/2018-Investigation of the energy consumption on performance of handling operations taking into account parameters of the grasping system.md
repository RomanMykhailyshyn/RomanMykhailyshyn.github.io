---
title: "Investigation of the energy consumption on performance of handling operations taking into account parameters of the grasping system"
collection: talks
type: "Conference Proceedings Talk"
permalink: /talks/2018-Investigation of the energy consumption on performance of handling operations taking into account parameters of the grasping system
venue: "IEEE 3rd International Conference on Intelligent Energy and Power Systems"
date: 2018-09-10
location: "Kharkiv, Ukraine"
citation: 'R. Mykhailyshyn, V. Savkiv, F. Duchon, V. Koloskov, I. Diahovchenko, (2018). &quot;Investigation of the energy consumption on performance of handling operations taking into account parameters of the grasping system.&quot; <i>2018 IEEE 3rd International Conference on Intelligent Energy and Power Systems (IEPS)</i>. 295-300. https://doi.org/10.1109/IEPS.2018.8559586.'
cite_key: mykhailyshyn2018investigation
kind: conference paper
authors: ["Roman Mykhailyshyn", "Volodymyr Savkiv", "Frantisek Duchon", "Volodymyr Koloskov", "Illia M. Diahovchenko"]
topics: [orientation]
takeaway: "How the mass of the gripper, its extender and the object change the motor power and energy a robot needs to move the object."
question: "How do the masses of the gripper and the object change the energy a robot needs?"
answer: "The heavier the object and the farther its center of mass from the robot's flange, the more energy the robot needs. The paper gives formulas for the center of mass and the moment of inertia of the gripper, its extender and the object together."
tested: "Simulation of an ABB IRB 1600 robot in RobotStudio with objects of 1, 4 and 8 kg."
limits: "The results come from simulation."
basis: full text
key_points:
  - "The gripper is tilted with the help of an extender between the robot and the gripper. It should be short, light and stiff."
  - "With an object of 8 kg, an extender that is 0.25 m longer raised the energy 1.6 times."
  - "If the extender is too long, a motor of the robot can reach the limit of its power."
figures:
  - src: /images/papers/mykhailyshyn2018investigation-1.webp
    alt: "Simulation of a gray industrial robot that holds a blue disc above a conveyor"
    caption: "The simulated task: the robot moves an object from a conveyor to a table with the best orientation of the gripper."
    source: "Fig. 4 of the paper, © 2018 IEEE"
    size: 1116x635
    wide: true
  - src: /images/papers/mykhailyshyn2018investigation-2.webp
    alt: "Line chart: the energy after six seconds is lowest for 1 kg and highest for 8 kg"
    caption: "Total power (left scale) and energy (right scale) of the robot's motors for objects of 1, 4 and 8 kg."
    source: "Fig. 7 of the paper, © 2018 IEEE"
    size: 1600x716
    wide: true
related_works:
  - key: savkiv2017energy
    why: "the energy saved with the best orientation"
  - key: mykhailyshyn2018analysis
    why: "the air drag in the same task"
---
Abstract: In this article the research of process of transportation of an object of manipulation on a rectilinear trajectory with optimization of Bernoulli gripping device orientation at different parameters of grasping system was made. Here offered dependence for calculation of coordinates of the center of masses of grasping system and its moment of inertia. Graphic dependences of influence of mass of the “extender-gripper-object” system on total motor power and total motor energy are shown. The energy efficiency of handling operations for different parameters of grasping system and the mass of an object of manipulation was investigated.
