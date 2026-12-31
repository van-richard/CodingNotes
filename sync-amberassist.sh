#!/usr/bin/env bash
# Refresh only the ignored checkout used for the site's offline examples.
set -euo pipefail
cd "$(dirname "$0")"
repo=van-richard/amberassist
dir=_external/amberassist

if [[ ! -e "$dir" ]]; then
    git clone --depth 1 --branch main "https://github.com/$repo.git" "$dir"
else
    if [[ ! -d "$dir/.git" || -L "$dir" ]]; then
        echo "Expected an AmberAssist clone in $dir. Left it alone." >&2
        exit 1
    fi
    cd "$dir"
    case "$(git remote get-url origin)" in
        "https://github.com/$repo"|"https://github.com/$repo.git"|"git@github.com:$repo.git") ;;
        *) echo "Unexpected AmberAssist origin. Left the checkout alone." >&2; exit 1 ;;
    esac
    if [[ $(git branch --show-current) != main || -n $(git status --porcelain) ]]; then
        echo "Expected a clean main branch in $dir. Left it alone." >&2
        exit 1
    fi
    git fetch --no-tags origin main
    if ! git merge-base --is-ancestor HEAD FETCH_HEAD; then
        echo "Local commits in $dir are absent from origin/main. Stopping." >&2
        exit 1
    fi
    git merge --ff-only FETCH_HEAD
    cd ../..
fi
git -C "$dir" log -1 --format="AmberAssist %h  %s"
