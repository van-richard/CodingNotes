# `mksquashfs`

:::{index} ! SquashFS
:::

```bash
conda activate jupyter
echo "$CONDA_PREFIX"
```

I want to carry around a whole [Conda environment](../../00-quickstart/04PythonConda.md) in one compressed file. I'm using an existing environment named `jupyter` as an example. Check the path above first. If activation failed, stop here!!

From a folder **outside** that environment, choose a new filename. `mksquashfs` can append to an existing image.

```bash
mksquashfs "$CONDA_PREFIX" jupyter.squashfs -processors 1
unsquashfs -s jupyter.squashfs
```

The first command packs the contents of that directory into a read-only filesystem. I'm using one processor here. The second shows me information about the image.

## How did I mount that again??

Say I built the environment at `/opt/conda/envs/jupyter` and want it at that same location inside `base.sif`.

```bash
apptainer shell -B jupyter.squashfs:/opt/conda/envs/jupyter:image-src=/ base.sif
```

Inside the shell, try `ls /opt/conda/envs/jupyter`. Type `exit` when you're done.

That last `image-src=/` tells Apptainer to [mount the contents of the image](https://apptainer.org/docs/user/1.5/bind_paths_and_mounts.html) starting at its root. Leave it off and I'd just be mounting the file itself!

This doesn't activate Conda or fix hard-coded paths in the environment. I use the original installation path and a compatible Linux image and CPU architecture. If you built yours somewhere else, change the destination accordingly.

:::{dropdown} What if I have a data SIF or just want the files back?

If `env.sif` contains a SquashFS data partition with my environment folders at its root, I can use the same idea.

```bash
apptainer shell -B env.sif:/opt/conda/envs:image-src=/ ubuntu.sif
```

To extract the original `.squashfs` into a new folder on the host, I use

```bash
unsquashfs -processors 1 -d unpacked-jupyter jupyter.squashfs
```
:::

**More notes** · [Bind a folder](app-bind-mount.md) · [`mksquashfs`](https://manpages.debian.org/bookworm/squashfs-tools/mksquashfs.1.en.html) · [`unsquashfs`](https://manpages.debian.org/bookworm/squashfs-tools/unsquashfs.1.en.html)
