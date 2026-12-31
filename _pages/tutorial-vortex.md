---
title: "How Vortex Grippers Work for Soft and Delicate Objects"
permalink: /vortex-gripper/
description: "A vortex gripper holds soft, curved and uneven objects with spinning air. See how it works, how strong it is, why it turns the object and how to design one."
share_image: share/vortex-gripper.jpg
share_alt: "A vortex gripper cut open: air spins in the chamber above the object, and the object is lifted"
tutorial: true
order: 2
project: /portfolio/portfolio-4/
research:
  - key: mykhailyshyn2026investigating
    why: "The gripper, its nozzles and friction pads, and the lifting force on flat and curved soft surfaces."
  - key: mykhailyshyn2026vortexinduced
    why: "How strongly the spinning air turns the object, and the best gap for hard objects."
  - key: mykhailyshyn2024lowcontact
    why: "The first version of the gripper and the first tests on curved soft surfaces."
  - key: kojouharov2026soft
    why: "A soft vortex gripper in the finger of a robot hand."
  - key: mykhailyshyn2022systematic
    why: "How vortex grippers compare with other pneumatic grippers."
sources:
  - text: "X. Li, N. Li, G. Tao, H. Liu, T. Kagawa"
    title: "Experimental comparison of Bernoulli gripper and vortex gripper"
    venue: "International Journal of Precision Engineering and Manufacturing"
    year: 2015
    doi: 10.1007/s12541-015-0270-3
    why: "Both types of gripper in the same test."
  - text: "C. Wang, J. Zhao, X. Li"
    title: "Effect of chamber diameter of vortex gripper on maximum suction force and flow field"
    venue: "Advances in Mechanical Engineering"
    year: 2019
    doi: 10.1177/1687814019837401
    why: "How the air really moves in the chamber, and why the simple formula is only a rough guide."
  - text: "X. Li, K. Kawashima, T. Kagawa"
    title: "Analysis of vortex levitation"
    venue: "Experimental Thermal and Fluid Science"
    year: 2008
    doi: 10.1016/j.expthermflusci.2008.03.010
    why: "An early study of how spinning air can lift an object."
last_modified_at: 2026-12-31
---
A vortex gripper lifts objects with spinning air. Compressed air enters a small round chamber from the side and circles in it like a tiny whirlwind. In the middle the pressure falls, and the object is lifted toward the gripper. The gripper hardly touches it, so robots can use it for soft, curved and uneven objects.

This tutorial explains how the gripper works, how strong it is and how to design one. Most numbers come from our own measurements with a 3D-printed gripper of 26&nbsp;mm diameter, and each one is linked to its paper.

<div class="brief" markdown="1">
## The short answer

* **When to use it.** For small objects that are soft, curved or uneven, so that a suction cup cannot seal ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]). For flat and thin objects, look at the [Bernoulli gripper](/bernoulli-gripper/) first.
* **How to design it.** Wide nozzles need less pressure. For a target lifting force of 2&nbsp;N on a soft cylinder with a radius of 50&nbsp;mm, increasing the nozzle diameter from 0.6 to 1.0&nbsp;mm reduced the required supply pressure from 300 to 100&nbsp;kPa ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]).
* **What to add.** Three small friction pads. The spinning air turns the object, and the pads stop it ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]).
* **What is not proven.** The use in surgery. We tested real tissue only outside the body ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]).
</div>

## How it works

<div class="guide-split">
<figure>
<img src="/images/guides/vortex-how-it-works.svg" alt="Two views of a vortex gripper cut open. From above: compressed air flows through a ring channel and two nozzles into a round chamber and spins in it. From the side: the pressure in the middle is low, the object is lifted, and the air leaves through the gap past the friction pads." width="560" height="562">
<figcaption>A vortex gripper, cut open. The gap is drawn larger than it is.</figcaption>
</figure>
<div markdown="1">
1. **Air enters from the side.** A ring channel leads the compressed air to two nozzles, which blow along the wall of the round chamber.
2. **The air spins.** It is pushed outward, so the pressure in the middle falls below atmospheric pressure.
3. **Atmospheric pressure lifts the object.** The pressure below the object is now higher than the pressure above it.
4. **The air leaves through the gap.** Friction pads keep the gap open and stop the object from turning with the air.
{: .guide-steps}
</div>
</div>

A simple model shows what decides the force:

<p class="guide-formula"><i>F</i> = (π / 16) · <i>ρ</i> · <i>u</i>² · <i>d</i>²</p>

