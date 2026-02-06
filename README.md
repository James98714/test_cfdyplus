# CFD y+ 計算器

🇹🇼 **正體中文版本** | **Full UTF-8 Support**

[![CI Status](https://github.com/James98714/test_cfdyplus/actions/workflows/utf8-testing.yml/badge.svg)](https://github.com/James98714/test_cfdyplus/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![GitHub Stars](https://img.shields.io/github/stars/James98714/test_cfdyplus?style=social)](https://github.com/James98714/test_cfdyplus)
[![GitHub Forks](https://img.shields.io/github/forks/James98714/test_cfdyplus?style=social)](https://github.com/James98714/test_cfdyplus/fork)
[![GitHub Issues](https://img.shields.io/github/issues/James98714/test_cfdyplus)](https://github.com/James98714/test_cfdyplus/issues)

高精度計算流體動力學 (CFD) 無量綱牆面距離 y+ (y-plus) 的桌面應用程式。

## 功能特性

✨ **核心功能**：
- 🧮 計算 y+ 值：基於摩擦速度、網格高度和運動粘度
- 📊 多種輸入方式：直接輸入或使用動粘度和密度計算
- 💾 參數保存和歷史記錄
- 🎨 友善的圖形用戶界面 (GUI)

🌐 **國際化支援**：
- 🇹🇼 完整的正體中文支持
- 📝 中文標籤、說明和錯誤信息
- ✅ 完整的 UTF-8 編碼支持

🔧 **技術特性**：
- Python 3.9+ 支持
- 跨平台：Windows、Linux、macOS
- PySide6 現代 GUI 框架
- 完整的單元測試和 UTF-8 驗證
- CI/CD 整合 (GitHub Actions)

## 快速開始

### 安裝

#### 前置要求
- Python 3.9 或更高版本
- pip 或 uv (推薦)

#### 使用 pip

```bash
# 克隆或下載項目
cd cfd_yplus_calculator

# 安裝依賴（含 UTF-8 支持）
pip install -e ".[test]"
```

#### 使用 uv (推薦)

```bash
# 安裝 uv (如果還未安裝)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 使用 uv 安裝
uv pip install -e ".[test]"
```

### 運行應用程式

```bash
# 方法 1: 直接運行
python cfd_yplus_calculator.py

# 方法 2: 使用項目入口點 (如果已安裝)
yplus-calc
```

### 運行測試

#### 基本測試
```bash
# 運行所有測試
pytest tests/ -v

# 只運行 UTF-8 相關測試
pytest tests/test_utf8_support.py -v

# 運行並生成覆蓋率報告
pytest tests/ --cov=. --cov-report=html
```

#### Windows 的 UTF-8 測試

```batch
REM 方法 1: 使用提供的腳本
run_with_utf8.bat pytest tests/

REM 方法 2: 手動設定環境變數
set PYTHONIOENCODING=utf-8
chcp 65001
pytest tests/
```

#### PowerShell 中

```powershell
# 運行 UTF-8 設置腳本
.\run_with_utf8.ps1

# 然後運行 pytest
pytest tests/ -v
```

## 項目結構

```
cfd_yplus_calculator/
├── cfd_yplus_calculator.py      # 主應用程式 (UTF-8 編碼)
├── pyproject.toml               # 項目配置 & 依賴 (UTF-8)
├── pytest.ini                   # Pytest 配置 (UTF-8)
├── conftest.py                  # Pytest 初始化 & UTF-8 設置
├── requirements.txt             # 依賴清單
│
├── tests/                       # 測試目錄
│   ├── test_utf8_support.py    # UTF-8 編碼測試
│   └── .gitkeep
│
├── .github/
│   └── workflows/
│       └── utf8-testing.yml     # CI/CD 工作流 (UTF-8 支持)
│
├── .editorconfig                # 編輯器配置 (UTF-8 強制)
├── .gitattributes               # Git 文件屬性 (UTF-8 設置)
├── .env.example                 # 環境變數範例
├── run_with_utf8.bat            # Windows 批處理 (UTF-8 支持)
├── run_with_utf8.ps1            # PowerShell 腳本 (UTF-8 支持)
│
├── UTF8_SUPPORT.md              # UTF-8 支持詳細文檔
└── README.md                    # 本文件
```

## UTF-8 支持詳情

本項目完全支持正體中文和 UTF-8 編碼。詳見 [UTF8_SUPPORT.md](UTF8_SUPPORT.md)。

### 關鍵特性

✅ **文件編碼**：所有 `.py/.toml/.ini/.md/.txt` 檔案都以 UTF-8 編碼存儲  
✅ **讀寫明確**：所有檔案 I/O 操作明確指定 `encoding="utf-8"`  
✅ **測試輸出**：執行測試時自動設置 `PYTHONIOENCODING=utf-8`  
✅ **CI 一致性**：GitHub Actions 中配置正確的編碼和區域設置  
✅ **Pytest 支持**：輸出和差異顯示正確支持中文字符  

### 快速驗證

```python
# 驗證 UTF-8 支持可用
python -c "
import sys
print(f'預設編碼: {sys.getdefaultencoding()}')
print(f'標出編碼: {sys.stdout.encoding}')
print('驗證: 中文支持 ✓')
print('計算參數:')
print('  • 摩擦速度 u* (m/s)')
print('  • 運動粘度 ν (m²/s)')
print('  • 密度 ρ (kg/m³)')
"
```

## 使用說明

### 基本計算

1. **輸入參數**：
   - 摩擦速度 (u*): m/s
   - 第一層網格高度 (y): m
   - 運動粘度 (ν): m²/s

   或者：
   - 摩擦速度 (u*): m/s
   - 第一層網格高度 (y): m
   - 動粘度 (μ): Pa·s
   - 密度 (ρ): kg/m³

2. **點擊「計算 y+」**

3. **查看結果**和網格級別建議

### y+ 網格級別指南

| y+ 範圍 | 用途 | 說明 |
|---------|------|------|
| y+ < 1 | 精確邊界層分析 | 適用於層流和湍流邊界層精細模擬 |
| 1 < y+ < 30 | 層流邊界層 | 標準邊界層模擬 |
| 30 < y+ < 300 | 過渡區域 | 混合处理，可用牆面函數 |
| y+ > 300 | 牆面法則 | 使用牆面法則（光滑牆近似） |

## 開發

### 設置開發環境

```bash
# 安裝含開發工具的依賴
pip install -e ".[dev,test]"

# 或使用 uv
uv pip install -e ".[dev,test]"
```

### 代碼質量檢查

```bash
# 格式檢查
black --check .
isort --check-only .

# Linting
flake8 . --max-line-length=100

# 類型檢查
mypy . --ignore-missing-imports

# 自動格式化
black .
isort .
```

### 貢獻指南

1. Fork 項目
2. 建立特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. Push 到分支 (`git push origin feature/amazing-feature`)
5. 開啟 Pull Request

## 測試覆蓋

```bash
# 生成詳細的測試覆蓋報告
pytest tests/ --cov=. --cov-report=html --cov-report=term-missing

# 查看 HTML 報告
open htmlcov/index.html  # macOS
start htmlcov/index.html  # Windows
```

## 故障排除

### UTF-8 編碼問題

#### Windows 上出現亂碼

```powershell
# 解決方案 1: 使用 run_with_utf8.ps1
.\run_with_utf8.ps1

# 解決方案 2: 手動設定
$env:PYTHONIOENCODING = "utf-8"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
```

#### Linux/macOS 上的編碼問題

```bash
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
export PYTHONIOENCODING=utf-8
python cfd_yplus_calculator.py
```

### 常見錯誤

**錯誤**: `ModuleNotFoundError: No module named 'PySide6'`
```bash
# 解決方案: 安裝依賴
pip install -e .
```

**錯誤**: Pytest 測試中出現亂碼
```bash
# 解決方案: 確保環境變數設置
export PYTHONIOENCODING=utf-8
pytest tests/
```

## 相關資源

- [Qt for Python (PySide6)](https://wiki.qt.io/Qt_for_Python)
- [Pytest Documentation](https://docs.pytest.org/)
- [Python UTF-8 Support](https://docs.python.org/3/library/codecs.html)
- [CFD y+ 概念](https://en.wikipedia.org/wiki/Y-plus)

## Star History

![Star History Chart](https://api.star-history.com/svg?repos=James98714/test_cfdyplus&type=Date)

## 許可證

本項目採用 **MIT 許可證** 發行。詳見 [LICENSE](LICENSE) 檔案。

## 作者

CFD Team  
📧 contact@example.com  
🌐 https://example.com

## 致謝

- PySide6 團隊
- Pytest 社群
- 所有貢獻者

## 更新日誌

### v1.0.0 (2026-02-06)
- ✨ 初始發行
- 🇹🇼 完整的正體中文支持
- ✅ 全面的 UTF-8 編碼配置
- 🧪 完整的單元測試套件
- 🔄 GitHub Actions CI/CD 整合

---

**Made with ❤️ for CFD Engineers**  
**2026 年 2 月 6 日**
