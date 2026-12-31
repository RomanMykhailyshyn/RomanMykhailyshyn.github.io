---
title: "Optimization of design parameters of Bernoulli gripper with an annular nozzle"
collection: talks
type: "Conference Proceedings Talk"
permalink: /talks/2019-Optimization of design parameters of Bernoulli gripper with an annular nozzle
venue: "Transport Means - Proceedings of the International Conference"
date: 2019-10-02
location: "Palanga, Lithuania"
citation: 'V. Savkiv, R. Mykhailyshyn, P. Maruschak, L. Chovanec, E. Prada, I. Virgala, O. Prentkovskis, (2019). &quot;Optimization of design parameters of Bernoulli gripper with an annular nozzle.&quot; <i>Transport Means - Proceedings of the International Conference</i>. 423-428.'
paperurl: "https://www.researchgate.net/profile/Roman-Mykhailyshyn/publication/337146506_Optimization_of_Design_Parameters_of_Bernoulli_Gripper_with_an_Annular_Nozzle/links/5dc71ffba6fdcc575038432a/Optimization-of-Design-Parameters-of-Bernoulli-Gripper-with-an-Annular-Nozzle.pdf"
cite_key: savkiv2019optimization
kind: conference paper
authors: ["V. Savkiv", "R. Mykhailyshyn", "P. Maruschak", "L. Chovanec", "E. Prada", "I. Virgala", "O. Prentkovskis"]
topics: [pneumatic]
takeaway: "In simulation, a curved surface raised the lifting force of a Bernoulli gripper with a ring nozzle by up to 60%, a supersonic nozzle by another 15%."
question: "How should a Bernoulli gripper with a ring-shaped nozzle be designed?"
answer: "With a surface that is first flat and then curved (toroidal), and with a supersonic nozzle. In the simulation the surface raised the lifting force by up to 60%. The nozzle added another 15%, with only 5% more air."
tested: "Airflow simulation in Ansys CFX."
limits: "The results come from simulation."
basis: full text
key_points:
  - "The air leaves the usual (transonic) nozzle at 370 m/s and the supersonic nozzle at 550 m/s."
  - "The supersonic nozzle reaches its highest force at a larger gap. This helps with rough objects and objects that are not quite flat."
figures:
  - src: /images/papers/savkiv2019optimization-1.webp
    alt: "Two simulation pictures: the air is fast over a longer distance in the supersonic nozzle"
    caption: "Speed of the air in a transonic (left) and a supersonic (right) ring nozzle."
    source: "Fig. 5 of the paper, Transport Means 2019"
    size: 1600x536
    wide: true
  - src: /images/papers/savkiv2019optimization-2.webp
    alt: "Line chart: the design with the supersonic nozzle and the toroidal surface has the highest force, about 48 N at 0.2 mm; the usual gripper reaches about 26 N"
    caption: "Lifting force of the three designs at different gaps h."
    source: "Fig. 7 of the paper, Transport Means 2019"
    size: 1299x900
    wide: true
related_works:
  - key: mykhailyshyn2022influence
    why: "the air supply of a gripper with a ring nozzle"
  - key: mykhailyshyn2023optimization
    why: "the same question for a round nozzle"
---
Abstract: Functional application advantages of the contactless Bernoulli grippers with an annular nozzle at robotization of handling operations are presented in the current paper. The method of calculation of power characteristics of Bernoulli grippers is presented as well. Computational modeling of dynamics of air flow in the camera, an annular nozzle of Bernoulli gripper and in a radial interval between its active surface and a surface of a flat object of transportation is for this purpose carried out. Modeling is carried out in the environment of computing hydraulic gas dynamics of AnsysCFX with use of SST of γ-model of turbulence. For increase in power characteristics of Bernoulli grippers’ options of constructive improvement of a form of an annular nozzle and its active surface are offered. What is more, the results of computational modeling of Bernoulli grippers with different design data are presented, contrastive analysis of constructions is carried out. 
