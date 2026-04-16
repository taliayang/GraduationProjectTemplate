# Bachelor Thesis Template Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 将 `paper/` 目录下现有 LaTeX 本科论文工程改造成可复用的毕业设计论文模板，同时保持整体编译结构稳定，并且不修改根目录 `paper.md`。

**Architecture:** 保留 `sample-bachelor.tex` 的装配结构和现有文件路径，仅把前置信息、正文章节、结论、成果与附录中的具体课题内容替换为通用模板文本。各 `.tex` 文件继续承担原有职责，但正文只保留一级、二级标题与少量填写提示。

**Tech Stack:** LaTeX, `buaathesis` 模板, Markdown 设计与计划文档

---

### Task 1: 模板化前置部分

**Files:**
- Modify: `paper/data/frontmatter/com_info.tex`
- Modify: `paper/data/frontmatter/bachelor_info.tex`
- Modify: `paper/data/frontmatter/assign.tex`
- Modify: `paper/data/frontmatter/abstract.tex`

- [ ] **Step 1: 将 `com_info.tex` 改为通用封面信息模板**

将学院、专业、题目、作者、导师、日期、关键词改为通用占位文本，保留原命令结构。

- [ ] **Step 2: 将 `bachelor_info.tex` 改为通用学籍信息模板**

保留 `\class{}`、`\studentID{}`、`\unicode{}`、`\thesisdate{}` 等字段，将具体值替换为模板占位值。

- [ ] **Step 3: 将 `assign.tex` 改为通用任务书模板**

保留任务要求、工作内容、参考资料三组命令，改写为通用毕业设计表述。

- [ ] **Step 4: 将 `abstract.tex` 改为中英文摘要模板**

保留 `cabstract` 与 `eabstract` 环境，正文改为简短填写提示。

### Task 2: 模板化正文骨架

**Files:**
- Modify: `paper/data/chapters/chapter1-intro.tex`
- Modify: `paper/data/chapters/chapter2-theory.tex`
- Modify: `paper/data/chapters/chapter3-design.tex`
- Modify: `paper/data/chapters/chapter4-evaluation.tex`

- [ ] **Step 1: 重写第一章为“绪论”模板**

保留：

```tex
\chapter{绪论}
\section{研究背景}
\section{研究现状}
\section{研究意义}
\section{研究内容与研究方法}
```

每节下添加 1 行填写提示。

- [ ] **Step 2: 重写第二章为“相关理论与技术基础”模板**

保留：

```tex
\chapter{相关理论与技术基础}
\section{相关理论}
\section{关键技术}
\section{本章小结}
```

- [ ] **Step 3: 重写第三章为“系统分析与设计”模板**

保留：

```tex
\chapter{系统分析与设计}
\section{需求分析}
\section{总体设计}
\section{功能模块设计}
\section{本章小结}
```

- [ ] **Step 4: 重写第四章为“系统实现与测试”模板**

保留：

```tex
\chapter{系统实现与测试}
\section{系统实现}
\section{功能测试}
\section{结果分析}
\section{本章小结}
```

### Task 3: 模板化后置部分与附录

**Files:**
- Modify: `paper/data/backmatter/conclusion.tex`
- Modify: `paper/data/backmatter/acknowledgement.tex`
- Modify: `paper/data/backmatter/achievements.tex`
- Modify: `paper/data/appendices/appendix1-work.tex`
- Modify: `paper/data/appendices/appendix2-survey.tex`

- [ ] **Step 1: 重写 `conclusion.tex`**

保留无编号章节与目录加入逻辑，内容改为：

```tex
\chapter*{结论\markboth{结论}{}}
\addcontentsline{toc}{chapter}{结论}
\section{研究结论}
\section{研究不足与展望}
```

- [ ] **Step 2: 精简 `acknowledgement.tex`**

保留致谢标题与占位说明，不写真实致谢内容。

- [ ] **Step 3: 重写 `achievements.tex`**

保留“学术论文”“专利及软件著作权”两部分，但只留模板条目。

- [ ] **Step 4: 重写 `appendix1-work.tex`**

保留“作品简介”“设计背景”“设计过程”“成果展示”四部分，正文改为填写提示。

- [ ] **Step 5: 重写 `appendix2-survey.tex`**

删除现有具体问卷内容，保留“调查问卷”“访谈提纲”“其他补充材料”等通用附录骨架。

### Task 4: 校验结构完整性

**Files:**
- Verify: `paper/sample-bachelor.tex`
- Verify: 所有本次修改过的 `.tex` 文件

- [ ] **Step 1: 检查入口引用是否仍完整**

确认 `sample-bachelor.tex` 仍然引用原有文件路径，无需改动装配顺序。

- [ ] **Step 2: 检查近期修改文件的静态问题**

检查近期改动文件是否存在明显 LaTeX 结构问题，如环境未闭合、命令缺失、特殊字符破坏语法。

- [ ] **Step 3: 汇总结果**

确认根目录 `paper.md` 未修改，`paper/` 已转换为通用毕业设计模板。
