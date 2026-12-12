# C++ 术语错位待修清单

来源：`src/zh_CN-kawaii.po`（gcc 9.1 时代的上游译文）× GCC 16.2.1 基线。

- **live** = 现在真的会显示给用户
- **fuzzy** = 被 msgfmt 丢弃，暂时显示英文（改好了才看得见）
- **16.2基线无** = Arch 原生 .mo 里没这条，补上就是净增益

| 状态 | 问题 | 源 | msgid | 现行译文 |
|---|---|---|---|---|
| fuzzy,16.2基线无 | 丢了 C++ | `c-family/c-pragma.cc:438` | `%<#pragma scalar_storage_order%> is not supported for C++` | `%P%F：不支持 -shared\n` |
| fuzzy,16.2基线无 | 丢了 C++; C++20 写错/缺失 | `c-family/c-warn.cc:3776` | `comparison between two arrays is deprecated in C++20` | `比较指针和整数` |
| fuzzy | 丢了 C++ | `c-family/c.opt:1607` | `Enable support for C++ concepts.` | `启用支持用于 GNU transactional 内存` |
| fuzzy,16.2基线无 | 丢了 C++; C++14 写错/缺失 | `c-family/c.opt:2053` | `Enable C++14 sized deallocation support.` | `启用硬件十进制浮点支持` |
| fuzzy | ISO 2014 写错/缺失 | `c-family/c.opt:2290` | `Conform to the ISO 2014 C++ standard.` | `遵循 ISO 2011 C++ 标准` |
| fuzzy | ISO 2017 写错/缺失 | `c-family/c.opt:2298` | `Conform to the ISO 2017 C++ standard.` | `遵循 ISO 2011 C++ 标准` |
| fuzzy,16.2基线无 | ISO 2020 写错/缺失 | `c-family/c.opt:2302` | `Conform to the ISO 2020 C++ standard (experimental and incomplete support).` | `遵循 ISO 2017(?) C++ 标准草案(试验性质的不完全支持)` |
| fuzzy,16.2基线无 | ISO 2023 写错/缺失 | `c-family/c.opt:2310` | `Conform to the ISO 2023 C++ draft standard (experimental and incomplete support).` | `遵循 ISO 2017(?) C++ 标准草案(试验性质的不完全支持)` |
| fuzzy | ISO 2017 写错/缺失 | `c-family/c.opt:2326` | `Conform to the ISO 2017 C standard (published in 2018).` | `遵循 ISO 2011 C++ 标准` |
| fuzzy | 丢了 C++; ISO 2011 写错/缺失 | `c-family/c.opt:2364` | `Conform to the ISO 2011 C++ standard with GNU extensions.` | `遵循 ISO 1990 C 标准，也支持 GNU 扩展` |
| fuzzy | 丢了 C++; ISO 2014 写错/缺失 | `c-family/c.opt:2376` | `Conform to the ISO 2014 C++ standard with GNU extensions.` | `遵循 ISO 1990 C 标准，也支持 GNU 扩展` |
| fuzzy | 丢了 C++; ISO 2017 写错/缺失 | `c-family/c.opt:2384` | `Conform to the ISO 2017 C++ standard with GNU extensions.` | `遵循 ISO 1990 C 标准，也支持 GNU 扩展` |
| fuzzy,16.2基线无 | ISO 2020 写错/缺失 | `c-family/c.opt:2388` | `Conform to the ISO 2020 C++ standard with GNU extensions (experimental and incomplete supp` | `遵循 ISO 201z(7?) C++ 标准草案和 GNU 扩展(试验性质的不完全支持)` |
| fuzzy,16.2基线无 | ISO 2023 写错/缺失 | `c-family/c.opt:2396` | `Conform to the ISO 2023 C++ draft standard with GNU extensions (experimental and incomplet` | `遵循 ISO 201z(7?) C++ 标准草案和 GNU 扩展(试验性质的不完全支持)` |
| fuzzy | ISO 2011 写错/缺失 | `c-family/c.opt:2404` | `Conform to the ISO 2011 C standard with GNU extensions.` | `遵循 ISO 1990 C 标准，也支持 GNU 扩展` |
| fuzzy | 丢了 C++ | `c-family/c.opt:241` | `Generate C++ Module dependency information.` | `生成运行时类型描述信息` |
| fuzzy | ISO 2017 写错/缺失 | `c-family/c.opt:2412` | `Conform to the ISO 2017 C standard (published in 2018) with GNU extensions.` | `遵循 ISO 1990 C 标准，也支持 GNU 扩展` |
| fuzzy,16.2基线无 | 丢了 C++ | `common.opt:1013` | `The version of the C++ ABI in use.` | `ELF 文件 ABI 版本无效` |
| fuzzy,16.2基线无 | 丢了 C++ | `common.opt:1190` | `Check the return value of new in C++.` | `检查 new 的返回值` |
| fuzzy,16.2基线无 | 丢了 C++ | `cp/call.cc:5357` | `ISO C++ forbids omitting the middle term of a %<?:%> expression` | `ISO C 不允许省略 ?: 表达式中的第二项` |
| fuzzy,16.2基线无 | 丢了 C++; C++14 写错/缺失 | `cp/call.cc:7328` | `%qD is a usual (non-placement) deallocation function in C++14 (or with %<-fsized-deallocat` | `非预定位的释放函数%q+D` |
| fuzzy,16.2基线无 | 丢了 C++; C++98 写错/缺失 | `cp/class.cc:3695` | `in C++98 %q+D may not be static because it is a member of a union` | `%q+D不能是静态的，因为它是联合的成员` |
| fuzzy,16.2基线无 | 丢了 C++; C++17 写错/缺失 | `cp/constexpr.cc:9007` | `lambda-expression is not a constant expression before C++17` | `常量表达式中的 Lambda 表达式` |
| fuzzy,16.2基线无 | 丢了 C++; C++20 写错/缺失 | `cp/constexpr.cc:9075` | `virtual functions cannot be %<constexpr%> before C++20` | `虚函数不能是友元` |
| fuzzy,16.2基线无 | 丢了 C++; C++11 写错/缺失 | `cp/cp-gimplify.cc:1556` | `in C++11 destructors default to %<noexcept%>` | `析构函数不能是%<constexpr%>` |
| live | 丢了 C++ | `cp/decl.cc:11138` | `ISO C++ forbids zero-size array %qD` | `ISO C 不允许大小为 0 的数组%qD` |
| fuzzy,16.2基线无 | 丢了 C++ | `cp/decl.cc:13906` | `ISO C++ forbids flexible array member %qs` | `ISO C 不允许大小为 0 的数组%qD` |
| fuzzy,16.2基线无 | 丢了 C++ | `cp/decl.cc:13909` | `ISO C++ forbids flexible array members` | `ISO C90 不允许可变数组成员` |
| fuzzy,16.2基线无 | C++17 写错/缺失 | `cp/decl.cc:8091` | `ISO C++17 does not allow %<register%> storage class specifier` | `ISO C++ 不允许指定元素初始值设定` |
| fuzzy | C++11 写错/缺失 | `cp/error.cc:4486` | `C++11 auto only available with %<-std=c++11%> or %<-std=gnu++11%>` | `C++0x auto 只在 -std=c++0x 或 -std=gnu++0x 下可用` |
| fuzzy,16.2基线无 | C++11 写错/缺失 | `cp/error.cc:4532` | `C++11 attributes only available with %<-std=c++11%> or %<-std=gnu++11%>` | `C++0x auto 只在 -std=c++0x 或 -std=gnu++0x 下可用` |
| fuzzy | 丢了 C++ | `cp/module.cc:19578` | `C++ modules are incompatible with traditional preprocessing` | `启用传统预处理。` |
| fuzzy,16.2基线无 | C++11 写错/缺失 | `cp/parser.cc:10052` | `%<>>%> operator is treated as two right angle brackets in C++11` | `%<>>%>运算符在 C++0x 中将被认为是两个右尖括号` |
| fuzzy,16.2基线无 | 丢了 C++; C++20 写错/缺失 | `cp/parser.cc:15765` | `the %<bool%> keyword is not allowed in a C++20 concept definition` | `%L处的属性不允许出现在 TYPE 定义中` |
| fuzzy,16.2基线无 | C++11 写错/缺失 | `cp/parser.cc:15835` | `%<auto%> changes meaning in C++11; please remove it` | `%<auto%>的语义在 C++0x 中将被改变；请考虑删除它` |
| fuzzy,16.2基线无 | 丢了 C++ | `cp/parser.cc:25424` | `C++ designated initializers only available with %<-std=c++20%> or %<-std=gnu++20%>` | `扩展初始值设定列表只在 -std=c++0x 或 -std=gnu++0x 下可用` |
| fuzzy,16.2基线无 | 丢了 C++; C++03 写错/缺失 | `cp/parser.cc:27029` | `in C++03 a class-key must be used when declaring a friend` | `声明友元时必须使用 class 关键字` |
| fuzzy,16.2基线无 | 丢了 C++; C++17 写错/缺失 | `cp/parser.cc:28060` | `ISO C++17 does not allow dynamic exception specifications` | `因为异常规范不一致` |
| fuzzy,16.2基线无 | C++11 写错/缺失 | `cp/parser.cc:28066` | `dynamic exception specifications are deprecated in C++11` | `动态异常规格被不宜用在中 C++0x; 使用 %<noexcept%> 作为替代` |
| fuzzy | 丢了 C++ | `cp/parser.cc:3351` | `ISO C++ forbids using a floating-point literal in a constant-expression` | `浮点字面量不能出现在常量表达式中` |
| fuzzy,16.2基线无 | 丢了 C++; C++98 写错/缺失 | `cp/parser.cc:33837` | `in C++98 %<template%> (as a disambiguator) is only allowed within templates` | `用作消歧义的%<template%>只能用于模板内` |
| fuzzy | C++11 写错/缺失 | `cp/parser.cc:3520` | `C++11 %<constexpr%> only available with %<-std=c++11%> or %<-std=gnu++11%>` | `C++0x %<constexpr%>只在 -std=c++0x 或 -std=gnu++0x 下可用` |
| fuzzy | C++11 写错/缺失 | `cp/parser.cc:3523` | `C++11 %<noexcept%> only available with %<-std=c++11%> or %<-std=gnu++11%>` | `C++0x %<constexpr%>只在 -std=c++0x 或 -std=gnu++0x 下可用` |
| fuzzy,16.2基线无 | 丢了 C++; C++20 写错/缺失 | `cp/parser.cc:3532` | `C++20 %qE only available with %<-fmodules-ts%>` | `带作用域的枚举只在 -std=c++0x 或 -std=gnu++0x 下可用` |
| fuzzy | C++11 写错/缺失 | `cp/parser.cc:3541` | `C++11 %<thread_local%> only available with %<-std=c++11%> or %<-std=gnu++11%>` | `C++0x %<constexpr%>只在 -std=c++0x 或 -std=gnu++0x 下可用` |
| fuzzy | C++20 写错/缺失 | `cp/parser.cc:3544` | `C++20 %<constinit%> only available with %<-std=c++20%> or %<-std=gnu++20%>` | `C++0x %<constexpr%>只在 -std=c++0x 或 -std=gnu++0x 下可用` |
| fuzzy | C++11 写错/缺失 | `cp/parser.cc:899` | `identifier %qE is a keyword in C++11` | `标识符%qE与 C++ 关键字冲突` |
| fuzzy | C++20 写错/缺失 | `cp/parser.cc:913` | `identifier %qE is a keyword in C++20` | `标识符%qE与 C++ 关键字冲突` |
| fuzzy,16.2基线无 | 丢了 C++ | `cp/pt.cc:1159` | `template specialization of %qD not allowed by ISO C++` | `友元模板特例化%qD中不允许出现默认参数` |
| fuzzy,16.2基线无 | 丢了 C++; C++98 写错/缺失 | `cp/pt.cc:7123` | `%qE is not a valid template argument of type %qT in C++98 because %qD does not have extern` | `%qE不是类型%qT的有效模板实参，因为函数%qD没有外部链接` |
| fuzzy,16.2基线无 | 丢了 C++ | `cp/tree.cc:4978` | `ISO C++ %qE attribute does not apply to functions; treating as %<[[gnu::%E]]%>` | `不能向类型添加属性%qE` |
| fuzzy,16.2基线无 | 丢了 C++ | `cp/typeck.cc:2571` | `ISO C++ forbids converting a string constant to %qT` | `已弃用从字符串常量到%qT的转换` |
| fuzzy,16.2基线无 | 丢了 C++; C++11 写错/缺失 | `cp/typeck2.cc:1066` | `narrowing conversion of %qE from %qH to %qI is ill-formed in C++11` | `在 {} 内将%qE从%qT转换为较窄的类型%qT` |
| fuzzy,16.2基线无 | 丢了 C++ | `cp/typeck2.cc:1081` | ` the expression has a constant value but is not a C++ constant-expression` | `位段%qs的宽度不是一个整数常量表达式` |
| fuzzy,16.2基线无 | 丢了 C++; C++20 写错/缺失 | `cp/typeck2.cc:2293` | `pointer-to-member-function type %qT requires an lvalue before C++20` | `生成非类类型%qT的成员函数指针` |
| fuzzy,16.2基线无 | 丢了 C++ | `d/lang.opt:276` | `-fdump-cxx-spec=<filename>\tWrite all declarations as C++ code to <filename>.` | `-fdump-go-spec=文件名\t写入所有声明到文件作为前往编码` |
| fuzzy | 丢了 C++ | `d/lang.opt:287` | `unknown C++ standard %qs` | `未知的 TLS 模型 %qs` |
| fuzzy,16.2基线无 | 丢了 C++ | `ipa-devirt.cc:1168` | `type %qT itself violates the C++ One Definition Rule` | `先前的定义在这里` |
| fuzzy,16.2基线无 | 丢了 C++ | `ipa-devirt.cc:4224` | `type %qs violates the C++ One Definition Rule` | `先前的定义在这里` |
| fuzzy,16.2基线无 | 丢了 C++ | `ipa-devirt.cc:908` | `type %qT (typedef of %qT) violates the C++ One Definition Rule` | `先前的定义在这里` |
| fuzzy,16.2基线无 | 丢了 C++ | `ipa-devirt.cc:916` | `type %qT violates the C++ One Definition Rule` | `先前的定义在这里` |
| fuzzy,16.2基线无 | 丢了 C++ | `lto/lto-symtab.cc:720` | `%qD violates the C++ One Definition Rule` | `先前的定义在这里` |

共 62 条。改法：整条写进 `src/kawaii-cxx-patch.po`（msgid + 新 msgstr），跑 `make check`。
