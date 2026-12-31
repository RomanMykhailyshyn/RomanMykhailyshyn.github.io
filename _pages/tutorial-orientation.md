---
title: "How Gripper Orientation Affects Holding Force and Energy Consumption"
permalink: /gripper-orientation/
description: "The angle of a gripper decides how much force it needs. See measured forces for fabric, film and rigid parts, the best tilt, and when tilting saves energy."
share_image: share/gripper-orientation.jpg
share_alt: "Two drawings: a part below the gripper needs 22 N, a part on top of the tilted gripper needs 0 N"
tutorial: true
order: 4
project: /portfolio/portfolio-7/
research:
  - key: mykhailyshyn2024toward
    why: "How the angle of the gripper changes the holding force for one film and six textiles."
  - key: savkiv2017energy
    why: "The equation for the force, and the energy for a straight path with different masses and accelerations."
  - key: savkiv2018modeling
    why: "The same for a curved path."
  - key: mykhailyshyn2017experimental
    why: "Measured forces for a rigid block on a robot, and the effect of slippery pads."
  - key: mykhailyshyn2019research
    why: "Bernoulli, vortex and vacuum grippers with a plate of 4 kg."
  - key: mykhailyshyn2018analysis
    why: "Air resistance of large and light parts, and the force while the robot turns them."
  - key: mykhailyshyn2018investigation
    why: "What a longer extender between the robot and the gripper costs."
  - key: savkiv2017orientation
    why: "Parts whose center of mass is not under the gripper."
  - key: mykhailyshyn2027dexterous
    why: "Moving and turning together saves energy with fabric."
sources:
  - text: "G. Mantriota"
    title: "Theoretical model of the grasp with vacuum gripper"
    venue: "Mechanism and Machine Theory"
    year: 2007
    doi: 10.1016/j.mechmachtheory.2006.03.003
    why: "The contact forces between a suction cup and an object."
  - text: "G. Mantriota"
    title: "Optimal grasp of vacuum grippers with multiple suction cups"
    venue: "Mechanism and Machine Theory"
    year: 2007
    doi: 10.1016/j.mechmachtheory.2006.02.007
    why: "How much vacuum and friction several suction cups need, and where they should hold the object."
  - text: "M. Maggi, G. Mantriota, G. Reina"
    title: "Influence of the Dynamic Effects and Grasping Location on the Performance of an Adaptive Vacuum Gripper"
    venue: "Actuators"
    year: 2022
    doi: 10.3390/act11020055
    why: "What the movement and the place of the grip change for a vacuum gripper that adapts to the object."
last_modified_at: 2026-12-31
---
The same gripper can hold an object firmly at one angle and lose it at another. Gravity always pulls down and inertia pulls against the movement, no matter how the gripper is turned. A robot can use this without new hardware. It only has to move its wrist in a different way.

This tutorial is for grippers that hold an object on one side with air: suction cups, Bernoulli grippers and vortex grippers. It covers flexible sheets, rigid parts and energy. Most numbers come from our own papers, and each one is linked to its source.

<div class="brief" markdown="1">
## The short answer

* **Fabric and film.** Turn the gripper by 90°, so that the sheet hangs down along it. In our test at a supply pressure of 100&nbsp;kPa, a film was held with 0.2&nbsp;N at 30° and with 2&nbsp;N at 90° ([Mykhailyshyn et al., IEEE/ASME T-Mech, 2024][tmech-2024]).
* **Rigid parts.** For fast movements, turn the gripper over, so that the part lies on it like on a tray, and lean the tray into the movement. Then the part is pressed onto the gripper, and little or no lifting force is needed ([Savkiv et al., Journal of Electrical Engineering, 2017][jee-2017]).
* **Energy.** Turning the gripper over pays off for heavy parts and fast robots. In our calculations for an ABB IRB&nbsp;4600 robot and a part of 0.9&nbsp;kg on a straight path, the transport took 7 to 54% less energy ([Savkiv et al., Journal of Electrical Engineering, 2017][jee-2017]). With this robot, it was not worth it below 0.6&nbsp;kg or 3&nbsp;m/s² ([Savkiv et al., Journal of Electrical Engineering, 2017][jee-2017]).
</div>

## Flexible sheets: let them hang

<div class="guide-split">
{% include orientation-charts.html part="sheets" %}
<div markdown="1">
When a gripper lifts a sheet straight up, the weight pulls the sheet off the gripper. When the gripper is turned by 90°, the weight pulls along it, and friction holds the sheet:

<p class="guide-formula"><i>F</i><sub>hold</sub> = (<i>k</i> + <i>k</i><sub>1</sub>) · <i>F</i><sub>lift</sub></p>

Here <i>F</i><sub>lift</sub> is the lifting force of the gripper and <i>k</i> the friction between sheet and gripper. The air also pulls some of the material into the holes of the grid, where it holds better. This is <i>k</i><sub>1</sub>, between 0.21 and 0.94 in our test.

The film gained most: ten times the force from 30° to 90°. The thick polyester gained only 22%.
</div>
</div>

