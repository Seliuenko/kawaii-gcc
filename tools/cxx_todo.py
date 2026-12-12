#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""列出待翻译 / 待修的 C++ 词条

  python3 tools/cxx_todo.py                  # 全部
  python3 tools/cxx_todo.py --grep member    # 找含关键词的
  python3 tools/cxx_todo.py --limit 20

每行: 状态 <TAB> 当前译文 <TAB> <- msgid
状态: EN=16.x 里没有译文（英文回退，最该下手）/ PLAIN=正经中文 / CUTE=已 kawaii
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_PO = os.path.join(ROOT, 'src', 'zh-origin.po')
BASE_PO = '/tmp/arch-gcc16-zh.po'
KAWAII_MO = os.path.join(ROOT, 'build', 'zh_CN-kawaii.mo')


def parse_po(text):
    out = {}
    for block in re.split(r'\n\s*\n', text):
        if 'msgid' not in block:
            continue
        refs = [l[2:].strip() for l in block.split('\n') if l.startswith('#:')]
        m = re.search(r'^msgid((?:[ \t]*"(?:[^"\\]|\\.)*"[ \t]*\n?)+)', block, re.M)
        if not m:
            continue
        msgid = ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1)))
        m = re.search(r'^msgstr((?:[ \t]*"(?:[^"\\]|\\.)*"[ \t]*\n?)+)', block, re.M)
        msgstr = ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1))) if m else ''
        out[msgid] = dict(refs=refs, msgstr=msgstr)
    return out


def main():
    args = sys.argv[1:]
    grep = args[args.index('--grep') + 1] if '--grep' in args else None
    limit = int(args[args.index('--limit') + 1]) if '--limit' in args else None

    src = parse_po(open(SRC_PO, encoding='utf-8').read())
    base = parse_po(open(BASE_PO, encoding='utf-8').read())
    kawaii = parse_po(subprocess.run(['msgunfmt', KAWAII_MO], capture_output=True,
                                     text=True, check=True).stdout)

    cp_ids = {k for k, v in src.items() if any('cp/' in r for r in v['refs'])}
    rows = []
    for k in sorted(cp_ids & set(base)):
        cur = kawaii.get(k, {}).get('msgstr', '')
        if cur and cur != base[k]['msgstr']:
            state = 'CUTE'
        elif base[k]['msgstr'].strip():
            state = 'PLAIN'
        else:
            state = 'EN'
        if grep and grep.lower() not in k.lower():
            continue
        rows.append((state, k, base[k]['msgstr']))

    order = {'EN': 0, 'PLAIN': 1, 'CUTE': 2}
    rows.sort(key=lambda r: (order[r[0]], r[1]))
    if limit:
        rows = rows[:limit]

    for state, k, cur in rows:
        print('%s\t%s\t<- %s' % (state, cur or '(空)', k[:110]))
    print('\n共 %d 条' % len(rows), file=sys.stderr)


if __name__ == '__main__':
    main()
