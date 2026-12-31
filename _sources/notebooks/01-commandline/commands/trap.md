# trap

## Run a command when a script exits

Let's say I started a script and want a reminder when it's done, even if I stop it early. I'd put this in a file called `wait.sh`.

```bash
#!/bin/bash
trap 'echo "Leaving the script"' EXIT
trap 'echo "Interrupted"; exit 130' INT
echo "Waiting 10 seconds..."
sleep 10
```

Run it with `bash wait.sh`. Wait 10 seconds and you'll see `Leaving the script`. Run it again and press `Ctrl` + `C` while it's waiting. This time I get two messages.

```text
Interrupted
Leaving the script
```

`INT` is the interrupt signal. The first message comes from handling that signal. Then `exit 130` ends the script, triggering the `EXIT` trap. I keep these lines in the script so I don't change how my interactive shell handles `Ctrl` + `C`!

**More notes** · [Commands](toc.md) · [Bash scripts](../bash/bash.md) · [Bash help](help.md)
