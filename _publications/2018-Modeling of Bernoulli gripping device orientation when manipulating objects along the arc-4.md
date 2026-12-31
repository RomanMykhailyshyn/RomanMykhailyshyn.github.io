---
title: "Modeling of Bernoulli Gripping Device Orientation when Manipulating Objects Along the Arc"
collection: publications
permalink: /publication/2018-Modeling of Bernoulli gripping device orientation when manipulating objects along the arc-4
excerpt: ''
date: 2018-03-01
last_modified_at: 2026-12-31
venue: 'International Journal of Advanced Robotic Systems'
paperurl: ''
citation: 'V. Savkiv, R. Mykhailyshyn, F. Duchon, M. Mikhalishin, (2018). &quot;Modeling of Bernoulli Gripping Device Orientation when Manipulating Objects Along the Arc.&quot; <i>International Journal of Advanced Robotic Systems</i>. 15(2), 1729881418762670. https://doi.org/10.1177/1729881418762670.'
cite_key: savkiv2018modeling
kind: journal article
pdf: /publication/savkiv2018modeling.pdf
license: CC BY 4.0
online: 2018-03-13
authors: ["Volodymyr Savkiv", "Roman Mykhailyshyn", "Frantisek Duchon", "Mykhailo Mikhalishin"]
topics: [orientation]
takeaway: "The best orientation of a Bernoulli gripper at every moment of an arc-shaped path. In the example given, it saved 41% of the energy."
question: "Which orientation of a Bernoulli gripper needs the least energy on a curved path?"
answer: "The arc is divided into speeding up, steady motion and slowing down. For every moment of each section, the paper calculates the orientation in which inertia and gravity help to hold the object. In the example given, the movement took 1140 J instead of 1937 J, 41% less, although the robot itself used 19% more."
tested: "Calculations, and a simulation of the robot in RobotStudio."
basis: full text
related_works:
  - key: savkiv2017energy
    why: "the energy saved on a straight path"
  - key: savkiv2017orientation
    why: "the model for off-center objects"
---
[Download paper here](https://journals.sagepub.com/doi/full/10.1177/1729881418762670)

The objective is to define optimal orientation of gripping device with minimal gripper energy consumption, having preset parameters of manipulator, Bernoulli device, object of manipulation and its path. The division of the arc into three sections—speed-up, steady motion, slowing-down—is presented. The optimal orientation is defined in any point of time on each section, which is defined using inertial and gravity forces as object of manipulation retention force with gripping device. Problem solution for a specific example, providing continuous transportation along the whole path for the object of manipulation, is introduced. The effectiveness of using this method of object transportation along the arc is proved. The energy efficiency of the implementation of the optimization orientation method was 41% for the example given.