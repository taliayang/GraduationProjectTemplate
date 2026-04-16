# BUAAthesis

北航本科论文 LaTeX 项目

## 项目说明

本仓库已从通用模板工作区整理为“当前本科论文主线工程”。

- 日常编译入口：`sample-bachelor.tex`
- 论文源码目录：`data/frontmatter/`、`data/chapters/`、`data/backmatter/`、`data/appendices/`、`data/bib/`
- 图片资源目录：`figure/`
- 历史模板与旧资料：`archive/`
- 环境说明与辅助文档：`docs/`

## 预览

当前仓库以本科论文正文为主，不再在根目录维护 `master` 与 `kaitireport` 多入口；相关模板样例已归档到 `archive/template-examples/`。

模版效果预览：

- [本科毕业设计论文模板预览 PDF](docs/preview/bachelor-template-preview.pdf)

## 依赖

模板依赖 v2.0 及以上版本的 ctex 包，请使用较新版本的 LaTeX 发行版。

目前已经测试的 LaTeX 发行版包括：

+ TeXLive 2015、TeXLive 2016、TeXLive 2019（** 推荐 **）
+ CTeX 2.9.3

对于老版本的 LaTeX 发行版，请通过包管理器升级 ctex 的版本。



此外，对于非Windows环境，会需要额外安装两个字体：

* `Times New Roman`，该字体可以在Windows系统字体库中获取，可以从[此链接下载](https://dl.freefontsfamily.com/download/Times-New-Roman-Font/)，也可以在Ubuntu/Debian下快速安装（**推荐使用此方法以实现自动化**）

```shell
echo ttf-mscorefonts-installer msttcorefonts/accepted-mscorefonts-eula select true | sudo debconf-set-selections  # 用于非交互模式下自动安装，其他情况下非必须
sudo apt-get install -y ttf-mscorefonts-installer  # 安装微软核心字体库
```

* `STXingKai`，该字体暂无可靠的自动安装手段，可以从Windows系统字体库中获取，或从[此链接下载](https://github.com/dolbydu/font/raw/master/unicode/STXingkai.TTF)。

* `STKaiTi`，该字体暂无可靠的自动安装手段，可以从Windows系统字体库中获取，或从[此链接下载](https://github.com/dolbydu/font/raw/master/unicode/STKaiti.TTF)。

* `SimSun`，该字体暂无可靠的自动安装手段，可以从Windows系统字体库中获取，或从[此链接下载](https://github.com/dolbydu/font/raw/master/unicode/SimSun.ttc)。

* `SimHei`，该字体暂无可靠的自动安装手段，可以从Windows系统字体库中获取，或从[此链接下载](https://github.com/dolbydu/font/raw/master/unicode/SimHei.ttf)。

关于Linux环境下安装字体，可以参考此篇：[linux安装字体](https://www.cnblogs.com/wangjiming/p/12553535.html)

如需更多字体文件，可以去[此仓库查找并下载](https://github.com/dolbydu/font)。


## 使用方法

1. 使用 Makefile，需要所使用的命令行环境支持 Make，进入仓库根目录后可使用：

+ `make bachelor` # 编译本科生的 LATEX（文件默认项，亦可直接输入 make）
+ `make clean` # 删除编译过程中生成的文件（除了 pdf）
+ `make depclean` # 删除编译过程中生成的文件（包括 pdf）

2. 使用 Visual Studio Code 等软件进行编译时，请以 `sample-bachelor.tex` 作为根文件，并使用 `xelatex->bibtex->xelatex*2` 方式进行完整编译。

## 参考文献相关

模板参考文献格式采用国家标准 `GB/T 7714-2005` 《信息与文献 参考文献著录规则》之中描述的格式。代码实现为 `CTeX-org / gbt7714-bibtex-style` v2.0.1[https://github.com/CTeX-org/gbt7714-bibtex-style/](https://github.com/CTeX-org/gbt7714-bibtex-style/)。参考文献详细说明请见该项目 README.md 或 [https://mirror.ctan.org/biblio/bibtex/contrib/gbt7714/gbt7714.pdf](https://mirror.ctan.org/biblio/bibtex/contrib/gbt7714/gbt7714.pdf)。

参考文献提供两种排序方式，分别为 `按出现顺序`（默认）和 `按作者姓名和年份`，请按需在 `data/backmatter/reference.tex` 中做相应修改。

注意：根据 `GB/T 7714-2005` 中 `8.4 节 出版项 ` 中相关规定：

+ 无出版地的中文文献著录 “出版地不详”，外文文献著录 “S.l.”
+ 无出版者的中文文献著录 “出版者不详”，外文文献著录 “s.n.”

相应的解决方法为

+ 若编译的参考文献条目中出现 “出版地不详” 或 “S.l.”，请在相应的 bib 条目中添加 address 相关信息
+ 若编译的参考文献条目中出现 “出版者不详” 或 “s.n.”，请在相应的 bib 条目中添加 publisher 相关信息

实际使用中应避免出现 `［S.l.］:［s.n.］` 这样的著录形式。

## 文件格式相关

目前论文提交网站不再要求必须提交 docx 等格式的 Word 文件，但部分老师会要求在 Word 文件上修改和批注。
可使用如下方法将 Latex 文件（或编译后的 pdf 格式文件）转换为 Word 文件。

**注意**：将未公开的论文上传至网络有风险，推荐在本地进行转换。

### 本地转换

推荐使用 [latex2word](https://github.com/Mingzefei/latex2word) 这一项目。
该项目支持指定 Word 文件格式，并且支持公式转换、多子图导入、公式图表文献的交叉引用等功能，转换出的 Word 文件可满足修改和批注需求。

### 在线转换

如下网址效果较好：

- [ilovepdf](https://www.ilovepdf.com/)：整体效果好，包括页眉和页脚；公式支持差。
- [nitro](https://cloud.gonitro.com/)：需要注册；对超链接、目录、段落格式和字体等支持较好；公式支持差。

