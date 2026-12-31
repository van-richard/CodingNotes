# `apptainer build`

```bash
apptainer build ubuntu.sif docker://ubuntu:22.04
```

Output first, source second. Yes, I still get them backwards.

This downloads the Ubuntu 22.04 image from Docker Hub and builds a compressed, read-only **SIF** file. I like having one file to copy to the supercomputer.

## What if I have a definition file?

```bash
apptainer build oxygen.sif oxygen.def
```

Here's a ridiculously small [definition file](https://apptainer.org/docs/user/1.5/definition_files.html) called `oxygen.def`. Save it *before* running the command above.

```text
Bootstrap: docker
From: ubuntu:22.04

%runscript
    exec grep -n '^O ' "$@"
```

Now [`apptainer run`](app-run.md) will look for the oxygens in whatever file I give it. `"$@"` passes along the filenames.

For more involved builds, check what [fakeroot](https://apptainer.org/docs/user/1.5/fakeroot.html) support your system has. I don't assume I can use `sudo` on a cluster!

## Can I make changes as I go?

```bash
apptainer build --sandbox ubuntu-dev/ ubuntu.sif
apptainer shell --writable ubuntu-dev/
```

The [sandbox](https://apptainer.org/docs/user/1.5/build_a_container.html) is a **directory**. I can also build it directly from `docker://ubuntu:22.04`. The `--writable` option lets me keep changes to files I have permission to edit.

Type `exit` to get back out. To save the result under a new name, I use

```bash
apptainer build ubuntu-test.sif ubuntu-dev/
```

Guess how much I remember about what I changed six months later.... If it worked, I put the changes in my definition file and rebuild from there.
