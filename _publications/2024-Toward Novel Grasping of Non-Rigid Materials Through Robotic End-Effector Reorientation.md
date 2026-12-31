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
answer: "Yes. The holding force grows with the angle of the gripper, for two reasons: the suction cup loses less vacuum, and friction between the object and the gripper helps. The extra friction at 90° was calculated and measured for various films and fabrics."
tested: "Theory and experiments with films and fabrics, lifted vertically at angles of up to 90°."
limits: "Changing the angle in real time under robot control is named as future work."
basis: abstract
related_works:
  - key: mykhailyshyn2023increasing
    why: "the workshop paper on the same idea"
  - key: mykhailyshyn2027dexterous
    why: "turning the gripper while lifting fabric by one end"
---
[Download paper here](https://doi.org/10.1109/TMECH.2023.3337628)

While manipulation of rigid objects in the context of automated manufacturing has been well studied, there are few examples in the literature on how to handle the manipulation of nonrigid objects. One of the fundamental control challenges in manipulating nonrigid objects (e.g., films and fabrics) centers on the fact that the object inherently deforms during grasping and the object's center of mass also changes during manipulation. While pneumatic grippers are typically used in manufacturing applications for nonrigid objects today, their use remains fundamentally limited to planar manipulation due to the aforementioned challenges. In this article, we introduce a new approach for manipulating nonrigid objects by leveraging the effects of friction, reorientation, and a novel pneumatic gripper. We show that holding force increases with an increase in the orientation angle due to both reduction of depressurization within the suction cup, as well as the ability to leverage friction forces between the object and the gripper. The additional frictional forces present at the 90° case are also determined theoretically and experimentally for various films and fabrics. The paper further demonstrates the effectiveness of using reorientation up to an angle of 90° during manipulation of nonrigid materials in the vertical direction. This article is the first step towards future work in real-time robotic controlled reorientation of nonrigid objects during dexterous manipulation.
