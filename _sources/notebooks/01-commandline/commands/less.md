# less

:::{index} ! read file
:::

## Read a file one screen at a time

I usually want to see just a few lines of a huge output file. Good luck finding those lines if you printed the whole thing with `cat`...

```bash
less 12345.out
```

| While I'm in `less` | What happens |
| --- | --- |
| `Space` or `b` | Move forward or back a page |
| `g` or `G` | Jump to the top or bottom |
| `/ERROR` then `Enter` | Search forward for `ERROR` |
| `n` or `N` | Repeat the search in the same or opposite direction |
| `q` | Quit and return to the prompt |

Want to try this with a smaller file? Open [`ala.xyz`](../../00-quickstart/07XYZFiles.md) with `less ala.xyz`. Search for `/^O` to find the first oxygen, then press `n` to find the second one.

**More notes** · [Commands](toc.md) · [Find text](grep.md) · [Follow a file](tail.md) · [Edit a file](../vim/vi.md)
