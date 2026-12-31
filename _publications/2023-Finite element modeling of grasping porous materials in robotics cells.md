---
title: "Finite element modeling of grasping porous materials in robotics cells"
collection: publications
permalink: /publication/2023-Finite element modeling of grasping porous materials in robotics cells
excerpt: ''
date: 2023-11-01
last_modified_at: 2026-12-31
venue: 'Robotica'
paperurl: 'https://doi.org/10.1017/S0263574723001121'
citation: 'Roman Mykhailyshyn, Ann Majewicz Fey, Jing Xiao, (2023). &quot;Finite element modeling of grasping porous materials in robotics cells.&quot; <i>Robotica</i>. 41(11), 3485-3500. https://doi.org/10.1017/S0263574723001121.'
cite_key: mykhailyshyn2023finite
kind: journal article
pdf: /publication/mykhailyshyn2023finite.pdf
license: CC BY 4.0
online: 2023-08-17
authors: ["Roman Mykhailyshyn", "Ann Majewicz Fey", "Jing Xiao"]
topics: [deformable, pneumatic]
takeaway: "A simulation model for gripping porous objects such as fabric. Its lifting force differs from experiments by 13%."
question: "How can the force of a gripper on fabric, which lets air through, be simulated?"
answer: "The model represents the porous object by a channel through which the air flows. The length of this channel is chosen to match the permeability of the material. For three textile materials, the calculated lifting force differs from the measured force by 13%. The pressure on the fabric is uneven, so the paper recommends feeding the air into the chamber through radial holes."
tested: "Finite element simulation with the SST turbulence model, and experiments with three textile materials."
limits: "If the anti-vibration insert or the gap of the ring nozzle changes, the parameters of the model have to be determined again."
basis: full text
related_works:
  - key: mykhailyshyn2023gripping
    why: "the gripper that is modeled here"
  - key: alkis2026robotic
    why: "automatic tests of materials with a gripper"
---
[Download paper here](https://www.cambridge.org/core/journals/robotica/article/finite-element-modeling-of-grasping-porous-materials-in-robotics-cells/2F3370037A36269D8690047F8A488880)

Handling and manipulating flexible porous objects is one of the main challenges in robotics for household and industrial tasks. Improving the design of grippers for flexible objects of manipulation is an important stage in the development of this topic. This article proposes a method of modeling a gripper for porous objects using the finite element method. It identifies the main parameters of the model that will affect the grasping force and the permeability of porous objects. The power characteristics of the obtained gripper model for different supply pressures, with varying porosity of the manipulated objects, are determined. The obtained characteristics are then used to find the correspondence of channel length for three textile materials with different permeable properties. An experimental study of the lifting force is conducted, and a comparison is made with the obtained modeling data for the presented samples. Additionally, using the obtained simulation data, an analysis of the pressure distribution on the surface of the porous object of manipulation is performed. As a result, it is found that the gripping device must use a design with elements to stabilize the distribution of pressure in its chamber, which will increase the stability of the gripping process.
