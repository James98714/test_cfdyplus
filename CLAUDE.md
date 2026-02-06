# 自動發布流程 (Release Agent)

## 概述

本專案使用 Semantic Versioning 進行版本管理和自動發布流程。所有的發布操作都由 Release Agent 自動執行。

## 版本規則 (Semantic Versioning)

### 版本號格式
格式：`vMAJOR.MINOR.PATCH`

### 版本遞增規則

| 變更類型 | Commit 前綴 | 版本變更 | 示例 |
|---------|----------|---------|------|
| Bug 修復 / 效能提升 | `fix:` | PATCH 版本 | v1.0.0 → v1.0.1 |
| 新功能 | `feat:` | MINOR 版本 | v1.0.0 → v1.1.0 |
| 重大變更 (Breaking Changes) | `breaking:` | MAJOR 版本 | v1.0.0 → v2.0.0 |

### 使用示例

```bash
# Bug 修復 - 觸發 PATCH 版本更新
git commit -m "fix: 修復 y+ 計算結果精度問題"

# 新功能 - 觸發 MINOR 版本更新
git commit -m "feat: 新增批量計算功能"

# 重大變更 - 觸發 MAJOR 版本更新
git commit -m "breaking: 改變 API 參數結構"
```

## 自動發布流程 (Release Agent)

### 流程概述

```
代碼變更
   ↓
執行測試 (pytest)
   ↓
執行 Lint 檢查與修復
   ↓
更新版本號 (自動識別)
   ↓
更新 README 和文檔
   ↓
提交變更 (git commit)
   ↓
標記版本 (git tag)
   ↓
推送到 GitHub (git push)
```

### 執行發布

#### 方法 1: 運行發布腳本

```powershell
# 進入專案目錄
cd C:\Users\Q86134085\test

# 執行發布腳本
.\release.ps1
```

#### 方法 2: 手動步驟

```powershell
# 1. 執行測試
uv run pytest

# 2. 執行 Lint 檢查與修復
uv run ruff check --fix .
uv run black .

# 3. 檢查變更
git status

# 4. 提交變更
git add .
git commit -m "fix: 描述您的修改"

# 5. 推送
git push origin main
```

## 版本號管理

當前版本存儲位置：
- **Primary**: `pyproject.toml` - `[project] version`
- **Backup**: `.releaserc` - 版本歷史記錄

### 查看當前版本

```bash
# 方法 1: 檢查 pyproject.toml
grep "^version" pyproject.toml

# 方法 2: 查看 git tag
git tag -l "v*" --sort=-version:refname | head -1

# 方法 3: 查看 .releaserc
type .releaserc
```

## Git 工作流

### 標準工作流程

1. **建立特性分支**
   ```bash
   git checkout -b feature/new-feature
   ```

2. **進行開發**
   ```bash
   # ... 編寫代碼 ...
   git add .
   git commit -m "feat: 新增功能"
   ```

3. **提交到主分支**
   ```bash
   git checkout main
   git merge feature/new-feature
   ```

4. **執行發布**
   ```bash
   .\release.ps1
   ```

### Commit 消息規範

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Type 列表**:
- `feat`: 新功能
- `fix`: Bug 修復
- `perf`: 效能改進
- `docs`: 文檔更新
- `style`: 代碼風格
- `refactor`: 代碼重構
- `test`: 測試相關
- `chore`: 構建相關
- `breaking`: 重大變更

**示例**:
```
feat(calculator): 新增批量計算功能

- 支持 CSV 導入
- 支持批量導出結果
- 新增進度條顯示

Fixes #123
```

## GitHub Actions (可選)

如需自動化 CI/CD，可在 `.github/workflows/` 中配置：
- 自動運行測試 (PR 時)
- 自動發布到 PyPI
- 自動生成 Release Notes

## 常見問題

### Q: 如何手動指定版本號？
A: 編輯 `pyproject.toml` 的 `version = "X.Y.Z"` 後，運行發布腳本。

### Q: 如何回滾版本？
A: 
```bash
git reset --hard <previous-tag>
git push origin main --force
```

### Q: 如何跳過 Lint 檢查？
A: 在提交前編輯 `release.ps1` 中的相應部分。

### Q: 多個 Commit 如何判斷版本？
A: Release Agent 會掃描所有新 Commit，選擇最高優先級的變更類型。
例：若有 `feat:` 和 `fix:`，則採用 `feat:` (MINOR 版本)。

## 發布檢查清單

- [ ] 所有測試通過 (`pytest`)
- [ ] 代碼通過 Lint 檢查 (`ruff`, `black`)
- [ ] 版本號已正確更新
- [ ] 提交消息符合規範
- [ ] 文檔已更新
- [ ] Git tag 已創建
- [ ] 推送到 GitHub 成功

## 相關檔案

- `pyproject.toml` - 項目配置與版本號
- `.releaserc` - 版本管理配置
- `release.ps1` - 自動發布腳本
- `pytest.ini` - 測試配置
- `README.md` - 項目說明

## 支持

如有問題，請查看現有的 Issue 或發起新的 Pull Request。
