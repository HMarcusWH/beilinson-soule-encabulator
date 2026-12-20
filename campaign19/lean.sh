#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export LEAN_PATH="$tmp"
(cd campaign4 && lean -DwarningAsError=true -o "$tmp/Cone.olean" Cone.lean)
(cd campaign5 && lean -DwarningAsError=true -o "$tmp/Lift.olean" Lift.lean)
lean -DwarningAsError=true campaign19/Bridge.lean
