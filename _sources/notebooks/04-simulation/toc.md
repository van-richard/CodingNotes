# simulation

## wait.... I thought they were 4.86 Å apart??

Remember the [two oxygens in `ala.xyz`](../00-quickstart/07XYZFiles.md)? It took us quite a while to get that one number. We even [submitted a job](../02-hpc/toc.md) just to find the oxygens!!

Well.... I put alanine dipeptide in water, ran a molecular dynamics (MD) simulation and measured the distance again.

I got **3.50 Å**. Then I got **4.06 Å**.

Did I mess up my calculation already??

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/simulation-oxygens.mp4" type="video/mp4">
    <a href="../../_static/videos/simulation-oxygens.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Watch the two red oxygens and the orange dot on the plot. I used ChimeraX to show all 22 atoms of alanine dipeptide, including the 12 hydrogens in white. I hid the water, rotated each frame to keep the oxygens level and paused at the largest and smallest distances.</figcaption>
</figure>

I measured the same two atoms in **different structures**. The 4.86 Å came from the structure I drew in IQmol. The next two numbers came from the first two of the 500 frames I saved in `prod.nc`. They're only 0.2 picoseconds apart!

## What would you like to find out?

| My question | Where I'd start |
| --- | --- |
| How do I get all 500 structures? | [Run my first MD simulation](simple.md) |
| How often did the oxygens get within 3 Å of each other? | {ref}`Measure the distance <measure-oxygens>` and [plot it](analysis.md) |
| What if I want to keep **two molecules** a certain distance apart? | [Apply a distance restraint](distance.md) |
| What if I'm interested in a bond breaking and another one forming? | [Follow the Claisen rearrangement](claisen.md) |

If you're following along for the first time, [start here](tutorial.md). I'll show you what to install, where I put my files and which parts you can do on your laptop.

If you're wondering how on earth the program figured out where to put the atoms in the first place.... that's where the [theory](theory.md) comes in :-)