**Why 90° and not 120°?** At 90° the force is 15% lower on average than at 120°. But a robot that turns this far can hit the table or reach a position in which it cannot move on evenly. That is why we recommend 90° ([Mykhailyshyn et al., IEEE/ASME T-Mech, 2024][tmech-2024]).

The way from the table to this position matters too. The tutorial on [grasping fabric](/grasping-textiles/#how-to-move-it) shows how to move and turn at the same time.

## Rigid parts: below, beside or on top

A rigid part can hang below the gripper, be held at its side or lie on top of it. The numbers in the drawings are for a part of 1&nbsp;kg, an acceleration of 5&nbsp;m/s² and a friction of 0.4 between the part and the pads.

<div class="guide-three">
<figure>
<img src="/images/guides/part-below.svg" alt="The part hangs below the gripper. Its weight pulls down and inertia pulls it back when the robot speeds up." width="300" height="236">
<figcaption><strong>Below: 22&nbsp;N</strong> The gripper carries the weight, and friction must keep the part from sliding.<br><i>F</i> = <i>m</i> · (<i>g</i> + <i>a</i> / <i>f</i>)</figcaption>
</figure>
<figure>
<img src="/images/guides/part-side.svg" alt="The part is held at the side of the gripper. Friction carries its weight." width="300" height="236">
<figcaption><strong>Beside: 25&nbsp;N</strong> Friction alone carries the weight. This much is needed even when the robot stands still.<br><i>F</i> = <i>m</i> · <i>g</i> / <i>f</i></figcaption>
</figure>
<figure>
<img src="/images/guides/part-on-top.svg" alt="The part lies on the gripper, which is tilted into the movement. Weight and inertia press the part onto the gripper." width="300" height="236">
<figcaption><strong>On top, tilted by 27°: 0&nbsp;N</strong> Weight and inertia press the part straight onto the pads.<br>tan(tilt) = <i>a</i> / <i>g</i></figcaption>
</figure>
</div>

Here <i>m</i> is the mass of the part, <i>a</i> the acceleration, <i>f</i> the friction and <i>g</i> = 9.81&nbsp;m/s². The formulas are simplified: the part is centered, the path is straight and level, and there is no air resistance. The complete equations are in our papers ([Savkiv et al., Journal of Electrical Engineering, 2017][jee-2017]). The same forces act on suction cups ([Mantriota, 2007][mantriota-2007]).

The best tilt for a part on top depends only on the acceleration:

| Acceleration (m/s²) | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
| ------------------- | - | - | - | - | - | - | -- |
| Tilt | 12° | 17° | 22° | 27° | 31° | 39° | 46° |
{: .guide-numbers}

When the robot speeds up, the front edge of the part goes down. When it brakes, the front edge goes up.

<div class="guide-videos">
<figure>
<img src="/images/papers/savkiv2017energy-1.webp" alt="Several positions of a robot arm drawn over each other. The gripper points up and leans one way at the start of the path and the other way at the end." width="1000" height="540">
<figcaption markdown="span">Gray: the gripper picks up and puts down the part. Orange: it has turned over, and leans one way while the robot speeds up and the other way while it brakes ([Savkiv et al., Journal of Electrical Engineering, 2017][jee-2017], CC&nbsp;BY-NC-ND&nbsp;4.0).</figcaption>
</figure>
<figure>
<iframe width="560" height="315" src="https://www.youtube.com/embed/IG_sIPefblQ" title="A robot turns the gripper while it moves a flat part" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<figcaption>A robot turns the gripper while it moves a flat part.</figcaption>
</figure>
</div>

{% include orientation-charts.html part="parts" %}

**The formula is the ideal case.** In a test with a block of 0.22&nbsp;kg on slippery pads (first chart), the best orientation needed much less force, but not zero: 3.05&nbsp;N instead of 6.30&nbsp;N at 5&nbsp;m/s² ([Mykhailyshyn et al., IEEE YSF, 2017][ysf-2017]). Keep a reserve and test with your own part.

**The way over costs force.** Before the part lies on top, the robot has to turn it over, and on the way friction must carry the weight (second chart). With a friction of 0.4, the gripper needs up to 2.7 times the weight of the part. With 0.6, it is 1.9 times. Choose your gripper for this moment, not for the fastest part of the path.

## How much energy it saves

| Transport | Energy saved | Conditions |
| --------- | ------------ | ---------- |
| **Straight path** | 11% if gripped from above, 43% from the side, 7% from below | 0.9&nbsp;kg, 5&nbsp;m/s², robot ABB IRB&nbsp;4600 ([Savkiv et al., Journal of Electrical Engineering, 2017][jee-2017]) |
| **Straight path, as fast as the robot can** | 35, 54 and 14% | The same part and robot, 7 to 10&nbsp;m/s² ([Savkiv et al., Journal of Electrical Engineering, 2017][jee-2017]) |
| **Curved path** | 41% (1140 instead of 1937&nbsp;J) | 1&nbsp;kg on an arc with a radius of 0.8&nbsp;m ([Savkiv et al., IJARS, 2018][ijars-2018]) |
| **Large plate** | 69% with Bernoulli grippers, 62% with vortex grippers, 25% with suction cups | 4&nbsp;kg, 0.5&nbsp;×&nbsp;0.5&nbsp;m. Not a comparison at equal speed: up to 22&nbsp;m/s² without turning and 5&nbsp;m/s² with it ([Mykhailyshyn et al., IEEE UKRCON, 2019][ukrcon-2019]) |
| **Fabric lifted by one edge** | 16 to 78% | Curved path and rounded grid, calculated from the measured pressure ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]) |
{: .guide-table}

