# my-python-project

开源软件开发 实验六：GitHub Actions 自动化单元测试

## 项目结构

```
my-python-project/
├── .github/workflows/ci.yml   # GitHub Actions 工作流
├── calculator.py              # 被测模块
├── test_calculator.py         # pytest 单元测试
├── requirements.txt           # 依赖（pytest）
└── .gitignore
```

## 本地运行测试

```bash
pip install -r requirements.txt
python -m pytest -v
```

每次 push 或发起 pull request 时，GitHub Actions 会在 ubuntu-latest + Python 3.11 环境下自动安装依赖并运行 pytest。