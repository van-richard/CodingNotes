# Applying Distance Restraints in Classical MD Simulations

In the [first tutorial](simple.md), we measured the distance between two oxygens in alanine dipeptide. What if I put **two** alanine dipeptides in the same box of water and asked you how far apart they were??

Which atoms would you pick?

I'll use all 22 atoms in each molecule to find its **center of mass** (COM). Now I have two points and I can measure the distance between them.

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/distance.mp4" type="video/mp4">
    <a href="../../_static/videos/distance.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Two alanine dipeptides (balls and sticks) solvated in water (lines) in VMD. I changed the target distance between their centers of mass from 4 Å to 15 Å in several steps.</figcaption>
</figure>

Did they just diffuse away from each other that quickly?? Well.... I helped them along a little bit :-)

I used a **distance restraint**. Think of a spring connecting the two centers of mass. I can change the length the spring prefers and the molecules can still move around. Let's do this with `sander` and see how close we get to each distance we ask for.

## Prepare Files & Folders

You can do this on your laptop. Activate the same {ref}`AmberTools environment <ambertools-setup>` you used for `simple`. Replace `ambertools` with the name you picked.

```bash
conda activate ambertools
```

::::{tab-set}
:::{tab-item} Run the simulations

Make a new project folder. We'll use `.mdin` for the MD inputs and go to **16 Å**.

```bash
mkdir -p ~/Tutorials/distance
cd ~/Tutorials/distance
```
:::
:::{tab-item} Use my results

Download {download}`distance.tar.xz <../../_drafts/tar/distance.tar.xz>`. From the folder where you saved it, unpack my files and skip ahead to {ref}`the analysis <distance-analysis>`.

```bash
mkdir -p ~/Tutorials/references
tar -xJf distance.tar.xz -C ~/Tutorials/references
cd ~/Tutorials/references/distance
```

My files use `.in` for the MD inputs and end at **15 Å**, as in the video.
:::
::::

:::{dropdown} Can I get the reference files from the command line too?

If you haven't downloaded them yet, here's how I'd get them with `curl`.

```bash
mkdir -p ~/Tutorials/references
cd ~/Tutorials/references
curl -fLO https://raw.githubusercontent.com/van-richard/CodingNotes/79059b233ce24e12ba779f981d50726ea5ec528c/assets/tar/distance.tar.xz
tar -xJf distance.tar.xz
cd distance
```

My results are in `~/Tutorials/references/distance`. If you're running the simulations yourself, go back to **your** project folder with `cd ~/Tutorials/distance` before moving on.
:::

## Make Topology and Coordinate Files

Remember `sequence { ACE ALA NME }`? We'll use it twice in `tleap.in`.

```shell
source leaprc.protein.ff19SB
source leaprc.water.tip3p

sys1 = sequence { ACE ALA NME }
sys2 = sequence { ACE ALA NME }
translate sys2 { 5 0 0 }
system = combine { sys1 sys2 }

solvatebox system TIP3PBOX 12.0 iso 0.8

saveamberparm system step3_pbcsetup.parm7 step3_pbcsetup.rst7
savepdb system step3_pbcsetup.pdb

quit
```

If I stopped after making `sys2`, the two molecules would be right on top of each other!! `translate` moves the second one 5 Å along the x-axis. `combine` puts them in the same system without making a bond between them. Now we can solvate both molecules at once.

Run `tleap`, check for errors and open the topology (`.parm7`) and coordinates (`.rst7`) in VMD. I also saved a [PDB file](../00-quickstart/06PDBFiles.md) so we can check the atom numbers.

```bash
tleap -sf tleap.in
head -n 50 step3_pbcsetup.pdb
```

| Which molecule? | Residue numbers | Atom numbers |
| --- | --- | --- |
| First `ACE ALA NME` | 1–3 | 1–22 |
| Second `ACE ALA NME` | 4–6 | 23–44 |
| First water (`WAT`) | 7 | 45–47 |

See the `TER` lines? Use the number beside `ATOM` for the restraint file. Counting lines with `head` would include the header and those `TER` lines too!

