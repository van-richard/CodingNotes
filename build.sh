#!/usr/bin/env bash

set -euo pipefail

# Save the current AmberAssist examples for offline readers.
bash sync-amberassist.sh

# Local build: generate the HTML site in _build/html.
sphinx-build ./ _build/html

# Deploy: replace the gh-pages branch with the build and push it to GitHub.
printf '%s\n' "Deploying _build/html to GitHub Pages with ghp-import..."
ghp-import -n -p -f _build/html
