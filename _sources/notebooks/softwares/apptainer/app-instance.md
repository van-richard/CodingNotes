# `apptainer instance start`

```bash
apptainer instance start ubuntu.sif test1
apptainer instance list
```

## Instances

Normally I just [run one command](app-run.md) and I'm done. What if I want to keep a service running in the background?

`test1` is the name I gave this [instance](https://apptainer.org/docs/user/1.5/running_services.html). Pick a name you aren't already using. If the image defines a `%startscript`, Apptainer runs it when I start the instance. I'm just using [Ubuntu](app-build.md) to try out the commands here.

On the same computer, I can run a command inside the instance.

```bash
apptainer exec instance://test1 cat /etc/os-release
```

Or I can open a shell.

```bash
apptainer shell instance://test1
```

## I typed `exit`.... why is it still running??

I exited the shell. To stop the instance, I use its name without the `instance://` part.

```bash
apptainer instance stop test1
apptainer instance list
```

On a cluster, follow the center's rules for background services. Starting an instance doesn't give me a [Slurm allocation](../../02-hpc/slurm.md) or extend my time limit!
