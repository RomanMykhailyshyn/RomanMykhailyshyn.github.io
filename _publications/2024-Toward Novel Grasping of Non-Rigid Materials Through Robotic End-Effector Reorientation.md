---
title: "Toward Novel Grasping of Nonrigid Materials Through Robotic End-Effector Reorientation"
collection: publications
permalink: /publication/2024-Toward Novel Grasping of Non-Rigid Materials Through Robotic End-Effector Reorientation
excerpt: ''
date: 2024-08-01
venue: 'IEEE/ASME Transactions on Mechatronics'
paperurl: 'https://doi.org/10.1109/TMECH.2023.3337628'
citation: 'Roman Mykhailyshyn, Ann Majewicz Fey, and Jing Xiao, (2024). &quot;Toward Novel Grasping of Nonrigid Materials Through Robotic End-Effector Reorientation.&quot; <i>IEEE/ASME Transactions on Mechatronics</i>. 29(4), 2614-2624. https://doi.org/10.1109/TMECH.2023.3337628.'
cite_key: mykhailyshyn2024toward
kind: journal article
authors: ["Roman Mykhailyshyn", "Ann Majewicz Fey", "Jing Xiao"]
topics: [deformable, orientation]
takeaway: "Turning the gripper by up to 90° increases the force that holds films and fabrics, because friction helps the suction."
question: "Can a robot hold films and fabrics better by turning the gripper?"
answer: "Yes. The holding force grows as the gripper turns, for two reasons: the gripper loses less vacuum, and friction between the material and the gripper helps. At 90° the force was 22% to 900% higher than at 30°, depending on the material."
tested: "One film and six textiles at seven angles from 30° to 120°, ten times each: 490 experiments at a supply pressure of 100 kPa."
limits: "Changing the angle in real time under robot control is named as future work."
basis: full text
key_points:
  - "At 0° and 15° the holding force is close to zero, because air gets in under the lifted edge."
  - "The force is highest at 120°, but such a strong turn is hard for the robot because of collisions and singular positions of the arm."
  - "At 90° the force is only about 15% lower than at 120°, so the paper recommends this angle for picking and placing."
  - "The material bends into the holes of the gripper's grid, which works like additional friction. With this effect, the average error of the model is at most 5%."
figures:
  - src: /images/papers/mykhailyshyn2024toward-1.webp
    alt: "Four drawings: grasping, reorientation, start of the upward movement, loss of the holding force"
    caption: "The experiment: the gripper takes the material, turns and moves up while a sensor measures the force."
    source: "Fig. 10(a) of the paper, IEEE/ASME Transactions on Mechatronics, 2024"
    size: 806x1000
  - src: /images/papers/mykhailyshyn2024toward-2.webp
    alt: "Line chart: the holding force of all seven materials grows with the angle, most of all for material 1, which reaches 2 N at 90 degrees"
    caption: "Holding force of the seven materials at different angles of the gripper. Material 1 is the film, the others are textiles."
    source: "Fig. 18 of the paper, IEEE/ASME Transactions on Mechatronics, 2024"
    size: 1000x767
related_works:
  - key: mykhailyshyn2023increasing
    why: "the workshop paper on the same idea"
  - key: mykhailyshyn2027dexterous
    why: "turning the gripper while lifting fabric by one end"
---
[Download paper here](https://doi.org/10.1109/TMECH.2023.3337628)

While manipulation of rigid objects in the context of automated manufacturing has been well studied, there are few examples in the literature on how to handle the manipulation of nonrigid objects. One of the fundamental control challenges in manipulating nonrigid objects (e.g., films and fabrics) centers on the fact that the object inherently deforms during grasping and the object's center of mass also changes during manipulation. While pneumatic grippers are typically used in manufacturing applications for nonrigid objects today, their use remains fundamentally limited to planar manipulation due to the aforementioned challenges. In this article, we introduce a new approach for manipulating nonrigid objects by leveraging the effects of friction, reorientation, and a novel pneumatic gripper. We show that holding force increases with an increase in the orientation angle due to both reduction of depressurization within the suction cup, as well as the ability to leverage friction forces between the object and the gripper. The additional frictional forces present at the 90° case are also determined theoretically and experimentally for various films and fabrics. The paper further demonstrates the effectiveness of using reorientation up to an angle of 90° during manipulation of nonrigid materials in the vertical direction. This article is the first step towards future work in real-time robotic controlled reorientation of nonrigid objects during dexterous manipulation.