The values for rigid parts are calculated or simulated. They count the compressed air and the motors of the robot together. The motors need a little more for the extra turns: 5% on the straight path and 19% on the curved path.

The saving comes from the compressed air. So the robot has to lower the pressure as soon as the part lies on top. If the pressure stays the same, nothing is saved.

## When it does not pay off

* **Light parts and slow movements.** With the ABB IRB&nbsp;4600, the limits were 0.6&nbsp;kg and 3&nbsp;m/s². Above them the saving grows quickly: 20% at 1&nbsp;kg and 32% at 2&nbsp;kg ([Savkiv et al., Journal of Electrical Engineering, 2017][jee-2017]).
* **Parts that bend easily.** The movement presses them harder onto the pads ([Savkiv et al., IJARS, 2018][ijars-2018]).
* **Off-center parts.** With its center of mass 95&nbsp;mm beside the gripper, a part of 0.1&nbsp;kg needed at least 1.58&nbsp;N. The centered part needed none ([Savkiv et al., Procedia Engineering, 2017][procedia-2017]).
* **Large and light parts.** The air pushes back. For a box of 1&nbsp;kg with sides of 0.5&nbsp;m, moved at 3&nbsp;m/s, this was 47% of the force needed ([Mykhailyshyn et al., IEEE IEPS, 2018][ieps-air]).
* **Long extenders.** Some robots need an extender to reach the tilt. With a load of 8&nbsp;kg, one that was 0.25&nbsp;m longer raised the energy for the motors 1.6 times ([Mykhailyshyn et al., IEEE IEPS, 2018][ieps-extender]).

## Step by step for a rigid part

1. **Collect the data.** You need the mass of the part, the acceleration of the robot and the friction between the part and the pads.
2. **Calculate the simple case.** The part hangs below the gripper: <i>F</i> = <i>m</i> · (<i>g</i> + <i>a</i> / <i>f</i>). If your gripper reaches this with a reserve and energy does not matter, stop here.
3. **Check the way over.** The gripper must be strong enough to turn the part, for example 2.7 times its weight with a friction of 0.4.
4. **Choose the tilt.** Take it from the table above.
5. **Plan the path.** Turn the part over while you lift it. Lean it forward to speed up, keep it level at constant speed and lean it back to brake. Turn it back before you put it down.
6. **Lower the pressure.** Little is enough while the part lies on top. Raise it again before you turn the part back.
7. **Test with your part.** Start slowly and with more pressure than you need.
{: .guide-steps}

## Common mistakes

* **Leaning to the wrong side.** Then inertia pushes the part off instead of pressing it on.
* **Slippery pads.** Below a friction of about 0.2, the force needed rises steeply ([Mykhailyshyn et al., IEEE YSF, 2017][ysf-2017]).
* **Looking only at the fast part of the path.** The highest force is needed while the part is turned over.
* **Constant pressure.** The part is held, but no energy is saved.

{% include tutorial-research.html tutorial=page %}

[tmech-2024]: /publication/2024-Toward%20Novel%20Grasping%20of%20Non-Rigid%20Materials%20Through%20Robotic%20End-Effector%20Reorientation
[rcim-2027]: /publication/2027-Dex
[jee-2017]: /publication/2017-Energy%20efficiency%20analysis%20of%20the%20manipulation%20process%20by%20the%20industrial%20objects%20with%20the%20use%20of%20Bernoulli%20gripping%20devices-3
[ijars-2018]: /publication/2018-Modeling%20of%20Bernoulli%20gripping%20device%20orientation%20when%20manipulating%20objects%20along%20the%20arc-4
[procedia-2017]: /publication/2017-Orientation%20Modeling%20of%20Bernoulli%20Gripper%20Device%20with%20Off-Centered%20Masses%20of%20the%20Manipulating%20Object-1
[ysf-2017]: /talks/2017-Experimental%20Research%20of%20the%20Manipulatiom%20Process%20by%20the%20Objects%20Using%20Bernoulli%20Gripping%20Devices
[ukrcon-2019]: /talks/2019-Research%20of%20Energy%20Efficiency%20of%20Manipulation%20of%20Dimensional%20Objects%20With%20the%20Use%20of%20Pneumatic%20Gripping%20Devices
[ieps-air]: /talks/2018-Analysis%20of%20frontal%20resistance%20force%20influence%20during%20manipulation%20of%20dimensional%20objects
[ieps-extender]: /talks/2018-Investigation%20of%20the%20energy%20consumption%20on%20performance%20of%20handling%20operations%20taking%20into%20account%20parameters%20of%20the%20grasping%20system
[mantriota-2007]: https://doi.org/10.1016/j.mechmachtheory.2006.03.003