Here <i>ρ</i> is the density of the air, <i>u</i> the speed of the air in the nozzle and <i>d</i> the diameter of the chamber. Twice the speed gives four times the force ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]). Use the formula only to compare designs. It assumes that all the air spins like a solid disk, but in a real gripper the air is fast near the wall and very slow in the middle ([Wang et al., 2019][wang-2019]).

## When to use it

| Gripper | Works well for | Keep in mind |
| ------- | -------------- | ------------ |
| **Vortex gripper** | Soft, curved and uneven objects, circuit boards with soldered parts, objects with holes. It works over a longer distance than a Bernoulli gripper. | The air turns the object. Rough surfaces weaken it more than a Bernoulli gripper. |
| **[Bernoulli gripper](/bernoulli-gripper/)** | Flat objects that are thin, fragile, hot or flexible. | It needs a small and even gap. |
| **Suction cup** | Smooth, airtight surfaces, such as glass, metal and plastic. | It must seal. From wet objects it can suck in liquid. |
| **Soft fingers** | Objects that they can reach around. | They press on the object from the sides and touch more of it. |
{: .guide-table .guide-table--compare}

The comparison is based on our review ([Mykhailyshyn et al., Transport, 2022][transport-2022]) and on our paper about soft objects ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]).

Does a vortex gripper need less air than a Bernoulli gripper? In one test it reached the same force with 15 instead of 36&nbsp;liters per minute ([Li et al., 2015][li-2015]). But the authors had optimized their own vortex gripper and compared it with a standard Bernoulli gripper, so this result is not a general rule ([Mykhailyshyn et al., Transport, 2022][transport-2022]).

## How strong it is

{% include vortex-charts.html part="strength" %}

Our small gripper lifts up to 4.3&nbsp;N on a flat soft surface, enough for about 0.4&nbsp;kg. With nozzles of 0.6&nbsp;mm, every 100&nbsp;kPa of pressure adds about 0.5&nbsp;N, and with wider nozzles more. At 200&nbsp;kPa, nozzles that are 0.2&nbsp;mm wider also add about 0.5&nbsp;N. The gripper can even catch a soft object of 0.1&nbsp;kg from a distance: from 0.5&nbsp;mm at 100&nbsp;kPa and from 2.5&nbsp;mm at 400&nbsp;kPa ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]).

The second chart shows why the gap matters. If a hard object is too close, the air cannot escape and pushes it away. The gripper is strongest at a gap of 0.2 to 0.25&nbsp;mm ([Mykhailyshyn et al., preprint, 2026][torque-2026]).

## Curved surfaces

{% include vortex-charts.html part="shapes" %}

What we found with all nozzles and pressures ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]):

* **Large curves are easy.** From a radius of 50&nbsp;mm, the force in the charts is almost the same as on a flat surface. With narrower nozzles, grooves stay harder.
* **Narrow cylinders are harder.** The gap is uneven. Wide nozzles help: from a radius of 100 to 15&nbsp;mm, the force fell by 37% with nozzles of 0.6&nbsp;mm, but only by 15% with 1.0&nbsp;mm (average of all pressures).
* **Tight hollows are the hardest.** At a radius of 15&nbsp;mm the air can hardly escape, and the force was 70% lower on average than at 20&nbsp;mm. With the widest nozzles, the gripper still held 2&nbsp;N, 20 times its own weight.

<div class="guide-split guide-split--photo guide-split--wide">
<figure>
<img src="/images/papers/mykhailyshyn2026investigating-10.webp" alt="Six photos of the gripper with soft balls: with small bumps, dents, waves, round knobs, deep grooves and long arms" width="1000" height="824">
</figure>
<div markdown="1">
**Real objects are often less regular.** These soft balls have bumps, dents, waves and deep grooves. The gripper holds all of them at 200&nbsp;kPa with nozzles of 1.0&nbsp;mm (photos: [Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026], CC&nbsp;BY&nbsp;4.0).
</div>
</div>

## The air also turns the object

The spinning air takes the object with it. We measured this torque on 41 soft surfaces ([Mykhailyshyn et al., preprint, 2026][torque-2026]):

* **More distance does not help.** On a hard, flat object the torque stays almost the same between a gap of 0.3 and 1&nbsp;mm, while the lifting force falls.
* **Pressure and wide nozzles increase it.** From 100 to 400&nbsp;kPa it grew by 24% with nozzles of 0.6&nbsp;mm and by 112% with 1.0&nbsp;mm (medians).
* **Hollows are worse than domes.** The torque was about twice as high. On a flat soft surface it reached 1.6&nbsp;N·mm, in a hollow with a radius of 20&nbsp;mm even 21.8&nbsp;N·mm.

