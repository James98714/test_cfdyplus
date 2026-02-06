# -*- coding: utf-8 -*-
"""
Pytest 配置文件 - 確保 UTF-8 編碼正確處理
"""

import ctypes
import os
import sys
from pathlib import Path

import pytest

# 將項目根目錄添加到 Python 路徑
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 強制 UTF-8 編碼
if sys.platform == "win32":
    # Windows 系統 - 設定控制台代碼頁為 UTF-8
    # 設定環境變數
    os.environ["PYTHONIOENCODING"] = "utf-8"

    # 嘗試設定 Windows 控制台代碼頁（可選）
    try:
        ctypes.windll.kernel32.SetConsoleCP(65001)  # CP_UTF8 = 65001
        ctypes.windll.kernel32.SetConsoleOutputCP(65001)
    except Exception:
        pass  # 如果失敗，繼續執行

else:
    # Linux/macOS 系統
    os.environ["LANG"] = "en_US.UTF-8"
    os.environ["LC_ALL"] = "en_US.UTF-8"
    os.environ["PYTHONIOENCODING"] = "utf-8"


def pytest_configure(config):
    """Pytest 配置鉤子 - 在開始測試前執行"""
    # 確定標準輸出編碼為 UTF-8
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")

    # 添加自定義標記
    config.addinivalue_line(
        "markers", "slow: marks tests as slow (deselect with '-m \"not slow\"')"
    )
    config.addinivalue_line("markers", "integration: marks tests as integration tests")
    config.addinivalue_line(
        "markers", "utf8: marks tests that specifically test UTF-8 encoding"
    )


@pytest.fixture(scope="session")
def encoding_info():
    """提供編碼資訊的 fixture"""
    return {
        "file_encoding": "utf-8",
        "stdout_encoding": sys.stdout.encoding,
        "stderr_encoding": sys.stderr.encoding,
        "filesystem_encoding": sys.getfilesystemencoding(),
        "default_encoding": sys.getdefaultencoding(),
    }


@pytest.fixture
def temp_utf8_file(tmp_path):
    """建立暫時 UTF-8 編碼的文件 fixture"""

    def _create_file(filename: str, content: str):
        file_path = tmp_path / filename
        # 明確指定 UTF-8 編碼寫入
        file_path.write_text(content, encoding="utf-8")
        return file_path

    return _create_file
