---
title: "ARTiS: An Adaptive Robotic Gripper for Enhanced Tool Manipulation in Disassembly Applications"
collection: publications
permalink: /publication/2026-ARTiS
excerpt: ''
date: 2026-09-07
last_modified_at: 2026-12-31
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
limits: "Vibration of the tool can loosen the grip, and screwdrivers with very smooth handles can slip out. Using the YCB objects as tools was not tested."
basis: full text
related_works:
  - key: kojouharov2026soft
    why: "a soft vortex gripper for hand-like robots"
  - key: buenaventura2026flexible
    why: "learning manipulation from demonstrations"
---
[Listed on robot-manipulation.org](https://www.robot-manipulation.org/hardware)
[ARTiS project, videos and hardware files](https://romanmykhailyshyn.github.io/artis/)
[Download paper here](https://doi.org/10.1109/TASE.2026.3731571)

Grasping and holding tools while using them presents a considerable challenge not only for robots but also for humans. Such a challenge is particularly noticeable in processes involving assembly and disassembly, where efficiency and consistency depend on performing rapidly adaptive tasks. Nonetheless, contemporary robotic grasping technologies that can securely manipulate tools during operation frequently have significant constraints. In this paper, we introduce ARTiS (Adaptive Robotic Tool Gripper in Disassembly Systems), a novel gripper that combines the adaptability of soft grippers, the dexterity of anthropomorphic hands, and the robustness of rigid mechanisms with a soft palm and fingertips. This unique combination makes it possible to hold tools securely in a variety of situations through using active jamming in the palm and fin-ray adaptation in fingertips. Furthermore, high finger dexterity is achieved through the seven degrees of freedom design, which enables the fingertips to orient to any surface, both for automated solutions and collaborative tasks. A comprehensive evaluation was conducted using a range of conventional disassembly tools to assess the gripper’s compliance, durability, and functional versatility. More information, hardware instructions, and videos at [https://romanmykhailyshyn.github.io/artis/](https://romanmykhailyshyn.github.io/artis/).
