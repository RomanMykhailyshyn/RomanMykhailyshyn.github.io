---
title: "Peg-in-Bench: A Modular Benchmark for High-Precision Robotic Insertion"
collection: publications
permalink: /publication/2026-Peg-in-Bench
excerpt: ''
date: 2026-09-01
last_modified_at: 2026-12-31
venue: 'arXiv preprint'
paperurl: 'https://doi.org/10.48550/arXiv.2609.00906'
citation: 'Yosel Delgado, José G. Buenaventura-Carreón, Floris Erich, Roman Mykhailyshyn, Tomohiro Motoda, Koshi Makihara, and Yukiyasu Domae, (2026). &quot;Peg-in-Bench: A Modular Benchmark for High-Precision Robotic Insertion.&quot; <i>arXiv preprint</i>. https://doi.org/10.48550/arXiv.2609.00906.'
cite_key: delgado2026peginbench
kind: preprint
status: "Under review for SII 2027"
preprint: "https://arxiv.org/abs/2609.00906"
authors: ["Yosel Delgado", "José G. Buenaventura-Carreón", "Floris Erich", "Roman Mykhailyshyn", "Tomohiro Motoda", "Koshi Makihara", "Yukiyasu Domae"]
topics: [learning]
takeaway: "A set of 3D-printable pegs, holes and bases for testing how well robots insert parts in new arrangements."
question: "How can one set of parts test robotic insertion in many different arrangements?"
answer: "Peg-in-Bench consists of 3D-printed parts: five shapes of pegs, holes with three tolerances (0.1, 1 and 3 mm) that can be turned to eight angles, and bases that can be joined to larger structures. A program creates the arrangements and saves them as files, so that other laboratories can repeat the same test."
limits: "The paper does not yet contain results of robots on this benchmark. Light, friction and the position of the cameras are not varied."
basis: preprint
related_works:
  - key: buenaventura2026flexible
    why: "learning flexible manipulation"
  - key: iwakata2026improving
    why: "learning new tasks from few demonstrations"
---
[Parts and software](https://github.com/aistairc/peg-in-bench)
[Download paper here](https://arxiv.org/abs/2609.00906)

High-precision insertion remains a fundamental challenge in robotic manipulation due to the strict alignment requirements and contact-rich interactions involved. Although peg-in-hole tasks are widely used for evaluation, existing benchmarks often rely on fixed task configurations, limiting their ability to assess robustness and generalization across different insertion scenarios. This paper introduces a reconfigurable peg-in-hole benchmark designed to evaluate task generalization in high-precision insertion. The benchmark consists of a set of fully 3D-printable modular components, including multiple peg geometries, tolerance levels, and configurable base structures that can be combined to generate a large variety of insertion and assembly tasks. By varying object layouts, orientations, and task structures while maintaining controlled physical conditions, the benchmark enables systematic evaluation of adaptation to unseen scenarios. To support reproducibility, we additionally provide a scenario generation tool capable of producing standardized task configurations and machine-readable task descriptions. The scenario generation tool and the STL files of the benchmark pieces are available through the project repository: [https://github.com/aistairc/peg-in-bench](https://github.com/aistairc/peg-in-bench).
