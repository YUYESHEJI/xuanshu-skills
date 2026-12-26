# 玄枢 Agent Skills（骨架）

面向各类 AI Agent 的命理能力包，基于 [Agent Skills](https://agentskills.io/) 开放格式构建，
结构与 [liuyao-skills](https://github.com/songgoldenwind-crypto/liuyao-skills) 对齐：
同一份 `skills/` 源文件供所有客户端读取，各平台元数据与引用语法由安装器和打包脚本生成。

> **当前状态：v0.2.0，四套技能已填入可用的方法内容。** 目录、安装器、打包脚本、
> 插件清单与校验链路均已通过自测；`SKILL.md` 为操作流程，`references/` 为规则、表与口径。

## 包含内容

| 目录 | 内容 |
| --- | --- |
| `skills/liuyao/` | 六爻：起卦、装卦定世应、取用神、判旺衰动变、定应期 |
| `skills/bazi/` | 八字：四柱排盘、日主旺衰、格局用神、大运流年 |
| `skills/ziwei/` | 紫微：命身宫与五行局、十四主星、三方四正、生年四化与大限 |
| `skills/qimen/` | 奇门：时家起局、三奇六仪九星八门八神、用神落宫、方位与时窗 |

每个技能目录内约定：

```text
skills/<skill>/
├── SKILL.md              # 操作流程：何时用、要什么输入、怎么排、怎么断、怎么输出
└── references/           # 规则表与口径：装卦纳甲、旺衰格局、星曜四化、起局布局、方法边界
```

## 兼容范围

所有客户端读取 `skills/` 下的同一份源文件，不维护内容不同的平台分叉。

| Agent / 渠道 | 用户级目录 | 项目级目录 |
| --- | --- | --- |
| 通用 Agent Skills 客户端 | `~/.agents/skills` | `.agents/skills` |
| Codex CLI、App、Cloud、IDE | `~/.agents/skills` | `.agents/skills` |
| Claude Code、Claude Agent SDK | `~/.claude/skills` | `.claude/skills` |
| Cursor | `~/.cursor/skills` | `.cursor/skills` |
| Gemini CLI | `~/.gemini/skills` | `.gemini/skills` |
| GitHub Copilot | `~/.copilot/skills` | `.github/skills` |
| OpenCode | `~/.config/opencode/skills` | `.opencode/skills` |
| Windsurf | `~/.codeium/windsurf/skills` | `.windsurf/skills` |
| Cline | `~/.cline/skills` | `.cline/skills` |
| WorkBuddy | `~/.codebuddy/skills` | `.codebuddy/skills` |

目录约定不同的客户端可用 `--agent custom --destination <path>` 指定准确位置。

## 一键安装

需要 Python 3.10+。

```bash
git clone https://github.com/YUYESHEJI/xuanshu-skills.git
cd xuanshu-skills
```

部署到全部已适配 Agent 的原生用户目录：

```bash
python3 scripts/install.py --agent all --scope user
```

只装到开放标准通用目录：

```bash
python3 scripts/install.py
```

只装一套技能、装进某个项目：

```bash
python3 scripts/install.py --agent cursor --scope project --target /path/to/project --skill bazi
```

装到 WorkBuddy 用户目录（自动补齐平台元数据与 `@references` 引用）：

```bash
python3 scripts/install.py --agent workbuddy --scope user
```

同名目录已存在时安装器会停止，确认要替换再加 `--force`；先看计划可加 `--dry-run`。

## 各平台分发

生成全部上传包：

```bash
python3 scripts/package-skills.py
```

产物在 `dist/`：

| 产物 | 用途 |
| --- | --- |
| `<skill>.skill`、`<skill>-agent.zip` | `SKILL.md` 位于压缩包根目录，供 Skill 文件上传入口与标准 ZIP 导入 |
| `<skill>.zip` | 带顶层技能目录，供 Claude 网页/桌面端 `Customize > Skills` 上传 |
| `<skill>-workbuddy.zip` | 带 WorkBuddy 元数据与 `@references` 引用，供 WorkBuddy 本地或开放平台导入 |
| `xuanshu-skills-plugin.zip` | 同时包含 OpenAI 与 Claude 插件清单 |

### Claude Code 插件市场

```text
/plugin marketplace add YUYESHEJI/xuanshu-skills
/plugin install xuanshu-skills@xuanshu-skills
```

### ChatGPT / OpenAI 工作区

在 `管理 > 插件 > 添加 > 导入市场` 填入仓库地址，路径留空：

```text
https://github.com/YUYESHEJI/xuanshu-skills
```

## 仓库结构

```text
.
├── .agents/plugins/marketplace.json   # OpenAI 市场适配
├── .claude-plugin/                    # Claude 市场适配（plugin.json / marketplace.json）
├── .codex-plugin/plugin.json          # OpenAI 插件适配
├── ci/github-validate.yml            # GitHub Actions 校验模板（启用方式见 ci/README.md）
├── skills/
│   ├── liuyao/
│   ├── bazi/
│   ├── ziwei/
│   └── qimen/
├── scripts/
│   ├── install.py                     # 多平台安装器
│   ├── package-skills.py              # 分发打包
│   ├── test-distribution.py           # 安装与打包集成测试
│   ├── validate-skills.mjs            # Skill 元数据、链接与清单校验
│   └── workbuddy_compat.py            # WorkBuddy 元数据渲染
├── CHANGELOG.md
└── LICENSE
```

## 验证

```bash
node scripts/validate-skills.mjs
python3 scripts/test-distribution.py
```

校验覆盖：Skill frontmatter 与目录名一致、正文相对链接有效、四份插件清单互相一致、
全部 Agent 安装目录落位、覆盖保护、`--dry-run`、WorkBuddy 元数据与引用转换、
各类上传包结构。

CI 配置以模板形式放在 `ci/github-validate.yml`，推送带 workflow 的文件需要 token 具备
`workflow` 权限；启用方式见 [ci/README.md](ci/README.md)。

## 下一步

1. 用真实盘例回归：每套技能各取 3–5 个已知结果的案例，核对排盘与判断是否站得住；
2. 按你的师门口径调整 `references/` 里的规则（如换日、真太阳时、起限流派、起局法），
   默认口径已写在文件里，改动只需改对应段落；
3. 新增技能时同步改三处：`scripts/install.py` 与 `scripts/package-skills.py` 的 `SKILLS`、
   `scripts/workbuddy_compat.py` 的 `WORKBUDDY_METADATA`、`scripts/validate-skills.mjs` 的技能清单断言；
4. 版本号在 `.codex-plugin/plugin.json`、`.claude-plugin/plugin.json`、
   `.claude-plugin/marketplace.json` 三处同步升级。

## 使用许可

[MIT License](LICENSE)。
