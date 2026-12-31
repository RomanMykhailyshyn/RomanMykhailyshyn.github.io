---
title: "Surface Illumination as a Factor Influencing the Efficacy of Defect Recognition on a Rolled Metal Surface Using a Deep Neural Network"
collection: publications
permalink: /publication/2024-Surface Illumination as a Factor Influencing the Efficacy of Defect Recognition on a Rolled Metal Surface Using a Deep Neural Network
excerpt: ''
date: 2024-03-20
last_modified_at: 2026-12-31
venue: 'Applied Sciences'
paperurl: 'https://doi.org/10.3390/app14062591'
citation: 'Pavlo Maruschak, Ihor Konovalenko, Yaroslav Osadtsa, Volodymyr Medvid, Oleksandr Shovkun, Denys Baran, Halyna Kozbur, Roman Mykhailyshyn (2024). &quot;Surface Illumination as a Factor Influencing the Efficacy of Defect Recognition on a Rolled Metal Surface Using a Deep Neural Network.&quot; <i>Applied Sciences</i>. 14(6):2591. https://doi.org/10.3390/app14062591.'
cite_key: maruschak2024surface
kind: journal article
authors: ["Pavlo Maruschak", "Ihor Konovalenko", "Yaroslav Osadtsa", "Volodymyr Medvid", "Oleksandr Shovkun", "Denys Baran", "Halyna Kozbur", "Roman Mykhailyshyn"]
license: CC BY 4.0
topics: [materials, sensing]
takeaway: "How bright should the light be when a neural network looks for defects on rolled steel? About 200 lx gave the best result."
question: "How does lighting change the way a neural network recognizes defects on rolled metal?"
answer: "The best result was reached at about 200 lx (Dice similarity coefficient of 0.93). Below about 150 lx, most defects were missed. Above about 250 lx, more small objects were wrongly recognized as defects."
tested: "One example surface of a steel sheet, lit by an LED unit and by an incandescent lamp at different brightness."
limits: "The numbers are for the tested steel surface and neural network. The method can be used to find the best lighting for other setups."
basis: full text
related_works:
  - key: beliakova2023research
    why: "keeping the light of LEDs stable"
---
[Download paper here](https://doi.org/10.3390/app14062591)

Modern neural networks have made great strides in recognising objects in images and are widely used in defect detection. However, the output of a neural network strongly depends on both the training dataset and the conditions under which the image was acquired for analysis. We have developed a software–hardware method for evaluating the effect of variable lighting on the results of defect recognition using a neural network model. The proposed approach allows us to analyse the recognition results of an existing neural network model and identify the optimal range of illumination at which the desired defects are recognised most consistently. For this purpose, we analysed the variability in quantitative parameters (area and orientation) of damage obtained at different degrees of illumination for two different light sources: LED and conventional incandescent lamps. We calculated each image’s average illuminance and quantitative parameters of recognised defects. Each set of parameters represents the results of defect recognition for a particular illuminance level of a given light source. The proposed approach allows the results obtained using different light sources and illumination levels to be compared and the optimal source type/illuminance level to be figured out. This makes implementing a defect detection environment that allows the best recognition accuracy and the most controlled product quality possible. An analysis of a steel sheet surface showed that the best recognition result was achieved at an illuminance of ~200 lx. An illuminance of less than ~150 lx does not allow most defects to be recognised, whereas an illuminance larger than ~250 lx increases the number of small objects that are falsely recognised as defects.
