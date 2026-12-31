# General Use Cases

## I committed my changes.... why don't I see them on GitHub??

Where did you run `git commit`? On your laptop? On the supercomputer? That's where your commit is!

I can keep working locally for as long as I want. When I'm ready to share my changes with the group, I'll need to **push** them to a shared repository. We use [GitHub](https://github.com/) for this.

| What I want to do | What I use |
| --- | --- |
| Get my first copy of a repository | `git clone` |
| Get new commits and update the branch I'm on | `git pull` |
| Send my commits to the remote repository | `git push` |

The `git-ala` folder from [our first example](git.md) is local. It doesn't have a remote set up. The examples below assume you've cloned a repository, e.g., the [CC-ATS example](git-ccats.md).

:::{dropdown} SSH connection to GitHub

I usually use the SSH address when I clone a repository. If you use HTTPS, skip this part.

First, [set up SSH for GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh). Then [check your connection](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection).

```bash
ssh -T git@github.com
```

On the first connection, compare the fingerprint with [GitHub's published fingerprints](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints) before accepting it. Look for your GitHub username in the response. The part about GitHub not providing shell access is normal!
:::

## Pull and push

In my local copy of a shared repository, I like to check a few things first.

```bash
git remote -v
git status
git branch -vv
```

`origin` is the usual nickname for the repository I cloned. `git branch -vv` shows which remote branch my local branch tracks, if any. Look for something like `[origin/main]` next to the branch with the `*`.

Before I start editing, I make sure I'm on the right branch, my working tree is clean and I have an upstream branch to pull from. Then I use

```bash
git pull --ff-only
```

If my branch can move forward to the latest commit, Git updates my files. If we both made different commits, Git stops. I check `git status` and `git log --oneline --graph --all` to see what happened.

After I edit my files, I review, stage and [commit the changes](git.md). If I'm ready to share those commits and I have permission to push to the branch, I use `git push`.

If Git rejects my push because somebody else pushed first, I check with them before trying to combine our changes. Please don't force push over somebody else's work!!

## Other commands I keep forgetting

:::{dropdown} What did I change? Did I already stage it?

| Command | What it shows |
| --- | --- |
| `git status` | Current branch, staged, unstaged and untracked files |
| `git diff` | Edits to tracked files since I last staged them |
| `git diff --cached` | Same as `git diff --staged`, the changes going into my next commit |
| `git diff HEAD` | Changes to tracked files compared with my current commit |

If I just made a new file, `git status` will show it as untracked. I won't see it in `git diff`.
:::

:::{dropdown} What if I don't want to track every output file?

I usually want the input script in Git. The 500 output files.... probably not.

If my temporary files are in a folder called `temp`, I can put `temp/` on its own line in a file called `.gitignore`. Git will ignore untracked files in folders with that name under it. Files I'm already tracking stay tracked.

Keep passwords and private keys out of the repository. Adding a filename to `.gitignore` won't remove it from earlier commits!
:::

:::{dropdown} Search the files I'm tracking

Remember [`grep`](../commands/grep.md)? To find the time limits in all my tracked Slurm scripts, I can use

```bash
git grep -n -e '--time' -- '*.slurm'
```

The quotes around `*.slurm` let Git handle the pattern. I can also look for lines containing `SBATCH` and either `time` or `output`.

```bash
git grep -e SBATCH --and \( -e time -e output \) -- '*.slurm'
```
:::

:::{dropdown} Look through the history

```bash
git log
git log --oneline
git log --merges
```

I use the second one when I'm trying to find a particular commit. The last one only lists merge commits. Press `q` to leave the scrollable view.
:::

:::{dropdown} Tag a version I want to come back to

Say I want to give my current commit a name. I can make an annotated tag with a short message, then check which commit it points to.

```bash
git tag -a v2.0 -m "My version 2.0"
git tag
git show v2.0
```

Unlike a branch, this tag stays on that commit when I make more commits.
:::

:::{dropdown} Help!!

`git help add` and `git add --help` both bring up the manual for `git add`. Replace `add` with `commit`, `init`, etc. For a shorter list of options, try `git add -h`.
:::

**More notes** · [Git basics](git.md) · [Branches](git-branch.md) · [CC-ATS](git-ccats.md)
