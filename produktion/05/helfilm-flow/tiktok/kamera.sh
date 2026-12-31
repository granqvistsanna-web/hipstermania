#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
export D="${D:-/tmp/balkongen-vertikal}" FLOW=1 EMMA=ny KONTAKT=ja SKARP=ja PORTRATT=ja
mkdir -p "$D"
node ../ljud/emma-002/synk.cjs "$@"
