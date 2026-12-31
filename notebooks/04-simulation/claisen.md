---
kernelspec:
  name: python3
  display_name: python3
jupytext:
  text_representation:
    extension: .md
    # format_name: myst
    format_version: '0.13'
    jupytext_version: 1.13.8
---

(qm-mm-simulation-of-the-claisen-rearrangment-reaction)=
# QM/MM Simulation of the Claisen Rearrangement Reaction

## wait.... did I just break a bond??

In the [last tutorial](distance.md), I pulled two molecules apart. What if I do that to two atoms **in the same molecule**??

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/claisen.mp4" type="video/mp4">
    <a href="../../_static/videos/claisen.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Watch the red oxygen in this ball-and-stick movie from VMD. Which carbon does it get close to? We're looking at a series of restrained simulations, one umbrella window after another.</figcaption>
</figure>

A [Claisen rearrangement](https://openstax.org/books/organic-chemistry/pages/30-8-some-examples-of-sigmatropic-rearrangements) takes allyl vinyl ether to pent-4-enal. I started with the **aldehyde** and went backwards! Keep this in mind when we get to the free energy profile.

We'll use Amber's QM/MM interface to let the bonds change. In this little example, all 14 atoms are in the quantum mechanical (QM) region. I used PM3, a semiempirical method. There's no water box or implicit solvent here, so we don't have any surrounding molecular mechanics (MM) atoms.

::::{tab-set}
:::{tab-item} Follow along on my laptop

Download {download}`claisen.tar.xz <../../_drafts/tar/claisen.tar.xz>`. From the folder where you saved it, extract my files into a separate reference folder.

```bash
mkdir -p ~/Tutorials/references
tar -xJf claisen.tar.xz -C ~/Tutorials/references
cd ~/Tutorials/references/claisen/pm3
```

You can look at the {ref}`atom numbers <claisen-restraint>`, {ref}`play the trajectories <claisen-visualize>` and {ref}`try the analysis <claisen-mbar>` without a supercomputing account. Use the scripts below for a new run. The older `.sh` files in the download have paths specific to the cluster I used at the time.
:::
:::{tab-item} Run the simulations

I'm using Pete for the Slurm examples. You'll need [cluster access](../02-hpc/ssh-login.md) and AmberTools with `antechamber`, `parmchk2`, `tleap` and `sander`.

1. Make a model with IQmol and submit a job to prepare the Amber files.
2. Choose two distances to follow and make 21 folders (one per umbrella window).
3. Submit two [Slurm jobs](../02-hpc/slurm.md) to run the simulations.
4. Check the trajectories and combine the windows with the multistate Bennett acceptance ratio (MBAR) method to estimate a free energy profile.
:::
::::

## Use IQmol to Make an `allyl_vinyl_ether.pdb`

Yes.... I named the PDB file after the **ether**. I'm keeping the name here so it matches my files. Here's what I actually drew in [IQmol](../00-quickstart/07XYZFiles.md).

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/iqmol_claisen.mp4" type="video/mp4">
    <a href="../../_static/videos/iqmol_claisen.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Making the starting structure of pent-4-enal in IQmol. Look for the C=O at one end and the C=C at the other.</figcaption>
</figure>

1. Draw `O=CH–CH₂–CH₂–CH=CH₂`. Keep the two ends near each other like I did in the video.
2. Add hydrogens, minimize the energy and save as `allyl_vinyl_ether.pdb`.
3. I only kept the `HETATM` lines from my IQmol PDB. The `CONECT` records didn't give me the double bonds. Check that you have 5 carbons, 8 hydrogens and 1 oxygen.

If you want the same starting coordinates and atom order I used, you can use `input/allyl_vinyl_ether_num.pdb` from my download. Save a copy as `allyl_vinyl_ether.pdb`.

I saved mine on my Desktop. Remember where you saved yours! We'll copy it later!!!

## Prepare Project Folder on the Cluster

[Log in to Pete](../02-hpc/ssh-login.md). Change `USERNAME` to your username. I put the project folder `claisen` in scratch and made a folder for the method `pm3` inside it. Check where your group runs jobs.

```bash
ssh USERNAME@pete.hpc.okstate.edu
```

On Pete, make a **new** project folder.

```bash
cd "/scratch/$USER"
mkdir -p claisen/pm3
cd claisen/pm3
```

*Before moving on, we should talk about file management.*

## Directories: Flow, Structure, & Organization

I strongly recommend organizing your project folder like this. My `SYSTEM_DIR` is `claisen/`, and `pm3/` is one `METHOD_DIR`. If I change QM methods, I can keep the same layout in a different folder.

I put a zero in front of the single digits so `ls` puts window `02/` before `10/`. Little things like this make me happy :-)

