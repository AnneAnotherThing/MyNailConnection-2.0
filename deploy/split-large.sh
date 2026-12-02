#!/usr/bin/env bash
# Cloudflare refuses files over 25 MiB. Cut any bigger zip into 20 MB parts (name.zip.part-aa, ...);
# deploy/worker.js joins them again at the zip's own address. Run right before wrangler deploy.
# "clean" removes the parts. Parts are never committed. List the zip itself in .assetsignore.ghpages.
set -e
cd "$(dirname "$0")/ghpages"
find . -name '*.zip.part-*' -delete
[ "$1" = "clean" ] && exit 0
find . -name '*.zip' -size +25600k | while read -r z; do split -b 20000000 "$z" "$z.part-"; echo "split $z"; done
