# Spin

:::{index} ! spin movie
:::

I already have my structure on the screen in [ChimeraX](chimera.md). Here's the one-liner I paste into its **command line** for one complete rotation.

## One-line spin command

```text
movie record supersample 3; turn y 1 360; wait 360; movie encode ~/Desktop/spin.mp4 framerate 25
```

I use a different filename if `spin.mp4` is already there. Change `~/Desktop` to an existing folder if you need to.

<figure class="qs-video" style="max-width: 30rem;">
  <video controls playsinline preload="metadata">
    <source src="../../../_static/videos/chimerax_spin_cas9_surface.mp4" type="video/mp4">
    <a href="../../../_static/videos/chimerax_spin_cas9_surface.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Spinning view of the Cas9 molecular surface.</figcaption>
</figure>

## Spin command

Here are the same commands in a ChimeraX script (`.cxc`).

```text
movie record supersample 3
turn y 1 360
wait 360
movie encode ~/Desktop/spin.mp4 framerate 25
```

## What each spin command does

- `movie record supersample 3` starts recording. The supersampling helps smooth out the edges of the surface.
- `turn y 1 360` rotates the view 1° per frame around the y-axis for 360 frames. One full turn!
- `wait 360` gives the rotation time to finish before I stop recording.
- `movie encode` stops recording and makes the MP4. At 25 frames per second, 360 frames take 14.4 seconds.

Want the protein to spin twice as fast? Keep the 360 frames and change `framerate 25` to `framerate 50`.

**More notes** · [Rock](chimera-mov-rock.md) · [FFmpeg](../ffmpeg.md) · [Movie options](https://www.cgl.ucsf.edu/chimerax/docs/user/commands/movie.html)