```text
SYSTEM_DIR/                      # Biological system or project name
├── METHOD1_DIR/                 # Like METHOD2_DIR but use QM method 1
└── METHOD2_DIR/                 # Like METHOD1_DIR but use QM method 2
    ├── 00/                      # First umbrella window
    ├── 01/                      # Second umbrella window
    ├── ...
    ├── NN/                      # Up to however many windows needed
    │   └── Trajectory files     # Each window has its own restraint
    ├── input/                   # PDB, .mdin, .parm7, .rst7, etc.
    ├── mbar/                    # Scripts for free energy analysis
    │   └── *.py, *.ipynb        # Python and Jupyter notebooks
    ├── gen_inputs.in            # Script for making umbrella windows
    ├── runqmmm1.slurm           # Slurm scripts
    └── runqmmm2.slurm
```

Adopted from Dr. Xiaoliang Pan (hehe)

```{note}

- `mbar/` has my original results. We'll use `mbar_check/` for our own analysis.
- `gen_inputs.in` is the script we will make!
- `runqmmm1.slurm` and `runqmmm2.slurm` are the Slurm scripts we'll use
```

## Reference Files to `input/` Directory

Make the `input` directory. This is where we will store the PDB files and generate Amber inputs. Go into the folder, and use `pwd` to print the current working directory. We will copy the output from `pwd` for our `scp` command later.

```bash
mkdir input # Make folder
cd input    # Go into folder
pwd         # Print working directory (Copy this output for scp)
```

Open another terminal **on your laptop** to [copy the PDB file](../02-hpc/ssh-copy.md). Use the path you just got from `pwd` after the colon. Here's mine with `USERNAME` in place of my username.

```bash
scp ~/Desktop/allyl_vinyl_ether.pdb USERNAME@pete.hpc.okstate.edu:/scratch/USERNAME/claisen/pm3/input/
```

Back **on Pete**, run `ls -l allyl_vinyl_ether.pdb` in `input/`. If it's missing, check the path before submitting anything!

(generate-parameters-for-allyl-vinyl-ether)=
### Generate Parameters for the Starting Structure

Remember `sequence { ACE ALA NME }` from the [alanine dipeptide tutorial](simple.md)? There's no standard amino acid template for our molecule. Even with all 14 atoms in the QM region, `sander` still needs an Amber topology and coordinates.

1. Add hydrogens (*We did this with IQmol*)
2. Compute charges with [`antechamber`](tools/antechamber.md)
3. Check for missing parameters with [`parmchk2`](tools/parmchk2.md)
4. Make topology and coordinate files with [`tleap`](tools/tleap.md)

I prepared `generate.slurm` to help with this. The `#SBATCH` lines are the [Slurm directives](../02-hpc/slurm.md).

```{important}
Before using **any of the 3 scripts**, {ref}`check the partition and time limit <before-i-submit>`. Put your group's [AmberTools setup commands](../02-hpc/module-overview.md) where I left the comment. I'm using one CPU and the serial version of `sander` for this little molecule.
```

```shell
#!/bin/bash
#SBATCH -p express
#SBATCH -t 00:10:00
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --output=%j.out
#SBATCH --error=%j.err
#SBATCH --job-name=antechamber

set -e
# Load AmberTools here
date

# This is a pain to type, so we should only do it once
name="allyl_vinyl_ether"

# Assign atom types and AM1-BCC charges, then check for missing parameters
antechamber -fi pdb -fo mol2 -i ${name}.pdb -o ${name}.mol2 -c bcc -pf y -nc 0
parmchk2 -i ${name}.mol2 -f mol2 -o ${name}.frcmod

# Write tleap.in
cat <<_EOF > tleap.in
source leaprc.gaff
loadamberparams ${name}.frcmod
ligand = loadmol2 ${name}.mol2

saveamberparm ligand step3_pbcsetup.parm7 step3_pbcsetup.rst7
savepdb ligand step3_pbcsetup.pdb

quit
_EOF

# Run tleap
tleap -sf tleap.in

date
```

