# `ffmpeg`: Movies

:::{index} ! MOV to MP4, ! PPM to MP4, ! PPM to PNG, ! VMD frames
:::

I just made 300 pictures in VMD. Am I going to put all 300 of them into my PowerPoint??

`cd` into the folder with the files and pick a tab. I'm assuming `ffmpeg` is on my `PATH`. If I downloaded it to `~/Programs`, I use `~/Programs/ffmpeg` instead.

<span id="convert-ppm-to-png"></span>

::::{tab-set}
:sync-group: convert

:::{tab-item} PPM to MP4
:sync: frames

```bash
ffmpeg -n -framerate 30 -start_number 0 -i 'file.%05d.ppm' \
    -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart output.mp4
```

My files are called `file.00000.ppm`, `file.00001.ppm`, `file.00002.ppm`, etc. At 30 frames per second, those 300 pictures give me a 10 second movie!
:::
:::{tab-item} MOV to MP4
:sync: mov

```{include} ffmpeg-mov2mp4.md
```
:::
:::{tab-item} PPM to PNG
:sync: png

```bash
mkdir png && ffmpeg -start_number 0 -i 'file.%05d.ppm' \
    -start_number 0 'png/file.%05d.png'
```

Yes, I typed `-start_number 0` twice. The first one tells FFmpeg where to start **reading**. The second tells it where to start **numbering the new pictures**. If the folder `png` already exists, `mkdir` stops me from writing over my old pictures.
:::
::::

## What's with the `%05d` again??

| What my files look like | What I put after `-i` |
| --- | --- |
| `file.00000.ppm`, `file.00001.ppm`, ... | `'file.%05d.ppm'` |
| `cas9.001.ppm`, `cas9.002.ppm`, ... | `'cas9.%03d.ppm'` |
| `frame1.png`, `frame2.png`, ... | `'frame%d.png'` |

The number is padded with zeros to the width I specify. If I started numbering at 1, I'd put `-start_number 1` **before** `-i`. Check for gaps in the numbering if the movie stops halfway through!

:::{dropdown} Which options did I use for the videos on this website?

- `-c:v libx264` encodes the video using H.264. Lowering `-crf` improves the quality and usually makes the file larger.
- `-pix_fmt yuv420p` helps with browser compatibility. Use even numbers for the width and height.
- `-movflags +faststart` lets the browser start playing the MP4 before the entire file downloads.
- `-n` stops FFmpeg if the output movie already exists. Pick another name if you want to keep both.
:::

:::{dropdown} What if I want my Cas9 movie to fit in a 1000 × 1000 square?

```bash
ffmpeg -n -framerate 30 -i 'cas9.%05d.ppm' \
    -vf 'scale=1000:1000:force_original_aspect_ratio=decrease:force_divisible_by=2' \
    -c:v libx264 -crf 25 -pix_fmt yuv420p -movflags +faststart cas9.mp4
```

For a square input I get 1000 × 1000. If my pictures are wider than they are tall, the height will be smaller. I'd like my protein to keep its shape :-)
:::

**More notes** · [FFmpeg downloads](https://ffmpeg.org/download.html) · [Numbered images](https://ffmpeg.org/ffmpeg-formats.html#image2-1) · [Scaling](https://ffmpeg.org/ffmpeg-filters.html#scale) · [ChimeraX movies](chimerax/chimera.md)
