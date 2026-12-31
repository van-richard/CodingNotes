# Briefly, Molecular Dynamics

Remember those two oxygens in [`ala.xyz`](07XYZFiles.md)? They were 4.86 Å apart. Now let's put alanine dipeptide in water and see what happens.

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/simple.mp4" type="video/mp4">
    <a href="../../_static/videos/simple.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>An MD trajectory of alanine dipeptide in VMD. The molecule in the middle is shown as balls and sticks. All those little lines moving around it are water molecules. Try following just the two red balls!!</figcaption>
</figure>

If I pause the video, I have one structure. Play it again and I'm watching a bunch of structures, one after the other. Each saved structure is a **frame**. Together, in order of simulation time, they make up a **trajectory**.

## So how far apart are they??

Well... which frame are you looking at?

I took the trajectory (`prod.nc`) from my [alanine dipeptide tutorial](../04-simulation/simple.md), measured the distance between the two oxygens in each frame and plotted it against time.

:::{figure} ../../static/images/quickstart-distance.svg
:width: 100%
:alt: Two ChimeraX snapshots show all 22 atoms of alanine dipeptide, including the hydrogens. The red oxygens are 5.37 angstroms apart at 34 ps and 2.79 angstroms apart at 64 ps, the two extremes in the 100 ps plot.
:align: center

At 34 picoseconds (ps) the oxygens are **5.37 Å** apart. At 64 ps they're only **2.79 Å** apart! I hid the water in ChimeraX. All 22 atoms of alanine dipeptide are still there, including the 12 hydrogens.
:::

These are the largest and smallest distances I found in *this* trajectory. Running the simulation again could give me a different plot.

:::{dropdown} Where did the 500 frames come from?

In the tutorial, I use AmberTools to build the molecule, so the atoms are in a different order from my IQmol file! I picked the oxygen on the acetyl group (`ACE`) and the one on alanine (`ALA`). In my Amber topology those are atoms 6 and 16. In the XYZ file they were 9 and 8, respectively.

The production run takes 50,000 tiny steps. Each **time step** is 2 femtoseconds (0.002 ps). I only save the coordinates every 100 steps.

- 50,000 steps × 0.002 ps = 100 ps of simulation time
- 100 steps × 0.002 ps = 0.2 ps between saved frames
- 50,000 steps ÷ 100 = 500 frames

I started the clock for the plot at the beginning of production, after heating. The first saved frame is at 0.2 ps.
:::

## How do we get a trajectory?

Here are the general steps of a molecular dynamics (MD) simulation and a few things I ask myself along the way.

::::{tab-set}
:::{tab-item} 1. Prepare

What molecules and ions are in my system? Do I need water? Which atoms have hydrogens attached? Do I have a force field that describes all of these molecules?

In our example, I build alanine dipeptide, put it in a box of water and minimize the energy to get rid of bad contacts.
:::
:::{tab-item} 2. Equilibrate

What temperature and pressure do I want? Have the properties I'm interested in settled down?

I give the water and the molecule time to adjust to each other. If I just heated my system from 0 to 300 K, I probably don't want to include that whole heating process in my average at 300 K!
:::
:::{tab-item} 3. Production

How long do I need to run my simulation? How often do I want to save the coordinates?

This is where I collect the frames I plan to analyze. If I save every single step, I'm going to run out of space pretty quickly...
:::
:::{tab-item} 4. Analyze

What property of the system actually answers my question?

In this case I wanted to know if the two oxygens move closer together. I can look at a few frames in VMD, but it's a lot easier to compare 500 measurements on one plot.
:::
::::

## Classical Mechanics

How does the program know where to put the atoms in the next frame?

A **force field** is a set of equations and parameters we use to describe how atoms interact. In classical MD, we calculate the forces on the atoms and use Newton's equations of motion to update their positions and velocities a little at a time. Repeat this a ridiculous number of times and we have a trajectory!

:::{figure} ../../static/images/quickstart-interactions.svg
:width: 100%
:alt: In the ChimeraX view of all 22 atoms in ala.xyz, carbon 5 is bonded to oxygen 8 at 1.22 angstroms. The dashed line links carbon 1 and oxygen 8, a nonbonded pair 4.95 angstroms apart.
:align: center

Back to the atom numbers in [`ala.xyz`](07XYZFiles.md). I colored the bond between atoms 5 and 8 green in ChimeraX. Stretching it changes the bond energy. Atoms 1 and 8 can also interact even though there's no bond between them.
:::

:::{dropdown} Where are the equations?

For a typical fixed-charge force field we can separate the potential energy into bonded and nonbonded terms.

$$
U = U_{\mathrm{bonded}} + U_{\mathrm{nonbonded}}
$$

$$
U_{\mathrm{bonded}} = U_{\mathrm{bonds}} + U_{\mathrm{angles}} + U_{\mathrm{torsions}}
$$

$$
U_{\mathrm{nonbonded}} = U_{\mathrm{vdW}} + U_{\mathrm{Coulomb}}
$$

For example, here's the Lennard-Jones potential for the van der Waals interaction between a pair of atoms.

$$
U_{\mathrm{LJ}}(r) = 4\epsilon \left[
\left(\frac{\sigma}{r}\right)^{12} -
\left(\frac{\sigma}{r}\right)^6 \right]
$$

$r$ is the distance between the atoms, $\epsilon$ is the depth of the potential well and $\sigma$ is the distance at which this potential is zero. When two atoms get too close, that $r^{-12}$ term gets really big, really fast!
:::

The force field in this example keeps the same bonding arrangement throughout the simulation. If my question involves breaking or forming a chemical bond, I'll need a different approach, e.g., [QM/MM](../04-simulation/theory-qmmm.md).

And that's it for the quickstart!! When you're ready to actually run the simulation, start with the first tutorial below.

**More notes** · [Alanine dipeptide in water](../04-simulation/simple.md) · [Classical MD](../04-simulation/theory-classical.md) · [Distance restraints](../04-simulation/distance.md)
