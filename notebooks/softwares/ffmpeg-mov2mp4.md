```bash
ffmpeg -n -i input.mov -c:v libx264 -crf 18 -pix_fmt yuv420p \
    -c:a aac -movflags +faststart output.mp4
```

Here I already have a movie. Change `input.mov` to the name of yours. I keep the timing from the original movie and use AAC for the audio if there is any.
