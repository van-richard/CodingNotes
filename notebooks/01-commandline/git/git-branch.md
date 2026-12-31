# Branching

Let's say I want to try something with `job.slurm`, but I also want to be able to go back to the version I know works.

A **branch** points to a commit. When I make another commit, my current branch moves along with me. The other branch stays where it was.

## Switch

I'm starting in the [repository I just made](git.md). Check that `git status` reports a clean working tree before moving on.

```bash
cd ~/git-ala
git status
git branch
```

Look for the `*` next to your current branch. Mine might be called `main` and yours might have a different name. I'll save that name in a Bash variable so I can use it later in this terminal.

```bash
original=$(git branch --show-current)
echo "$original"
git branch dev
git branch
```

Where's the `*` now? Still in the same place!! Making a branch and switching to it are two different things.

```bash
git switch dev
git branch
```

I can also make a new branch and switch to it in one step with `git switch -c dev`. If you just made `dev` above, you can skip that one!

## What happens to my files?

I want to be able to pick out my test job in the queue. On `dev`, open `vim job.slurm` and change `#SBATCH --job-name=ala` to `#SBATCH --job-name=ala-test`. Save and quit.

```bash
git diff
git add job.slurm
git commit -m "Label the test job ala-test"
```

Now watch what happens to the job name when I switch back.

```bash
grep -- '--job-name' job.slurm
git switch "$original"
grep -- '--job-name' job.slurm
```

```text
#SBATCH --job-name=ala-test
#SBATCH --job-name=ala
```

Same folder, same filename. Git updated the file when I switched branches. The change is still on `dev`.

## Merge

After some time.... the code is ready! I'm on my original branch and I want to bring in the changes from `dev`.

```bash
git branch
git diff HEAD dev -- job.slurm
git merge --ff-only dev
grep -- '--job-name' job.slurm
```

Now I see `ala-test` on my original branch too. Since I didn't make any other commits on that branch, Git can just move it forward to the commit on `dev`. This is called a *fast-forward*.

If `--ff-only` stops because the branches have diverged, look at `git log --oneline --graph --all` to see what changed on each branch.

:::{dropdown} What about `git checkout`? And how do I rename or delete a branch?

You might see `git checkout dev` in older notes. For switching to an existing branch, it does the same thing as `git switch dev`.

| What I want to do | Command |
| --- | --- |
| List my local branches | `git branch` |
| Rename the branch I'm on | `git branch -m NEW_BRANCH_NAME` |
| Delete the local `dev` branch after merging it | `git branch -d dev` |

Switch off `dev` first. If Git tells you the branch isn't fully merged, check which commits you're missing before deleting it!
:::

**More notes** · [Git basics](git.md) · [GitHub, pull and push](git-pullpush.md)
