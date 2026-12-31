---
title: "How to Grasp and Manipulate Deformable Textile Materials with Robots"
permalink: /grasping-textiles/
description: "Fabric bends, flutters and lets air through. See which gripper holds it, how to build a jet gripper with a grid, and how to lift it by one edge with less air."
share_image: share/grasping-textiles.jpg
share_alt: "Two drawings: a gripper that moves straight up loses the fabric, a gripper that moves and turns holds it"
tutorial: true
order: 3
project: /portfolio/portfolio-1/
research:
  - key: mykhailyshyn2027dexterous
    why: "The curved path, the rounded grid, the comparison of the movements and the values for 11 materials."
  - key: mykhailyshyn2025vibration
    why: "How the height of the grid edge stops the fluttering."
  - key: mykhailyshyn2023gripping
    why: "The jet gripper with a grid: thickness, open area and gap."
  - key: mykhailyshyn2024toward
    why: "Why fabric holds better when it hangs down, and how to measure the friction."
  - key: mykhailyshyn2023finite
    why: "How the air can be led through the gripper so that the object shifts less."
  - key: alkis2026robotic
    why: "A robot that measures a new fabric by itself, and the limits of a suction gripper with a grid."
sources:
  - text: "J. Borràs, G. Alenyà, C. Torras"
    title: "A Grasping-Centered Analysis for Cloth Manipulation"
    venue: "IEEE Transactions on Robotics"
    year: 2020
    doi: 10.1109/TRO.2020.2986921
    why: "An overview of the ways to grasp cloth and of the grippers that were built for it."
last_modified_at: 2026-12-31
---
Robots move boxes and metal parts all day, but a single piece of fabric is still a problem. It bends, it flutters in moving air, and most fabrics let air through, so a suction cup loses its hold.

This tutorial is about flat pieces of fabric that a robot lifts by one edge, for example cut parts in a clothing or composite factory. It explains which gripper to use, how to build it and how to move it. Most numbers come from our own experiments, and each one is linked to its paper.

<div class="brief" markdown="1">
## The short answer

* **Gripper.** If the fabric lets air through, use a jet gripper with a grid ([Mykhailyshyn et al., IEEE T-ASE, 2023][tase-2023]). For airtight sheets, such as leather or film, a suction cup is enough ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]).
* **Movement.** Do not lift the piece straight up. All four fabrics in our test fell off that way ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]). Move and turn the gripper at the same time, so that it always points along the hanging fabric.
* **Pressure.** Find the lowest pressure by trying. With this movement and a rounded grid, our 11 materials needed between 30&nbsp;kPa for PET film and 320&nbsp;kPa for two-layer rubber ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]). The [table below](#starting-values-for-the-pressure) gives you a value to start with.
</div>

## Why fabric is difficult

<div class="guide-split">
<figure>
<img src="/images/papers/mykhailyshyn2027dexterous-1.webp" alt="Six photos of a robot that turns the gripper and lifts a strip of blue denim, which flutters and falls" width="1016" height="635">
<figcaption markdown="span">Heavy denim, lifted by one edge. In pictures 4 to 6 the air from the gripper hits the hanging fabric until it comes off ([Mykhailyshyn et al., RCIM, 2027][rcim-2027], CC&nbsp;BY&nbsp;4.0).</figcaption>
</figure>
<div markdown="1">
1. **Air flows through it.** How much differs a lot: from 3.5 to 1500 liters per second for one square meter ([Mykhailyshyn et al., IEEE T-ASE, 2023][tase-2023]). The more air gets through, the weaker the grip.
2. **It bends.** The gripper holds only a small part of the piece. The rest hangs down, pulls at the gripper and drags over the table.
3. **It flutters.** Air that leaves the gripper along the fabric makes it vibrate, and in the end the fabric comes off.
{: .guide-steps}
</div>
</div>

## Which gripper to use

| Gripper | Works well for | Keep in mind |
| ------- | -------------- | ------------ |
| **Jet gripper with a grid** | Fabric that lets air through. It also catches an edge from a distance: thin cotton from 20&nbsp;mm and heavy cotton from 8&nbsp;mm at 300&nbsp;kPa. | It uses air as long as it holds the fabric, and the air can make the fabric flutter. |
| **Suction cup** | Airtight sheets, such as leather, film and packaging. | The vacuum breaks down when air flows through the fabric. |
| **Fingers or rollers** | Edges and folds. Fingers hold equally well in every direction. A pair of rollers holds even more firmly. | They have trouble taking one piece from a stack. |
| **Needle gripper** | Certain fabrics that allow small holes. | The needles can damage the fabric. |
| **Many grippers in one plane** | Large pieces that must stay flat. | The movement is simple, but it needs a lot of energy. |
{: .guide-table .guide-table--compare}

The comparison is based on the overview in our paper ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]). A paper by another group describes the ways to grasp cloth in more detail ([Borràs et al., IEEE T-RO, 2020][borras-2020]).

