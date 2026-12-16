# 类选项

中文 · English: [options.md](options.md)

选项写在 `\documentclass` 里：

```latex
\documentclass[heitipatch]{zhthesis}
```

## ZhThesis 自己的选项

| 选项 | 作用 |
| --- | --- |
| `minimal` | 只加载类本身必需的宏包，隐含 `nobib`。会跳过 `amssymb`、`bm`、`enumitem`、`xcolor`、`graphicx`、`array`、`longtable`、`booktabs`、`multirow`、`bigstrut`、`bigdelim`、`caption`、`subcaption`、`cprotect`、`listings`，以及全部定理类环境。 |
| `nobib` | 不加载 `biblatex`。`\addbibresource` 与 `\printbibliography` 仍然有定义，只是不做事并给出警告，所以为完整版写的文档在这里同样能编译。 |
| `heitipatch` | 设定 CJK 主字体，使加粗为黑体、倾斜为楷体：有 `SimSun`/`SimHei`/`SimKai` 时用它们，否则用 Fandol 系列。不加这个选项时，中文的粗体与斜体由 `ctex` 的默认设置决定。 |
| `noextrafonts` | 已废弃且被忽略：字体是否存在现在会自动检测。保留它只是为了让旧文档还能编译，使用时会产生一条警告。 |

`minimal` 适合快速出草稿，或者在 TeX 环境不完整的机器上先编一章看看。注意
`hyperref`、`overpic`、`algorithm2e` 在任何配置下都会加载，包括 `minimal`，因为
类本身要用它们。

## 透传给 `ctexart` 的选项

类不认识的选项会原样传给 `ctexart`，因此 `ctex` 的选项也可以用。最有用的是字体集：

```latex
\documentclass[fontset=fandol]{zhthesis}   % 免费字体，任何平台都能用
\documentclass[fontset=windows]{zhthesis}  % 宋体、黑体、楷体……
\documentclass[fontset=mac]{zhthesis}      % Songti SC、Heiti SC……
```

`fontset=none` 会完全关闭 `ctex` 的字体设置，由你自己声明每一种中文字体，做法见
[自定义](customization_zh.md)。

## 不做成选项的固定设置

下面这些由类写死，需要改就改 `zhthesis.cls`：

| 设置 | 取值 |
| --- | --- |
| 纸张与基础字号 | `a4paper`、`12pt` |
| 页边距 | 上 2.5 cm、下 2 cm、左 2.5 cm、右 2 cm，页眉页脚计入其中 |
| 引擎 | 只支持 XeLaTeX，由 `\RequireXeTeX` 强制 |
| 文献后端与样式 | `biber`、`gb7714-2015` |
| 编号深度 | `secnumdepth=3`（章 / 节 / 小节） |
