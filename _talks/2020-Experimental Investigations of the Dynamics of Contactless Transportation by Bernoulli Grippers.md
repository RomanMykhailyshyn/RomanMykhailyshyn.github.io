---
title: "Experimental Investigations of the Dynamics of Contactless Transportation by Bernoulli Grippers"
collection: talks
type: "Conference Proceedings Talk"
permalink: /talks/2020-Experimental Investigations of the Dynamics of Contactless Transportation by Bernoulli Grippers
venue: "IEEE 6th International Conference on Methods and Systems of Navigation and Motion Control"
date: 2020-10-20
location: "Kyiv, Ukraine"
citation: 'R. Mykhailyshyn, V. Savkiv, F. Duchon, L. Chovanec, (2020). &quot;Experimental Investigations of the Dynamics of Contactless Transportation by Bernoulli Grippers.&quot; <i>2020 IEEE 6th International Conference on Methods and Systems of Navigation and Motion Control (MSNMC)</i>. 97-100. https://doi.org/10.1109/MSNMC50359.2020.9255521.'
cite_key: mykhailyshyn2020experimental
kind: conference paper
authors: ["Roman Mykhailyshyn", "Volodymyr Savkiv", "Frantisek Duchon", "Lubos Chovanec"]
topics: [orientation, pneumatic]
takeaway: "Smoothing the path of a Bernoulli gripper reduced the inertial loads on the carried object by up to 70% in experiments."
question: "How can a robot move a fragile object with a Bernoulli gripper without high dynamic loads?"
answer: "By smoothing the path. On a path that goes up and then sideways, smoothing reduced the inertial loads on the object by up to 70%. For a vertical path, the paper gives the minimum lifting force at different accelerations. This matters for fragile and easily deformed objects."
tested: "Experiments with an industrial robot and acceleration sensors on the gripper and on the object, at speeds of up to 1 m/s."
basis: abstract and presentation
key_points:
  - "Without smoothing, the object hits the side stops of the gripper at the corner of the path, with a force of 3 to 4 times its weight."
  - "Rounding the corner by up to 100 mm lowered the acceleration by 68% on average. Rounding it more changed little."
  - "The faster the robot accelerates upward, the more lifting force the gripper needs, so the acceleration should be limited there."
figures:
  - src: /images/papers/mykhailyshyn2020experimental-1.webp
    alt: "Orange industrial robot above a metal plate, next to a control panel and a monitor with signals"
    caption: "The robot with the Bernoulli gripper, and the acceleration signals on the screen."
    source: "Presentation of the paper at MSNMC 2020"
    size: 1000x521
  - src: /images/papers/mykhailyshyn2020experimental-2.webp
    alt: "Line chart: the acceleration falls until the rounding reaches about 100 mm and then stays almost the same"
    caption: "Acceleration of the object for different rounding of the corner (z) and speeds from 300 to 1000 mm/s."
    source: "Presentation of the paper at MSNMC 2020"
    size: 1000x438
related_works:
  - key: savkiv2018modeling
    why: "the best orientation on a curved path"
  - key: mykhailyshyn2017experimental
    why: "earlier experiments on the orientation"
---
Abstract: The article presents experimental studies of dynamics of contactless transportation of production facilities by Bernoulli gripping devices along vertical and vertical-horizontal trajectory. For the vertical trajectory, the minimum required lifting force is determined at various acceleration parameters. Dynamics of contactless transportation along vertical-horizontal trajectory is investigated and method of reduction of dynamic loads due to smoothing of trajectory of motion of gripping devices is proposed. Smoothing made it possible to reduce inertial loads on the object of manipulation up to 70%, which is relevant for fragile and easily deformed objects of production.
