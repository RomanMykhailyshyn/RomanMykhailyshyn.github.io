---
title: "How Bernoulli Grippers Work and How to Design Them"
permalink: /bernoulli-gripper/
description: "A Bernoulli gripper lifts objects with air and hardly touches them. See when to use it instead of a vacuum cup and how to design its nozzle, gap and air supply."
share_image: share/bernoulli-gripper.jpg
share_alt: "A Bernoulli gripper cut open: air flows down through the nozzle and out through the gap, and the object is lifted"
tutorial: true
order: 1
project: /portfolio/portfolio-6/
research:
  - key: mykhailyshyn2023optimization
    why: "The pressure in the gap, the shape of the nozzle, the best diameter and the best gap."
  - key: mykhailyshyn2022influence
    why: "Grippers with a ring nozzle: its radius, the air inlet, the hose fitting and the power for each kilogram."
  - key: mykhailyshyn2022threedimensional
    why: "3D-printed grippers: thin layers, the size of the hole in the model and the measured lifting force."
  - key: mykhailyshyn2022systematic
    why: "How Bernoulli grippers compare with vacuum cups and vortex grippers, and how much they usually lift."
  - key: savkiv2021gripping
    why: "How much force is lost on curved objects."
  - key: mykhailyshyn2021substantiation
    why: "The shape and the number of the friction pads."
  - key: savkiv2019gasdynamic
    why: "What happens when the center of mass is not under the gripper."
  - key: mykhailyshyn2023gripping
    why: "The insert that stops fabric from vibrating."
  - key: mykhailyshyn2025vibration
    why: "How to turn the air jet away from the fabric, and the photos with smoke."
  - key: savkiv2017energy
    why: "The energy for moving an object with and without tilting it, for different masses and accelerations."
  - key: savkiv2018modeling
    why: "The same for a curved path."
last_modified_at: 2026-12-31
---
A Bernoulli gripper lifts objects with compressed air and hardly touches them. It is a type of non-contact gripper, also called a jet gripper. The air rushes through the narrow gap between the gripper and the object, the pressure in the gap falls, and the object is lifted towards the gripper. Robots use it for thin, fragile, hot or flexible objects, such as semiconductor wafers, solar cells, circuit boards, food, leather and fabric.

This page explains how the gripper works, when it is the right choice and how to design one. Most numbers come from our own simulations and experiments, and each one is linked to its paper.

<div class="brief" markdown="1">
## The short answer

* **When to use it.** For flat objects that are thin, fragile, hot or flexible ([Mykhailyshyn et al., Transport, 2022][transport-2022]). For small objects that are soft, curved or uneven, look at the [vortex gripper](/vortex-gripper/) first.
* **How to design it.** Round the edges of the nozzle. In our simulations, this gave 30 to 50% more lifting force for 4 to 8% more air ([Mykhailyshyn et al., Machines, 2023][machines-2023]). For a nozzle of 6&nbsp;mm diameter at a supply pressure of 300&nbsp;kPa, the best outer diameter was 50&nbsp;mm and the best gap was 0.3&nbsp;mm ([Mykhailyshyn et al., Machines, 2023][machines-2023]).
* **How much it lifts.** In our tests at 300&nbsp;kPa, with a gripper diameter of 60&nbsp;mm and a gap of 0.4&nbsp;mm, an aluminum gripper lifted with 30&nbsp;N and the best 3D-printed gripper with 24&nbsp;N ([Mykhailyshyn et al., Robotics, 2022][robotics-2022]).
* **What to keep in mind.** The gripper must come very close: it grips only from a distance of 0.2 to 2&nbsp;mm, depending on the weight of the object ([Mykhailyshyn and Xiao, Applied Sciences, 2022][applsci-2022]). Fabric vibrates in the air jet, so it needs a gripper with an insert against vibration ([Mykhailyshyn et al., IEEE T-ASE, 2023][tase-2023]).
</div>

## How it works

