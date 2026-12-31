---
title: "Usage of Light-Emitting-Diode Lamps in Decorative Lighting"
collection: talks
type: "Conference Proceedings Talk"
permalink: /talks/2019-Usage of Light-Emitting-Diode Lamps in Decorative Lighting
venue: "IEEE 20th International Conference on Computational Problems of Electrical Engineering (CPEE)"
date: 2019-09-15
location: "Lviv-Slavske, Ukraine"
citation: 'I. Belyakova, V. Medvid, V. Piscio, O. Shkodzinsky, R. Mykhailyshyn, M. Markovych, (2019). &quot;Usage of Light-Emitting-Diode Lamps in Decorative Lighting.&quot; <i>2019 IEEE 20th International Conference on Computational Problems of Electrical Engineering (CPEE)</i>. 1-4. https://doi.org/10.1109/CPEE47179.2019.8949154.'
cite_key: belyakova2019usage
kind: conference paper
authors: ["Iryna Belyakova", "Volodymyr Medvid", "Vadim Piscio", "Oleh Shkodzinsky", "Roman Mykhailyshyn", "Mariya Markovych"]
topics: [lighting]
takeaway: "A circuit that dims LED lamps without a built-in controller for decorative lighting, with the limits of its voltage and current."
question: "Can LED lamps without a built-in controller be dimmed for decorative lighting?"
answer: "Yes, by lowering the supply voltage in steps with a transformer. The light of the lamps studied can be reduced up to six times, and they stay on even if the supply voltage drops by another 10%."
tested: "Calculations and measurements for one type of lamp (E27, 3 W)."
limits: "At low voltage the shape of the current gets worse and may exceed the permitted values."
basis: authors' manuscript
key_points:
  - "The example is the ceiling of a café that looks like a night sky, with about 1300 LED lamps of 3 W."
  - "The circuit is simple and cheap: one transformer with several outputs and a switch."
  - "At the nominal voltage, the harmonic factor of the current is 0.4 to 0.5. Below 100 V it reaches 0.9."
figures:
  - src: /images/papers/belyakova2019usage-1.webp
    alt: "Ceiling covered with rows of small round lamps"
    caption: "The café ceiling with LED lamps."
    source: "Fig. 1 of the authors' manuscript, © 2019 IEEE"
    size: 936x695
  - src: /images/papers/belyakova2019usage-2.webp
    alt: "Two oscilloscope screens: at the lower voltage the current flows only in short peaks"
    caption: "Voltage (1) and current (2) of a lamp at 220 V (a) and at 69.9 V (b)."
    source: "Oscillogram from the authors' manuscript, © 2019 IEEE"
    size: 657x1000
related_works:
  - key: belyakova2021optimization
    why: "LED drivers and temperature"
---
<br/><img src='/images/CPEE.jpg' alt='Program and name badge of the CPEE 2019 conference' width='500' height='375'>
<br />
Abstract: The article considers the usage light-emitting-diode lamps in decorative lighting. The possibility of adjusting the brightness of the illumination of LED lamps, which do not have an integrated controller of regulating process of luminous flux, is considered. The electric circuit of the lighting system is proposed. The limits of voltage and current regulation are calculated. The estimation of the quality of electric energy input is given.
