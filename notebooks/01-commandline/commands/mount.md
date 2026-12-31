# mount

## Find where a drive is mounted

A *mount point* is the directory where you can access a filesystem. For example, my external drive might show up in `/mnt/archive`.

```bash
mount
```

With no arguments, `mount` lists mounted filesystems. That's usually a lot of text! On Linux, I can also ask which filesystem contains my current directory.

```bash
findmnt --target .
```

## Mount a filesystem

The usual Linux syntax is `mount DEVICE DIRECTORY`. Which device and directory? That depends on the machine. Check [`lsblk`](lsblk.md) before doing anything.

Mounting a disk usually requires administrator privileges. If you can't see a shared folder on a supercomputer, check the cluster's storage instructions or ask the admins.

**More notes** · [Commands](toc.md) · [List disks](lsblk.md) · [Current directory](pwd.md)