<div class="guide-split">
<figure>
<img src="/images/bernoulli/how-it-works.svg" alt="Cross-section of a Bernoulli gripper: air flows down through the nozzle and outward through the gap above the object. The curve below shows 300 kPa above atmospheric pressure under the nozzle and up to 70 kPa below it in the ring around the nozzle." width="560" height="512">
<figcaption markdown="span">Pressure above and below atmospheric pressure, calculated for a gripper of 30&nbsp;mm diameter with a gap of 0.2&nbsp;mm at a supply pressure of 300&nbsp;kPa ([Mykhailyshyn et al., Machines, 2023][machines-2023]). The gap is drawn larger than it is.</figcaption>
</figure>
<div markdown="1">
1. **Air leaves the nozzle.** It hits the object. Right under the nozzle the pressure is high and pushes the object away.
2. **Air rushes through the gap.** If the supply pressure is more than 30&nbsp;kPa above atmospheric pressure, the air reaches the speed of sound at the edge of the nozzle. Then it becomes even faster, and its pressure falls below atmospheric pressure. Farther out it slows down suddenly ([Mykhailyshyn et al., Machines, 2023][machines-2023]).
3. **Atmospheric pressure lifts the object.** The pressure below the object is now higher than the pressure above it.
4. **Friction pads hold the object.** They set the gap and keep the object from sliding sideways.
{: .guide-steps}
</div>
</div>

The suction around the nozzle is weaker than the push under it, but it acts on a much larger area. In total, the gripper in the drawing lifts with 11.5&nbsp;N, enough to hold about 1&nbsp;kg.

## When to use it

| Gripper | Works well for | Keep in mind |
| ------- | -------------- | ------------ |
| **Bernoulli gripper** | Flat objects that are thin, fragile, hot or flexible. Rough surfaces, food, leather and fabric are possible too. | It grips only from a distance of 0.2 to 2&nbsp;mm, and it uses air as long as it holds the object. |
| **Vacuum cup** | Smooth, airtight surfaces: glass, metal, stone, wood, plastic. | It fails on fabric, which lets air through. Large cups can bend or break thin plates, and hot objects wear the cups out quickly. |
| **[Vortex gripper](/vortex-gripper/)** | Soft or uneven surfaces, such as circuit boards with soldered parts or objects with holes. Its force depends less on the gap. | Rough surfaces weaken it more than a Bernoulli gripper. |
{: .guide-table .guide-table--compare}

The comparison is based on our review of pneumatic grippers ([Mykhailyshyn et al., Transport, 2022][transport-2022]). The review also gives typical loads: up to 1&nbsp;kg for a gripper with a round nozzle and up to 10&nbsp;kg for one with a ring nozzle. For parts above 5&nbsp;kg and for large parts, use several grippers at a lower pressure. They share the load and need less energy ([Mykhailyshyn and Xiao, Applied Sciences, 2022][applsci-2022]).

<div class="guide-videos">
<figure>
<iframe width="560" height="315" src="https://www.youtube.com/embed/nIoEO3vjNYQ" title="A vacuum cup fails to lift fabric" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<figcaption>A vacuum cup fails to lift fabric.</figcaption>
</figure>
<figure>
<iframe width="560" height="315" src="https://www.youtube.com/embed/2Dp1j-EONhM" title="A Bernoulli gripper made for fabric lifts it" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<figcaption>A Bernoulli gripper made for fabric lifts it.</figcaption>
</figure>
</div>

Two kinds of objects are difficult:

* **Curved objects.** If the curve has a radius of 0.6&nbsp;m, the force is 39% lower than on a flat object. From a radius of 3&nbsp;m, there is no difference ([Savkiv et al., Transport, 2021][transport-2021]).
* **Off-center objects.** If the center of mass is not under the gripper, the object tilts and the gap becomes uneven ([Savkiv et al., Vacuum, 2019][vacuum-2019]).

## How much it can lift

The gap matters most. If the object is too close, the air jet pushes it away. As the gap grows, the lifting force rises to its peak and then falls again. More supply pressure gives more force.