<div class="guide-videos">
<figure>
<iframe width="560" height="315" src="https://www.youtube.com/embed/nIoEO3vjNYQ" title="A suction cup fails to lift fabric" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<figcaption>A suction cup fails to lift fabric.</figcaption>
</figure>
<figure>
<iframe width="560" height="315" src="https://www.youtube.com/embed/2Dp1j-EONhM" title="A jet gripper with a grid lifts fabric" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<figcaption>A jet gripper with a grid lifts it.</figcaption>
</figure>
</div>

## How to build the gripper

<div class="guide-split">
<figure>
<img src="/images/papers/mykhailyshyn2027dexterous-4.webp" alt="Section of the gripper with its grid, and two photos of the air jet: to the side with a flat grid, upward with a rounded grid" width="1000" height="787">
<figcaption markdown="span">The gripper cut open (a), and smoke in its air jet with a flat grid and with a rounded grid (b) ([Mykhailyshyn et al., RCIM, 2027][rcim-2027], CC&nbsp;BY&nbsp;4.0).</figcaption>
</figure>
<div markdown="1">
A jet gripper for fabric is a [Bernoulli gripper](/bernoulli-gripper/) with a grid in front of it:

* **The air** flows out sideways through the gap between the body and the grid. This makes the pressure in the gap fall.
* **The grid** lets the low pressure act on the fabric but keeps the fabric away from the fast air.
* **The rounded edge** of the grid turns the jet upward, away from the fabric. This stops most of the fluttering.
</div>
</div>

| Part | Rule | Effect |
| ---- | ---- | ------ |
| **Open area of the grid** | 70 to 80% | 80% instead of 60% gives 30% more force ([Mykhailyshyn et al., IEEE T-ASE, 2023][tase-2023]) |
| **Thickness of the grid** | As thin as you can print it. We used 0.8&nbsp;mm. | Stronger than 1.0 and 1.2&nbsp;mm ([Mykhailyshyn et al., IEEE T-ASE, 2023][tase-2023]) |
| **Gap between body and grid** | 0.5 to 1&nbsp;mm | Most force ([Mykhailyshyn et al., IEEE T-ASE, 2023][tase-2023]) |
| **Edge of the grid** | Rounded and at least 3&nbsp;mm high, or 5&nbsp;mm if the robot also turns the gripper. | Thin cotton does not vibrate at 200 to 400&nbsp;kPa. In the simulation, the force is 53% higher on average with the 5&nbsp;mm edge ([Mykhailyshyn et al., IEEE CASE, 2025][case-2025]) |
| **Supply pressure with a flat grid** | Not above 150 to 200&nbsp;kPa | More pressure makes the fabric vibrate ([Mykhailyshyn et al., IEEE T-ASE, 2023][tase-2023]) |
{: .guide-table}

If the piece must not shift when it is gripped, lead the air through a small chamber with holes on all sides first. This costs about 10% of the force ([Mykhailyshyn et al., Robotica, 2023][robotica-2023]).

## How to move it