Save this script as `generate.slurm` in the `input/` folder and submit the job to Slurm.

```bash
sbatch generate.slurm
```

Once it finishes, look for `Errors = 0` at the end of `leap.log`. Check that `antechamber` picked up both double bonds in the `@<TRIPOS>BOND` section of the `.mol2` file. In mine, atom pairs 1–2 and 5–6 have bond order 2.

```bash
ls allyl_vinyl_ether.mol2 allyl_vinyl_ether.frcmod step3_pbcsetup.*
tail leap.log
grep -c '^ATOM' step3_pbcsetup.pdb
```

I get `14`. Where's the water?? I left out `solvatebox`. `step3_pbcsetup` is just the filename I used in all three tutorials.

(claisen-restraint)=
### Restraint Files `cv.rst`

[Copy](../02-hpc/ssh-copy.md) `step3_pbcsetup.pdb` back to your laptop and open it in IQmol. Use **Display → Atom Labels → Index**. Check the numbers against the atom serials in the PDB that `tleap` wrote.

```{figure} ../../static/images/iqmol_claisen_num.png
---
width: 70%
align: center
alt: Amber atoms 3 and 4 are bonded carbons. Atom 1 is the carbonyl oxygen and atom 6 is the carbon at the other end of the chain.
---
Find atoms 3 and 4. Now look at 1 and 6. These are **my** atom numbers. If you drew the molecule in a different order, yours could be different!
```

## How do I restrain two distances with one number?

Going from the aldehyde to the ether, I want the C–C bond (3–4) to break and an O–C bond (1–6) to form. As one distance gets longer, the other gets shorter. Let's subtract them!

$$
r = d(3,4) - d(1,6)
$$

In my starting structure, $r$ is about $1.54 - 3.14 = -1.60$ Å. A **negative distance**?? It's the *difference* that's negative. As the oxygen gets closer to carbon 6 and carbons 3 and 4 move apart, $r$ increases. This is our **reaction coordinate**.

:::{figure} ../../static/images/simulation-reaction.svg
:width: 100%
:alt: ChimeraX snapshots show all eight hydrogens in white. Carbons 3 and 4 are bonded in the aldehyde. Oxygen 1 and carbon 6 are bonded in the ether. The difference in distances changes from −1.97 Å to +2.01 Å.

Follow the red oxygen (atom 1). Which carbon did it get close to?? I opened the {ref}`first saved frame in windows 00 and 20 <claisen-visualize>` in ChimeraX and rotated each molecule so you can see all 8 hydrogens in white. I labeled the oxygen and carbons with their Amber atom numbers. The dashed line shows the distance between the two atoms that aren't bonded.
:::

### Notation of `cv.rst`

Back on Pete, save this template as `cv.rst` in the `input/` folder.

```shell
# d(3,4) - d(1,6)
 &rst
  iat=3,4,1,6,
  rstwt=1.,-1.,
  r1=-99, r2=__REST__, r3=__REST__, r4=99,
  rk2=150.0, rk3=150.0,
 &end
```

| What I typed | What it does |
| --- | --- |
| `iat=3,4,1,6` | Select the two atom pairs. **Check these numbers first!!** |
| `rstwt=1.,-1.` | Multiply the first distance by 1 and the second by −1, then add them. |
| `r1=-99, r2=__REST__, r3=__REST__, r4=99` | Set the shape of the restraint. Here `r2` and `r3` are equal, so the restraint has a single minimum. |
| `rk2=150.0, rk3=150.0` | Use the same coefficient on either side of the minimum, in kcal/mol/Å². |

Leave **both** copies of `__REST__` alone! `gen_inputs.in` will fill in the center of each window for us.

### QM/MM MD Input files

Save both files in `input/`. For each window, `step5` gives us a starting structure (500 steps × 0.001 ps = 0.5 ps), then `step6` continues from that window's restart for 10 ps. These are short practice runs.

Look for `ifqnt=1` and the new `&qmmm` section. `qmmask=':1'` means **residue 1**, which in this case is the whole molecule. `DISANG` tells Amber where to find the restraint. `DUMPAVE` tells it where to write the measured values of $r$.

