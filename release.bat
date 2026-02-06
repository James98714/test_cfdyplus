@echo off
REM Release Agent - 自動發布腳本 (Batch 版本)
REM 用途: 自動執行測試、Lint、版本更新、提交和推送

setlocal enabledelayedexpansion

set "SCRIPT_DIR=%~dp0"
set "DRY_RUN=0"
set "SKIP_TESTS=0"
set "SKIP_LINT=0"

REM 解析命令行參數
for %%A in (%*) do (
    if "%%A"=="--dry-run" set DRY_RUN=1
    if "%%A"=="--skip-tests" set SKIP_TESTS=1
    if "%%A"=="--skip-lint" set SKIP_LINT=1
)

echo ========================================
echo 🚀 CFD y+ Calculator Release Agent
echo ========================================
echo.

REM 1. 檢查 git 狀態
echo 📋 Step 1: 檢查 git 狀態...
git status --porcelain > nul
if errorlevel 1 (
    echo ✗ Git 不可用，請檢查安裝
    exit /b 1
)

for /f %%A in ('git status --porcelain') do (
    echo ⚠️  工作目錄有未提交的變更
    echo 請先提交或暫存您的變更
    echo   git add .
    echo   git commit -m "您的提交消息"
    exit /b 1
)
echo ✓ 工作目錄乾淨
echo.

REM 2. 執行測試
if %SKIP_TESTS% equ 1 (
    echo ⏭️  Step 2: 跳過測試
) else (
    echo 🧪 Step 2: 執行測試...
    call uv run pytest --tb=short
    if errorlevel 1 (
        echo ✗ 測試失敗
        echo 請修復測試問題後重試
        exit /b 1
    )
    echo ✓ 測試通過
)
echo.

REM 3. 執行 Lint 檢查與修復
if %SKIP_LINT% equ 1 (
    echo ⏭️  Step 3: 跳過 Lint 檢查
) else (
    echo 🔍 Step 3: 執行 Lint 檢查與修復...
    echo   • 運行 ruff check...
    call uv run ruff check --fix . >nul 2>&1
    echo   • 運行 black...
    call uv run black . >nul 2>&1
    echo ✓ Lint 檢查完成
)
echo.

REM Note: 完整的版本管理需要 PowerShell
echo ⚠️  Batch 版本僅提供基礎流程
echo 建議使用 PowerShell 版本以獲得完整功能:
echo   .\release.ps1
echo.
echo 如需完整自動化發布，請運行:
echo   powershell -ExecutionPolicy Bypass -File release.ps1
echo.
