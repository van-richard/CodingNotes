# bash

## How do I know if I'm using Bash?

On my laptop I can open a terminal, log into a supercomputer, and open another shell once I'm there. All in the same window. So which shell is reading my commands??

Try this in your terminal.

```bash
echo "$SHELL"
echo "$BASH_VERSION"
```

- `$SHELL` usually tells me my **login shell**. It can still say `/bin/zsh` after I've started Bash.
- In **Bash**, `$BASH_VERSION` gives me the version I'm using right now.

If you're in Zsh on your Mac, type `bash` to follow along. On Windows, open your Linux terminal in WSL. On Linux, you may already be in Bash. Type `exit` to leave the extra shell when you're done. You don't need to change your login shell for this!

## Search history

Remember how I found the two oxygens in [`ala.xyz`](../toc.md)? Now I want the nitrogens. Am I going to type that whole thing again??

If you just switched from Zsh to Bash, run the two `grep` commands from the previous page in Bash first. In the video, I type a literal caret (`^`) and a capital O to search for the pattern I used.

<figure class="qs-video cli-video">
  <video controls playsinline preload="metadata">
    <source src="../../../_static/videos/cli-history.mp4" type="video/mp4">
    <a href="../../../_static/videos/cli-history.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>I press <kbd>Ctrl+R</kbd> and type <code>^O</code> to find my last search. Another <kbd>Ctrl+R</kbd> finds the earlier one without the pipe. I use the Right arrow to start editing, replace O with N, then press <kbd>Ctrl+E</kbd> and Enter.</figcaption>
</figure>

```bash
grep -n '^N ' ala.xyz
```

```text
5:N         -2.20323        0.42630       -0.00959
8:N          1.45796        1.17048       -0.29496
```

`Ctrl+R` searches commands I've typed in this shell's history. `grep` searches the contents of the file. If you find the wrong command, press `Ctrl+C` to start over. Check what's on the line before hitting Enter!!

## What's with all the quotes?

Let's give the filename a name. I know how stupid that sounds....

```bash
file=ala.xyz
echo "$file"
grep -n '^O ' "$file"
```

`file` is a *variable*. No spaces around the `=` when I assign it a value. I use `$file` when I want that value back.

| What I type | What Bash does |
| --- | --- |
| `echo '$file'` | Prints the literal text `$file` |
| `echo "$file"` | Prints `ala.xyz` |
| `printf '%s\n' *.xyz` | Lists the matching XYZ filenames in this folder, one per line |
| `printf '%s\n' '*.xyz'` | Prints the literal text `*.xyz` |

If the file were called `alanine dipeptide.xyz`, I'd use `file="alanine dipeptide.xyz"`. The double quotes in `"$file"` keep that name together as one argument.

`*` is a wildcard. By default, if Bash doesn't find a match, it leaves `*.xyz` as is. If I see that printed on the screen, first thing I do is check `pwd` and `ls`.

## Where did my output go?

Some programs read from a file, some read whatever I type, and some read the output of another program. Here are three terms you'll keep running into.

| Name | Number | What it's for |
| --- | --- | --- |
| Standard input (`stdin`) | 0 | Input a program reads, e.g., from my keyboard |
| Standard output (`stdout`) | 1 | Results, usually printed on my screen |
| Standard error (`stderr`) | 2 | Messages such as errors, also usually printed on my screen |

:::{figure} ../../../static/images/cli-pipes.svg
:width: 100%
:alt: grep reads ala.xyz. The matching lines can go through a pipe to wc -l or into oxygens.txt. Errors use a separate output stream.

I can send the exact same two lines to another command or save them in a file. What happens if I misspell the filename? I'll still see the error on my screen.
:::

::::{tab-set}
:::{tab-item} Pipe

```bash
grep '^O ' ala.xyz | wc -l
```

The `|` connects the standard output of `grep` to the standard input of `wc`. I get `2`.
:::
:::{tab-item} Write a file

```bash
grep '^O ' ala.xyz > oxygens.txt
cat oxygens.txt
```

`>` creates the file or **overwrites it**. To add something at the end of an existing file, use `>>`. If I append the same two lines again I'll have four lines!
:::
:::{tab-item} Read a file

```bash
wc -l < ala.xyz
```

`<` feeds the entire file to `wc`. I get `24`. That's 22 atoms, the atom count and the blank comment line.
:::
::::

:::{dropdown} What do `2>` and `2>&1` mean?

Say I accidentally typed `alla.xyz`. Try these in a practice folder. Like `>`, `2>` replaces the contents of its destination file.

```bash
grep '^O ' alla.xyz > output.out 2> error.err
cat error.err
```

I get a message about the missing file in `error.err`. Here's how I keep both streams together in one log.

