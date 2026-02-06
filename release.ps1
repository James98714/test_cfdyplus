# Release Agent - 自動發布腳本
# 用途: 自動執行測試、Lint、版本更新、提交和推送

param(
    [switch]$SkipTests,
    [switch]$SkipLint,
    [string]$CommitMessage,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$ScriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "🚀 CFD y+ Calculator Release Agent" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 1. 檢查 git 狀態
Write-Host "📋 Step 1: 檢查 git 狀態..." -ForegroundColor Yellow
$gitStatus = git status --porcelain
if ($gitStatus) {
    Write-Host "⚠️  工作目錄有未提交的變更:" -ForegroundColor Red
    Write-Host $gitStatus
    Write-Host ""
    Write-Host "請先提交或暫存您的變更:" -ForegroundColor Yellow
    Write-Host "  git add ." -ForegroundColor Gray
    Write-Host "  git commit -m '您的提交消息'" -ForegroundColor Gray
    exit 1
}
Write-Host "✓ 工作目錄乾淨" -ForegroundColor Green
Write-Host ""

# 2. 執行測試
if ($SkipTests) {
    Write-Host "⏭️  Step 2: 跳過測試" -ForegroundColor Yellow
} else {
    Write-Host "🧪 Step 2: 執行測試..." -ForegroundColor Yellow
    try {
        uv run pytest --tb=short
        Write-Host "✓ 測試通過" -ForegroundColor Green
    } catch {
        Write-Host "✗ 測試失敗" -ForegroundColor Red
        Write-Host "請修復測試問題後重試" -ForegroundColor Red
        exit 1
    }
}
Write-Host ""

# 3. 執行 Lint 檢查與修復
if ($SkipLint) {
    Write-Host "⏭️  Step 3: 跳過 Lint 檢查" -ForegroundColor Yellow
} else {
    Write-Host "🔍 Step 3: 執行 Lint 檢查與修復..." -ForegroundColor Yellow
    try {
        # 使用 ruff 進行檢查和修復
        Write-Host "  • 運行 ruff check..." -ForegroundColor Gray
        uv run ruff check --fix . 2>&1 | ForEach-Object {
            if ($_ -match "error|Error|ERROR") {
                Write-Host "  ⚠️  $_" -ForegroundColor Yellow
            } else {
                Write-Host "  $_" -ForegroundColor Gray
            }
        }
        
        # 使用 black 進行格式化
        Write-Host "  • 運行 black..." -ForegroundColor Gray
        uv run black . 2>&1 | ForEach-Object {
            Write-Host "  $_" -ForegroundColor Gray
        }
        
        Write-Host "✓ Lint 檢查完成" -ForegroundColor Green
    } catch {
        Write-Host "⚠️  Lint 檢查有警告，但繼續" -ForegroundColor Yellow
    }
}
Write-Host ""

# 4. 檢查是否有新的變更（Lint 修復）
Write-Host "📝 Step 4: 檢查 Lint 修復結果..." -ForegroundColor Yellow
$lintChanges = git status --porcelain
if ($lintChanges) {
    Write-Host "  檢測到 Lint 修復，準備提交..." -ForegroundColor Yellow
    git add .
    if (-not $DryRun) {
        git commit -m "chore: auto-fix lint issues"
        Write-Host "✓ Lint 修復已提交" -ForegroundColor Green
    }
}
Write-Host ""

# 5. 獲取最後一個 Tag 和當前版本
Write-Host "📌 Step 5: 判斷版本變更..." -ForegroundColor Yellow
$lastTag = git describe --tags --abbrev=0 2>$null | Select-String -Pattern 'v\d+\.\d+\.\d+' -AllMatches | ForEach-Object { $_.Matches[0].Value }
if (-not $lastTag) {
    $lastTag = "v0.0.0"
    Write-Host "  未找到 tag，使用初始版本: $lastTag" -ForegroundColor Gray
}

# 獲取最後一個 tag 之後的 commits
$commitsSinceTag = git log "$lastTag..HEAD" --oneline 2>$null | Measure-Object -Line

if ($commitsSinceTag.Lines -eq 0 -and -not $CommitMessage) {
    Write-Host "⚠️  沒有新的提交，退出發布" -ForegroundColor Yellow
    exit 0
}

Write-Host "  最後一個版本: $lastTag" -ForegroundColor Gray
Write-Host "  新的 Commit 數: $($commitsSinceTag.Lines)" -ForegroundColor Gray

# 分析 commit 類型
$breakingCount = (git log "$lastTag..HEAD" --pretty=%B 2>$null | Select-String -Pattern "^breaking:" | Measure-Object -Line).Lines
$featCount = (git log "$lastTag..HEAD" --pretty=%B 2>$null | Select-String -Pattern "^feat:" | Measure-Object -Line).Lines
$fixCount = (git log "$lastTag..HEAD" --pretty=%B 2>$null | Select-String -Pattern "^fix:" | Measure-Object -Line).Lines

Write-Host "  Breaking Changes: $breakingCount, New Features: $featCount, Bug Fixes: $fixCount" -ForegroundColor Gray

# 判斷版本變更類型
if ($breakingCount -gt 0) {
    $versionType = "MAJOR"
} elseif ($featCount -gt 0) {
    $versionType = "MINOR"
} else {
    $versionType = "PATCH"
}

Write-Host "✓ 版本變更類型: $versionType" -ForegroundColor Green

# 解析版本號
$lastTagVersion = $lastTag -replace "^v", ""
$versionParts = $lastTagVersion -split '\.'
[int]$major = $versionParts[0]
[int]$minor = $versionParts[1]
[int]$patch = $versionParts[2]

# 計算新版本號
switch ($versionType) {
    "MAJOR" {
        $major++
        $minor = 0
        $patch = 0
    }
    "MINOR" {
        $minor++
        $patch = 0
    }
    "PATCH" {
        $patch++
    }
}

$newVersion = "$major.$minor.$patch"
$newTag = "v$newVersion"

Write-Host "  新版本號: $newTag (從 $lastTag)" -ForegroundColor Cyan
Write-Host ""

# 6. 更新 pyproject.toml
Write-Host "🔧 Step 6: 更新版本號..." -ForegroundColor Yellow
$pyprojectPath = Join-Path $ScriptRoot "pyproject.toml"
$pyprojectContent = Get-Content $pyprojectPath -Raw
$pyprojectContent = $pyprojectContent -replace 'version = "[^"]+"', "version = ""$newVersion"""
if (-not $DryRun) {
    Set-Content -Path $pyprojectPath -Value $pyprojectContent -NoNewline
    Write-Host "✓ pyproject.toml 已更新" -ForegroundColor Green
}
Write-Host ""

# 7. 更新 .releaserc（版本歷史）
Write-Host "📚 Step 7: 更新版本歷史..." -ForegroundColor Yellow
$releaseRcPath = Join-Path $ScriptRoot ".releaserc"
$timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
$releaseEntry = @"
# Version: $newVersion
# Released: $timestamp
# Type: $versionType
# Changes: $($commitsSinceTag.Lines) commits
# Previous: $lastTag

"@

if (Test-Path $releaseRcPath) {
    $releaseRcContent = Get-Content $releaseRcPath -Raw
    $releaseRcContent = $releaseEntry + $releaseRcContent
} else {
    $releaseRcContent = $releaseEntry
}

if (-not $DryRun) {
    Set-Content -Path $releaseRcPath -Value $releaseRcContent -NoNewline
    Write-Host "✓ .releaserc 已更新" -ForegroundColor Green
}
Write-Host ""

# 8. 生成 Release Notes
Write-Host "📄 Step 8: 生成 Release Notes..." -ForegroundColor Yellow
$releaseNotes = @"
## Release $newTag

**Released**: $timestamp  
**Type**: $versionType Release  
**Changes**: $($commitsSinceTag.Lines) commits

### Changes Summary
"@

if ($breakingCount -gt 0) {
    $releaseNotes += "`n`n#### Breaking Changes`n"
    git log "$lastTag..HEAD" --pretty=%B | Select-String -Pattern "^breaking:" -A 5 | ForEach-Object {
        $releaseNotes += "- $_`n"
    }
}

if ($featCount -gt 0) {
    $releaseNotes += "`n#### New Features`n"
    git log "$lastTag..HEAD" --pretty=%B | Select-String -Pattern "^feat:" -A 2 | ForEach-Object {
        $releaseNotes += "- $_`n"
    }
}

if ($fixCount -gt 0) {
    $releaseNotes += "`n#### Bug Fixes`n"
    git log "$lastTag..HEAD" --pretty=%B | Select-String -Pattern "^fix:" -A 2 | ForEach-Object {
        $releaseNotes += "- $_`n"
    }
}

$releaseNotes += "`n#### All Commits`n"
$releaseNotes += "``````"
git log "$lastTag..HEAD" --oneline | ForEach-Object {
    $releaseNotes += "$_`n"
}
$releaseNotes += "``````"

$releaseNotesPath = Join-Path $ScriptRoot "RELEASE_NOTES.md"
if (Test-Path $releaseNotesPath) {
    $existingNotes = Get-Content $releaseNotesPath -Raw
    $releaseNotes = $releaseNotes + "`n`n---`n`n" + $existingNotes
}

if (-not $DryRun) {
    Set-Content -Path $releaseNotesPath -Value $releaseNotes
    Write-Host "✓ RELEASE_NOTES.md 已生成" -ForegroundColor Green
}
Write-Host ""

# 9. 提交變更
Write-Host "💾 Step 9: 提交變更..." -ForegroundColor Yellow
git add pyproject.toml .releaserc RELEASE_NOTES.md

$defaultCommitMsg = "release: bump version to $newVersion ($versionType)"
$finalCommitMsg = if ($CommitMessage) { $CommitMessage } else { $defaultCommitMsg }

if (-not $DryRun) {
    git commit -m $finalCommitMsg
    Write-Host "✓ 變更已提交: $finalCommitMsg" -ForegroundColor Green
} else {
    Write-Host "ℹ️  [DRY RUN] 提交消息: $finalCommitMsg" -ForegroundColor Cyan
}
Write-Host ""

# 10. 建立 Git Tag
Write-Host "🏷️  Step 10: 建立版本標籤..." -ForegroundColor Yellow
$tagMessage = "Release version $newVersion`n`nType: $versionType`nPrevious: $lastTag`nCommits: $($commitsSinceTag.Lines)`nDate: $timestamp"

if (-not $DryRun) {
    git tag -a $newTag -m $tagMessage
    Write-Host "✓ 標籤已建立: $newTag" -ForegroundColor Green
} else {
    Write-Host "ℹ️  [DRY RUN] 標籤: $newTag" -ForegroundColor Cyan
}
Write-Host ""

# 11. 推送到 GitHub
Write-Host "🚀 Step 11: 推送到 GitHub..." -ForegroundColor Yellow
if (-not $DryRun) {
    try {
        git push origin main
        Write-Host "✓ 主分支推送成功" -ForegroundColor Green
        
        git push origin $newTag
        Write-Host "✓ 標籤推送成功" -ForegroundColor Green
    } catch {
        Write-Host "✗ 推送失敗: $_" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "ℹ️  [DRY RUN] 將推送:" -ForegroundColor Cyan
    Write-Host "  - 主分支 (main)" -ForegroundColor Cyan
    Write-Host "  - 標籤 ($newTag)" -ForegroundColor Cyan
}
Write-Host ""

# 完成
Write-Host "========================================" -ForegroundColor Green
Write-Host "✅ 發布完成！" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "摘要:" -ForegroundColor Cyan
Write-Host "  版本: $newTag" -ForegroundColor White
Write-Host "  類型: $versionType Release" -ForegroundColor White
Write-Host "  變更: $($commitsSinceTag.Lines) commits" -ForegroundColor White
Write-Host "  URL: https://github.com/James98714/test_cfdyplus/releases/tag/$newTag" -ForegroundColor White
Write-Host ""

if ($DryRun) {
    Write-Host "⚠️  這是演練執行，未進行實際變更" -ForegroundColor Yellow
}