{% include bernoulli-charts.html %}

Experiments show the same behavior. At 300&nbsp;kPa, an aluminum gripper of 60&nbsp;mm diameter was strongest at a gap of 0.4&nbsp;mm, where it lifted with 30&nbsp;N ([Mykhailyshyn et al., Robotics, 2022][robotics-2022]).

## Design rules

| Part | Rule | Effect |
| ---- | ---- | ------ |
| **Nozzle edges** | Round them on both sides. | 30 to 50% more force for 4 to 8% more air ([Mykhailyshyn et al., Machines, 2023][machines-2023]) |
| **Narrowest part of the nozzle** | Diameter <i>d</i> = √(<i>k</i> · <i>r</i> · <i>h</i>), with <i>k</i> = 10.4 to 12, nozzle radius <i>r</i> and gap <i>h</i>. Example: 2.5 to 2.7&nbsp;mm for <i>r</i> = 3&nbsp;mm and <i>h</i> = 0.2&nbsp;mm. | Less push under the nozzle ([Mykhailyshyn et al., Machines, 2023][machines-2023]) |
| **Outer diameter** | 50&nbsp;mm for a 6&nbsp;mm nozzle. Between 40 and 60&nbsp;mm the force is almost the same. | A gripper of 80&nbsp;mm diameter lifts with 22% less force ([Mykhailyshyn et al., Machines, 2023][machines-2023]) |
| **Gap** | 0.3&nbsp;mm for a rounded nozzle, 0.2 to 0.3&nbsp;mm for a ring nozzle, 0.3 to 0.4&nbsp;mm for a 3D-printed gripper. | Most force ([Mykhailyshyn et al., Machines, 2023][machines-2023]; [Mykhailyshyn and Xiao, Applied Sciences, 2022][applsci-2022]; [Mykhailyshyn et al., Robotics, 2022][robotics-2022]) |
| **Friction pads** | Make them as high as the best gap. Use elliptical pads that cover 73% of the gap at the edge. | Up to 7% more force than without pads ([Mykhailyshyn et al., IJMMME, 2021][ijmmme-2021]) |
| **Air inlet** | From the side, not from above. | An inlet from above can cost 13% of the force ([Mykhailyshyn and Xiao, Applied Sciences, 2022][applsci-2022]) |
| **Hose fitting** | Inner diameter of 5 to 6&nbsp;mm at 200 to 300&nbsp;kPa, 7 to 8&nbsp;mm at 400 to 500&nbsp;kPa. | An opening of only 2.5&nbsp;mm can cost 55% of the force ([Mykhailyshyn and Xiao, Applied Sciences, 2022][applsci-2022]) |
| **Ring nozzle** | Radius of 20&nbsp;mm instead of 15&nbsp;mm in a gripper of 60&nbsp;mm diameter. | 25% less energy: 105&nbsp;W for each kilogram ([Mykhailyshyn and Xiao, Applied Sciences, 2022][applsci-2022]) |
{: .guide-table}

The rules for the air inlet and the hose fitting were also calculated for a ring nozzle in a gripper of 60&nbsp;mm diameter.

## 3D-printed grippers

A simple FDM printer is enough. In our tests the best printed gripper lifted with 24&nbsp;N, and the aluminum gripper with 30&nbsp;N. Three things help ([Mykhailyshyn et al., Robotics, 2022][robotics-2022]):

* **Thin layers.** Layers of 0.05&nbsp;mm gave the most force, because the surface is smoother.
* **A larger hole in the model.** Small holes come out too small. For a 6&nbsp;mm nozzle, the hole in the model had to be 6.325&nbsp;mm with one PLA filament. Other filaments shrink differently, so print a test piece first.
* **A fine model.** Save the STL file with a small angular tolerance, such as 0.5°, and print the nozzle upright.

## Fabric and other soft objects

