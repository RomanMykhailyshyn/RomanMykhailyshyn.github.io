---
title: "Gripping Device for Textile Materials"
collection: publications
permalink: /publication/2022-Gripping Device for Textile Materials
excerpt: ''
date: 2023-10-01
venue: 'IEEE Transactions on Automation Science and Engineering'
paperurl: 'https://doi.org/10.1109/TASE.2022.3208796'
citation: 'R. Mykhailyshyn, V. Savkiv, A. Majewicz Fey, J. Xiao, (2023). &quot;Gripping Device for Textile Materials.&quot; <i>IEEE Transactions on Automation Science and Engineering</i>. 20(4), 2397–2408. https://doi.org/10.1109/TASE.2022.3208796.'
cite_key: mykhailyshyn2023gripping
kind: journal article
authors: ["Roman Mykhailyshyn", "Volodymyr Savkiv", "Ann Majewicz Fey", "Jing Xiao"]
topics: [deformable, pneumatic]
takeaway: "A Bernoulli gripper with a 3D-printed insert that stops fabric from vibrating, so a robot can grip porous textiles from a stack."
question: "How can a robot grip fabric, which lets air through and vibrates in the jet of a Bernoulli gripper?"
answer: "The paper adds a 3D-printed anti-vibration insert, a thin grid, to a Bernoulli gripper. The fabric is held against the grid instead of waving in the air jet, so the robot can pick up textiles in different positions and from a longer distance."
tested: "A theoretical model and experiments with an ABB IRB 120 robot, with inserts of 20 to 80% porosity and a supply pressure of up to 300 kPa."
limits: "The insert reduces vibration but does not remove it completely when several grippers work together. The model leaves out the bending of the insert."
basis: full text
key_points:
  - "In the model, the grip was strongest at a gap of 0.6 to 1.2 mm between the grid and the body of the gripper."
  - "The highest force in the experiments was 5.2 N, with an insert of 80% porosity at 300 kPa."
  - "For little vibration, the paper recommends an insert of 70 to 80% porosity and a supply pressure of 150 to 200 kPa."
  - "With the insert of 70% porosity, the model differed from the measurements by 6% on average at a gap of 0.5 mm and by 19% at 0.6 mm."
figures:
  - src: /images/papers/mykhailyshyn2023gripping-1.webp
    alt: "Exploded view of the gripper: hose, fitting, housing, conical insert, ring-shaped holder, round grid and screws"
    caption: "Parts of the gripper: housing (1), conical insert (4), holder (5) and the printed anti-vibration insert (6)."
    source: "Fig. 10 of the paper, © 2022 IEEE"
    size: 520x954
  - src: /images/papers/mykhailyshyn2023gripping-2.webp
    alt: "Line chart: the lifting force first grows with the gap, is highest between 0.6 and 1.2 mm and then falls slowly"
    caption: "Calculated lifting force F for different gaps h₁, supply pressures and air permeabilities of the fabric."
    source: "Fig. 9 of the paper, © 2022 IEEE"
    size: 1000x933
related_works:
  - key: mykhailyshyn2025vibration
    why: "the next design, with a grid that redirects the air"
  - key: mykhailyshyn2023finite
    why: "a simulation model of gripping porous objects"
  - key: mykhailyshyn2027dexterous
    why: "lifting fabric by one end with this gripper"
---
[Download paper here](https://doi.org/10.1109/TASE.2022.3208796)

Gripping and manipulating non-rigid and porous objects is an important challenge for manufacturing. Now there are many problems in handling textile materials from a stack or oriented in space. Therefore, the paper presents the design of an improved Bernoulli gripping device with an anti-vibration insert. The inventive gripper structure allows gripping and manipulating textile materials and partially eliminates the shortcomings present in the classic design of the gripper. A technique for theoretical modeling of a gripping device for textile materials has been developed. This made it possible to determine the rational parameters of the gripping device in terms of maximum attraction. Experimental study of power characteristics of gripping device for textile materials has been carried out. The choice of the thickness of the anti-vibration insert made by the 3D printing method is justified. The advantages of the design include enabling gripping of textile materials of manipulation at different position, orientation and from a longer distance. Influence of supply pressure on the beginning of object vibration is analyzed. Parameters of anti-vibration insert are defined for the operation of gripper without object vibration.
