#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kawaii-gcc C++ 覆盖率体检（未跟踪文件，随便删）

  python3 tools/cxx_coverage.py base <arch-gcc.mo>   # 拆原生 .mo -> /tmp/arch-gcc16-zh.po
  python3 tools/cxx_coverage.py report               # 覆盖率报表

基底必须来自「本机实际安装的那个 GCC」的原生 .mo：
  tar -xOf /var/cache/pacman/pkg/gcc-*.pkg.tar.zst \
      usr/share/locale/zh_CN/LC_MESSAGES/gcc.mo > /tmp/arch-gcc16-zh.mo
"""
import os, re, sys, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_PO = os.path.join(ROOT, 'src', 'zh-origin.po')
BASE_PO = '/tmp/arch-gcc16-zh.po'
KAWAII_MO = os.path.join(ROOT, 'build', 'zh_CN-kawaii.mo')


def parse_po(text):
    entries = {}
    for block in re.split(r'\n\s*\n', text):
        if 'msgid' not in block:
            continue
        refs = [l[2:].strip() for l in block.split('\n') if l.startswith('#:')]
        flags = set()
        for l in block.split('\n'):
            if l.startswith('#,'):
                flags.update(x.strip() for x in l[2:].split(','))
        m = re.search(r'^msgid((?:[ \t]*"(?:[^"\\]|\\.)*"[ \t]*\n?)+)', block, re.M)
        if not m:
            continue
        msgid = ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1)))
        m = re.search(r'^msgstr((?:[ \t]*"(?:[^"\\]|\\.)*"[ \t]*\n?)+)', block, re.M)
        msgstr = ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1))) if m else ''
        entries[msgid] = dict(refs=refs, flags=flags, msgstr=msgstr)
    return entries


def mo_to_po(path):
    return subprocess.run(['msgunfmt', path], capture_output=True, text=True, check=True).stdout


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'report'
    if mode == 'base':
        open(BASE_PO, 'w', encoding='utf-8').write(mo_to_po(sys.argv[2]))
        print('wrote', BASE_PO)
        return

    src = parse_po(open(SRC_PO, encoding='utf-8').read())
    base = parse_po(open(BASE_PO, encoding='utf-8').read())
    kawaii = parse_po(mo_to_po(KAWAII_MO))

    cp_ids = {k for k, v in src.items() if any('cp/' in r for r in v['refs'])}
    # 9.1 的老 po 只是给 msgid 打 C++ 标签用的对照表
    cxx_base = sorted(cp_ids & set(base))
    drift = sorted(cp_ids - set(base))
    cute = [k for k in cxx_base if kawaii.get(k) and base[k]['msgstr'].strip()
            and kawaii[k]['msgstr'] != base[k]['msgstr']]
    missing_all = sorted(set(base) - set(kawaii))

    print('=== GCC C++ 覆盖率 ===')
    print('原生 .mo 词条        :', len(base))
    print('当前 kawaii .mo 词条 :', len(kawaii), '（少了 %d 条）' % (len(base) - len(kawaii)))
    print('能识别的 C++ 词条    :', len(cxx_base))
    print('  ✅ kawaii 化       :', len(cute))
    print('  ⬜ 还正经          :', len(cxx_base) - len(cute))
    print('  9.1 msgid 已废     :', len(drift), '（16.x 里没有这些字符串，写了也不生效）')
    print()
    print('=== 被回退成英文的词条（前 10）===')
    for k in missing_all[:10]:
        print('  -', k[:90])


if __name__ == '__main__':
    main()
