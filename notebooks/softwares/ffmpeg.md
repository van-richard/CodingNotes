# `ffmpeg`: Movies

[ffmpeg Download](https://ffmpeg.org)

`ffmpeg` can convert image files to a video. Download the program, and add this to your `~/Programs` folder.

After creating image files from VMD, `cd` into the folder where you saved them. Say I have `file.00000.ppm`, `file.00001.ppm`, `file.00002.ppm`, etc.

```bash
~/Programs/ffmpeg -framerate 30 -i file.%05d.ppm \
    -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart output.mp4
```

- `-framerate 30` uses 30 images per second. If you have 300 images, your movie is 10 seconds long!
- `-i file.%05d.ppm` tells `ffmpeg` which images to use. `%05d` is a 5 digit number padded with zeros on the left.
- `-c:v libx264` encodes the movie with H.264. Lowering `-crf` improves the quality and usually makes the file larger.
- `-pix_fmt yuv420p` helps with browser compatibility. Use even numbers for the width and height of your images.
- `-movflags +faststart` lets the browser start playing `output.mp4` before the whole file downloads.

## Convert `ppm` to `png`

```bash
~/Programs/ffmpeg -i file.%05d.ppm -start_number 0 file.%05d.png
```
