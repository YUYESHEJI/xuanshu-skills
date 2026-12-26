# Changelog

## 0.2.0 - 2026-12-26

填入四套技能的方法内容，从骨架变为可用。

- `skills/liuyao/`：起卦确认、装卦九步、断卦七步、五段式输出；references 补
  `zhuang-gua.md`（成卦、八宫世应、纳甲、六亲、六神、旬空、动变）、
  `yongshen-wangshuai.md`（用神取法、四层旺衰、世应忌原）、
  `yingqi.md`（应期取法、动变细判、卦体、六类常见问事口径）；
- `skills/bazi/`：排盘六步、旺衰五档、格局取法、用神喜忌、大运流年；references 补
  `pai-pan.md`（换年换月、五虎遁五鼠遁、日柱、真太阳时、藏干表）、
  `wangshuai-geju.md`（四要素打分、格局、用神、十神、刑冲合害）、
  `dayun-liunian.md`（排运顺逆与起运折算、看运次序、流年三层写法）；
- `skills/ziwei/`：命身宫与五行局、十四主星与辅星安法、三方四正、生年四化、大限流年；
  references 补 `pai-pan.md`、`geju-sihua.md`（九大格局、四化含义、三层叠宫）；
- `skills/qimen/`：时家起局八步、解局六步、方位与时窗；references 补
  `qi-ju.md`（节气三元局数表、符头与拆补、旬首值符、三奇六仪、九宫、空亡马星击刑入墓）、
  `pan-mian.md`（九星八门八神象意、用神取法、吉凶格、应期与方位）；
- 四份 `references/scope.md` 写入统一边界：不作生死病名、诉讼定论、投资点位，
  不卖化解物，不宣称准确率，并各自补齐口径约定；
- 三处清单版本号升至 0.2.0。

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
