# UTF-8 編碼支援設定 (Windows PowerShell)
# 此腳本設定環境變數與系統設定以確保 Python 應用程式使用 UTF-8 編碼

# 設定 PYTHONIOENCODING 環境變數
$env:PYTHONIOENCODING = "utf-8"

# 設定控制台編碼為 UTF-8
try {
    [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
    [Console]::InputEncoding = [System.Text.Encoding]::UTF8
}
catch {
    Write-Warning "無法設定控制台編碼：$_"
}

# 或者，對於 PowerShell 5.1+，使用以下命令
# $OutputEncoding = [System.Text.UTF8Encoding]::new($false)

# 確認設定
Write-Host "UTF-8 編碼支援已啟用" -ForegroundColor Green
Write-Host "PYTHONIOENCODING=$env:PYTHONIOENCODING" -ForegroundColor Green
Write-Host "控制台輸出編碼：$([Console]::OutputEncoding.EncodingName)" -ForegroundColor Green
