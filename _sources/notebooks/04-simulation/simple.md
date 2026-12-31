# Simple MD Tutorial of Alanine Dipeptide

Remember [alanine dipeptide](../00-quickstart/07XYZFiles.md)? Let's make it again, put it in a box of water and see what those two oxygens do over the next 100 ps.

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/simple.mp4" type="video/mp4">
    <a href="../../_static/videos/simple.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>My MD trajectory in VMD. Alanine dipeptide is shown as balls and sticks. All those little lines moving around it are water molecules.</figcaption>
</figure>

You can do this on your laptop with {ref}`AmberTools <ambertools-setup>`. I'd set aside about an hour for this tutorial. How long the calculation takes depends on your computer.

## Prepare Files & Folders

Open your [terminal](../00-quickstart/01terminal.md) and make a project folder called `simple`.

```bash
conda activate ambertools
mkdir -p ~/Tutorials/simple
cd ~/Tutorials/simple
pwd
ls
```

Nothing?? Good!! We haven't made any files yet. If you **do** see files from a previous run, use a new folder. The `-O` in my `sander` commands lets Amber overwrite the old output.

You can also download my {download}`simple.tar.xz <../../_drafts/tar/simple.tar.xz>` for reference. My original input files end in `.in`. We'll use `.mdin` for the MD inputs here.

:::{dropdown} Can I download and extract your files from the command line?

Yes! This saves me from downloading files to my laptop just to [copy them to a supercomputer](../02-hpc/ssh-copy.md). If you already clicked the download link, use the [instructions for your computer](tutorial.md) instead.

```bash
mkdir -p ~/Tutorials/references
cd ~/Tutorials/references
curl -fLO https://raw.githubusercontent.com/van-richard/CodingNotes/79059b233ce24e12ba779f981d50726ea5ec528c/assets/tar/simple.tar.xz
tar -xJf simple.tar.xz
cd ~/Tutorials/simple
```

Notice the last line!! I'm back in **my project folder**. If you only want to {ref}`measure the oxygens <measure-oxygens>` in the downloaded trajectory, use `cd ~/Tutorials/references/simple` instead.
:::

## Prepare Topology and Coordinate Files

So where do I put `ala.xyz`?

Well.... nowhere :-) Amber already has building blocks for the three residues I need. I'll cap alanine (`ALA`) with an acetyl group (`ACE`) on the N-terminal end and N-methylamide (`NME`) on the C-terminal end. This gives us the same molecule we drew in IQmol. The starting coordinates and the order of the atoms can be different!

To give `tleap` instructions, make a file called `tleap.in` using [`vi`](../01-commandline/vim/vi.md) and copy the following lines.

:::{code-block} text
:linenos:

source leaprc.protein.ff19SB
source leaprc.water.tip3p

system = sequence { ACE ALA NME }

solvatebox system TIP3PBOX 12.0 iso 0.8

saveamberparm system step3_pbcsetup.parm7 step3_pbcsetup.rst7

quit
:::

* The two `source` lines load the protein force field (ff19SB) and water model (TIP3P).
* `sequence` connects the three residues in the order I listed them. I called the resulting molecule `system`.
* `solvatebox` puts water around `system`. I'm asking for a 12 Å buffer and a cubic box (`iso`). The last number, `0.8`, scales the radii used to check for overlaps when placing water.
* `saveamberparm` writes **two files**. The topology (`.parm7`) tells Amber which atoms we have, how they're connected and what parameters to use. The coordinates (`.rst7`) tell Amber where they are.
* `quit` exits `tleap`.

Now run `tleap` in your project folder.

```bash
tleap -sf tleap.in
```

Here `-s` skips the default startup file and `-f` tells `tleap` to read `tleap.in`. Check the last few lines for errors. Then look for `step3_pbcsetup.parm7` and `step3_pbcsetup.rst7`.

:::{important}
Visualize these two files before moving on!! In VMD, load the topology first, then load the coordinates into the **same molecule**. Try the selection `resname ACE ALA NME` to see the peptide. Switch it back to `all`. Where did all that water come from??
:::

## Prepare MD Inputs - Simulation Settings

Make one file for each tab below. I like to think about what I'm asking the atoms to do in each step.

1. **Minimization**. Move atoms out of bad contacts. There's no simulation time yet.
2. **Heating**. Increase the target temperature from 0 to 300 K over 18 ps and hold it there for another 2 ps at constant volume.
3. **Production**. Save a trajectory for 100 ps with the temperature set to 300 K and the pressure set to 1 bar.

This is a short practice run. For a research project I'd spend more time equilibrating and check, for example, whether the density had settled down before collecting data.

