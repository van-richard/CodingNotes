# Branching

- A branch points to a commit. When you make another commit, your current branch moves along with you.
- The first branch is typically `main`

Here are a few options. Replace `BRANCH_NAME` with the name of your branch.

```bash
git branch                          # List branches
git branch BRANCH_NAME              # Create a new branch
git branch -d BRANCH_NAME           # Delete a merged branch
git branch -m NEW_BRANCH_NAME       # Rename the current branch
```

If `git branch -d` tells you the branch isn't fully merged, check which commits you're missing before deleting it!

## Switch

Say I'm on `main` and I want to try something on a new branch called `dev`.

```bash
git branch dev      # Make a new branch called dev
git switch dev      # Move to dev
git branch          # Which branch am I on?
```

Look for the `*` next to `dev`! Just making the branch doesn't move you there.

## Checkout

You can also use `git checkout dev` to switch to `dev`.

After some time.... the code is ready! Say I edited `README.md`. First, commit the changes on `dev`, then switch back to `main` and merge `dev` into it.

```bash
git status
git add README.md
git commit -m "Update the README"

git switch main
git merge dev
```

If you're using GitHub and your remote is called `origin`, you can now run `git push origin main`.