```bash
grep '^O ' alla.xyz > run.log 2>&1
```

Read this from left to right. First I send standard output to `run.log`. Then I send standard error (`2`) to wherever standard output (`1`) is going. The order matters!

- `2>> error.err` appends error messages.
- `> /dev/null` discards standard output. Probably won't help you debug anything....
- `grep '^O ' ala.xyz | tee oxygens.txt` lets me see the output and save it at the same time.
:::

## Use Standard Output of Command in a Variable

Suppose I want to use the answer later on in my script.

```bash
file=ala.xyz
num_oxygen=$(grep -c '^O ' "$file")
echo "I found $num_oxygen oxygen atoms in $file"
```

```text
I found 2 oxygen atoms in ala.xyz
```

`grep -c` counts the matching lines for me. Bash runs the command inside `$(...)` and puts its standard output, minus trailing newlines, in the variable. This is called *command substitution*. You might also see a pair of backticks around a command in older scripts. Personally, I find `$(...)` easier to read.

## My first Bash script

I want to run this on more than one file, so I'll save the commands in a plain text file called `count-oxygen.sh`. You can use [Vim](../vim/vi.md) to make it.

```{code-block} bash
:caption: `count-oxygen.sh`

#!/bin/bash
for file in "$@"; do
    if [[ ! -f "$file" || ! -r "$file" ]]; then
        echo "Can't read $file" >&2
        continue
    fi
    count=$(grep -c '^O ' "$file")
    echo "$file has $count oxygen atoms"
done
```

- The first line tells the computer which program to use when I run the file directly.
- `"$@"` gives me all the filenames I passed to the script, keeping each one separate.
- The [`for` loop](bash-loops.md) runs once for each file. The `if` statement skips anything that isn't a readable file.

From the folder containing the script and `ala.xyz`, try the first example. The second one is for when you have a bunch of files in the same format.

```bash
bash count-oxygen.sh ala.xyz
bash count-oxygen.sh *.xyz
```

This little script assumes I gave it XYZ files with the element at the beginning of each line, like the one in Quickstart. If I hand it the output from a simulation with 500 structures, it'll count every matching line in the whole file!

:::{dropdown} Redirect commands to a file with `EOF`

Sometimes in my notes you'll see me make a whole file from the command line. This is called a *here document*. Here's a shorter example that writes a new script called `hello.sh`. Check the name first because `>` will overwrite an existing file.

```bash
cat > hello.sh <<'EOF'
#!/bin/bash
echo "Hello $USER"
EOF
bash hello.sh
```

Bash keeps reading until I type `EOF` by itself at the beginning of a line. Quoting the first `'EOF'` keeps `$USER` in the file so it gets expanded when I **run** the script. Without those quotes, Bash substitutes my username when I **make** the file.
:::

:::{dropdown} Can I do the same thing with a Python script?

Yup! Here's my little test for figuring out where `stdin`, `stdout` and `stderr` go. Try this in an empty folder if you have [Python](../../00-quickstart/04PythonConda.md) installed.

```bash
cat > hello.py <<'EOF'
import sys

print("Hello from stdout")
print("Hello from stderr", file=sys.stderr)
for line in sys.stdin:
    print(line, end="")
EOF

echo "Here's my input" > input.in
python3 hello.py < input.in > output.out 2> error.err
cat output.out
cat error.err
```

I see `Hello from stdout` and my input in `output.out`. The only line in `error.err` is `Hello from stderr`. I didn't actually have an error!!

What if I don't want to make `input.in`? I can pipe the output of `echo` into Python. In Bash you might also see this written using *process substitution*, `<(...)`.

```bash
echo "Here's my input" | python3 hello.py
python3 hello.py < <(echo "Here's my input")
```

Two `<` signs with a space in between?? The first one redirects input. Bash lets me read the output of the command inside `<(...)` just like a file. Try `echo <(echo "Hello")` to see what that filename looks like.
:::

## help.... I'm stuck

| What I see | How I get out |
| --- | --- |
| A `>` prompt after I forgot to close a quote | `Ctrl+C` cancels the unfinished command. |
| A long file in `less` or a manual page | `q` |
| `-- INSERT --` in Vim | `Esc`, then `:wq` and Enter to save and quit. `:q!` discards unsaved edits. |
| A command still running in the foreground | `Ctrl+C` asks it to stop. |
| The supercomputer's prompt | `exit` leaves my SSH session. |

Logging out doesn't cancel a batch job I submitted with `sbatch`. Check [`squeue`](../commands/squeue.md) and [`scancel`](../commands/scancel.md) for those!

**More notes** · [Loops](bash-loops.md) · [Functions](bash-functions.md) · [My Bash configuration](bash-startup.md) · [Commands](../commands/toc.md)
