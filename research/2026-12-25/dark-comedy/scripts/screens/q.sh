#!/bin/sh
curl -s -m 88 -G http://127.0.0.1:5299/ --data-urlencode "q=$*"; echo
