# Changelog

## 0.1.0 - 2026-12-26

结构骨架首次落地，对齐 liuyao-skills 的目录约定与分发链路。

- 建立 `skills/liuyao`、`skills/bazi`、`skills/ziwei`、`skills/qimen` 四个技能目录，
  各自含 `SKILL.md` 与 `references/scope.md` 占位；
- 新增多平台安装器 `scripts/install.py`，支持 universal / codex / claude / cursor /
  gemini / copilot / opencode / windsurf / cline / workbuddy 及自定义目录；
- 新增分发打包 `scripts/package-skills.py`，产出 `.skill`、`-agent.zip`、`.zip`、
  `-workbuddy.zip` 与插件包；
- 新增校验与测试：`scripts/validate-skills.mjs`、`scripts/test-distribution.py`，
  并接入 GitHub Actions；
- 补齐插件清单：`.codex-plugin/plugin.json`、`.claude-plugin/plugin.json`、
  `.claude-plugin/marketplace.json`、`.agents/plugins/marketplace.json`；
- 方法内容尚未填写，`SKILL.md` 中标为待填。
