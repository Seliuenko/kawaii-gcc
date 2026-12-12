#!/usr/bin/env bash
# 跑 test/cxx/*.cc，对比「英文原文」与「中文现状」
#
#   ./run.sh                                   # 看当前系统 .mo 的效果
#   ./run.sh 01                                # 只跑文件名含 01 的
#   KAWAII_MO=build/zh_CN-kawaii.mo ./run.sh   # 用指定 .mo 测（unshare，免 root）
#
# 用 SARIF 输出抓消息正文，避开「错误：」「笨蛋！」这种严重级别前缀的干扰。
# 标记 !! = 正文里没有一个汉字 = 这条还在说英文（没命中 / fuzzy / 压根没译）
MO="$KAWAII_MO"
if [ -n "$MO" ]; then
    MO="$(cd "$(dirname "$MO")" 2>/dev/null && pwd)/$(basename "$MO")"
fi
cd "$(dirname "$0")" || exit 1
PATTERN="$1"
HERE="$PWD"

gxx() {  # $1=file $2=locale 前缀
    local f="$1" loc="$2"
    if [ -n "$MO" ]; then
        unshare -rm sh -c "mount --bind '$MO' /usr/share/locale/zh_CN/LC_MESSAGES/gcc.mo 2>/dev/null; cd '$HERE' && $loc g++ -fsyntax-only -fdiagnostics-format=sarif-stderr '$f' 2>&1"
    else
        sh -c "$loc g++ -fsyntax-only -fdiagnostics-format=sarif-stderr '$f' 2>&1"
    fi
}

total=0
same=0
for f in *.cc; do
    if [ -n "$PATTERN" ]; then
        case "$f" in *"$PATTERN"*) ;; *) continue ;; esac
    fi
    total=$((total + 1))
    en=$(gxx "$f" "LC_ALL=C" | python3 sarif2txt.py)
    zh=$(gxx "$f" "LC_ALL=zh_CN.UTF-8 LANGUAGE=zh_CN" | python3 sarif2txt.py)

    echo "── $f"
    echo "$en" | cut -f2 | sed 's/^/  EN| /'
    echo "$zh" | cut -f2 | sed 's/^/  ZH| /'
    echo

    while IFS= read -r line; do
        [ -n "$line" ] || continue
        line=$(printf '%s' "$line" | cut -f2)
        if ! printf '%s' "$line" | grep -qP '[\x{4e00}-\x{9fff}]'; then
            same=$((same + 1))
            echo "  !! 未翻译: $line"
        fi
    done <<<"$zh"
done

echo "──────────────────────────────"
echo "样本 $total 个，未翻译消息 $same 条"