Friction pads solve the problem. On a model of an intestine, three pads also raised the lifting force by 68% on average, because the soft material vibrated and slipped less ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]). As an estimate: pads that sit 10&nbsp;mm from the center must hold about 2.2&nbsp;N of friction together to resist the highest torque.

## Design rules

<div class="guide-split">
<figure>
<img src="/images/papers/mykhailyshyn2026investigating-2.webp" alt="The round gripper cut open, with the supply channel and one of the nozzles, and two technical drawings" width="1000" height="757">
<figcaption markdown="span">Our gripper ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026], CC&nbsp;BY&nbsp;4.0).</figcaption>
</figure>
<div markdown="1">
Our gripper is 3D-printed in one piece:

* **Body:** 26&nbsp;mm wide.
* **Chamber:** 14&nbsp;mm wide and 4&nbsp;mm high, open at the bottom.
* **Supply channel:** a ring around the chamber that brings the air to both nozzles.
* **Nozzles:** two holes of 0.6, 0.8 or 1.0&nbsp;mm.
</div>
</div>

| Part | Rule | Effect |
| ---- | ---- | ------ |
| **Nozzles** | Two, on opposite sides, blowing along the wall. Rather 1.0 than 0.6&nbsp;mm wide. | 2&nbsp;N on a soft cylinder (radius 50&nbsp;mm) at 100&nbsp;kPa instead of 300&nbsp;kPa ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]) |
| **Friction pads** | Three, one every 120°. Ours are 2&nbsp;mm wide and 0.4&nbsp;mm high. | 68% more force on average on a model of an intestine ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]) |
| **Gap for hard, flat objects** | 0.2 to 0.25&nbsp;mm | Most force ([Mykhailyshyn et al., preprint, 2026][torque-2026]) |
| **Supply pressure** | Test whether 300&nbsp;kPa is enough. | With pads of 0.4&nbsp;mm, 400&nbsp;kPa hardly added force, because the best height of the pads changes with the pressure ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]) |
| **3D printing** | Print it upright in gray resin. For nozzles of 0.6, 0.8 and 1.0&nbsp;mm, draw holes of 0.722, 0.869 and 1.036&nbsp;mm. | Without this correction, a hole of 0.6&nbsp;mm comes out 30% too small, and 50% too small in transparent resin ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]) |
{: .guide-table}

### Example

A robot has to lift a soft cylinder with a radius of 50&nbsp;mm that weighs 0.1&nbsp;kg. The weight is about 1&nbsp;N. We plan for twice as much, 2&nbsp;N. Nozzles of 0.6, 0.8 and 1.0&nbsp;mm need 300, 200 and 100&nbsp;kPa for this ([Mykhailyshyn and Majewicz Fey, IEEE Access, 2026][access-2026]). We choose 1.0&nbsp;mm, because the low pressure leaves room for more force later. Then we add the three pads and test the lift.

## In a robot finger

A vortex gripper can be very small. In another project, a soft one that is a little over 15&nbsp;mm wide and 4&nbsp;mm high was built into the fingertip of a robot hand. It lifts 0.59&nbsp;N at 300&nbsp;kPa. With it, a person who controlled the robot pulled blocks out of a Jenga tower in all six trials and took single cards from a deck in 93% of the trials. With a silicone finger without air, it was 67 and 33% ([Kojouharov et al., IEEE ICRA, 2026][icra-2026]).

## Limits

* **Surgery.** We tested bovine intestine and porcine kidney, both outside the body. Before any use on patients, the tissue must be examined for damage, and the gripper must be tested under clinical conditions.
* **Weight.** A gripper of this size holds a few newtons. Heavier objects need more than one gripper.
* **Other sizes.** Our numbers belong to a chamber of 14&nbsp;mm and to soft silicone. Measure again if your gripper or your object is different.
* **Air.** The gripper uses air as long as it holds the object.

## Data

All 4920 measurements behind the charts for soft surfaces are open. You can download them on the page of the project: [datasets for nozzles of 0.6, 0.8 and 1.0&nbsp;mm](/portfolio/portfolio-4/#datasets).

{% include tutorial-research.html tutorial=page %}

[access-2026]: /publication/2026-Investigating%20a%20Fluidic%20Vortex%20Grasping%20Mechanism%20for%20Complex%20Objects%20and%20Bio-Inspired%20Tissue
[torque-2026]: /publication/2026-Vortex-Torque
[icra-2026]: /talks/2026-ICRA
[transport-2022]: /publication/2022-A%20systematic%20review%20on%20pneumatic%20gripping%20devices%20for%20industrial%20robots
[li-2015]: https://doi.org/10.1007/s12541-015-0270-3
[wang-2019]: https://doi.org/10.1177/1687814019837401
