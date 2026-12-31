# Functions

How many times have I typed `grep` in these notes already??

Let's say I keep looking up the oxygens in different XYZ files. I can give that command a name and tell Bash which file to use each time. This is a *function*.

```bash
find_oxygens() {
    grep -n '^O ' "$1"
}
```

Type the whole definition into Bash, including the closing brace. Nothing happened??

Well.... I haven't called it yet!

```bash
find_oxygens ala.xyz
```

```text
10:O          0.27431       -0.56825        0.48031
11:O         -3.70495        1.85032       -0.89391
```

The first argument (`$1`) was `ala.xyz`. If I want a different file, I just change the filename when I call the function.

## Passing arguments

What if I want to look for nitrogen too?

```bash
find_element() {
    if [[ $# -ne 2 ]]; then
        echo "Usage: find_element ELEMENT FILE" >&2
        return 2
    fi
    local element="$1"
    local file="$2"
    awk -v atom="$element" '$1 == atom {print NR, $0}' "$file"
}
```

```bash
find_element O ala.xyz
find_element N ala.xyz
```

I get lines 10 and 11 for oxygen and lines 5 and 8 for nitrogen. Try calling `find_element` without the filename and you'll see why I put the `if` statement in there.

| Inside a function or a script | What it means |
| --- | --- |
| `$1`, `$2` | First and second arguments |
| `${10}` | Tenth argument (notice the braces!) |
| `$#` | How many arguments I passed |
| `"$@"` | All of the arguments, keeping each one separate |

`local` keeps those two variables inside the function. Once it's done, I still have whatever value I had for `file` in my shell before calling it.

:::{dropdown} Why are there two different `$1`s??

Bash reads `local element="$1"`. The first argument to my function is the element I want.

[`awk`](../commands/awk.md) reads the part inside the single quotes. Its `$1` is the **first field on each line of the file**. `-v atom="$element"` tells `awk` what to compare it to. `NR` gives me the line number and `$0` gives me the entire line.
:::

## What does `return` do?

`return` stops the function and gives Bash an *exit status*. Zero usually means success. If I forget an argument in the example above, I get a message on standard error and a status of 2.

```bash
find_element O
echo "$?"
```

`$?` is the status of the **last** command. Check it before you type anything else!! If I want the actual text a function printed, I can use [command substitution](bash.md), e.g., `oxygens=$(find_element O ala.xyz)`.

## Adding choices with `case`

Here's a different example. I have a folder with a bunch of files and I want my script to print a description based on the extension.

Make a file called `fileformat.sh` in [Vim](../vim/vi.md) and put this in it.

```{code-block} bash
:caption: `fileformat.sh`

#!/bin/bash
describe_file() {
    case "$1" in
        *.xyz|*.pdb) echo "Molecular structure" ;;
        *.slurm)     echo "Slurm job script" ;;
        *.sh)        echo "Shell script" ;;
        *.py)        echo "Python script" ;;
        *.md)        echo "Markdown notes" ;;
        *.tar.*)     echo "Compressed archive" ;;
        *)           echo "Something else...." ;;
    esac
}

for file in ./*; do
    [[ -f "$file" ]] || continue
    printf '%s  ' "$file"
    describe_file "$file"
done
```

Save and quit. Then run this **in your terminal**.

```bash
bash fileformat.sh
```

If I have `ala.xyz`, `fileformat.sh` and `job.slurm` in this folder, I get

```text
./ala.xyz  Molecular structure
./fileformat.sh  Shell script
./job.slurm  Slurm job script
```

Bash checks the patterns from top to bottom. `|` separates choices in a pattern, `;;` ends that choice, and `*` catches anything I didn't think of. `esac` ends the statement (it's `case` backwards).

If you typed the first two functions into a terminal, they'll be gone when you close that shell. Want them back next time? That's where [`.bashrc`](bash-startup.md) comes in.

**More notes** · [Loops](bash-loops.md) · [Bash startup files](bash-startup.md) · [Bash help](../commands/help.md)
