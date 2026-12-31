---
keywords: cpptraj, autoimage, strip, :WAT, rms, parmstrip, parmwrite, traj.in, trajin, trajout
---

# Export Dry Trajectory (no water)

I have 4,150 atoms in my [alanine dipeptide simulation](../simple.md). How many of those belong to the molecule I actually want to watch?? **22**.

I can hide the water in VMD, but I'm still loading all those coordinates. Here's how I use CPPTRAJ to save a smaller copy. Keep the originals if you want to [look at the water](rdf.md) later!

## Make a matching pair of files

Save this as `dry.in` in the `simple` folder.

```text
parm step3_pbcsetup.parm7
trajin prod.nc
autoimage
strip :WAT nobox parmout dry-step3.parm7
rms first :1-3&!@H=
trajout dry-prod.nc netcdf nobox
run
```

- `autoimage` puts the peptide back in the center of the periodic box.
- `strip :WAT` removes the water. `parmout` writes the matching topology and `nobox` leaves out the box information.
- `rms first` fits the non-hydrogen atoms of the peptide to the first frame. I still save all 22 atoms in `dry-prod.nc`.

Run CPPTRAJ and check the number of frames in the new trajectory.

```bash
cpptraj -i dry.in
cpptraj -p dry-step3.parm7 -y dry-prod.nc -tl
```

I still have **500 frames**. In VMD, load `dry-step3.parm7` first and add `dry-prod.nc` to that molecule. If you get an error about the number of atoms, did you accidentally open the original topology?

:::{dropdown} I already stripped the water.... can I just make the topology?

Sure! Save these lines as `traj2.in` and run `cpptraj -i traj2.in`. Use the same mask you used to strip your trajectory. For example, if you also removed sodium and chloride, your mask might be `:WAT,Na+,Cl-`. Check the residue names in your topology.

```text
parm step3_pbcsetup.parm7
parmstrip :WAT
parmwrite out dry-step3.parm7 nobox
```
:::

[Original example on AMBER-hub](https://amberhub.chpc.utah.edu/combining-multiple-trajectory-files-into-a-single-trajectory-and-remove-water-molecules-to-save-space/)
