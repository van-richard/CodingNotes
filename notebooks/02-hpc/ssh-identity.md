(permission-denied-identify-file)=
# Permission denied (Identity file)

- Check which keys your SSH agent has loaded

```bash
ssh-add -l
```

- If your key isn't listed, add it. Change `id_rsa` to the name of your private key.

```bash
ssh-add ~/.ssh/id_rsa
```