::::{tab-set}
:::{tab-item} min.mdin
```shell
Minimization input file in explicit solvent
 &cntrl
  ! Minimization options
  imin=1,        ! Turn on minimization
  maxcyc=2000,   !  Maximum number of minimization cycles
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
Heating at constant volume
 &cntrl
  imin=0,        ! Turn off minimization
  irest=0,       ! This is NOT a restart of an old MD simulation
  ntx=1,         ! So our inpcrd file has no velocities

  ! Temperature control
  ig=-1,         ! Choose a random seed
  ntt=3,         ! Langevin dynamics
  gamma_ln=2.0,  ! Friction coefficient (ps^-1)
  tempi=0.0,     ! Initial temperature
  temp0=300,     ! Target temperature

  ! Potential energy control
  cut=8.0,       ! nonbonded cutoff, in angstroms

  ! MD settings
  ntb=1,         ! Periodic box, constant volume
  nstlim=10000,  ! MD steps
  dt=0.002,      ! Time step (ps)

  ! SHAKE
  ntc=2,         ! Constrain bonds containing hydrogen
  ntf=2,         ! Do not calculate forces of bonds containing hydrogen

  ! Control how often information is printed
  ntpr=100,      ! Print energies every 100 steps
  ntwx=100,      ! Write coordinates every 100 steps
  ioutfm=1,      ! NetCDF trajectory
  ntxo=2,        ! NetCDF restart

  ! Temperature schedule
  nmropt=1,      ! Read the &wt lines below
 /
! This section will vary the temperature
! For the first 9000 steps, temp increases from 0 to 300 K.
! For steps 9001 to 10000, temp will remain at 300 K
&wt type='TEMP0', istep1=0, istep2=9000, value1=0.0, value2=300.0 /
&wt type='TEMP0', istep1=9001, istep2=10000, value1=300.0, value2=300.0 /
&wt type='END' /

```
:::
:::{tab-item} prod.mdin
```shell
Production at constant pressure
 &cntrl
  imin=0,        ! Turn off minimization
  irest=1,       ! This is a restart of an old MD simulation
  ntx=5,         ! So our inpcrd file has velocities

  ! Temperature control
  ig=-1,         ! Choose a random seed
  ntt=3,         ! Langevin dynamics
  gamma_ln=2.0,  ! Friction coefficient (ps^-1)
  temp0=300,     ! Target temperature

  ! Potential energy control
  cut=8.0,       ! nonbonded cutoff, in angstroms

  ! MD settings
  nstlim=50000,  ! MD steps
  dt=0.002,      ! Time step (ps)

  ! SHAKE
  ntc=2,         ! Constrain bonds containing hydrogen
  ntf=2,         ! Do not calculate forces of bonds containing hydrogen

  ! Control how often information is printed
  ntpr=100,      ! Print energies every 100 steps
  ntwx=100,      ! Write coordinates every 100 steps
  ioutfm=1,      ! NetCDF trajectory
  ntxo=2,        ! NetCDF restart

  ! Constant pressure control.
  ntb=2,         ! Periodic box, constant pressure
  barostat=1,    ! Berendsen barostat
  ntp=1,         ! 1=isotropic, 2=anisotropic, 3=semi-isotropic w/ surften
  pres0=1.0,     ! Target external pressure, in bar
  taup=1.0,      ! Pressure relaxation time (in ps)
 /

```
:::
::::

## Running the Simulation

We'll use `sander`, which comes with AmberTools. Run the commands in order. **Wait for each one to finish** and check its `.mdout` before starting the next one.

:::{figure} ../../static/images/simulation-files.svg
:width: 100%
:alt: Starting coordinates go into minimization. The restart from minimization starts heating and the restart from heating starts production. Each stage reads the same topology.

Follow the filename after `-r` in one command. Where does it show up in the next one??
:::

::::{tab-set}
:::{tab-item} Step 1 - Minimization
```bash
sander -O -i min.mdin -p step3_pbcsetup.parm7 -c step3_pbcsetup.rst7 -o min.mdout -r min.ncrst -inf min.mdinfo
```
:::
:::{tab-item} Step 2 - Heating
```bash
sander -O -i heat.mdin -p step3_pbcsetup.parm7 -c min.ncrst -o heat.mdout -r heat.ncrst -inf heat.mdinfo -x heat.nc
```
:::
:::{tab-item} Step 3 - Production MD
```bash
sander -O -i prod.mdin -p step3_pbcsetup.parm7 -c heat.ncrst -o prod.mdout -r prod.ncrst -inf prod.mdinfo -x prod.nc
```
:::
::::

| Option | What I'm giving `sander` or asking it to save |
| --- | --- |
| `-i` and `-p` | The settings for this step and the topology I made with `tleap` |
| `-c` and `-r` | Where to **start** and where to save the **restart** for the next step |
| `-o` and `-inf` | The detailed output and a short progress report |
| `-x` | The trajectory. This is the one I want to watch!! |

While production is running you can open another terminal in the same folder and type `cat prod.mdinfo`. Once it finishes, try

```bash
grep -m 1 'NSTEP = *50000 ' prod.mdout
```

Did you reach step 50,000? We took 50,000 steps at 0.002 ps per step, which gives us 100 ps. If `TIME(PS)` says 120, remember that we already spent 20 ps heating!

(measure-oxygens)=
## Visualize and measure the trajectory

Open `step3_pbcsetup.parm7` in VMD and load `prod.nc` into that molecule. Hit play. You should see something similar to the video at the top of this page.

I'm too lazy to pause the video 500 times and measure a distance.... Let's have CPPTRAJ do it for us! Save this as `oxygen.in` in the folder containing **both** files.

```text
parm step3_pbcsetup.parm7
trajin prod.nc
distance oxygens :ACE@O :ALA@O out oo.dat
run
```

```bash
cpptraj -i oxygen.in
head -n 3 oo.dat
```

`:` picks a residue and `@` picks an atom name. So `:ACE@O` is the oxygen on the acetyl group and `:ALA@O` is the one on alanine. Check that CPPTRAJ found **one atom** for each. Good thing we didn't just copy atom numbers 8 and 9 from [the XYZ file](../00-quickstart/07XYZFiles.md)!!

Here's what I get with the downloaded trajectory.

```text
#Frame        oxygens
       1       3.5004
       2       4.0642
```

There's my 3.50 Å and 4.06 Å from the [first page](toc.md)!! Your own run will give you different distances. You should still have **500 frames**, since we saved one every 100 steps (`ntwx=100`).

Now [plot the distances](analysis.md) or try putting [two molecules in the box](distance.md).
