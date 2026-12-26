# CI 模板

`github-validate.yml` 是 GitHub Actions 配置模板，不放在 `.github/workflows/` 下，
因为推送带 workflow 的文件需要 token 具备 `workflow` 权限。

## 启用方式

二选一。

**方式一：授权后直接落位**

```bash
gh auth refresh -h github.com -s workflow
mkdir -p .github/workflows
git mv ci/github-validate.yml .github/workflows/validate.yml
git commit -m "ci: 启用结构与分发校验" && git push
```

**方式二：在网页添加**

打开仓库 `Actions` → `New workflow` → `set up a workflow yourself`，
把 `github-validate.yml` 的内容整段粘进去，命名 `validate.yml` 保存。

## 本地等效检查

不启用 CI 也能在本地跑同一套检查：

```bash
node scripts/validate-skills.mjs
python3 scripts/test-distribution.py
```
