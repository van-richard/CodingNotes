# touch

## Create an empty file

I want a blank file called `notes.txt`.

```bash
touch notes.txt
ls -l notes.txt
```

If it's a new file, the size should be 0 bytes. If `notes.txt` already exists, `touch` updates its timestamps and leaves the text alone.

You can also make several files at once.

```bash
touch run1.txt run2.txt run3.txt
```

Now if you want to actually *write* something in one of those files, see my [`vi/vim` notes](../vim/vi.md).

**More notes** · [Commands](toc.md) · [List files](ls.md) · [Make a directory](mkdir.md)
