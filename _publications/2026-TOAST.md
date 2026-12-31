---
title: "TOAST: Stochastic Robot Action Tokenization for Autoregressive Vision-Language-Action Models"
collection: publications
permalink: /publication/2026-TOAST
excerpt: ''
date: 2026-10-01
last_modified_at: 2026-12-31
venue: 'arXiv preprint'
paperurl: 'https://doi.org/10.48550/arXiv.2610.00899'
citation: 'Keisuke Shirai, Tomohiro Motoda, Hanbit Oh, Ryoichi Nakajo, Roman Mykhailyshyn, Ryo Hanai, Shotaro Miwa, and Yukiyasu Domae, (2026). &quot;TOAST: Stochastic Robot Action Tokenization for Autoregressive Vision-Language-Action Models.&quot; <i>arXiv preprint</i>. https://doi.org/10.48550/arXiv.2610.00899.'
cite_key: shirai2026toast
kind: preprint
status: "Under review for ICRA 2027"
preprint: "https://arxiv.org/abs/2610.00899"
authors: ["Keisuke Shirai", "Tomohiro Motoda", "Hanbit Oh", "Ryoichi Nakajo", "Roman Mykhailyshyn", "Ryo Hanai", "Shotaro Miwa", "Yukiyasu Domae"]
topics: [learning]
takeaway: "TOAST trains robot policies with many token sequences for the same movement. It helps most when there are few demonstrations."
question: "Can a robot learn more from the same demonstrations if each movement is written in more than one way?"
answer: "Yes. Vision-language-action models write the movements of a robot as tokens, usually in one fixed way. During training, TOAST picks at random from many token sequences that stand for the same movement. On four real tasks this raised the mean success rate by 15.8 points to 50.8%. In simulation the gain was largest with the least data."
tested: "The LIBERO benchmark with all of its data down to 1/16 of it, and four tasks on a Franka Research 3 robot with 60 to 200 demonstrations each."
limits: "It cannot be used directly with learned (vector-quantized) tokens, and only one type of robot arm was tested."
basis: preprint
related_works:
  - key: motoda2026selfsupervised
    why: "touch and proximity sensors for learning"
  - key: iwakata2026improving
    why: "pretraining with simple generated scenes"
---
[Project page](https://kskshr.github.io/toast/)
[Download paper here](https://arxiv.org/abs/2610.00899)

Autoregressive Vision-Language-Action models often represent continuous robot actions as discrete token sequences, enabling action prediction with standard next-token objectives. FAST has substantially improved this representation by compactly encoding action containing diverse temporal frequencies into relatively few tokens. However, while such compression reduces the number of action tokens required for autoregressive prediction, it does not necessarily improve the efficiency of policy learning from limited demonstrations. In particular, FAST typically assigns a single deterministic tokenization to each quantized action sequence, although multiple token sequences can represent and decode to the same robot motion. We investigate whether exploiting this representational redundancy can improve policy learning. In this paper, we propose TOkenization of Action sequences with STochastic sampling (TOAST), a stochastic action tokenization method that samples alternative tokenizations of the same quantized action sequence during policy training. This diversifies the discrete supervision while preserving the underlying robot action and requires no additional demonstrations. Experiments on LIBERO show that TOAST consistently improves over its deterministic counterpart, with the improvement increasing as training data decreases, achieving a 6.8 point gain in success rate when only 1/16 of training data is available. Across four real-robot manipulation tasks, TOAST further improves mean success rate by 15.8 points over the deterministic counterpart. These results demonstrate the effectiveness of stochastic action tokenization for autoregressive robot policy learning, particularly when training data are limited.