<div class="guide-three">
<figure>
<img src="/images/guides/lift-straight.svg" alt="The gripper moves straight up. Air gets in behind it and the fabric falls off." width="300" height="236">
<figcaption><strong>Straight up: it falls</strong> The fabric bends sharply behind the gripper, air gets in, and less of the fabric touches the grid. None of our four fabrics stayed on.</figcaption>
</figure>
<figure>
<img src="/images/guides/lift-turned.svg" alt="The gripper has turned by 90 degrees and moves straight up. The rest of the fabric is dragged over the table." width="300" height="236">
<figcaption><strong>Turn, then lift: better</strong> The fabric now hangs along the grid, and friction helps to hold it. But the rest of the piece is dragged over the table.</figcaption>
</figure>
<figure>
<img src="/images/guides/lift-curve.svg" alt="The gripper moves on a curve and turns at the same time. The fabric comes off the table like a page." width="300" height="236">
<figcaption><strong>Move and turn together: best</strong> The gripper follows a curve and always points along the hanging fabric. The piece comes off the table like a page, and nothing is dragged.</figcaption>
</figure>
</div>

{% include textile-charts.html %}

Together, the curved path and the rounded grid need 16 to 43% less pressure and 16 to 78% less energy than turning first and lifting then. The path matters more than the grid. The saving is largest for heavy denim, because above 400&nbsp;kPa the gripper uses much more air. For one million lifts of heavy denim in a year, this would save about 15,900&nbsp;kWh of electricity ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]).

<div class="guide-videos">
<figure>
<iframe width="560" height="315" src="https://www.youtube.com/embed/EPyknf2_78Q" title="How a robot lifts fabric by one edge" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<figcaption>The paper in three minutes.</figcaption>
</figure>
<figure>
<img src="/images/papers/mykhailyshyn2027dexterous-2.webp" alt="Several positions of a robot arm on a curved path, lifting a green sheet by one edge" width="1000" height="553">
<figcaption markdown="span">The curved path with several positions of the robot ([Mykhailyshyn et al., RCIM, 2027][rcim-2027], CC&nbsp;BY&nbsp;4.0).</figcaption>
</figure>
</div>

### The path in numbers

The hanging fabric has the shape of a hanging chain. This gives simple formulas for the position of the gripper. We rearranged them from the equations of the paper ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]):

<p class="guide-formula"><i>a</i> = <i>L</i> · <i>k</i> / (1 + <i>k</i> · sinh&nbsp;<i>u</i>)<br>
height = <i>a</i> · (cosh&nbsp;<i>u</i> − 1)<br>
distance forward = <i>a</i> · (sinh&nbsp;<i>u</i> − <i>u</i>)<br>
tilt = arctan(sinh&nbsp;<i>u</i>)</p>

Here <i>L</i> is the length of the piece and <i>k</i> is the friction between the fabric and the table. The value <i>u</i> starts at 0 and grows during the lift. "Forward" is the direction toward the far end of the piece. The weight of the fabric is not in the formulas, because it cancels out.

**Example:** heavy denim, 500&nbsp;mm long, on a rubber cover (<i>k</i> = 1.49).

| Height (mm) | 50 | 100 | 200 | 300 | 400 |
| ----------- | -- | --- | --- | --- | --- |
| Forward (mm) | 8 | 25 | 81 | 167 | 290 |
| Tilt | 26° | 40° | 59° | 72° | 82° |
{: .guide-numbers}

You can measure the friction yourself. Put a piece of the fabric on a plate with the same surface as your table, and raise one side slowly until the fabric begins to slide. The friction is the tangent of this angle. Do it ten times and take the average ([Mykhailyshyn et al., IEEE/ASME T-Mech, 2024][tmech-2024]). It is worth the effort: with a wrong value, the gripper needed 10% more pressure on average and up to 16% more ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]).

### Many materials, many pieces

What helped in our tests ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]):

* **One path can serve several materials.** We calculated a path with a friction of 0.3 and lifted seven materials with it, although their measured friction was 0.58 to 1.48. Only the pressure had to change.
* **A camera can find the pieces.** It sits on the robot arm and measures the position, length and width of each piece. The robot then calculates the path by itself, lifts the piece and drops it into a box.
* **Six joints are enough.** The robot arm does not need a seventh joint for this movement.

