# macOS LaTeX 本地环境说明

本文档用于当前本科论文仓库的本地写作环境配置，目标是让你在 `macOS + VS Code` 下稳定完成以下流程：

- 打开仓库
- 编辑 `.tex` 文件
- 保存后自动编译
- 在 VS Code 内预览 PDF
- 必要时用命令行兜底编译

## 1. 仓库当前编译入口

当前仓库已经内置了一套本科论文主线编译入口：

- 命令行：`Makefile`
- 编辑器：`.vscode/settings.json`

默认编译链路保持一致，都是：

```bash
xelatex -> bibtex -> xelatex -> xelatex
```

当前主入口文件：

- 本科论文：`sample-bachelor.tex`

常用命令：

```bash
make bachelor
make clean
```

## 2. 安装 TeX 发行版

推荐直接安装 `MacTeX`，这样缺包概率最低。

可选方式一：使用 Homebrew

```bash
brew install --cask mactex-no-gui
```

可选方式二：从官网安装完整版 `MacTeX`

- 官网：[https://www.tug.org/mactex/](https://www.tug.org/mactex/)

安装完成后，建议确认 `xelatex`、`bibtex` 是否在命令行可用：

```bash
xelatex --version
bibtex --version
```

如果安装后仍提示找不到 `xelatex`，通常是 `PATH` 未生效。对于 `zsh`，可在 `~/.zprofile` 中加入：

```bash
export PATH="/Library/TeX/texbin:$PATH"
```

然后重新打开终端，或执行：

```bash
source ~/.zprofile
```

## 3. 安装 VS Code 扩展

推荐安装扩展：

- `LaTeX Workshop`（扩展 ID：`James-Yu.latex-workshop`）

本仓库已附带：

- `.vscode/settings.json`：配置完整编译 recipe、保存自动构建、PDF 预览
- `.vscode/tasks.json`：补充 `make bachelor` 与清理任务入口
- `.vscode/extensions.json`：提示安装推荐扩展

## 4. 安装模板所需字体

当前模板在 `buaathesis.cls` 中直接引用了以下字体名：

- `Times New Roman`
- `SimSun`
- `SimHei`
- `STXingkai`
- `STKaiti`

建议优先安装到当前用户字体目录：

```bash
~/Library/Fonts
```

如果字体文件已经在本机，可以直接双击安装，或复制到该目录。若需要下载，可参考仓库已有来源：

- `SimSun.ttc`：
  [https://github.com/dolbydu/font/raw/master/unicode/SimSun.ttc](https://github.com/dolbydu/font/raw/master/unicode/SimSun.ttc)
- `SimHei.ttf`：
  [https://github.com/dolbydu/font/raw/master/unicode/SimHei.ttf](https://github.com/dolbydu/font/raw/master/unicode/SimHei.ttf)
- `STXingkai.TTF`：
  [https://github.com/dolbydu/font/raw/master/unicode/STXingkai.TTF](https://github.com/dolbydu/font/raw/master/unicode/STXingkai.TTF)
- `STKaiti.TTF`：
  [https://github.com/dolbydu/font/raw/master/unicode/STKaiti.TTF](https://github.com/dolbydu/font/raw/master/unicode/STKaiti.TTF)

`Times New Roman` 在不少 macOS 环境中已存在；若你的机器缺失，再单独补装即可。

不建议一开始就修改 `buaathesis.cls` 中的字体名，因为这会直接影响模板排版表现。

## 5. 运行本地环境自检

仓库已新增一个自检脚本：

```bash
python3 scripts/check-macos-latex-env.py
```

它会检查：

- `xelatex`、`bibtex`、`make`、`code` 是否可用
- 模板依赖字体是否已安装
- 当前仓库的主入口文件是否存在

如果检查失败，先补环境，再继续编译。

## 6. 推荐使用流程

### VS Code

1. 安装 `LaTeX Workshop`
2. 打开仓库根目录
3. 打开你正在使用的主入口文件
4. 保存文件，等待自动编译
5. 在编辑器标签页中预览 PDF

如果你需要显式触发任务，也可以在 VS Code 中运行：

- `paper: build bachelor`
- `paper: clean`

### 命令行

```bash
make bachelor
```

如果你还需要查看旧模板入口，可到 `archive/template-examples/` 中查阅归档内容，但它们不再参与当前日常编译流程。

## 7. 常见问题

### 1. `xelatex: command not found`

说明 `MacTeX` 尚未安装，或 `/Library/TeX/texbin` 没有加入 `PATH`。

### 2. 字体找不到或 PDF 字体异常

优先检查以下字体是否可见：

- `SimSun`
- `SimHei`
- `STXingkai`
- `STKaiti`

补装到 `~/Library/Fonts` 后，重新打开 VS Code 和终端，再次编译。

### 3. VS Code 保存后没有自动编译

检查：

- 是否已经安装 `LaTeX Workshop`
- 是否打开的是仓库根目录
- 是否打开了正确的主入口 `.tex`

### 4. 命令行可以编译，但 VS Code 不行

通常是 VS Code 进程没有读取到新的环境变量。完全退出 VS Code 后重新打开即可。

## 8. 建议的首次验证顺序

```bash
python3 scripts/check-macos-latex-env.py
make bachelor
```

命令行成功后，再回到 VS Code 验证保存自动编译流程。这样排查路径最短。
