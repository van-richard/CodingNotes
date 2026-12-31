# echo

## Print text or a variable

```bash
echo "Hello World!"
echo "My home directory is $HOME"
echo 'My home directory is $HOME'
```

Look at the last two lines. With double quotes, Bash substitutes the value of `$HOME`. With single quotes, it prints the five characters `$HOME`.

If I'm writing a script and I have no idea what a variable contains, guess what I use to check...

**More notes** · [Commands](toc.md) · [Bash scripts](../bash/bash.md) · [Print a file](cat.md)
