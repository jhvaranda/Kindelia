#!/usr/bin/env bash
set -euo pipefail
repo=$(cd "${1:?Usage: bash reproduce.sh /path/to/Kindelia}" && pwd)
cd -- "$(dirname -- "$0")"
sha=ff64423d2d7303c45a91d9140446209c4b3cb2ed
git -C "$repo" cat-file -e "$sha^{commit}"
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
git -C "$repo" archive "$sha" clang | tar -x -C "$build"
"${CC:-cc}" -std=gnu11 -O2 -pthread -I "$build/clang" fixture.c -lm -o "$build/fixture"
"$build/fixture"
