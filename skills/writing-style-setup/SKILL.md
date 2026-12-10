---
name: writing-style-setup
description: 建写作风格档案，升级或扩展已有档案，并把档案路径写进项目配置，供写作 skill 读取。用于“建风格档案”“初始化写作风格”“关联风格档案”“升级风格档案”“给风格档案加体裁”。
license: MIT
disable-model-invocation: true
metadata:
  author: simonwong
  version: "0.4.0"
---

# 写作风格档案设置

风格档案存放作者的个人写法。index.md 列出档案里的载体入口文件，并带一份使用说明：写稿的 agent 只要读到 index.md，就知道读哪些文件、怎么用。

## 1. 定位置

问用户档案放在哪，给一个具体的默认路径：有笔记库时用 `<笔记库里存写作资料的目录>/writing-style/`，没有时用 `~/writing-style/`。把 `~` 展开为绝对路径；用户直接给了 `.../index.md` 文件路径时，取它所在的目录。

目录本身或其下的 `writing-style/` 里已有 index.md 时，那就是现成的档案：沿用它，问用户这次要做哪几项——给当前项目写入指向、把档案骨架和使用说明升级到最新版，还是给档案新增体裁。只做项目指向时直接去第 4 步；要补文件、升级或新增体裁时继续第 2、3 步（用户说只建档或只升级、不改当前项目配置时，第 3 步做完即跳到第 5 步）。

完成标准：档案目录的绝对路径和本次操作范围已经用户确认。

## 2. 定体裁

新建档案或用户要新增体裁、补建缺失的 `default.md` 时执行；已有档案只升级骨架和说明且所有 `genres/<体裁>/default.md` 都在时跳过。

把第 3 步的文件清单给用户看，每个文件用一句话说明放什么，问：「除了长文和推文，你还写别的体裁吗？比如视频配音稿。每种体裁发在哪里？」

内置载体目录：长文是 `genres/article/`，推文是 `genres/tweet/`，配音稿是 `genres/voiceover/`，`/write` 按这些路径读取对应载体。加其他体裁时用 `genres/<英文短名>/`，在 index.md「文件」一节加一项；没有内置 playbook 的新体裁，`/write` 和其他 agent 都能按 index.md 的「使用说明」直接读。

类型文件、范文由 writing-style-learn 在入档时加，这一步不建。

完成标准：要建的体裁和每种体裁发在哪里已经用户确认。

## 3. 建档案

在档案目录建或升级下面的文件。已存在的文件保留作者原有的规则和条目，只补缺少的文件、节和说明：

- index.md：新建时照下面的模板，把第 2 步确认过的体裁都列进「文件」一节（只列到各体裁的 `default.md`，不列子类型和范文）。已有 index.md 时，把它的「使用说明」一节换成下面模板里的这一节，「文件」一节按当前 `genres/*/default.md` 补齐缺失体裁并收拢到载体级。
- style.md：照 [archive-format.md](references/archive-format.md)「style.md」一节的骨架，去掉花括号占位的行，「用法：」一行留着。已有 style.md 时保留原规则，按骨架补齐缺失的节、调整节序并更新每节的「用法：」行。
- `genres/article/default.md`、`genres/tweet/default.md` 和用户加的体裁：照 archive-format.md「default.md」一节，新建时只写一级标题和「适用」（写第 2 步用户说的发在哪里），其余各节有内容时由 writing-style-learn 建。已有的 `default.md` 和类型文件按骨架补齐或更新各节的「用法：」行；不在骨架里的空节直接删去，非空时先问用户并入何处。
- candidates.md：照 archive-format.md「candidates.md」一节的开头和 `## 留观`、`## 待整理` 两节，花括号照写。已有 candidates.md 时，把文件开头的格式说明换成最新版，补齐 `## 留观` 和置底的 `## 待整理`，原有未分组条目保留在 `## 待整理` 下。

index.md：

