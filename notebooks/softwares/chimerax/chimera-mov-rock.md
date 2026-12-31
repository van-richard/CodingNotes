# Rocking

:::{index} ! rock movie
:::

I want to see the depth of the binding pocket. If I [spin](chimera-mov-spin.md) the protein, half the time I'm looking at the back of it....

## One-line rock command

```text
movie record supersample 3; rock y 25 360; wait 360; movie encode ~/Desktop/rock.mp4 framerate 60
```

I paste this into the **ChimeraX command line** with my structure already in view. Pick a new filename in a folder that exists on your computer.

<figure class="qs-video" style="max-width: 30rem;">
  <video controls playsinline preload="metadata">
    <source src="../../../_static/videos/chimerax_rock_cas9.mp4" type="video/mp4">
    <a href="../../../_static/videos/chimerax_rock_cas9.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Rocking view of the Cas9 structure.</figcaption>
</figure>

## Rock command

Here are the same commands in a ChimeraX script (`.cxc`).

```text
movie record supersample 3
rock y 25 360
wait 360
movie encode ~/Desktop/rock.mp4 framerate 60
```

## What each rock command does

- `movie record supersample 3` starts recording with smoother edges.
- `rock y 25 360` rocks the view around the y-axis for 360 frames. That's 25° from one extreme to the other, or 12.5° on either side of my starting view.
- `wait 360` lets the motion finish.
- `movie encode` saves the MP4. At 60 frames per second, I get 6 seconds of rocking.

Wait.... how many times does it go back and forth?? To control that too, I can use `rock y 25 360 cycle 120`. That's 120 frames per cycle, so I get 3 complete cycles.

**More notes** · [ChimeraX](chimera.md) · [Fade](chimera-mov-fade.md) · [Rock options](https://www.cgl.ucsf.edu/chimerax/docs/user/commands/rock.html)
