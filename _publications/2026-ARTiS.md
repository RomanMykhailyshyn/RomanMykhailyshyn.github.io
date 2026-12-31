---
title: "ARTiS: An Adaptive Robotic Gripper for Enhanced Tool Manipulation in Disassembly Applications"
collection: publications
permalink: /publication/2026-ARTiS
excerpt: ''
date: 2026-09-07
venue: 'IEEE Transactions on Automation Science and Engineering'
paperurl: 'https://doi.org/10.1109/TASE.2026.3731571'
citation: 'Roman Mykhailyshyn, Yukiyasu Domae, and Kensuke Harada, (2026). &quot;ARTiS: An Adaptive Robotic Gripper for Enhanced Tool Manipulation in Disassembly Applications.&quot; <i>IEEE Transactions on Automation Science and Engineering</i>. 23, 16261-16279. https://doi.org/10.1109/TASE.2026.3731571.'
cite_key: mykhailyshyn2026artis
kind: journal article
authors: ["Roman Mykhailyshyn", "Yukiyasu Domae", "Kensuke Harada"]
preprint: "https://arxiv.org/abs/2609.03362"
topics: [adaptive]
takeaway: "ARTiS is a robotic gripper that holds and uses human tools with a soft jamming palm and adaptive fingertips. It grasped tools with 97% success."
question: "Can one robotic gripper pick up and use ordinary tools, such as screwdrivers, hammers and drills?"
answer: "ARTiS holds a tool with a soft palm that becomes stiff (active jamming) and with fingertips that adapt to its shape. The success rate was 97% for grasping and 68% for turning and using the tools. On 43 objects of the YCB set, 1229 of 1290 grasps succeeded (95%)."
tested: "Thirteen tools (nine screwdrivers, two hammers and two drills) with 30 attempts for each tool and stage, 43 objects of the YCB set, and a study with twelve people."
limits: "Vibration of the tool can loosen the grip, and one screwdriver with a very smooth handle slipped out. Using the YCB objects as tools was not tested."
basis: full text
key_points:
  - "The palm is a rubber ball filled with glass beads. It is soft while it closes around the tool and becomes stiff when the air is sucked out."
  - "At the tip of two screwdrivers, ARTiS could apply 5.4 and 7.8 times the force of the LEAP Hand with two fingers, and 20% and 33% more than the LEAP Hand with three fingers."
  - "The highest torque when tightening a screw was 4.79 N·m."
  - "When ARTiS held the part, people unscrewed three screws in 33.2 s instead of 39.1 s on average, including 8 s to set up the gripper."
figures:
  - src: /images/papers/mykhailyshyn2026artis-1.webp
    alt: "Section of the ARTiS gripper with labels, drawings of the finger movements and a diagram of the joints"
    caption: "Design of ARTiS: the jamming palm, the three fingers, the two kinds of fingertips and the kinematic diagram."
    source: "Fig. 4 of the paper, © 2026 IEEE"
    size: 1600x693
    wide: true
  - src: /images/papers/mykhailyshyn2026artis-2.webp
    alt: "Eight photos of the gripper picking up and turning a screwdriver"
    caption: "ARTiS takes a screwdriver from a holder: the palm presses on the handle and becomes stiff, the tool is lifted, two fingers grip it and turn it."
    source: "Fig. 12 of the paper, © 2026 IEEE"
    size: 1600x208
    wide: true
related_works:
  - key: kojouharov2026soft
    why: "a soft vortex gripper for hand-like robots"
  - key: buenaventura2026flexible
    why: "learning manipulation from demonstrations"
---
[ARTiS project, videos and hardware files](https://romanmykhailyshyn.github.io/artis/)
[Download paper here](https://doi.org/10.1109/TASE.2026.3731571)

Grasping and holding tools while using them presents a considerable challenge not only for robots but also for humans. Such a challenge is particularly noticeable in processes involving assembly and disassembly, where efficiency and consistency depend on performing rapidly adaptive tasks. Nonetheless, contemporary robotic grasping technologies that can securely manipulate tools during operation frequently have significant constraints. In this paper, we introduce ARTiS (Adaptive Robotic Tool Gripper in Disassembly Systems), a novel gripper that combines the adaptability of soft grippers, the dexterity of anthropomorphic hands, and the robustness of rigid mechanisms with a soft palm and fingertips. This unique combination makes it possible to hold tools securely in a variety of situations through using active jamming in the palm and fin-ray adaptation in fingertips. Furthermore, high finger dexterity is achieved through the seven degrees of freedom design, which enables the fingertips to orient to any surface, both for automated solutions and collaborative tasks. A comprehensive evaluation was conducted using a range of conventional disassembly tools to assess the gripper’s compliance, durability, and functional versatility. More information, hardware instructions, and videos at [https://romanmykhailyshyn.github.io/artis/](https://romanmykhailyshyn.github.io/artis/).
