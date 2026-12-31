# Fading

:::{index} ! crossfade
:::

I want the ribbon and atoms to disappear gradually. I start with them visible in [ChimeraX](chimera.md) and check the model number first.

## One-line fade command

```text
crossfade 48; hide #1 target ac; wait 48
```

Paste the whole line into the **ChimeraX command line**. If your structure is model `#2`, change `#1` to `#2`.

<figure class="qs-video" style="max-width: 30rem;">
  <video controls playsinline preload="metadata">
    <source src="../../../_static/videos/chimerax_fade_cas9.mp4" type="video/mp4">
    <a href="../../../_static/videos/chimerax_fade_cas9.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Crossfade that hides the Cas9 ribbon and atoms.</figcaption>
</figure>

## Fade command

Here are the same commands in a ChimeraX script (`.cxc`).

```text
crossfade 48
hide #1 target ac
wait 48
```

## What each fade command does

- `crossfade 48` takes the current image and fades it into the next view over 48 frames.
- `hide #1 target ac` hides the atoms (`a`) and cartoons or ribbons (`c`) of model `#1`. If I had a surface showing, it's still there.
- `wait 48` lets the transition finish before the next command runs.

This plays the fade on screen. To record it as part of a movie, I put these commands between `movie record` and `movie encode` like I did for the [spin](chimera-mov-spin.md).

If the whole thing disappeared.... yup, that's what I asked it to do!! `show #1 cartoons` brings the ribbon back.

**More notes** · [Morph](chimera-mov-morph.md) · [Crossfade options](https://www.cgl.ucsf.edu/chimerax/docs/user/commands/crossfade.html)
