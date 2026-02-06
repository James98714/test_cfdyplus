# Release Notes

## v1.0.0 - Initial Release (2026-02-06)

**Type**: Initial Release

### Overview
CFD y+ Calculator 項目首次發布，包含完整的計算功能和中文本地化支持。

### Features
- ✓ y+ 值計算核心功能
- ✓ 正體中文界面和文檔
- ✓ UTF-8 完整支持
- ✓ 完整的單元測試覆蓋
- ✓ Lint 檢查和代碼品質工具
- ✓ 自動化發布管道

### Technical Details
- Python 3.9+
- PySide6 GUI 框架
- Pytest 測試框架
- Ruff 代碼檢查
- Black 代碼格式化

### Installation
```bash
pip install cfd-yplus-calculator
```

OR

```bash
git clone https://github.com/James98714/test_cfdyplus.git
cd test_cfdyplus
pip install -r requirements.txt
```

### Getting Started
```bash
# Run the calculator
python cfd_yplus_calculator.py

# Run tests
pytest

# Run linting
ruff check .
black .
```

### Documentation
- See [README.md](README.md) for general information
- See [CLAUDE.md](CLAUDE.md) for release process documentation
- See [UTF8_SUPPORT.md](UTF8_SUPPORT.md) for UTF-8 configuration
- See [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) for technical details

### Known Issues
None at this time.

### Future Roadmap
- [ ] Batch calculation support
- [ ] CSV import/export functionality
- [ ] Advanced plotting features
- [ ] Performance optimizations
- [ ] Extended documentation

---

## Release Process

For detailed information about the automated release process, see [CLAUDE.md](CLAUDE.md).

This project uses [Semantic Versioning](https://semver.org/) and automated release management via PowerShell scripts.
