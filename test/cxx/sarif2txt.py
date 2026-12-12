#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 g++ -fdiagnostics-format=sarif-stderr 的输出压成 level<TAB>message"""
import json
import sys

raw = sys.stdin.read()
i = raw.find('{')
if i < 0:
    sys.exit(0)
try:
    doc = json.loads(raw[i:])
except json.JSONDecodeError:
    sys.exit(0)
for run in doc.get('runs', []):
    for r in run.get('results', []):
        msg = r.get('message', {}).get('text', '').replace('\n', ' ')
        print('%s\t%s' % (r.get('level', '?'), msg))
