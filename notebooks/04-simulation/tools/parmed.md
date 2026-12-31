---
keywords: parmed, bash, ambertools, 12-6-4, C4, magnesium
---

# ParmEd

I loaded the 12-6-4 ion parameters in [tleap](tleap.md). Am I done yet??

For this example I still need to add the $C_4$ coefficients to the topology. My system contains magnesium ions named `MG` and TIP3P water. Check the metal selection and water model in the script before you run it. The little alanine dipeptide tutorial doesn't have any magnesium!

Save the script below as `parmed.sh` next to `step3_pbcsetup.parm7` and `step3_pbcsetup.rst7`. I use a separate folder since `setOverwrite True` lets ParmEd replace the output files.

```bash
bash parmed.sh
grep 'LENNARD_JONES_CCOEF' step3_pbcsetup_1264.parm7
```

Check that ParmEd selected the right ion. The `grep` command checks for the new section in the topology. Use the new `_1264.parm7` and `_1264.rst7` files together.

```{amberassist} ambertools/parmed.sh
:language: bash
:linenos:
```
