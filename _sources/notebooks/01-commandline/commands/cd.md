# cd

:::{index} ! change directory
:::

## Change directories

Let's say I have a folder called `Tutorials` in my home directory and a project called `simple` inside it.

```bash
cd ~/Tutorials/simple
pwd
```

I can type `cd ~/Tut` and hit `Tab` to finish the name if there's only one match. I refuse to type out some of these paths...

| What I type | Where I end up |
| --- | --- |
| `cd ..` | One level up, in `Tutorials` |
| `cd -` | Back in the previous directory, `simple` |
| `cd` or `cd ~` | My home directory |

**What's the difference between `..` and `-`?** One takes me to the parent folder. The other takes me back to wherever I was, even if it's on the other side of my project!

If a folder name has spaces, keep the name together with quotes, e.g., `cd "old runs"`.

**More notes** · [Commands](toc.md) · [Where am I?](pwd.md) · [List files](ls.md) · [Make a folder](mkdir.md)
