@echo off
REM UTF-8 編碼支援設定 (Windows)
REM 此腳本設定環境變數以確保 Python 應用程式使用 UTF-8 編碼

REM 強制 Python 使用 UTF-8 編碼
set PYTHONIOENCODING=utf-8

REM 設定控制台代碼頁為 UTF-8
chcp 65001 >nul 2>&1

REM 設定 locale (如果適用)
REM set LANG=en_US.UTF-8
REM set LC_ALL=en_US.UTF-8

REM 確認設定
echo UTF-8 編碼支援已啟用
echo PYTHONIOENCODING=%PYTHONIOENCODING%

REM 執行傳入的命令（如果有）
%*