:::{figure} ../../static/images/simulation-centers.svg
:width: 100%
:alt: Two alanine dipeptides with white hydrogens. Their centers of mass are 4.048 angstroms apart in prod0.nc and 14.869 angstroms apart in prod3.nc.
:align: center

Which atom is that orange dot?? It doesn't have an atom number! I marked the center of mass of each molecule. I took frame 8 from each of these two trajectories in my download and hid the water in ChimeraX. Both snapshots are at the same scale and include all 12 hydrogens on each molecule.
:::

:::{dropdown} Can I keep moving the molecules farther apart?

Look at the `CRYST1` line. My shortest box length is about 41.5 Å. With periodic boundaries there's another copy of my system on the other side of each face of the box. If the two molecules were 30 Å apart along that short axis, the nearest copy of the second molecule would only be 11.5 Å from the first!

For this exercise, I keep the targets well below half the shortest box length. For a larger separation I'd also check the size of the molecules and how close their atoms get to the neighboring copies.
:::

## Prepare MD Inputs - Simulation Settings

Make `min.mdin` and `heat.mdin`. We'll minimize the system and then run 10 ps with the thermostat set to 300 K.

There's already a restraint in `heat.mdin`!! `ntr=1` turns on **positional restraints**. I'll use the minimized coordinates as a reference (`-ref min.ncrst`) to keep the atoms in residues 1–6 near their starting positions while the water moves around.

::::{tab-set}
:::{tab-item} min.mdin

```shell
Minimization input file in explicit solvent
 &cntrl
  ! Minimization options
  imin=1,        ! Turn on minimization
  maxcyc=2000,   ! Maximum number of minimization cycles
  ncyc=1000,     ! Steepest-descent steps, better for strained systems

  ! Potential energy function options
  cut=8.0,       ! nonbonded cutoff, in angstroms

  ! Control how often information is printed to the output file
  ntpr=100,      ! Print energies every 100 steps
 /
```
:::
:::{tab-item} heat.mdin

```shell
Heating with positional restraints
 &cntrl
    imin=0,        ! No minimization
    irest=0,       ! Start a new MD simulation
    ntx=1,         ! Read coordinates without velocities
    ntb=1,         ! Periodic box, constant volume

    ! Temperature control
    ntt=3,         ! Langevin dynamics
    gamma_ln=1.0,  ! Friction coefficient (ps^-1)
    temp0=300,     ! Target temperature (K)

    ! Potential energy control
    cut=9.0,       ! nonbonded cutoff, in angstroms

    ! MD settings
    nstlim=10000,  ! 10,000 steps, 10 ps total
    dt=0.001,      ! time step (ps)

    ! SHAKE
    ntc=2,         ! Constrain bonds containing hydrogen
    ntf=2,         ! Do not calculate forces of bonds containing hydrogen

    ! Control how often information is printed
    ntpr=1000,     ! Print energies every 1000 steps
    ntwx=1000,     ! Save coordinates every 1000 steps
    ntwr=1000,     ! Update the restart file every 1000 steps
    ntxo=2,        ! NetCDF restart
    ioutfm=1,      ! NetCDF trajectory

    ! Restraint options
    ntr=1,
    restraint_wt=5,
    restraintmask=':1-6', ! Both molecules, including their caps
 /
```
:::
::::

## Restraint Files

Now I want the two molecules to be able to move around too. I'll remove the positional restraints and put a **distance restraint** between the two groups of atoms we found in the PDB file.

When I set up an umbrella sampling calculation, I run separate simulations at different target values of the quantity I'm interested in. Here my **collective variable** (CV) is the COM distance. Let's practice setting up four of these simulations, called **windows**, for 10 ps each.

| MD input | Read the restraint from | Target (Å) | Write the measured distance to |
| --- | --- | --- | --- |
| `prod0.mdin` | `cv0.rst` | 4 | `prod0.cv` |
| `prod1.mdin` | `cv1.rst` | 8 | `prod1.cv` |
| `prod2.mdin` | `cv2.rst` | 12 | `prod2.cv` |
| `prod3.mdin` | `cv3.rst` | 16 | `prod3.cv` |

