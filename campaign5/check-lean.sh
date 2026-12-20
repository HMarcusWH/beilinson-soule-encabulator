#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
(cd ../campaign4 && lean -DwarningAsError=true -o "$work/Cone.olean" Cone.lean)
LEAN_PATH="$work" lean -DwarningAsError=true Lift.lean
