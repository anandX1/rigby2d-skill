#!/bin/sh
cd "$(dirname "$0")"; rm -f "$TMP/drv.log"; curl -s -m 5 http://127.0.0.1:5299/quit
while netstat -ano | grep 5299 | grep -q LISTENING; do sleep 1; done
exec python -X utf8 drv.py > "$TMP/drv.log" 2>&1