I really don't want to type out eight files. Save these two templates as `prod.mdin` and `cv.rst`. Leave `__NUMBER__` and `__VALUE__` in there for now!

::::{tab-set}
:::{tab-item} prod.mdin

```shell
NVT with a distance restraint
 &cntrl
    imin=0,        ! No minimization
    irest=1,       ! Continue the previous simulation
    ntx=5,         ! Read coordinates and velocities
    ntb=1,         ! Periodic box, constant volume

    ! Temperature control
    ntt=3,         ! Langevin dynamics
    gamma_ln=1.0,  ! Friction coefficient (ps^-1)
    temp0=300,     ! Target temperature (K)

    ! Potential energy control
    cut=9.0,       ! nonbonded cutoff, in angstroms

    ! MD settings
    nstlim=10000,  ! 10,000 steps, 10 ps total
    dt=0.001,      ! time step (ps)

    ! SHAKE
    ntc=2,         ! Constrain bonds containing hydrogen
    ntf=2,         ! Do not calculate forces of bonds containing hydrogen

    ! Control how often information is printed
    ntpr=1000,     ! Print energies every 1000 steps
    ntwx=1000,     ! Save coordinates every 1000 steps
    ntwr=1000,     ! Update the restart file every 1000 steps
    ntxo=2,        ! NetCDF restart
    ioutfm=1,      ! NetCDF trajectory

    ! Restraints
    nmropt=1,
 /
 &wt type='DUMPFREQ', istep1=10 /
 &wt type='END' /
 DISANG=cv__NUMBER__.rst
 DUMPAVE=prod__NUMBER__.cv
```
:::
:::{tab-item} cv.rst

```shell
 &rst
  iat=-1,-1,
  iresid=0,
  igr1=1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,
  igr2=23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,
  r1=-20, r2=__VALUE__, r3=__VALUE__, r4=20,
  rk2=10.0, rk3=10.0,
 /
```
:::
::::

### Which number goes where??

Remember those [Bash loops](../01-commandline/bash/bash-loops.md)? We'll use one to replace `__NUMBER__` with the window number and `__VALUE__` with the target distance. The `g` in the second `sed` command is important. We have **two** values to replace on the same line!

```bash
for number in 0 1 2 3; do
    value=$((4 * (number + 1)))
    sed "s/__NUMBER__/$number/g" prod.mdin > "prod$number.mdin"
    sed "s/__VALUE__/$value/g" cv.rst > "cv$number.rst"
done
```

Take a look at window 1 before running anything.

```bash
grep -E 'DISANG|DUMPAVE' prod1.mdin
grep ' r2=' cv1.rst
```

```text
 DISANG=cv1.rst
 DUMPAVE=prod1.cv
  r1=-20, r2=8, r3=8, r4=20,
```

:::{dropdown} What did I just tell sander to do?

- `nmropt=1` turns on Amber's NMR restraint options. `DISANG` tells `sander` where to read the restraint. `DUMPAVE` tells it where to write the measurements.
- `iat=-1,-1` tells `sander` to use two groups. With `iresid=0`, `igr1` and `igr2` list **atom numbers** for each molecule.
- Setting `r2` and `r3` to 8 gives the spring a single preferred distance of 8 Å. `rk2` and `rk3` control how stiff it is on either side (kcal/mol/Å²). `r1` and `r4` mark where the quadratic potential changes to a linear one. We can't actually have a distance of −20 Å!
- `DUMPFREQ` is set to 10 steps. We save a frame every 1,000 steps (`ntwx`), so we'll have 100 times as many distance measurements as frames.
:::

## Run MD with a Bash Script

Instead of running each simulation one command at a time (like we did in `simple`), make a file called `runmd.sh`.

