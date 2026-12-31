#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export D="$(mktemp -d /tmp/balkongen-test.XXXXXXXX)"
node render.cjs still 32 243 402 610 895 1317 1550 1941 2407 2501 2574 2645 2722 2840 2923 3006 3089
(cd "$D" && shasum -a 256 ./*.jpg > ordning)
node render.cjs still 3089 1317 2840 895 610 2501 2722 402 1941 1550 2645 3006 243 2574 2407 2923 32
(cd "$D" && shasum -a 256 -c ordning)
if [[ "$D" == /tmp/balkongen-test.* ]];then for item in "$D"/[0-9]*.jpg "$D"/ordning; do unlink "$item"; done; rmdir "$D";fi
