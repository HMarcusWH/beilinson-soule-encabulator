#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export LEAN_PATH="$work"
(cd ../campaign4 && lean -DwarningAsError=true -o "$work/Cone.olean" Cone.lean)
(cd ../campaign5 && lean -DwarningAsError=true -o "$work/Lift.olean" Lift.lean)
lean -DwarningAsError=true Triangle.lean
