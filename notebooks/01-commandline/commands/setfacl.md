# setfacl

## Share a folder with another user on Linux

Say I want a labmate to be able to look inside one of my folders. On filesystems that support access control lists (ACLs), I can give a specific user permissions.

First I look at the current permissions.

```bash
getfacl results
```

If I own the folder and I'm allowed to share it, I can use `setfacl -m u:username:rx results`. Replace `username` with my labmate's account name. Then I'd check `getfacl results` again.

- `r` lets them list the directory.
- `x` lets them enter it.
- `w` would let them modify directory entries in combination with `x`. I left that out here.

They also need permission to get through the parent directories and to read the files themselves. This command only changes the ACL on `results`.

To remove that user's entry, use `setfacl -x u:username results`. Be careful with `-R`, which applies changes recursively.

**More notes** · [Commands](toc.md) · [List permissions](ls.md) · [Manual pages](man.md)