## Starting values for the pressure

The table shows the lowest pressure that lifted a piece of 200&nbsp;×&nbsp;500&nbsp;mm ten times out of ten, with the curved path and the rounded grid. The pieces lay on a rubber cover ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]).

| Material | Weight (g/m²) | Thickness (mm) | Friction | Pressure (kPa) |
| -------- | ------------- | -------------- | -------- | -------------- |
| PET film | 30 | 0.015 | 0.58 | 30 |
| Flame-retardant polyester | 70 | 0.2 | 0.90 | 95 |
| Waterproof canvas (Cordura) | 310 | 0.4 | 1.71 | 105 |
| Thin denim | 140 | 0.28 | 1.54 | 115 |
| Glass fiber fabric | 100 | 0.1 | 1.23 | 115 |
| Carbon fiber fabric | 260 | 0.25 | 1.48 | 135 |
| Non-woven polypropylene | 50 | 0.25 | 1.33 | 140 |
| Foam rubber (neoprene) | 340 | 2.75 | 1.04 | 160 |
| Heavy natural denim | 310 | 0.62 | 1.38 | 170 |
| Heavy denim | 360 | 0.74 | 1.49 | 295 |
| Two-layer rubber | 3610 | 2.25 | 0.67 | 320 |
{: .guide-numbers}

Do not guess the pressure from the weight alone. The polypropylene weighs half as much as the glass fiber fabric but needs more pressure. How much air flows through the material, its thickness and its stiffness matter too.

## A new fabric, step by step

1. **Check the air flow.** Does air pass through the fabric? The standard test for this is ISO&nbsp;9237. If the fabric is airtight, a suction cup may be enough.
2. **Measure the friction.** Use the same surface as your table, as described above.
3. **Calculate the path.** The formulas need the friction and the length of your piece.
4. **Place the gripper.** Start 5&nbsp;mm above the edge of the fabric. Set the tool center point to the edge of the gripper.
5. **Find the holding pressure.** Turn the gripper by 90° and look for the lowest pressure that holds the hanging piece.
6. **Raise it in steps of 5&nbsp;kPa.** Stop when the whole lift works, and repeat the lift ten times. If one lift fails, raise the pressure again.
7. **Add a reserve.** The values in our table are the lowest ones that worked. They have no reserve for a real production line.
{: .guide-steps}

Steps 4 to 6 are the procedure from our experiments ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]).

## Common mistakes

* **Lifting straight up by one edge.** Do not try to solve this with more pressure. Change the path.
* **More pressure against fluttering.** It can make the fluttering stronger. Use a grid with a rounded edge first.
* **The friction of another table.** The same denim had a friction of 1.49 on rubber and 0.32 on a smooth table ([Mykhailyshyn et al., RCIM, 2027][rcim-2027]).
* **One gripper for a wide piece.** The fabric sags at the sides. Use several grippers next to each other along the edge.

## What is still open

* **The robot does not see the fabric during the lift.** The path is calculated before and is not corrected. A camera that watches the fabric could make it more reliable.
* **We tested rectangular pieces.** More complex shapes are the next step.
* **Every new fabric needs a test.** A robot can already do some of this work alone: it measures how well a fabric holds at different pressures. So far this was shown with two fabrics ([Alkis et al., IEEE/SICE SII, 2026][sii-2026]).

{% include tutorial-research.html tutorial=page %}

[rcim-2027]: /publication/2027-Dex
[case-2025]: /talks/2025-CASE
[tase-2023]: /publication/2022-Gripping%20Device%20for%20Textile%20Materials
[tmech-2024]: /publication/2024-Toward%20Novel%20Grasping%20of%20Non-Rigid%20Materials%20Through%20Robotic%20End-Effector%20Reorientation
[robotica-2023]: /publication/2023-Finite%20element%20modeling%20of%20grasping%20porous%20materials%20in%20robotics%20cells
[sii-2026]: /talks/2026-SII
[borras-2020]: https://doi.org/10.1109/TRO.2020.2986921
