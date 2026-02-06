# -*- coding: utf-8 -*-
"""
UTF-8 快速設置指南 - 一鍵配置
此腳本幫助用戶快速驗證和配置 UTF-8 支持
"""

import sys
import os
import platform
from pathlib import Path


def print_header(text):
    """列印標題"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)


def print_section(text):
    """列印分區標題"""
    print(f"\n► {text}")
    print("-" * 60)


def check_python_encoding():
    """檢查 Python 編碼設定"""
    print_section("Python 編碼檢查")

    print(f"Python 版本: {sys.version}")
    print(f"預設編碼: {sys.getdefaultencoding()}")
    print(f"文件系統编碼: {sys.getfilesystemencoding()}")
    print(f"標準輸出編碼: {sys.stdout.encoding}")
    print(f"標準錯誤編碼: {sys.stderr.encoding}")

    # 檢查 PYTHONIOENCODING
    pythonioencoding = os.environ.get("PYTHONIOENCODING", "未設定")
    print(f"PYTHONIOENCODING: {pythonioencoding}")

    status = sys.stdout.encoding and "utf" in sys.stdout.encoding.lower()
    print(f"\n✅ UTF-8 支持: {'是' if status else '否'}")

    return status


def check_environment_variables():
    """檢查環境變數"""
    print_section("環境變數檢查")

    env_vars = {
        "PYTHONIOENCODING": "Python I/O 編碼",
        "LANG": "系統語言",
        "LC_ALL": "本地設定",
    }

    for var, description in env_vars.items():
        value = os.environ.get(var, "未設定")
        status = "✓" if value != "未設定" else "✗"
        print(f"{status} {var:20s}: {value:30s} ({description})")


def check_files():
    """檢查項目檔案"""
    print_section("項目檔案檢查")

    files_to_check = [
        "cfd_yplus_calculator.py",
        "pyproject.toml",
        "conftest.py",
        "pytest.ini",
        "UTF8_SUPPORT.md",
    ]

    current_dir = Path(__file__).parent

    for filename in files_to_check:
        filepath = current_dir / filename
        exists = filepath.exists()
        status = "✓" if exists else "✗"
        print(f"{status} {filename}")

    print(f"\n✓ 已檢查 {len(files_to_check)} 個檔案")


def display_utf8_test():
    """顯示 UTF-8 測試輸出"""
    print_section("UTF-8 輸出測試")

    test_strings = [
        ("中文字符", "中文測試"),
        ("希臘字母", "α β γ δ ν μ ρ"),
        ("符號", "→ ← ↑ ↓ ≈ ≠ ± × ÷"),
        ("方框符號", "■ □ ◆ ◇ ● ○"),
        ("CFD 參數", "y+ < 1 | 1 < y+ < 30 | 30 < y+ < 300 | y+ > 300"),
    ]

    for category, text in test_strings:
        print(f"{category:10s}: {text}")


def suggest_setup():
    """建議設置步驟"""
    print_section("建議的設置步驟")

    if platform.system() == "Windows":
        print("🪟 Windows 系統")
        print("""
1. 使用 PowerShell:
   .\run_with_utf8.ps1
   pytest tests/ -v

2. 或使用批處理:
   run_with_utf8.bat pytest tests/ -v

3. 或手動設定:
   set PYTHONIOENCODING=utf-8
   chcp 65001
   pytest tests/
""")
    else:
        print("🐧 Linux / macOS 系統")
        print("""
1. 設定環境變數:
   export LANG=en_US.UTF-8
   export LC_ALL=en_US.UTF-8
   export PYTHONIOENCODING=utf-8

2. 運行測試:
   pytest tests/ -v
""")


def test_chinese_output():
    """測試中文輸出"""
    print_section("中文輸出測試")

    try:
        # 測試 print
        test_message = "✓ CFD y+ 計算器正在運行中..."
        print(test_message)

        # 測試編碼
        if sys.stdout.encoding and "utf" in sys.stdout.encoding.lower():
            print("✓ 標準輸出編碼: UTF-8")
        else:
            print(f"⚠ 標準輸出編碼: {sys.stdout.encoding}")

        return True
    except UnicodeEncodeError as e:
        print(f"✗ 編碼錯誤: {e}")
        return False


def main():
    """主函數"""
    print_header("CFD y+ 計算器 - UTF-8 快速設置指南")

    # 執行檢查
    check_python_encoding()
    check_environment_variables()
    check_files()
    display_utf8_test()
    test_chinese_output()
    suggest_setup()

    # 最後建議
    print_section("下一步行動")
    print("""
1. 查看詳細指南:
   閱讀 UTF8_SUPPORT.md 了解完整的配置說明

2. 運行測試:
   pytest tests/test_utf8_support.py -v

3. 運行應用程式:
   python cfd_yplus_calculator.py

4. 開發：
   pip install -e ".[dev,test]"
   pytest tests/ --cov=.
""")

    print_header("✓ 檢查完成！")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n退出...", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ 發生錯誤: {e}", file=sys.stderr)
        sys.exit(1)
