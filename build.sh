#!/usr/bin/env bash

set -euo pipefail
cd "$(dirname "$0")"

# Compare with our last reviewed Pages revision before importing anything.
previous=$(git rev-parse --verify refs/remotes/origin/gh-pages)
source_commit=$(git rev-parse --short HEAD)

# Save the current AmberAssist examples for offline readers.
bash sync-amberassist.sh
examples=$(git -C _external/amberassist rev-parse --short HEAD)

# Keep local previews, obsolete files and Sphinx's cache out of the release.
mkdir -p _build
release=$(mktemp -d _build/publish.XXXXXXXX)
trap 'rm -rf -- "$release"' EXIT
sphinx-build -E -a -n -W --keep-going -d "$release/doctrees" ./ "$release/html"
rm -f -- "$release/html/.buildinfo"

# ghp-import starts the local gh-pages branch at origin/gh-pages.
remote=$(git ls-remote --exit-code origin refs/heads/gh-pages)
if [[ ${remote%%[[:space:]]*} != "$previous" || $(git rev-parse origin/gh-pages) != "$previous" ]]; then
    echo "GitHub Pages changed. Fetch and review origin/gh-pages before publishing." >&2
    exit 1
fi
if git worktree list --porcelain | grep -Fx 'branch refs/heads/gh-pages' >/dev/null; then
    echo "The gh-pages branch is checked out. Leave it before publishing." >&2
    exit 1
fi
if git show-ref --verify --quiet refs/heads/gh-pages && ! git merge-base --is-ancestor gh-pages "$previous"; then
    echo "Local gh-pages has unpublished commits. Review them before publishing." >&2
    exit 1
fi

ghp-import -n -m "Publish CodingNotes $source_commit with AmberAssist $examples" "$release/html"
if [[ $(git rev-parse gh-pages^) != "$previous" ]]; then
    echo "Unexpected Pages parent. Nothing was pushed." >&2
    exit 1
fi
# A normal push also rejects concurrent updates after the check above.
git push origin refs/heads/gh-pages:refs/heads/gh-pages
