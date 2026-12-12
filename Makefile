.PHONY: all clean check
all: zh-origin zh_CN-kawaii zh_TW-kawaii ja-kawaii

# 基底：默认用仓库里的上游 po。
# 想要「和本机 GCC 版本严格对齐」的覆盖率，换成从 pacman 缓存拆出来的原生 mo：
#   tar -xOf /var/cache/pacman/pkg/gcc-*.pkg.tar.zst \
#       usr/share/locale/zh_CN/LC_MESSAGES/gcc.mo > /tmp/arch-gcc16-zh.mo
#   msgunfmt /tmp/arch-gcc16-zh.mo > /tmp/arch-gcc16-zh.po
#   make BASE_PO=/tmp/arch-gcc16-zh.po
BASE_PO ?= src/zh-origin.po

build:
	mkdir -p build

%: src/%.po | build
	msgfmt -o build/$*.mo $<

# C++ 层放最前面：同 msgid 时它优先
src/zh_CN-kawaii.po: src/zh-origin.po src/zh_CN-kawaii-patch.po src/kawaii-cxx-patch.po $(BASE_PO)
	msgcat -o src/zh_CN-kawaii.po --no-wrap --use-first src/kawaii-cxx-patch.po src/zh_CN-kawaii-patch.po $(BASE_PO)

src/zh_TW-kawaii.po: src/zh-origin.po src/zh_TW-kawaii-patch.po
	msgcat -o src/zh_TW-kawaii.po --no-wrap --use-first src/zh_TW-kawaii-patch.po src/zh-origin.po

# 格式指令体检：只查我们自己写的层。
# 上游 po 里有 20 来条历史遗留的 %qT/%qD 错配，全量 -c 一定红，别被它带偏。
check: src/kawaii-cxx-patch.po src/zh_CN-kawaii-patch.po
	msgfmt -c --statistics -o /dev/null src/kawaii-cxx-patch.po
	msgfmt -c --statistics -o /dev/null src/zh_CN-kawaii-patch.po
	python3 tools/po_lint.py src/kawaii-cxx-patch.po
	# C 层是历史遗留，63 条格式错配还没修，先只报告不阻断
	python3 tools/po_lint.py src/zh_CN-kawaii-patch.po --warn-only

# 全库体检（上游历史债很多，只报告不阻断）
lint-all:
	python3 tools/po_lint.py src/zh_CN-kawaii.po --warn-only --limit 5

clean:
	rm -f src/zh_CN-kawaii.po src/zh_TW-kawaii.po
	rm -rf build
