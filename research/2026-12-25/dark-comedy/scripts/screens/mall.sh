#!/bin/sh
cd "$(dirname "$0")"; for g in "$@"; do python measure.py $g > "$TMP/m_$g.txt" 2>&1; done; echo done >> "$TMP/m_all.txt"
