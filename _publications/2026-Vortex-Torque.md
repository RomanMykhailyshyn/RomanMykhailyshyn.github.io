---
title: "Vortex-Induced Torque in Grasping Soft Objects: Influence of Geometry and Pneumatic Parameters"
collection: publications
permalink: /publication/2026-Vortex-Torque
excerpt: ''
date: 2026-11-04
last_modified_at: 2026-12-31
venue: 'arXiv preprint'
paperurl: 'https://doi.org/10.48550/arXiv.2611.06359'
citation: 'Roman Mykhailyshyn, Tomohiro Motoda, Ivan Virgala, Ann Majewicz Fey, and Yukiyasu Domae, (2026). &quot;Vortex-Induced Torque in Grasping Soft Objects: Influence of Geometry and Pneumatic Parameters.&quot; <i>arXiv preprint</i>. https://doi.org/10.48550/arXiv.2611.06359.'
cite_key: mykhailyshyn2026vortexinduced
kind: preprint
status: "Accepted for SII 2027"
preprint: "https://arxiv.org/abs/2611.06359"
authors: ["Roman Mykhailyshyn", "Tomohiro Motoda", "Ivan Virgala", "Ann Majewicz Fey", "Yukiyasu Domae"]
topics: [vortex]
takeaway: "How strongly a vortex gripper twists the soft object it holds, depending on the air pressure, the nozzles and the shape of the surface."
question: "How strongly does a vortex gripper twist a soft object?"
answer: "It depends on the pressure, the nozzles and the shape of the surface together. When the pressure rose from 100 to 400 kPa, the torque grew by 24% with nozzles of 0.6 mm and by 112% with nozzles of 1.0 mm (medians). Concave domes caused about twice the torque of convex ones, at most 21.8 N·mm."
tested: "Three grippers with nozzles of 0.6, 0.8 and 1.0 mm on 41 soft silicone surfaces at four pressures, ten times each: 4920 trials."
limits: "The torque was measured on the gripper and not on the object, so it can include other effects of the airflow. The surfaces were artificial."
basis: preprint
related_works:
  - key: mykhailyshyn2026investigating
    why: "the lifting force on the same kinds of surfaces"
  - key: mykhailyshyn2024lowcontact
    why: "the first design of this gripper"
  - key: kojouharov2026soft
    why: "a soft vortex gripper on a robotic hand"
---
[Download paper here](https://arxiv.org/abs/2611.06359)

Vortex grippers are commonly integrated into automated systems for handling objects with complex geometries in packaging, sorting, and assembling. However, their interaction with compliant objects remains difficult to predict, particularly with respect to the vortex-induced torque transmitted during grasping. This study investigates vortex-induced torque during the grasping of compliant objects and quantifies the coupled effects of supply pressure, tangential nozzle diameter, surface geometry, and curvature. The results show that increasing the tangential nozzle diameter primarily enhances the sensitivity of the generated torque to supply pressure rather than producing a uniformly higher torque. Surface geometry also strongly influences the rotational interaction, with dome-concave surfaces generally producing substantially greater torque than corresponding dome-convex surfaces, whereas the difference between cylindrical concave and convex surfaces is comparatively small. The strongest and most repeatable response was observed for a dome-concave surface exhibiting favorable object-gripper geometric matching. Among the evaluated machine-learning regression methods, Gaussian Process Regression provided the best overall predictive performance under repeated cross-validation, demonstrating that vortex-induced torque can be estimated from combined pneumatic and geometric parameters. These findings provide a basis for predicting and utilizing vortex-induced torque in the dexterous manipulation of soft objects.