::::{tab-set}
:::{tab-item} step5.00_equilibration.mdin
```shell
Claisen rearrangement, PM3 in vacuum
 &cntrl
    imin=0,        ! No minimization
    irest=1,       ! Restart except in window 00, where we'll change this to 0
    ntx=5,         ! Read velocities except in window 00, where we'll use 1

    ! Boundary conditions
    ntb=0,         ! Non-periodic
    igb=0,         ! No implicit solvent
    ntp=0,         ! No pressure control

    ! Temperature control
    ntt=3,         ! Langevin Dynamics
    gamma_ln=5.0,  ! Friction coefficient (ps^-1)
    temp0=300.0,   ! Target temperature
    ig=-1,         ! Random number seed

    ! Potential energy control
    cut=999.0,      ! nonbonded cutoff, in Angstroms

    ! MD settings
    nstlim=500,    ! 0.5 ps total
    dt=0.001,      ! time step (ps)

    ! SHAKE
    ntc=1,         ! No bond constraints
    ntf=1,         ! Include all bond forces

    ! Control how often information is printed
    ntpr=100,      ! Print energies every 100 steps
    ntwx=100,      ! Print coordinates every 100 steps to the trajectory
    ntwr=100,      ! Write a restart every 100 steps
    ntxo=2,        ! Write NetCDF format
    ioutfm=1,      ! Write NetCDF format (always do this!)

    ! Restraints
    nmropt=1,      ! Turn on restraints

    ! QM/MM
    ifqnt=1,       ! Turn on QM/MM
 /


 &qmmm
    ! QM atoms
    qmmask=':1',    ! Amber residue mask for QM atoms

    ! QM settings
    qm_theory='PM3', ! Semiempirical method
    qmcharge=0,    ! Charge of QM subsystem

    ! Shake
    qmshake=0,     ! No SHAKE for QM atoms

    ! Potential energy control
    qmcut=999.0,    ! Cutoff for QM/MM electrostatic interactions
    writepdb=1,    ! Check QM atoms
 /

 &wt type='DUMPFREQ', istep1=10 /
 &wt type='END' /
 DISANG=cv.rst
 DUMPAVE=step5.00_equilibration.cv
```
:::
:::{tab-item} step6.00_equilibration.mdin
```shell
Claisen rearrangement, PM3 in vacuum
 &cntrl
    imin=0,        ! No minimization
    irest=1,       ! This IS a restart of an old MD simulation
    ntx=5,         ! So our inpcrd file has velocities

    ! Boundary conditions
    ntb=0,         ! Non-periodic
    igb=0,         ! No implicit solvent
    ntp=0,         ! No pressure control

    ! Temperature control
    ntt=3,         ! Langevin Dynamics
    gamma_ln=5.0,  ! Friction coefficient (ps^-1)
    temp0=300.0,   ! Target temperature
    ig=-1,         ! Random number seed

    ! Potential energy control
    cut=999.0,      ! nonbonded cutoff, in Angstroms

    ! MD settings
    nstlim=10000,  ! 10 ps total
    dt=0.001,      ! time step (ps)

    ! SHAKE
    ntc=1,         ! No bond constraints
    ntf=1,         ! Include all bond forces

    ! Control how often information is printed
    ntpr=100,      ! Print energies every 100 steps
    ntwx=100,      ! Print coordinates every 100 steps to the trajectory
    ntwr=100,      ! Write a restart every 100 steps
!   ntwv=-1,       ! Uncomment to also print velocities to trajectory
!   ntwf=-1,       ! Uncomment to also print forces to trajectory
    ntxo=2,        ! Write NetCDF format
    ioutfm=1,      ! Write NetCDF format (always do this!)

    ! Restraints
    nmropt=1,      ! Turn on restraints

    ! QM/MM
    ifqnt=1,       ! Turn on QM/MM
 /

 &qmmm
    ! QM atoms
    qmmask=':1',

    ! QM settings
    qm_theory='PM3',
    qmcharge=0,

    ! Shake
    qmshake=0,     ! No SHAKE for QM atoms
    ! Potential energy control
    qmcut=999.0,    ! Cutoff for QM/MM electrostatic interactions
    writepdb=1,    ! Check QM atoms
 /

 &wt type='DUMPFREQ', istep1=10 /
 &wt type='END' /
 DISANG=cv.rst
 DUMPAVE=step6.00_equilibration.cv
```
:::
::::

