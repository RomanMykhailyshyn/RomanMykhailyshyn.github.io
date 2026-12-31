---
title: "Analysis of frontal resistance force influence during manipulation of dimensional objects"
collection: talks
type: "Conference Proceedings Talk"
permalink: /talks/2018-Analysis of frontal resistance force influence during manipulation of dimensional objects
venue: "IEEE 3rd International Conference on Intelligent Energy and Power Systems"
date: 2018-09-10
location: "Kharkiv, Ukraine"
citation: 'R. Mykhailyshyn, V. Savkiv, F. Duchon, V. Koloskov, I. Diahovchenko, (2018). &quot;Analysis of frontal resistance force influence during manipulation of dimensional objects.&quot; <i>2018 IEEE 3rd International Conference on Intelligent Energy and Power Systems (IEPS)</i>. 301-305. https://doi.org/10.1109/IEPS.2018.8559527.'
cite_key: mykhailyshyn2018analysis
kind: conference paper
authors: ["Roman Mykhailyshyn", "Volodymyr Savkiv", "Frantisek Duchon", "Volodymyr Koloskov", "Illia M. Diahovchenko"]
topics: [orientation]
takeaway: "Air drag matters when a robot moves large objects with a Bernoulli gripper. The paper gives formulas for the drag and the force needed."
question: "Does air drag matter when a robot moves large, flat objects with a Bernoulli gripper?"
answer: "Yes. The drag depends on the orientation, the speed and the size of the object. For a box of 1 kg with sides of 0.5 m that moves at 3 m/s, the drag was 47% of the lifting force the gripper needed."
tested: "Calculations for a box of 1 kg with sides of 0.5 to 1.5 m, at speeds of 1 to 3 m/s."
limits: "The results are calculated, not measured."
basis: full text
key_points:
  - "For a box with sides of 1.5 m at 2 m/s, the drag was 78% of the lifting force needed."
  - "Drag matters most for large and light objects."
  - "The gripper needs the most force when it turns while the robot moves up or down."
  - "On the straight part of the path, with the best orientation, the movement presses the object against the gripper, so no lifting force is needed."
figures:
  - src: /images/papers/mykhailyshyn2018analysis-1.webp
    alt: "Line chart: both forces are highest at 3 m/s in the first quarter of a second and then fall"
    caption: "Drag (solid lines) and the lifting force needed (dashed lines) at speeds of 1, 2 and 3 m/s."
    source: "Fig. 6 of the paper, © 2018 IEEE"
    size: 569x1000
  - src: /images/papers/mykhailyshyn2018analysis-2.webp
    alt: "Line chart: both forces grow with the size of the box, the lifting force up to about 66 N"
    caption: "The same forces for boxes with sides of 0.5, 1 and 1.5 m at 2 m/s."
    source: "Fig. 7 of the paper, © 2018 IEEE"
    size: 489x1000
related_works:
  - key: mykhailyshyn2018investigation
    why: "the energy use in the same task"
  - key: mykhailyshyn2019research
    why: "comparison of three kinds of grippers"
---
Abstract: In this article influence of force of frontal resistance of air, acting on object of manipulation in the course of its transportation on a rectilinear trajectory, on the necessary loading capacity of Bernoulli gripping device is analyzed. The analytical dependences are provided for calculation of force of frontal resistance of air considering orientation of an object of manipulation during transportation. The main consistent patterns of influence of speed of transportation of an object of manipulation and its dimensions on force of frontal resistance of air are determined. Need of accounting for design models influence of forces of frontal resistance of air when determining the minimum necessary lifting force of Bernoulli gripping device is proved.
