# `apptainer run`

:::{index} ! apptainer exec
:::

```bash
apptainer exec ubuntu.sif pwd
```

Wait.... why did I use `exec` on the page about `run`??

| What I want | What I type |
| --- | --- |
| Pick the command myself | `apptainer exec ubuntu.sif pwd` |
| See what the image is set up to run | `apptainer inspect --runscript oxygen.sif` |
| Give that script a filename in my current folder | `apptainer run oxygen.sif ala.xyz` |

## Same file, two different images

I'm in the folder with {download}`ala.xyz <../../../static/quickstart/ala.xyz>` and the [images I built](app-build.md). I'm making my current folder available at `/data` inside the container with a [bind mount](app-bind-mount.md).

::::{tab-set}
:::{tab-item} exec
```bash
apptainer exec -B "$PWD:/data:ro" ubuntu.sif grep -n '^O ' /data/ala.xyz
```

With [`exec`](https://apptainer.org/docs/user/1.5/cli/apptainer_exec.html), I supply the program (`grep`) and its arguments.
:::
:::{tab-item} run
```bash
apptainer inspect --runscript oxygen.sif
apptainer run -B "$PWD:/data:ro" oxygen.sif /data/ala.xyz
```

With [`run`](https://apptainer.org/docs/user/1.5/cli/apptainer_run.html), the image's `%runscript` gets the arguments after `oxygen.sif`. I already put `grep` in the definition file!
:::
::::

Both give me the oxygen lines from [Quickstart](../../00-quickstart/07XYZFiles.md).

```text
10:O          0.27431       -0.56825        0.48031
11:O         -3.70495        1.85032       -0.89391
```
