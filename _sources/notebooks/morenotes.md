# More Notes !!

:::{index} ! AmberTools 23, ! AmberTools 26
:::

How did I compile that again?? Or get rid of the white background behind my protein??

This page is mostly for me. If I go through the trouble of figuring something out twice, I should probably write it down :-)

::::{tab-set}
:::{tab-item} Compile & install

| What was I trying to do? | Tool and version |
| --- | --- |
| [Compile Amber with QMHub on Pete](04-simulation/amber-install-patch.md) (partial notes) | Amber22 + AmberTools23 |
| [Compile just Sander](04-simulation/amber-install-cmake.md) | Sander26 + PLUMED 2.9.4 |
| Install [QMHub](04-simulation/amber-install-qmhub.md) and [helpmelib](04-simulation/amber-install-helpmelib.md) | Intel/MKL 2021.2.0 |
| [Build helpme in my QMHub environment](04-simulation/amber-install-helpme.md) | Conda, CMake |
| [Set up TorchMD-Net](04-simulation/amber-install-torchmdnet.md) | `tensornet-ext`, CUDA 12.1 |
| Compare the QMHub patches for [AT23](04-simulation/amber-install-qmhub-at23-patch-summary.md) and [AT26](04-simulation/amber-install-qmhub-at26-patch-summary.md) | AmberTools 23 and 26 |
| [Look up the SQM and SINR changes](04-simulation/amber-install-qmhub-sqm-sinr-at26-patch-summary.md) | AmberTools 26 |
| [Switch compilers](softwares/linux-compilers.md) | GCC 9, 10 and 11 on Ubuntu 22.04 |
| [Install AutoDock-GPU on my Mac](softwares/vina/how_to_install_autodock_vina_gpu_macos_silicon.md) | v1.6, Apple silicon |

Check the paths and module names in [my Amber notes](04-simulation/amber.md) before copying anything!! I didn't include the environment file or patches for the Pete build. My old TorchMD-Net page says CPU in the title, but the commands install CUDA packages too.
:::
:::{tab-item} Containers

| What was I trying to do? | Tool and version |
| --- | --- |
| [Build an image from Docker or a definition file](softwares/apptainer/app-build.md) | Apptainer 1.5, Ubuntu 22.04 |
| [Run a command inside a container](softwares/apptainer/app-run.md) | Apptainer 1.5, `exec` vs. `run` |
| [Open a shell](softwares/apptainer/app-shell.md) | Apptainer 1.5, `shell` |
| [Make my scratch folder visible](softwares/apptainer/app-bind-mount.md) | Apptainer 1.5, bind mounts |
| [Pack a whole Conda environment into one file](softwares/apptainer/app-squashfs.md) | SquashFS tools 4.5 |
| [Start and stop an instance](softwares/apptainer/app-instance.md) | Apptainer 1.5, `instance` |

New to [Apptainer](softwares/apptainer/apptainer.md)? Start there and check what's available on your cluster first!
:::
:::{tab-item} Figures & movies

| What was I trying to do? | Tool and version |
| --- | --- |
| [Get back to the exact same view](softwares/chimerax/chimera.md) | ChimeraX 1.9 |
| [Open a PDB and select a residue](softwares/chimerax/chimera-cli-overview.md) | ChimeraX 1.9 |
| [Save a transparent PNG](softwares/chimerax/chimera-img-save.md) | ChimeraX 1.9 |
| [Spin](softwares/chimerax/chimera-mov-spin.md), [rock](softwares/chimerax/chimera-mov-rock.md) or [fade](softwares/chimerax/chimera-mov-fade.md) my protein | ChimeraX 1.9, Cas9 |
| [Morph between two structures](softwares/chimerax/chimera-mov-morph.md) | ChimeraX 1.9, 6I1K and 6GTG |
| <a href="softwares/ffmpeg.html?convert=frames">Turn VMD frames into a movie</a> | FFmpeg 4.4.2, PPM to MP4 |
| <a href="softwares/ffmpeg.html?convert=mov">Convert a MOV to MP4</a> or <a href="softwares/ffmpeg.html?convert=png">PPMs to PNGs</a> | FFmpeg 4.4.2 |
:::
:::{tab-item} Parallel jobs

| What was I trying to do? | Tool and version |
| --- | --- |
| {ref}`Run umbrella sampling windows 00 through 42 <more-parallel-windows>` | GNU Parallel 20210822 |
| {ref}`Figure out how many I can run at once <more-parallel-cpus>` | GNU Parallel, 8 threads per window |
| [Check how many CPUs I asked for](02-hpc/slurm.md) | Slurm |

32 CPUs, 43 windows, 4 at a time. Yes, I started numbering at 0 again....
:::
::::

---

**A few people I should thank**

I started working in computational chemistry with very little background in math or computers. A lot of these notes came from trial and error and things I wish someone had shown me when I started.

I'm forever grateful to Dr. Genwei Zhang, Dr. Zheng Pei, Dr. Xiaoliang Pan, and Dr. Yihan Shao for their guidance and continued support.

Hopefully some of this saves you a little time too!
