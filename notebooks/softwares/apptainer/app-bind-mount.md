# Bind mounts

:::{index} bind mount
:::

```bash
apptainer shell -B "/scratch/$USER:/work" ubuntu.sif
```

I have a perfectly good folder full of input files on the supercomputer. Why can't my program find them inside the container??

The [bind option](https://apptainer.org/docs/user/1.5/bind_paths_and_mounts.html) (`-B` or `--bind`) lets me make the same folder available under another name. Here I'm assuming my scratch directory is `/scratch/$USER`. Replace it with a folder you actually have access to!

| Outside | Inside |
| --- | --- |
| `/scratch/$USER` | `/work` |
| `/scratch/$USER/ala.xyz` | `/work/ala.xyz` |

Inside the container, try `ls /work`. I didn't copy anything! If my program writes `/work/output.out`, I'll find it in my scratch directory after I type `exit`.

## Can I keep my inputs read-only?

Say I have two folders called `inputs` and `results` in my current directory. I'd like to read from one and write to the other.

```bash
apptainer shell -B "$PWD/inputs:/input:ro,$PWD/results:/output:rw" ubuntu.sif
```

- The order is `outside:inside:options`. The comma separates the two mounts.
- `ro` means read-only through that mount. `rw` means read/write and is the default. I still need permission to write there.
- Want the same path inside and outside? I can just use `-B "/scratch/$USER"`.

I can put the same options before the image name with [`exec` and `run`](app-run.md). To mount the contents of an image file instead of a folder, see [`image-src=/`](app-squashfs.md).