```markdown
# 写作风格档案

## 文件

- [个人风格](style.md)：每句话怎么说，所有体裁通用。
- [长文](genres/article/default.md)：长文的结构、讲事和解释、排版、固定表达和类型。
- [推文](genres/tweet/default.md)：推文的结构、讲事和解释、排版、固定表达和类型。
- [候选](candidates.md)：还没定的写法。

## 使用说明

1. 写稿前读 style.md 和本体裁的 default.md；按 default.md「类型」一节选一个类型，再读它的类型文件，没有合适的类型时只用 default.md。default.md 和类型文件「范文」一节链接的范文也读。档案里没有当前体裁的目录时，只读 style.md。
2. 先按类型文件和 default.md 定整体结构，再按 style.md 定每句话怎么说。
3. 说法冲突时按这个顺序取前者：用户本次的要求和所用工具的基本约定、类型文件、default.md、style.md、通用写法。
4. 节标题下的「用法」写这一节怎么用，照它用。
5. 规则的「适用」写这条规则用在哪里，只在这些地方用。
6. 规则下的例子和范文示范语气和句子的写法，照着学；事实、经历和数据来自本次材料，不搬例子里的句子。例子里的标点、大小写和错字以「标点和排版」为准；范文开头「不照搬」列出的写法不学。
7. candidates.md 是还没定的写法，不用于写稿。
```

完成标准：上面的文件都已存在；style.md 的节名、顺序和每节的「用法：」同 archive-format.md，各体裁 default.md 有一级标题和「适用」；index.md 只索引到载体级且「使用说明」和模板一字不差；candidates.md 开头有最新格式说明且依次包含 `## 留观` 与 `## 待整理`。

## 4. 写指向

默认写进当前项目，用户也可以指定别的项目（第 1 步确认不改项目配置时跳过）。

先在目标项目根目录依次查看 `CLAUDE.local.md`、`AGENTS.md`、`CLAUDE.md` 是否已有 `### Writing style profile`：已在哪个文件（包括 `CLAUDE.local.md`）就原地更新它的路径和说明，不另写第二份。

都没有时：有 `AGENTS.md` 写 `AGENTS.md`；只有 `CLAUDE.md` 时写 `CLAUDE.md`；两个都没有时，问用户平时用 Claude Code 还是 Codex——只用 Claude Code 建 `CLAUDE.md`；只用 Codex 建 `AGENTS.md`；两个都用建 `AGENTS.md`，再建一份只有一行 `@AGENTS.md` 的 `CLAUDE.md`。放在 `## Agent skills` 下，没有这一节就在文件末尾加上：

```markdown
### Writing style profile

`<档案目录的绝对路径>/index.md`. Read it before writing any article or post, and follow its 使用说明.
```

写进 `AGENTS.md` 时，查看同目录是否有 `CLAUDE.md`：若 `CLAUDE.md` 是指向 `AGENTS.md` 的符号链接则无需处理；若是独立文件且不含 `@AGENTS.md`，或没有 `CLAUDE.md` 而用户也用 Claude Code，告诉用户 Claude Code 读不到 `AGENTS.md` 里的指向，问要不要在 `CLAUDE.md` 加一行 `@AGENTS.md`。`git remote -v` 有远端且当前准备写进受版本跟踪的文件时，问用户仓库是否公开；公开的话提醒个人路径会随提交公开，可改写进 `CLAUDE.local.md`（检查 `.gitignore` 是否包含它，缺少时询问一并补上），代价是 Codex 读不到。写入前把内容和目标文件给用户看，用户同意后再写。

完成标准：目标配置文件里恰有一处 `### Writing style profile`（或用户明确选择不写配置），路径指向的 index.md 存在。

## 5. 交付

告诉用户档案位置和改过的配置文件，再按本次实际情况说明：

- 新建空档案时说明：档案目前是空的；之后用 `/write` 写稿时，作者改过的句子和明确的写作偏好会记进 candidates.md 的「待整理」，攒下一些后运行 `/writing-style-learn` 提炼成规则；手上已有亲笔稿、改稿记录或旧风格文件，现在就可以运行 `/writing-style-learn` 入档。
- 升级或关联已有档案时说明：本次更新或补建了哪些文件与说明，原有规则和候选均已保留。
- 在其他项目写稿时，在那个项目运行 `/writing-style-setup` 并给出这份档案的路径即可接入。

完成标准：用户已知道档案路径、改过的配置文件和后续用法。
