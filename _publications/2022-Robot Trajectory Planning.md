---
title: "Robot Trajectory Planning"
collection: publications
permalink: /publication/2022-Robot Trajectory Planning
excerpt: ''
date: 2022-11-16
venue: 'MM Science Journal'
paperurl: 'https://www.mmscience.eu/journal/issues/november-2022/articles/robot-trajectory-planning'
citation: 'Darina Hroncova, Peter Jan Sincak, Tomas Merva, and Roman Mykhailyshyn, (2022). &quot;Robot Trajectory Planning.&quot; <i>MM Science Journal</i>. 2022(4), 6098-6108. https://doi.org/10.17973/MMSJ.2022_11_2022093.'
authors: ["Darina Hroncova", "Peter Jan Sincak", "Tomas Merva", "Roman Mykhailyshyn"]
cite_key: hroncova2022robot
kind: journal article
topics: [motion]
takeaway: "A worked example of robot arm kinematics: position, velocity and acceleration with matrix methods in Matlab and a simulation in MSC Adams."
question: "How can the position, velocity and acceleration of a robot arm be calculated and simulated?"
answer: "The paper solves the forward and the inverse kinematics of a robot arm with the matrix method in Matlab, and shows a simulation of the arm in MSC Adams. The authors recommend the approach for teaching and for practice."
tested: "Numerical calculation and computer simulation."
limits: "The simulation leaves out friction and play in the joints and the bending of the arms."
basis: full text
key_points:
  - "An arm with two links can usually reach the same point in more than one way."
  - "The joint angles follow polynomials of the fifth degree, so that speed and acceleration are zero at the start and at the end."
  - "For an arm with four joints, the paper sets up the matrices in two ways, with Denavit-Hartenberg parameters and with basic movements. Both give the same distance of the end point from the base."
  - "The torques in the joints follow from the calculation. They help to choose the motors for a real arm."
figures:
  - src: /images/papers/hroncova2022robot-1.webp
    alt: "Drawing of an arm with two links in two positions, with the angles of both joints"
    caption: "Start (M₀) and end (Mfin) of a movement. The solid and the dashed lines show the two possible positions of the arm."
    source: "Fig. 2 of the paper, MM Science Journal, 2022"
    size: 972x713
  - src: /images/papers/hroncova2022robot-2.webp
    alt: "Chart with a closed curve through the four points A, B, C and D"
    caption: "Calculated path of the end point from A through B, C and D back to A. It is a circle; the scales of the two axes differ."
    source: "Fig. 8 of the paper, MM Science Journal, 2022"
    size: 988x776
related_works:
  - key: prada2024mathematical
    why: "a geometric model of a snake robot"
---
[Download paper here](https://www.mmscience.eu/journal/issues/november-2022/articles/robot-trajectory-planning)

The paper deals with the kinematic analysis of the robot model. The matrix method of kinematic analysis is used. The robot mechanism is an open kinematic chain. The position, velocity and acceleration vector of the end point of the robot arm is determined in the Matlab program. Computer simulation is also performed in the MSC Adams program.