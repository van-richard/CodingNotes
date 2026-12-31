# Loops

Suppose I want to make 100 folders for my simulations, numbered from 0 to 99.

I could sit here and type `mkdir 0`, `mkdir 1`, `mkdir 2`, etc....

I'm already tired.

## Example with a `for` loop

Let's see what Bash is going to do **before** we make any folders.

```bash
for number in {0..99}; do
    echo "mkdir -p runs/$number"
done
```

If you type this one line at a time, Bash might give you a `>` prompt after the first line. It's waiting for the rest of the loop. Press `Enter` after `done`.

```text
mkdir -p runs/0
mkdir -p runs/1
mkdir -p runs/2
...
mkdir -p runs/99
```

- `{0..99}` gives me a list of numbers. Both ends are included!
- Bash assigns the first number to the variable `number`, runs the commands between `do` and `done`, then goes back for the next number.
- All I did was [`echo`](../commands/echo.md) the commands. Take a look with `ls`. Where are my folders??

When I'm happy with the names, I replace the `echo` line with the command I actually want to run. Here's what I'd use in a practice directory on my laptop.

```bash
for number in {0..99}; do
    mkdir -p "runs/$number"
done
```

:::{figure} ../../../static/images/cli-folders.svg
:width: 100%
:alt: An empty runs directory becomes a directory containing 100 folders numbered 0 through 99.

If `runs` doesn't exist yet, [`mkdir -p`](../commands/mkdir.md) makes it too. If you start at 1 and end at 99, you're missing a folder!
:::

To check the count, I can use `ls -d runs/*/ | wc -l`. I'm assuming this folder only contains my numbered directories. On a cluster, don't start by making thousands of files just to see if a loop works. Try the `echo` version first!

:::{dropdown} What if I want the names to line up?

Try [`seq -w 0 99`](../commands/seq.md) on a system with `seq`. You can also use Bash's `printf`.

```bash
for number in {0..3}; do
    printf 'runs/%02d\n' "$number"
done
```

```text
runs/00
runs/01
runs/02
runs/03
```

`%02d` prints an integer at least two digits wide, padding it with a zero if needed. `\n` starts a new line.
:::

## What about files I already have?

Remember the [script for counting oxygens](bash.md)? Here's how I look at the first line of each XYZ file in the current folder.

```bash
for file in ./*.xyz; do
    [[ -f "$file" ]] || continue
    echo "$file"
    head -n 1 "$file"
done
```

Bash expands `./*.xyz` into a list of matching paths. `[[ -f "$file" ]]` checks if the path points to a regular file. If it doesn't, `continue` skips to the next one. This also handles the case where there are no matches and Bash leaves the pattern alone.

Why the quotes around `"$file"`? Try it with a filename like `alanine dipeptide.xyz`. I want [`head`](../commands/head.md) to read **one** file. This is also why I avoid looping over the text printed by `ls`.

:::{dropdown} How would I check the output of several jobs?

Let's say each run has an output file named `prod.mdout`. I want the last two lines of each one. Some of my jobs haven't started yet.

```bash
for folder in runs/*/; do
    [[ -d "$folder" ]] || continue
    output="${folder}prod.mdout"
    echo "$folder"
    if [[ -f "$output" ]]; then
        tail -n 2 "$output"
    else
        echo "No output file yet"
    fi
done
```

The slash at the end of `runs/*/` gives me directory names ending in `/`. The braces in `${folder}prod.mdout` tell Bash where the variable name ends. A file being there doesn't tell me the simulation finished successfully. I still have to read it!
:::

## Example with a `while` loop

A `while` loop repeats as long as its test succeeds. Here I want to count down from 3.

```bash
number=3
while (( number > 0 )); do
    echo "$number"
    number=$((number - 1))
done
```

I get `3`, `2` and `1`. What happens if I forget to subtract 1?? Now would be a good time to remember `Ctrl+C`.

I can use `break` to leave a loop early. Compare that to `continue`, which skips the rest of just the current iteration.

:::{dropdown} The “traditional” `for` loop

If you've seen a loop in C, this might look familiar.

```bash
for ((number=1; number<=3; number++)); do
    echo "$number"
done
```

Start at 1, check that the number is less than or equal to 3 and add 1 after each trip through the loop.
:::

**More notes** · [Bash scripts](bash.md) · [Functions](bash-functions.md) · [Read the end of a file](../commands/tail.md)
