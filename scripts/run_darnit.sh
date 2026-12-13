#!/bin/sh
# Run darnit on the 14 repositories and save its JSON output.
# Usage: scripts/run_darnit.sh <darnit checkout> <out dir>
# Example: scripts/run_darnit.sh ../darnit data/darnit
# Then: python scripts/darnit_to_gemara.py data/darnit data/darnit-gemara
set -e
darnit=$(cd "$1" && pwd)
out=$(mkdir -p "$2" && cd "$2" && pwd)
clones=$(mktemp -d)
for r in psf/requests pallets/flask encode/httpx psf/black pytest-dev/pytest pydantic/pydantic \
         expressjs/express axios/axios fastify/fastify pinojs/pino yargs/yargs remy/nodemon \
         celery/celery scrapy/scrapy; do
  n=$(echo "$r" | sed 's#/#__#')
  git clone -q --depth 1 "https://github.com/$r" "$clones/$n"
  (cd "$darnit" && uv run darnit audit --no-fail -o json --repo "github.com/$r" "$clones/$n") \
    > "$out/$n.json" 2> "$out/$n.err"
  echo "$r done"
done
rm -rf "$clones"
