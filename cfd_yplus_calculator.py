# -*- coding: utf-8 -*-
"""CFD y+ 計算器 - 正體中文版本"""

import sys
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QGroupBox,
    QGridLayout,
)
from PySide6.QtGui import QFont


class YPlusCalculator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CFD y+ 計算器")
        self.setGeometry(100, 100, 600, 500)
        self.init_ui()

    def init_ui(self):
        """初始化使用者介面"""
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout()

        # 標題
        title_label = QLabel("CFD y+ 計算器")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        main_layout.addWidget(title_label)

        # 輸入參數區塊
        input_group = QGroupBox("輸入參數")
        input_layout = QGridLayout()

        # 摩擦速度 (u*)
        input_layout.addWidget(QLabel("摩擦速度 u* (m/s):"), 0, 0)
        self.u_star_input = QLineEdit()
        self.u_star_input.setPlaceholderText("例如: 0.5")
        input_layout.addWidget(self.u_star_input, 0, 1)

        # 第一層網格高度 (y)
        input_layout.addWidget(QLabel("第一層網格高度 y (m):"), 1, 0)
        self.y_input = QLineEdit()
        self.y_input.setPlaceholderText("例如: 0.0001")
        input_layout.addWidget(self.y_input, 1, 1)

        # 運動粘度 (ν)
        input_layout.addWidget(QLabel("運動粘度 ν (m²/s):"), 2, 0)
        self.nu_input = QLineEdit()
        self.nu_input.setPlaceholderText("例如: 1e-5")
        input_layout.addWidget(self.nu_input, 2, 1)

        # 或者使用動粘度和密度
        input_layout.addWidget(QLabel("--- 或使用動粘度與密度 ---"), 3, 0, 1, 2)

        # 動粘度 (μ)
        input_layout.addWidget(QLabel("動粘度 μ (Pa·s):"), 4, 0)
        self.mu_input = QLineEdit()
        self.mu_input.setPlaceholderText("例如: 1e-3")
        input_layout.addWidget(self.mu_input, 4, 1)

        # 密度 (ρ)
        input_layout.addWidget(QLabel("密度 ρ (kg/m³):"), 5, 0)
        self.rho_input = QLineEdit()
        self.rho_input.setPlaceholderText("例如: 1000")
        input_layout.addWidget(self.rho_input, 5, 1)

        input_group.setLayout(input_layout)
        main_layout.addWidget(input_group)

        # 按鈕區塊
        button_layout = QHBoxLayout()

        self.calculate_btn = QPushButton("計算 y+")
        self.calculate_btn.clicked.connect(self.calculate_yplus)
        button_layout.addWidget(self.calculate_btn)

        self.clear_btn = QPushButton("清除")
        self.clear_btn.clicked.connect(self.clear_fields)
        button_layout.addWidget(self.clear_btn)

        main_layout.addLayout(button_layout)

        # 結果區塊
        result_group = QGroupBox("計算結果")
        result_layout = QVBoxLayout()

        self.result_display = QTextEdit()
        self.result_display.setReadOnly(True)
        self.result_display.setMaximumHeight(150)
        result_layout.addWidget(self.result_display)

        result_group.setLayout(result_layout)
        main_layout.addWidget(result_group)

        main_layout.addStretch()
        main_widget.setLayout(main_layout)

    def calculate_yplus(self):
        """計算 y+ 值"""
        try:
            # 嘗試使用直接輸入的方法 (u*, y, ν)
            u_star_str = self.u_star_input.text().strip()
            y_str = self.y_input.text().strip()
            nu_str = self.nu_input.text().strip()

            if u_star_str and y_str and nu_str:
                u_star = float(u_star_str)
                y = float(y_str)
                nu = float(nu_str)
            else:
                # 使用動粘度和密度計算運動粘度
                mu_str = self.mu_input.text().strip()
                rho_str = self.rho_input.text().strip()

                if not (mu_str and rho_str):
                    raise ValueError("請輸入必要的參數")

                if not u_star_str or not y_str:
                    raise ValueError("請輸入摩擦速度和第一層網格高度")

                u_star = float(u_star_str)
                y = float(y_str)
                mu = float(mu_str)
                rho = float(rho_str)
                nu = mu / rho  # 運動粘度 = 動粘度 / 密度

            # 計算 y+
            # y+ = (u* * y) / ν
            yplus = (u_star * y) / nu

            # 顯示結果
            result_text = f"""
計算結果：
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
摩擦速度 u*:             {u_star:.6e} m/s
第一層網格高度 y:       {y:.6e} m
運動粘度 ν:             {nu:.6e} m²/s

y+ = (u* × y) / ν
y+ = ({u_star:.6e} × {y:.6e}) / {nu:.6e}

y+ = {yplus:.4f}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

網格級別建議：
• y+ < 1:        適用於精確的邊界層分析
• 1 < y+ < 30:   適用於層流邊界層
• 30 < y+ < 300: 過渡區域
• y+ > 300:      適用於牆面法則
            """
            self.result_display.setText(result_text)

        except ValueError as e:
            self.result_display.setText(
                f"❌ 輸入錯誤：{str(e)}\n\n請確保所有必要欄位都已填入有效的數字。"
            )
        except ZeroDivisionError:
            self.result_display.setText("❌ 錯誤：運動粘度不能為零")
        except Exception as e:
            self.result_display.setText(f"❌ 計算錯誤：{str(e)}")

    def clear_fields(self):
        """清除所有輸入欄位和結果"""
        self.u_star_input.clear()
        self.y_input.clear()
        self.nu_input.clear()
        self.mu_input.clear()
        self.rho_input.clear()
        self.result_display.clear()


def main():
    app = QApplication(sys.argv)
    calculator = YPlusCalculator()
    calculator.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