## Automate the Umbrella Windows

Now we are done preparing our reference files! Go back one directory to `pm3/`.

```bash
cd ..
pwd
```

We'll have 21 windows from −2.00 to +2.00 Å in steps of 0.20 Å. Do I really want to make 21 folders and edit 21 copies of `cv.rst`?? Absolutely not.

Save the **first tab** as `gen_inputs.in`. The other tabs explain the [Bash loops](../01-commandline/bash/bash-loops.md). Run this in a fresh `pm3/` folder so we don't overwrite any results.

::::{tab-set}
:::{tab-item} gen_inputs.in
```bash
#!/bin/bash
set -e

# Section 1
mkdir 00
sed 's/irest=1/irest=0/;s/ntx=5/ntx=1/' input/step5.00_equilibration.mdin > 00/step5.00_equilibration.mdin
cp input/step3_pbcsetup.rst7 00/step5.00_equilibration_inp.rst7

# Section 2
for i in $(seq -w 1 20); do
    mkdir "$i"
    ln -s ../input/step5.00_equilibration.mdin "$i/"
done

# Section 3
for i in $(seq -w 0 20); do
    ln -s ../input/step3_pbcsetup.parm7 "$i/"
    ln -s ../input/step6.00_equilibration.mdin "$i/"
    center=$(awk -v i="$i" 'BEGIN {printf "%.2f", (i - 10) / 5}')
    sed "s/__REST__/$center/g" input/cv.rst > "$i/cv.rst"
done
```
:::
:::{tab-item} Section 1 - DEET

I made `00/` separately. Why?? The coordinates we just got from `tleap` don't have velocities.

- `sed` switches to `irest=0` and `ntx=1` in this window's copy of `step5`. We're starting a new simulation.
- `cp` copies our initial coordinates into `00/`. I renamed the file so it starts with `step5.00_equilibration`. You'll see why when we get to the Slurm script.
:::
:::{tab-item} Section 2 - WEET

`seq -w 1 20` gives us `01 02 03 ... 20`. The `-w` pads the single digits with a zero. `$(...)` gives that list to our `for` loop.

For each number, make a folder and put a symbolic link to the **same** `step5` input file in it. `../input/` makes sense from inside each window. We're going to read velocities from the previous window's restart here.
:::
:::{tab-item} Section 3 - YEET

All the windows use the same topology and `step6` settings. Again, I use `ln -s` so I don't have 21 copies of the same file.

For window `00`, `(0 - 10) / 5` gives −2. For `01`, I get −1.8. `printf "%.2f"` gives me two decimal places. The `g` in `sed` replaces **both** occurrences of `__REST__` on the same line. Check `r2` AND `r3`!
:::
::::

I hope that wasn't too bad. Let's check three windows before submitting anything.

```bash
bash gen_inputs.in
grep 'r2=' 00/cv.rst 10/cv.rst 20/cv.rst
grep 'irest=' 00/step5.00_equilibration.mdin 01/step5.00_equilibration.mdin
```

I get `-2.00`, `0.00` and `2.00` for the centers. Only `00/` starts with `irest=0`.

## Running the QM/MM Simulations

We have 2 files to make in `pm3/`. Remember to edit the Slurm directives and load AmberTools in **both**. `set -e` stops the script if a command fails. `sander -O` overwrites output, so check the folder before you run it!

::::{tab-set}
:::{tab-item} runqmmm1.slurm
```shell
#!/bin/bash
#SBATCH --partition=express
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --output=%j.out
#SBATCH --error=%j.err
#SBATCH --time=00:30:00
#SBATCH --job-name=run1

set -e
# Load AmberTools here
date

init="step3_pbcsetup"

istep="step5.00_equilibration"

for i in $(seq 0 20); do
    printf -v j "%02d" $i
    cd $j
    sander -O -i ${istep}.mdin -o ${istep}.mdout -p ${init}.parm7 -c ${istep}_inp.rst7 -r ${istep}.ncrst -x ${istep}.nc -inf ${istep}.mdinfo
    if (( i < 20 )); then
        printf -v j "%02d" "$((i + 1))"
        cp ${istep}.ncrst ../${j}/${istep}_inp.rst7
    fi
    cd ..
done

date

```

