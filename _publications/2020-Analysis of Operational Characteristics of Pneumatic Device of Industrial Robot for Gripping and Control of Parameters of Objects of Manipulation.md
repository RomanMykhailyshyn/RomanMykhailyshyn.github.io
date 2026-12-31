---
title: "Analysis of Operational Characteristics of Pneumatic Device of Industrial Robot for Gripping and Control of Parameters of Objects of Manipulation"
collection: publications
permalink: /publication/2020-Analysis of Operational Characteristics of Pneumatic Device of Industrial Robot for Gripping and Control of Parameters of Objects of Manipulation
excerpt: ''
date: 2020-01-01
venue: 'Lecture Notes in Intelligent Transportation and Infrastructure'
paperurl: ''
citation: 'V. Savkiv, R. Mykhailyshyn, F. Duchon, O. Prentkovskis, P. Maruschak, I. Diahovchenko (2020). &quot;Analysis of Operational Characteristics of Pneumatic Device of Industrial Robot for Gripping and Control of Parameters of Objects of Manipulation.&quot; <i>Lecture Notes in Intelligent Transportation and Infrastructure</i>. 504–510. https://doi.org/10.1007/978-3-030-38666-5_53.'
cite_key: savkiv2020analysis
kind: book chapter
book: "TRANSBALTICA XI: Transportation Science and Technology"
authors: ["Volodymyr Savkiv", "Roman Mykhailyshyn", "Frantisek Duchon", "Olegas Prentkovskis", "Pavlo Maruschak", "Illia Diahovchenko"]
topics: [pneumatic]
takeaway: "A Bernoulli gripper that can also check the dimensions and weight of the object it holds, designed with airflow simulation."
question: "Can a Bernoulli gripper measure an object while holding it?"
answer: "Yes. A small channel leads from the stepped nozzle to a pressure sensor. The pressure there shows the size of the gap between the gripper and the object. From it, the thickness and the weight of the object can be checked without touching its surface."
tested: "Airflow simulation in Ansys CFX at 400 kPa, with gaps of 0.05 to 1 mm."
limits: "The results come from simulation."
basis: full text
key_points:
  - "The thickness of an object is measured best at gaps of 0.2 to 0.4 mm, its weight at 0.12 to 0.25 mm."
  - "The attraction is strongest at a gap of about 0.3 mm."
  - "Such a gripper could sort objects by weight and check their thickness while it carries them."
figures:
  - src: /images/papers/savkiv2020analysis-1.webp
    alt: "Section drawing of the gripper above a flat object, with a pressure sensor"
    caption: "Section of the gripper with a stepped nozzle and a channel (6) to the pressure sensor."
    source: "Fig. 1 of the paper, © 2020 Springer Nature"
    size: 806x601
  - src: /images/papers/savkiv2020analysis-2.webp
    alt: "Line chart: below about 0.13 mm the gripper pushes the object away, at 0.3 mm the attraction is highest, about 36 N"
    caption: "Attraction force F at different gaps."
    source: "Fig. 5 of the paper, © 2020 Springer Nature"
    size: 748x606
related_works:
  - key: savkiv2021gripping
    why: "a gripper that checks the shape of antenna blanks"
  - key: savkiv2020justification
    why: "the shape of the nozzle and the active surface"
---
[Download paper here](https://link.springer.com/chapter/10.1007/978-3-030-38666-5_53)

The advantages of application in the transport and loading systems of gripping devices with the integrated functions of control of parameters of objects of transportation were substantiated. Modeling of Bernoulli gripping devices with a possibility of dimensional check and weight objects of manipulation is offered. Modeling of dynamics of course of air flow in step nozzle and in a radial interval between the interacting flat surfaces of Bernoulli gripping devices and object of manipulation is carried out. For modeling based on RANS equation of dynamics of viscous gas, SST-model of turbulence and γ-model of laminar and turbulent transition are used. As a result of numerical modeling in the program Ansys-CFX environment operational characteristics of Bernoulli gripping device and static characteristic of a measuring nozzle are defined.