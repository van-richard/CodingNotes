# Morphing

:::{index} ! morph structures, ! matchmaker
:::

I have two structures of FnCas12a, [6I1K](https://www.rcsb.org/structure/6I1K) and [6GTG](https://www.rcsb.org/structure/6GTG). How do I get from one to the other??

## One-line morph command

```text
open 6i1k; open 6gtg; matchmaker #2/A to #1/A pairing ss; morph #1,2 frames 100
```

I start with an empty [ChimeraX](chimera.md) session and paste this into the **ChimeraX command line**. If you've already opened the structures, skip both `open` commands and check their model numbers.

<figure class="qs-video" style="max-width: 30rem;">
  <video controls playsinline preload="metadata">
    <source src="../../../_static/videos/chimerax_morph_fncas12a.mp4" type="video/mp4">
    <a href="../../../_static/videos/chimerax_morph_fncas12a.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Morphing transition between FnCas12a structures 6GTG and 6I1K.</figcaption>
</figure>

## Morph command

Here are the same commands one at a time.

```text
open 6i1k
open 6gtg
matchmaker #2/A to #1/A pairing ss
morph #1,2 frames 100
```

## What each morph command does

- I open `6i1k` first (`#1`), then `6gtg` (`#2`).
- `matchmaker #2/A to #1/A pairing ss` superimposes the structures using chain A of each one. That's the protein chain in both of these PDB files.
- `morph #1,2 frames 100` creates a new trajectory going from model `#1` to `#2`. I can drag the slider to look at the intermediate structures.

Why do I see 101 frames?? For two models, `frames 100` gives me 99 intermediate structures plus the two endpoints.

ChimeraX interpolated the coordinates in between. I'd use this to illustrate the difference between two structures. I wouldn't use it to tell you how the protein actually moved during a [simulation](../../00-quickstart/08BasicMD.md)!

**More notes** · [Fade](chimera-mov-fade.md) · [Matchmaker](https://www.cgl.ucsf.edu/chimerax/docs/user/commands/matchmaker.html) · [Morph options](https://www.cgl.ucsf.edu/chimerax/docs/user/commands/morph.html)
