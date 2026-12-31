# Saving Images

:::{index} ! transparent PNG, ! save image
:::

## Save a transparent PNG

Here's my one-liner for the **ChimeraX command line**. I use a new filename each time so I don't overwrite my last figure!

```text
save ~/Desktop/picture.png supersample 3 transparentBackground true
```

Now when I put my protein on a slide with a dark background, I don't get that ugly white box around it :-)

| Option | What it does |
| --- | --- |
| `~/Desktop/picture.png` | Save a PNG on my Desktop. Change the folder if yours is somewhere else. |
| `supersample 3` | Render at 3 times the width and height, then shrink back down to smooth out the edges. |
| `transparentBackground true` | Make the background transparent. |

## I want a bigger image

```text
save ~/Desktop/lysozyme.png width 2400 supersample 3 transparentBackground true
```

`width 2400` gives me a figure 2400 pixels wide. If I leave off `height`, ChimeraX keeps the proportions of my graphics window. Increasing `supersample` alone won't make the final image any bigger!

:::{dropdown} Where did it go??

If I just typed `save picture.png`, I'd check `pwd` in ChimeraX to find out which folder I saved it in. I can also use `save browse` to pick a folder and filename.
:::

**More notes** · [ChimeraX](chimera.md) · [Command line](chimera-cli-overview.md) · [Save options](https://www.cgl.ucsf.edu/chimerax/docs/user/commands/save.html)
