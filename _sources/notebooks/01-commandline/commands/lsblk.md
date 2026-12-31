# lsblk

## List disks, partitions and mount points on Linux

When I plug an external drive into a Linux computer, how do I know which folder to look in?

```bash
lsblk
```

Here's part of an example. The names and sizes on your computer will be different.

```text
NAME   MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
sdb      8:16   0  10.9T  0 disk
└─sdb1   8:17   0  10.9T  0 part /mnt/archive
```

`sdb` is the disk. `sdb1` is a partition on it. The last column tells me I can use `ls /mnt/archive` to see the files.

On a supercomputer, `lsblk` shows block devices visible to the node you're on. Shared network storage can be available even if you don't see it here!

**More notes** · [Commands](toc.md) · [Mount points](mount.md) · [List files](ls.md)
