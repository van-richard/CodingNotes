# `git` Examples (CC-ATS)

Here's an example of how we use Git to share research updates in [CC-ATS](https://github.com/cc-ats). If you don't have access to the group's `literature` repository, feel free to skip this one!

## Clone the repository

I keep my copy in `~/ccats/literature`. If you've already cloned the repository, go straight to the next section. You don't have to clone it every week!!

On GitHub, click the green **Code** button and copy the SSH or HTTPS address. Pick **one** of the options below. I'm using [SSH with GitHub](git-pullpush.md) in both examples.

::::{tab-set}
:::{tab-item} Full copy

```bash
mkdir -p ~/ccats
cd ~/ccats
git clone git@github.com:cc-ats/literature.git
cd literature
git branch --show-current
```
:::
:::{tab-item} Group meetings only

```bash
mkdir -p ~/ccats
cd ~/ccats
git clone --sparse git@github.com:cc-ats/literature.git
cd literature
git sparse-checkout set group_meetings
git branch --show-current
```

This is called a *sparse checkout*. I see the files in the top level of the repository and the `group_meetings` folder. Git can still download the history for the other folders.
:::
::::

Either way, Git starts on the repository's default branch. If you're using HTTPS, replace the address in the clone command with the one you copied.

## Updating the repository

Before adding my research update, I check which branch I'm on and whether I have unfinished edits.

```bash
cd ~/ccats/literature
git status
```

If my working tree is clean and I'm on the branch we use for updates, I get the latest changes and look for my folder.

```bash
git pull --ff-only
ls group_meetings/research_updates
```

What if my username on my laptop is different from my folder name?? Use the name you found with `ls`. Here's how I'd get there if they match.

```bash
cd ~/ccats/literature/group_meetings/research_updates/"$USER"
pwd
```

Double check that you're in **your** folder before copying your update there. Say I added a file called `update.pdf`. Change the filename below to yours.

```bash
git status --short
git add -- update.pdf
git diff --staged --stat
```

Check that the file you meant to share is the only one staged before committing!

```bash
git commit -m "Add my research update for group meeting"
```

If your group pushes directly to this branch and you have permission, use `git push` to share your commit. Otherwise, follow the group's instructions for submitting your changes.

**More notes** · [Branches](git-branch.md) · [Working with GitHub](git-pullpush.md)