`printf -v j "%02d" $i` turns `0` into `00` and stores it in `j`. I go into `00/`, run `sander`, then copy the restart (coordinates AND velocities) into `01/` as the next input. Leave, go to the next window, and REPEATTTTTTTT until `20/`. That's our last window, so we skip the copy.

:::
:::{tab-item} runqmmm2.slurm
```shell
#!/bin/bash
#SBATCH --partition=express
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --output=%j.out
#SBATCH --error=%j.err
#SBATCH --time=00:30:00
#SBATCH --job-name=run2

set -e
# Load AmberTools here
date

init="step3_pbcsetup"

pstep="step5.00_equilibration"
istep="step6.00_equilibration"

for i in $(seq -w 0 20); do
    cd $i
    sander -O -i ${istep}.mdin -o ${istep}.mdout -p ${init}.parm7 -c ${pstep}.ncrst -r ${istep}.ncrst -x ${istep}.nc -inf ${istep}.mdinfo
    cd ..
done

date

```

This one's a little simpler. Each window uses **its own** `step5` restart. Normally I'd use a Slurm array for this part. Can you see why I couldn't start all the `step5` windows at the same time??
:::
::::

From `pm3/` submit the first script.

```bash
sbatch runqmmm1.slurm
```

Once the job [finishes successfully](../02-hpc/slurm.md), look for 21 nonempty restarts and check the final step in the last window.

```bash
find [0-9][0-9] -name 'step5.00_equilibration.ncrst' -size +0c | wc -l
grep 'NSTEP' 20/step5.00_equilibration.mdout | tail -1
```

Got `21` and `NSTEP = 500`? Now submit the second script.

```bash
sbatch runqmmm2.slurm
```

After the second job finishes, try the following in `pm3/`. You can do this with my reference files too.

```bash
wc -l [0-9][0-9]/step6.00_equilibration.cv
head -3 00/step6.00_equilibration.cv
```

My download has 1,000 measurements per window. The first column is the MD step and the second is $r$ in Å. Check for missing or unexpectedly short files before you combine anything!

(claisen-visualize)=
## Visualize the Trajectories

I'm back on my laptop. If you ran the jobs on Pete, [copy your results back](../02-hpc/ssh-copy.md), including `input/` and the numbered folders.

1. In VMD, load `input/step3_pbcsetup.parm7` as an Amber topology. Load `00/step6.00_equilibration.nc` **into the same molecule** as an Amber NetCDF trajectory.
2. Try `Graphics → Representations → DynamicBonds` or show the atoms as spheres. The original bonds in the topology stay the same even as the QM atoms rearrange!
3. Compare with `20/step6.00_equilibration.nc`. Which end of the molecule is closer to the oxygen now?

:::{dropdown} Can I check the distances without opening VMD?

Yes! From `pm3/` with AmberTools loaded, try this on your laptop. Replace the indices if yours differ.

```bash
cpptraj -p input/step3_pbcsetup.parm7 <<'EOF'
trajin 00/step6.00_equilibration.nc 1 1
trajin 20/step6.00_equilibration.nc 1 1
distance CC @3 @4 out ends.dat
distance OC @1 @6 out ends.dat
run
EOF
cat ends.dat
```

I took one frame from each end. Here's what I get with the files in my download.

```text
#Frame             CC           OC
       1       1.5384       3.5061
       2       3.4277       1.4146
```

Subtract `OC` from `CC`. I get −1.97 Å for the first frame and +2.01 Å for the second. The restraint center is a **target**, so don't expect exactly −2 and +2.
:::

(claisen-mbar)=
## Free Energy Profile with MBAR

So I have 21 files.... can't I just put all the distances into one histogram??

Remember `cv.rst`? I **made** the molecule spend time near each of those distances. MBAR uses the restraint energies to account for that bias. First, let's look at what we actually sampled.

From `pm3/` on your laptop, run

```bash
for i in 11 12; do
    awk 'NR==1 {lo=hi=$2} $2<lo {lo=$2} $2>hi {hi=$2} END {print FILENAME, lo, hi}' "$i/step6.00_equilibration.cv"
done
```

