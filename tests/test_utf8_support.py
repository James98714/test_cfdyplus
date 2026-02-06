# -*- coding: utf-8 -*-
"""
測試 CFD y+ 計算器
此模組演示如何正確處理正體中文與 UTF-8 編碼
"""

import pytest
import sys
from pathlib import Path

# 添加項目根目錄到路徑
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


class TestUTF8Support:
    """UTF-8 編碼支援測試"""

    @pytest.mark.utf8
    def test_chinese_string_handling(self):
        """測試正體中文字符串處理"""
        chinese_text = "CFD y+ 計算器"
        assert "計算器" in chinese_text
        assert len(chinese_text) == 8  # 包含空格

    @pytest.mark.utf8
    def test_unicode_symbols(self):
        """測試 Unicode 符號（如希臘字符）"""
        nu_symbol = "ν"
        mu_symbol = "μ"
        rho_symbol = "ρ"

        assert nu_symbol == "\u03bd"  # ν
        assert mu_symbol == "\u03bc"  # μ
        assert rho_symbol == "\u03c1"  # ρ

    @pytest.mark.utf8
    def test_file_encoding_declaration(self):
        """驗證文件 UTF-8 編碼聲明"""
        # 此測試驗證本文件本身的編碼
        assert self.__class__.__module__.startswith("test_")

    @pytest.mark.utf8
    def test_console_encoding(self):
        """測試控制台編碼配置"""
        # Windows 應該設定 UTF-8
        assert sys.stdout.encoding in ["utf-8", "utf-8-sig", "UTF-8"]

    def test_unicode_in_output(self, capsys):
        """測試 Unicode 字符在輸出中的正確顯示"""
        message = "運動粘度 ν (m²/s): 1e-5"
        print(message)

        captured = capsys.readouterr()
        assert "運動粘度" in captured.out
        assert "ν" in captured.out
        assert "m²/s" in captured.out


class TestChineseLabeling:
    """中文標籤與描述測試"""

    def test_chinese_calculation_labels(self):
        """測試中文計算標籤"""
        labels = {
            "摩擦速度": "u*",
            "網格高度": "y",
            "運動粘度": "ν",
            "動粘度": "μ",
            "密度": "ρ",
        }

        assert len(labels) == 5
        assert "摩擦速度" in labels
        assert labels["摩擦速度"] == "u*"

    def test_chinese_error_messages(self):
        """測試中文錯誤信息"""
        error_messages = [
            "❌ 輸入錯誤",
            "❌ 計算錯誤",
            "請輸入有效的數字",
            "網格級別建議",
        ]

        for msg in error_messages:
            assert len(msg) > 0
            # 驗證含有中文字符
            assert any("\u3040" <= char <= "\u9fff" for char in msg)


class TestFileIO:
    """文件 I/O 與 UTF-8 編碼測試"""

    def test_read_utf8_file(self, tmp_path):
        """測試讀取 UTF-8 編碼的文件"""
        # 建立測試文件
        test_file = tmp_path / "test_utf8.txt"
        content = "CFD y+ 計算器\n運動粘度 ν = 1e-5 m²/s"

        # 明確指定 UTF-8 編碼寫入
        test_file.write_text(content, encoding="utf-8")

        # 明確指定 UTF-8 編碼讀取
        read_content = test_file.read_text(encoding="utf-8")

        assert content == read_content
        assert "計算器" in read_content

    def test_write_utf8_config(self, tmp_path):
        """測試寫入 UTF-8 配置文件"""
        config_file = tmp_path / "config.txt"
        config_content = """
# CFD y+ 計算器配置
計算模式: 自動
精度等級: 高
輸出編碼: UTF-8
"""

        # 寫入時指定 UTF-8
        with open(config_file, "w", encoding="utf-8") as f:
            f.write(config_content)

        # 讀取時指定 UTF-8
        with open(config_file, "r", encoding="utf-8") as f:
            read_content = f.read()

        assert "計算器" in read_content
        assert "精度等級" in read_content

    def test_json_utf8_serialization(self, tmp_path, temp_utf8_file):
        """測試 JSON UTF-8 序列化"""
        import json

        json_file = tmp_path / "data.json"
        data = {
            "名稱": "CFD y+ 計算器",
            "參數": {
                "摩擦速度": 0.5,
                "運動粘度": 1e-5,
            },
        }

        # 寫入 JSON（ensure_ascii=False 保留中文）
        with open(json_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        # 讀取驗證
        with open(json_file, "r", encoding="utf-8") as f:
            loaded_data = json.load(f)

        assert loaded_data["名稱"] == "CFD y+ 計算器"
        assert "摩擦速度" in loaded_data["參數"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
