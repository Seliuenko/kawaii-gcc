#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""po 词条体检：格式指令 + 术语一致性 + fuzzy 陷阱

  python3 tools/po_lint.py src/kawaii-cxx-patch.po        # 自写层（严格，出错退出码 1）
  python3 tools/po_lint.py src/zh_CN-kawaii.po --cxx-only --warn-only
  python3 tools/po_lint.py src/zh_CN-kawaii.po --limit 20

检查项:
  format  msgid 与 msgstr 的 % 指令多重集不一致（%qT/%qD/%<...%> 等）
  term    msgid 有 ISO C++ / C++17 / ISO 2011，译文却丢了或写错
  fuzzy   有译文但标了 fuzzy —— msgfmt 会丢掉它，等于白写
  dup     同一个译文被多个不同 msgid 共用（msgmerge 错配的典型症状）
"""
import collections
import re
import sys

TOK = re.compile(
    r"%(?:[0-9]+\$)?[-+ #0']*(?:[0-9]+|\*)?(?:\.(?:[0-9]+|\*))?"
    r"(?:hh|h|ll|l|L|q|z|j|t)?(?:[#+])?[A-Za-z%<>]"
)
YEAR = re.compile(r'ISO (\d{4})')
CXXVER = re.compile(r'C\+\+(\d{2})')


def directives(s):
    return [m.group(0) for m in TOK.finditer(s)]


def parse(path):
    out = []
    for n, block in enumerate(re.split(r'\n\s*\n', open(path, encoding='utf-8').read()), 1):
        if 'msgid' not in block:
            continue
        mid = re.search(r'^msgid((?:[ \t]*"(?:[^"\\]|\\.)*"[ \t]*\n?)+)', block, re.M)
        if not mid:
            continue
        mst = re.search(r'^msgstr((?:[ \t]*"(?:[^"\\]|\\.)*"[ \t]*\n?)+)', block, re.M)
        unq = lambda m: ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1)))
        refs = [l[2:].strip() for l in block.split('\n') if l.startswith('#:')]
        flags = [x.strip() for l in block.split('\n') if l.startswith('#,') for x in l[2:].split(',')]
        out.append(dict(msgid=unq(mid), msgstr=unq(mst) if mst else '', refs=refs, flags=flags))
    return out


def main():
    args = sys.argv[1:]
    path = args[0]
    cxx_only = '--cxx-only' in args
    warn_only = '--warn-only' in args
    limit = int(args[args.index('--limit') + 1]) if '--limit' in args else 20

    entries = parse(path)
    errors = collections.Counter()
    examples = collections.defaultdict(list)

    def add(kind, sev, e, detail):
        errors[kind] += 1
        if len(examples[kind]) < limit:
            examples[kind].append((sev, e, detail))

    for e in entries:
        if cxx_only and not any('cp/' in r for r in e['refs']):
            continue
        if not e['msgstr'].strip():
            continue
        mid, ms = e['msgid'], e['msgstr']

        a, b = collections.Counter(directives(mid)), collections.Counter(directives(ms))
        if a != b:
            miss = list((a - b).elements())
            extra = list((b - a).elements())
            add('format', 'E', e, '缺 %s 多 %s' % (miss or '-', extra or '-'))

        if 'fuzzy' in e['flags']:
            add('fuzzy', 'W', e, '译文会被 msgfmt 丢弃')

        if 'C++' in mid and 'C++' not in ms:
            add('term', 'E', e, 'msgid 有 C++，译文没有')

        for y in YEAR.findall(mid):
            if y not in ms:
                add('term', 'E', e, 'ISO %s 没跟过去' % y)
        for v in CXXVER.findall(mid):
            if 'C++' + v not in ms:
                add('term', 'E', e, 'C++%s 没跟过去' % v)

    # 撞车：一个译文伺候多个 msgid
    by_str = collections.defaultdict(list)
    for e in entries:
        if e['msgstr'].strip() and e['msgid'].strip():
            by_str[e['msgstr']].append(e)
    for ms, group in by_str.items():
        ids = {g['msgid'] for g in group}
        if not (1 < len(ids) <= 6):
            continue
        # 只有「指令集不一样却共用同一句译文」才可疑，其余多半是正常复用
        sigs = {tuple(sorted(directives(i))) for i in ids}
        if len(sigs) > 1:
            add('dup', 'W', group[0], '%d 个 msgid 共用: %s' % (len(ids), ' / '.join(sorted(ids))[:110]))

    print('== %s ==' % path)
    for kind in ('format', 'term', 'fuzzy', 'dup'):
        for sev, e, detail in examples[kind]:
            print('%s %-6s %s' % (sev, kind, detail[:110]))
            print('        id : %s' % e['msgid'][:100])
            print('        str: %s' % (e['msgstr'] or '<空>')[:100])
            if e['refs']:
                print('        ref: %s' % e['refs'][0][:60])
        n = errors[kind]
        if n > len(examples[kind]):
            print('  ... %s 另有 %d 条' % (kind, n - len(examples[kind])))
    print('---')
    print('format=%d term=%d fuzzy=%d dup=%d' % (errors['format'], errors['term'], errors['fuzzy'], errors['dup']))

    hard = errors['format'] + errors['term']
    if hard and not warn_only:
        sys.exit(1)


if __name__ == '__main__':
    main()