<div class="guide-split guide-split--photo">
<figure>
<img src="/images/Jet_gripper_air-flow.jpg" alt="Smoke showing the air jet of a modified Bernoulli gripper in three photos, each with a different flow direction" width="900" height="1414">
<figcaption markdown="span">Smoke shows the air jet at 200&nbsp;kPa. From top to bottom: a grid without a rounded edge, with an edge of 3&nbsp;mm and with an edge of 5&nbsp;mm ([Mykhailyshyn et al., IEEE CASE, 2025][case-2025]). The picture was a finalist in the [Wiki Science Competition 2025](/posts/2026/7/Wiki/).</figcaption>
</figure>
<div markdown="1">
Fabric lets air through, and the jet makes it flutter. Two ideas help:

* **An insert in the gripper.** A 3D-printed insert stops the vibration. The gripper then picks up fabric in different positions and from a longer distance ([Mykhailyshyn et al., IEEE T-ASE, 2023][tase-2023]).
* **A guided air jet.** The jet is blocked or turned away from the fabric, as the smoke shows ([Mykhailyshyn et al., IEEE CASE, 2025][case-2025]).

How to build such a gripper and how to move the fabric is explained in the tutorial on [grasping textiles](/grasping-textiles/). More videos and all tested materials are on the page [Grasping and Manipulation of Deformable Objects](/portfolio/portfolio-1/).
</div>
</div>

## Moving objects with less air

When a robot speeds up, the gripper needs more force to keep hold of the object. If the robot turns the gripper over, so that the object lies on it, and tilts it in the right way, gravity and inertia press the object against the pads, and less air is enough.

For an ABB IRB 4600 robot, the calculated energy for one transport task fell by 7 to 54%, depending on how the object was picked up and how fast the robot moved ([Savkiv et al., Journal of Electrical Engineering, 2017][jee-2017]). With this robot, tilting only pays off for objects above 0.6&nbsp;kg and accelerations above 3&nbsp;m/s². In another example, on a curved path, the energy fell by 41% ([Savkiv et al., IJARS, 2018][ijars-2018]).

More about this is in the tutorial on [gripper orientation](/gripper-orientation/).

{% include tutorial-research.html tutorial=page %}

[machines-2023]: /publication/2023-Optimization%20of%20Outer%20Diameter%20Bernoulli%20Gripper%20with%20Cylindrical%20Nozzle
[applsci-2022]: /publication/2022-Influence%20of%20Inlet%20Parameters%20on%20Power%20Characteristics%20of%20Bernoulli%20Gripping%20Devices%20for%20Industrial%20Robots
[robotics-2022]: /publication/2022-Three-Dimensional%20Printing%20of%20Cylindrical%20Nozzle%20Elements%20of%20Bernoulli%20Gripping%20Devices%20for%20Industrial%20Robots
[transport-2022]: /publication/2022-A%20systematic%20review%20on%20pneumatic%20gripping%20devices%20for%20industrial%20robots
[transport-2021]: /publication/2021-Gripping%20Devices%20of%20Industrial%20Robots%20for%20Manipulating%20Offset%20Dish%20Antenna%20Billets%20and%20Controlling%20their%20Shape
[ijmmme-2021]: /publication/2021-Substantiation%20of%20Parameters%20of%20Friction%20Elements%20of%20Bernoulli%20Grippers%20With%20a%20Cylindrical%20Nozzle
[vacuum-2019]: /publication/2019-Gasdynamic%20analysis%20of%20the%20Bernoulli%20grippers%20interaction%20with%20the%20surface%20of%20flat%20objects%20with%20displacement%20of%20the%20center%20of%20mass
[tase-2023]: /publication/2022-Gripping%20Device%20for%20Textile%20Materials
[case-2025]: /talks/2025-CASE
[jee-2017]: /publication/2017-Energy%20efficiency%20analysis%20of%20the%20manipulation%20process%20by%20the%20industrial%20objects%20with%20the%20use%20of%20Bernoulli%20gripping%20devices-3
[ijars-2018]: /publication/2018-Modeling%20of%20Bernoulli%20gripping%20device%20orientation%20when%20manipulating%20objects%20along%20the%20arc-4