```bash
#!/bin/bash
set -e

top=step3_pbcsetup.parm7
sander -O -i min.mdin -p "$top" -c step3_pbcsetup.rst7 \
    -o min.mdout -r min.ncrst -inf min.mdinfo

sander -O -i heat.mdin -p "$top" -c min.ncrst -ref min.ncrst \
    -o heat.mdout -r heat.ncrst -inf heat.mdinfo -x heat.nc

restart=heat.ncrst
for number in 0 1 2 3; do
    run="prod$number"
    echo "Starting $run from $restart"
    sander -O -i "$run.mdin" -p "$top" -c "$restart" \
        -o "$run.mdout" -r "$run.ncrst" -inf "$run.mdinfo" -x "$run.nc"
    restart="$run.ncrst"
done
```

The first window starts with `heat.ncrst`. The next one starts with `prod0.ncrst`, etc. `set -e` stops this script if a command returns an error. The `-O` option lets `sander` overwrite files, so make sure you're in your new project folder!

```bash
pwd
bash runmd.sh
```

You can follow along in a second terminal with `tail ~/Tutorials/distance/heat.mdout`. Change the filename as the script moves on.

:::{dropdown} Can I keep using the same terminal?

If you haven't started the script yet, you can run it in the background with `bash runmd.sh &`. Use `jobs` to check on it and `wait` to wait for your background jobs to finish. Keep the terminal open and don't start a second copy!!
:::

Once it's done, check that all four windows made it to step 10,000. I use `-m 1` to get just the first match in each file so I can skip the averages printed at the end.

```bash
grep -m 1 'NSTEP.*= *10000 ' prod[0-3].mdout
```

(distance-analysis)=
## Did my restraint work??

If you're following along with my files, `cd ~/Tutorials/references/distance`. Otherwise, stay in `~/Tutorials/distance`. Load `step3_pbcsetup.parm7` in VMD and add `prod0.nc` through `prod3.nc` in order to the same molecule. Try hiding the water with the selection `not water`.

I asked for **8 Å** in window 1. Let's see what I got. The first column is the step within this window and the second is the distance in Å. Your numbers will probably be a little different.

```bash
head -n 3 prod1.cv
tail -n 3 prod1.cv
```

```text
       0     4.050
      10     4.077
      20     4.156
    9970     8.053
    9980     8.056
    9990     8.062
```

Wait.... why does the first line say **4.050 Å**?? Look at the restart file we used! We just finished the 4 Å window. Changing the restraint doesn't instantly put the molecules 8 Å apart.

:::{figure} ../../static/images/simulation-restraints.svg
:width: 100%
:alt: The measured center-of-mass distance fluctuates around each target after a short adjustment when the target changes from 4 to 8, 12 and finally 15 angstroms.
:align: center

I plotted the distances from my four reference files. Each window starts from the last structure of the previous run. My last target was **15 Å**. If you used the loop above, yours is **16 Å**.
:::

:::{dropdown} Can I get the same distance from the trajectory?

Save this as `distance.in`. By default, CPPTRAJ calculates the distance between the centers of mass of the two atom selections. Here I've selected each molecule by **residue number**.

```text
parm step3_pbcsetup.parm7
trajin prod1.nc
distance com :1-3 :4-6 out compare.dat
run
```

```bash
cpptraj -i distance.in
head -n 2 compare.dat
awk '$1 == 1000' prod1.cv
```

The first column in `compare.dat` is the **frame**. The first column in `prod1.cv` is the **step** within this window. Frame 1 was saved at step 1,000 (1 ps). In my files I get 8.1580 Å from the trajectory and 8.158 Å from `prod1.cv`. Compare the two values from your own run!
:::

**PHEWWWW**, that was kind of confusing, huh?

We can see that the molecules respond to the restraint. I wouldn't use these four short runs to measure how fast the molecules diffuse apart or calculate a binding free energy. For an umbrella sampling calculation I'd first equilibrate the water density, let each window settle, collect more data and check that neighboring windows sample overlapping distances.

**More notes** · [Alanine dipeptide in water](simple.md) · [Claisen rearrangement](claisen.md) · [Analysis](analysis.md)