:::{figure} ../../static/images/simulation-claisen.svg
:width: 100%
:alt: Sampled reaction coordinates in windows 10 through 13 with a gap between windows 11 and 12.

The largest $r$ in my window `11` is 0.254 Å. The smallest in `12` is 0.376 Å. See the gap??
:::

**I'd want more sampling here.** For a research project I'd try additional windows in this region and check the overlap again. Let's see what happens if we go ahead and plot my old data anyway.

### Reproduce my plot

My download has `mbar/mbar.pdf` and `mbar/freefile_mbar`. I'll work in a separate folder so I can compare with the original. I used [PyMBAR 3.0.5](https://pypi.org/project/pymbar/3.0.5/) for this particular script. If you already have a compatible [Conda environment](../00-quickstart/04PythonConda.md), just activate it.

```bash
conda create -n claisen-mbar -c conda-forge python=3.10 numpy=1.26 scipy=1.13 \
    scikit-learn ipython matplotlib six pip
conda activate claisen-mbar
python -m pip install pymbar==3.0.5
```

From `pm3/` make a new folder with `mkdir mbar_check` and go into it with `cd mbar_check`. Save {download}`mbar_pmf.py <../../static/scripts/mbar_pmf.py>` and the following script, `plot.py`, **in the same folder**.

```python
import numpy as np
import matplotlib.pyplot as plt
from mbar_pmf import mbar_pmf

val_kn = []
for i in range(21):
    cv = np.loadtxt(f"../{i:02d}/step6.00_equilibration.cv", usecols=1)
    val_kn.append(cv)
    print(f"{i:02d}  {cv.min():7.3f}  {cv.max():7.3f}")

samples = np.concatenate(val_kn)
print("Samples in the 0.30 Å bin", samples[(samples >= 0.20) & (samples < 0.40)])

val0_k = np.linspace(-2.0, 2.0, 21)
K_k = np.full(21, 300.0)
mbar = mbar_pmf(val_kn, val0_k, K_k, 300.0)

x, pmf, error, _ = mbar.get_pmf(-2.0, 2.0, 20)
np.savetxt("freefile_mbar", np.column_stack((x, pmf, error)))

plt.errorbar(x, pmf, yerr=error, linewidth=2, label="PM3")
plt.xlabel("C–C distance − O–C distance (Å)")
plt.ylabel("Potential of Mean Force (kcal/mol)")
plt.legend()
plt.savefig("claisen_pmf.png", dpi=300, bbox_inches="tight")
plt.show()
```

Why did I put `300` in there twice??

- `K_k` is the spring constant. The helper uses $K(r-r_0)^2/2$ and I used $150(r-r_0)^2$ in Amber, so $K = 300$ kcal/mol/Å².
- The last argument in `mbar_pmf(...)` is the temperature, 300 K.

Run `python plot.py`. You should get `claisen_pmf.png` and `freefile_mbar`. The three columns are the bin center, the potential of mean force (PMF) and its estimated uncertainty. There are 20 bins here. The 21 **windows** are the simulations we used to sample them.

If you ran your own simulations, your numbers will be different. If MBAR complains about an empty bin, check which windows should have sampled that region. You can use my files to finish the example.

:::{figure} ../../static/images/claisen_pmf.png
:width: 100%
:alt: Original PM3 profile with a peak at 0.3 Å and much larger uncertainty on the positive side.

My original plot. R1 is the C–C distance and R2 is the O–C distance. Notice what happens to the error bars right where we saw that gap!
:::

Wait.... how did I get a point at 0.30 Å if it's right in the gap?? That's the **center of a bin** covering 0.20 up to 0.40 Å. Look at what the script printed. Out of 21,000 measurements, only **5** went into that bin!!

Would I report 60 kcal/mol as the barrier for the forward Claisen rearrangement?? **No!!** I measured up from the aldehyde side, and those two windows don't even overlap. I also used all the saved values here to reproduce my old plot. Neighboring measurements can be correlated. I'd check equilibration, independent sampling and convergence before trusting the height or the error bars.

**More notes** · [Plot a saved PMF](tools/pymbar.md) · [Analysis](analysis.md) · [Other tutorials](tutorial.md)
