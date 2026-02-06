# UTF-8 編碼支援文檔

## 概述

本專案已完全配置為支援正體中文 (UTF-8) 編碼。本文檔說明 UTF-8 支援的各個方面及使用方法。

## 文件編碼配置 (必做)

### 1. Python 源代碼文件

所有 `.py` 檔案均使用 **UTF-8** 編碼存儲。檔案開頭包含編碼聲明：

```python
# -*- coding: utf-8 -*-
```

**範例** ([cfd_yplus_calculator.py](cfd_yplus_calculator.py#L1)):
```python
# -*- coding: utf-8 -*-
"""CFD y+ 計算器 - 正體中文版本"""
```

### 2. 項目配置文件

- **[pyproject.toml](pyproject.toml)** - TOML 格式，UTF-8 編碼
- **[pytest.ini](pytest.ini)** - INI 格式，UTF-8 編碼
- **[conftest.py](conftest.py)** - Python 配置文件，UTF-8 編碼

## 讀寫檔案時的明確編碼指定

### Python 文件 I/O

**必須明確指定 `encoding="utf-8"`**：

```python
# 讀取 UTF-8 檔案
with open("file.txt", "r", encoding="utf-8") as f:
    content = f.read()

# 寫入 UTF-8 檔案
with open("file.txt", "w", encoding="utf-8") as f:
    f.write(content)

# 使用 Path（Python 3.6+）
from pathlib import Path
content = Path("file.txt").read_text(encoding="utf-8")
Path("file.txt").write_text(content, encoding="utf-8")
```

### JSON 序列化

確保保留中文字符（不轉義為 Unicode）：

```python
import json

data = {"名稱": "計算器"}

# 寫入：使用 ensure_ascii=False
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# 讀取：明確指定編碼
with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)
```

## 測試執行環境設定

### 環境變數配置

#### Windows 批處理

使用提供的 [run_with_utf8.bat](run_with_utf8.bat) 腳本：

```batch
run_with_utf8.bat pytest tests/
```

或手動設定：
```batch
set PYTHONIOENCODING=utf-8
chcp 65001
pytest tests/
```

#### Windows PowerShell

使用提供的 [run_with_utf8.ps1](run_with_utf8.ps1) 腳本：

```powershell
.\run_with_utf8.ps1
pytest tests/
```

或手動設定：
```powershell
$env:PYTHONIOENCODING = "utf-8"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
pytest tests/
```

#### Linux / macOS

```bash
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
export PYTHONIOENCODING=utf-8
pytest tests/
```

## CI/CD 配置

### GitHub Actions 範例

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, windows-latest, macos-latest]
        python-version: ["3.9", "3.10", "3.11", "3.12"]
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}
      
      - name: Install dependencies
        run: pip install -e ".[test]"
      
      - name: Set UTF-8 encoding (Linux/macOS)
        run: |
          echo "LANG=en_US.UTF-8" >> $GITHUB_ENV
          echo "LC_ALL=en_US.UTF-8" >> $GITHUB_ENV
          echo "PYTHONIOENCODING=utf-8" >> $GITHUB_ENV
        if: runner.os != 'Windows'
      
      - name: Set UTF-8 encoding (Windows)
        run: |
          echo "PYTHONIOENCODING=utf-8" | Out-File -FilePath $env:GITHUB_ENV -Encoding utf8 -Append
        if: runner.os == 'Windows'
      
      - name: Run tests
        run: pytest tests/ -v
```

## Pytest 配置細節

### conftest.py 功能

[conftest.py](conftest.py) 提供 UTF-8 支援的自動初始化：

1. **Windows 控制台編碼設定**
   - 設定控制台代碼頁為 UTF-8 (CP 65001)
   - 設定 `PYTHONIOENCODING` 環境變數

2. **Linux/macOS 區域設定**
   - 設定 `LANG` 和 `LC_ALL` 環境變數

3. **標準流編碼重配置**
   - 重新配置 `stdout` 和 `stderr` 編碼為 UTF-8

4. **自定義 Pytest Fixtures**
   - `encoding_info`: 提供當前編碼資訊
   - `temp_utf8_file`: 建立 UTF-8 檔案

### 執行 UTF-8 測試

```bash
# 執行所有 UTF-8 相關測試
pytest tests/ -m utf8 -v

# 執行包含中文輸出的測試
pytest tests/test_utf8_support.py -v

# 查看詳細輸出
pytest tests/ -v -s
```

## 測試檔案結構

專案包含 UTF-8 測試程序 ([tests/test_utf8_support.py](tests/test_utf8_support.py))：

### 測試類別

1. **TestUTF8Support** - UTF-8 編碼功能測試
   - 中文字符串處理
   - Unicode 符號（希臘字母）
   - 控制台編碼驗證
   - 輸出顯示測試

2. **TestChineseLabeling** - 中文標籤測試
   - 計算標籤驗證
   - 錯誤信息正確性

3. **TestFileIO** - 檔案 I/O 測試
   - UTF-8 檔案讀寫
   - JSON 序列化
   - 配置檔案處理

## 驗證 UTF-8 支援

### 快速檢查

```python
import sys
print(f"默認編碼: {sys.getdefaultencoding()}")
print(f"FileSystem 編碼: {sys.getfilesystemencoding()}")
print(f"標準輸出編碼: {sys.stdout.encoding}")
print(f"標準錯誤編碼: {sys.stderr.encoding}")
```

### 執行測試驗證

```bash
pytest tests/test_utf8_support.py -v
```

## 常見問題排除

### 問題：輸出出現亂碼

**Windows 解決方案：**
```powershell
# 1. 修改控制台代碼頁
chcp 65001

# 2. 設定環境變數
$env:PYTHONIOENCODING = "utf-8"

# 3. 重啟 Python 或 pytest
```

### 問題：文件讀寫編碼錯誤

**確保所有檔案操作指定編碼：**
```python
# ❌ 錯誤
with open("file.txt") as f:
    content = f.read()

# ✅ 正確
with open("file.txt", encoding="utf-8") as f:
    content = f.read()
```

### 問題：JSON 包含轉義的 Unicode

**使用 `ensure_ascii=False`：**
```python
# ❌ 錯誤 - 輸出: {"name": "\u4e2d\u6587"}
json.dump(data, f)

# ✅ 正確 - 輸出: {"name": "中文"}
json.dump(data, f, ensure_ascii=False)
```

## 最佳實踐

### 1. 文件編碼聲明
✅ 始終在 Python 檔案頂部添加編碼聲明：
```python
# -*- coding: utf-8 -*-
```

### 2. 顯式指定編碼
✅ 所有檔案操作明確指定 `encoding="utf-8"`

### 3. 環境變數設定
✅ 在執行 Python/pytest 前設定 `PYTHONIOENCODING=utf-8`

### 4. JSON 序列化
✅ 使用 `ensure_ascii=False` 保留中文字符

### 5. 測試驗證
✅ 包含 UTF-8 編碼相關的單元測試

### 6. CI 配置
✅ 在 CI 管道中設定適當的區域和編碼設定

## 相關資源

- [Python 3  官方文檔 - 文本編碼](https://docs.python.org/3/library/codecs.html)
- [PEP 263 - 定義 Python 源代碼編碼](https://www.python.org/dev/peps/pep-0263/)
- [UTF-8 標準](https://en.wikipedia.org/wiki/UTF-8)

## 支援語言

- 🇹🇼 正體中文 (Traditional Chinese)
- 🇬🇧 English (supported through UTF-8)
- 多種語言通過 Unicode 支援

---

**最後更新**: 2026 年 2 月 6 日
