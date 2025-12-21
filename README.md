# 🎨 Sum Calculator

A colorful Python terminal app to calculate the sum of numbers from 1 to n, with input validation and stylish output using `colorama`. Perfect for beginners and anyone who loves interactive terminal apps!

---

## 🎯 Project Goal

This is a public repository created for **learning Python**, practicing **clean code (PEP 8)**, and making **first open-source contributions**.

The main goal of this project is to demonstrate:
- Writing clean and readable Python code
- Input validation and user interaction
- Using terminal styling with `colorama.`
- Structuring a professional GitHub repository

## ✨ Features

- ✅ Handles decimal numbers (rounds to nearest integer)  
- ✅ Validates input and ensures the number is positive  
- ✅ Colorful and styled terminal output  
- ✅ Beginner-friendly and easy to extend  
- ✅ Works on any system with Python 3.x  

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/username/sum_calculator.git
cd sum_calculator

### 2. Install Dependencies
```bash
pip install colorama
pip install -r requirements.txt

# 📂 Project Structure

sum_calculator/
├── 📘 .github/                    # تنظیمات GitHub
│   ├── workflows/                # GitHub Actions
│   │   ├── ci.yml               # Continuous Integration
│   │   ├── cd.yml               # Continuous Deployment
│   │   ├── release.yml          # انتشار خودکار
│   │   └── security.yml         # اسکن امنیتی
│   ├── ISSUE_TEMPLATE/
│   │   ├── 🐛_bug_report.md     # تمپلیت گزارش باگ
│   │   ├── 🚀_feature_request.md # تمپلیت درخواست ویژگی
│   │   └── 📚_documentation.md  # تمپلیت مستندات
│   ├── PULL_REQUEST_TEMPLATE.md  # تمپلیت Pull Request
│   └── CODEOWNERS               # مالکان کد
│
├── 📘 docs/                      # مستندات جامع
│   ├── 📄 getting_started.md     # راهنمای شروع
│   ├── 📄 api_documentation.md   # مستندات API
│   ├── 📄 architecture.md        # معماری پروژه
│   ├── 📄 contributing.md        # راهنمای مشارکت
│   ├── 📄 code_of_conduct.md     # قوانین رفتاری
│   ├── 📄 changelog.md           # تاریخچه تغییرات
│   ├── 📄 roadmap.md             # نقشه راه پروژه
│   ├── 📁 tutorials/             # آموزش‌های گام به گام
│   │   ├── 📄 beginner_guide.md
│   │   ├── 📄 advanced_features.md
│   │   └── 📄 deployment_guide.md
│   ├── 📁 api/                   # مستندات API
│   │   ├── 📄 endpoints.md
│   │   └── 📄 examples.md
│   ├── 📁 images/                # تصاویر مستندات
│   │   ├── 🖼️ architecture.png
│   │   ├── 🖼️ flowchart.png
│   │   └── 🖼️ screenshot.png
│   └── 📁 translations/          # ترجمه‌های مستندات
│       └── 📄 README_fa.md       # فارسی
│
├── 📘 src/                       # کد منبع اصلی
│   ├── 📁 sum_calculator/        # پکیج اصلی
│   │   ├── __init__.py          # Initialization
│   │   ├── __version__.py       # Version information
│   │   ├── __main__.py          # Entry point for -m flag
│   │   ├── core.py              # منطق اصلی محاسبات
│   │   │   ├── gaussian_formula()
│   │   │   ├── iterative_sum()
│   │   │   ├── recursive_sum()
│   │   │   └── range_sum()
│   │   ├── validation.py        # اعتبارسنجی ورودی
│   │   │   ├── validate_number()
│   │   │   ├── validate_range()
│   │   │   ├── sanitize_input()
│   │   │   └── parse_arguments()
│   │   ├── ui/                  # رابط کاربری
│   │   │   ├── cli.py           # Command Line Interface
│   │   │   ├── colors.py        # مدیریت رنگ‌ها
│   │   │   ├── prompts.py       # Promptهای تعاملی
│   │   │   └── progress.py      # نمایش پیشرفت
│   │   ├── utils/               # ابزارهای کمکی
│   │   │   ├── file_utils.py    # کار با فایل
│   │   │   ├── math_utils.py    # توابع ریاضی
│   │   │   ├── string_utils.py  # کار با رشته‌ها
│   │   │   └── time_utils.py    # مدیریت زمان
│   │   ├── models/              # مدل‌های داده
│   │   │   ├── calculation.py   # مدل محاسبه
│   │   │   ├── history.py       # مدل تاریخچه
│   │   │   └── settings.py      # مدل تنظیمات
│   │   ├── exporters/           # سیستم export
│   │   │   ├── json_exporter.py
│   │   │   ├── csv_exporter.py
│   │   │   ├── txt_exporter.py
│   │   │   └── markdown_exporter.py
│   │   ├── algorithms/          # الگوریتم‌های مختلف
│   │   │   ├── gaussian.py      # فرمول گاوس
│   │   │   ├── iterative.py     # حلقه تکراری
│   │   │   ├── recursive.py     # بازگشتی
│   │   │   └── benchmark.py     # بنچمارک
│   │   └── config/              # پیکربندی
│   │       ├── settings.py      # تنظیمات برنامه
│   │       ├── constants.py     # ثابت‌ها
│   │       └── logger.py        # لاگینگ
│   │
│   ├── 📁 tests/                # تست‌های پکیج
│   │   ├── __init__.py
│   │   ├── test_core.py
│   │   ├── test_validation.py
│   │   ├── test_ui.py
│   │   ├── test_exporters.py
│   │   ├── test_algorithms.py
│   │   ├── conftest.py         # Fixtures پیکربندی
│   │   └── test_integration.py # تست یکپارچگی
│   │
│   └── 📁 scripts/              # اسکریپت‌های کمکی
│       ├── install.sh          # نصب پروژه
│       ├── build.sh            # ساخت پکیج
│       ├── deploy.sh           # استقرار
│       └── benchmark.sh        # بنچمارک
│
├── 📘 tests/                    # تست‌های خارج از پکیج
│   ├── 📁 unit/                # تست واحد
│   │   ├── test_basic.py
│   │   ├── test_edge_cases.py
│   │   └── test_performance.py
│   ├── 📁 integration/         # تست یکپارچگی
│   │   ├── test_cli.py
│   │   ├── test_export.py
│   │   └── test_import.py
│   ├── 📁 e2e/                 # End-to-End
│   │   ├── test_user_flow.py
│   │   └── test_error_handling.py
│   └── 📁 fixtures/            # داده‌های تست
│       ├── sample_data.json
│       ├── test_config.yaml
│       └── expected_outputs/
│
├── 📘 examples/                 # مثال‌های کاربردی
│   ├── 📄 basic_usage.py       # استفاده پایه
│   ├── 📄 advanced_usage.py    # استفاده پیشرفته
│   ├── 📄 cli_examples.sh      # مثال‌های خط فرمان
│   ├── 📄 api_example.py       # مثال API
│   ├── 📄 export_example.py    # مثال export
│   └── 📄 custom_integration.py # یکپارچه‌سازی سفارشی
│
├── 📘 config/                   # فایل‌های پیکربندی
│   ├── 📄 settings.yaml        # تنظیمات اصلی
│   ├── 📄 logging.yaml         # تنظیمات لاگ
│   ├── 📄 development.yaml     # تنظیمات توسعه
│   ├── 📄 production.yaml      # تنظیمات production
│   └── 📄 testing.yaml         # تنظیمات تست
│
├── 📘 data/                     # داده‌های پروژه
│   ├── 📁 input/               # داده‌های ورودی
│   │   ├── sample_numbers.txt
│   │   └── test_cases.csv
│   ├── 📁 output/              # داده‌های خروجی
│   │   ├── exports/
│   │   ├── logs/
│   │   └── reports/
│   └── 📁 cache/               # کش
│       ├── calculations/
│       └── benchmarks/
│
├── 📘 notebooks/                # Jupyter Notebooks
│   ├── 📄 analysis.ipynb       # تحلیل داده
│   ├── 📄 visualization.ipynb  # مصورسازی
│   ├── 📄 algorithm_comparison.ipynb # مقایسه الگوریتم
│   └── 📄 tutorial.ipynb       # آموزش تعاملی
│
├── 📘 hooks/                    # Git hooks
│   ├── pre-commit              # قبل از commit
│   ├── pre-push                # قبل از push
│   └── commit-msg              # اعتبارسنجی commit message
│
├── 📘 .vscode/                  # تنظیمات VS Code
│   ├── settings.json
│   ├── extensions.json
│   └── launch.json
│
├── 📘 .idea/                    # تنظیمات PyCharm
│   ├── workspace.xml
│   ├── modules.xml
│   └── vcs.xml
│
├── 📄 main.py                   # نقطه ورود اصلی
├── 📄 cli.py                    # رابط خط فرمان
├── 📄 requirements.txt          # وابستگی‌ها (پایین‌سطح)
├── 📄 pyproject.toml           # پیکربندی مدرن (پیشنهادی)
├── 📄 setup.py                  # پیکربندی قدیمی
├── 📄 setup.cfg                 # پیکربندی setuptools
├── 📄 MANIFEST.in               # فایل‌های شامل پکیج
├── 📄 Dockerfile                # برای containerization
├── 📄 docker-compose.yml       # Docker Compose
├── 📄 .env.example              # متغیرهای محیطی نمونه
├── 📄 .pre-commit-config.yaml  # پیکربندی pre-commit
├── 📄 README.md                 # مستندات اصلی
├── 📄 CONTRIBUTING.md          # راهنمای مشارکت
├── 📄 CODE_OF_CONDUCT.md       # قوانین رفتاری
├── 📄 CHANGELOG.md             # تاریخچه تغییرات
├── 📄 LICENSE                  # مجوز پروژه
├── 📄 .gitignore               # فایل ignore (کامل زیر)
├── 📄 .editorconfig            # تنظیمات editor
└── 📄 .python-version          # نسخه پایتون مورد نیاز

> This section shows the main files and folders of the project.  

# ⚙️ .gitignore
This project includes a .gitignore file to exclude unnecessary files and folders from Git tracking.
It helps keep the repository clean and avoids committing temporary files, bytecode, virtual environments, or IDE configurations.
# Byte-compiled / optimized / DLL files


# Virtual environment
.venv/
venv/

# IDEs
.vscode/
.idea/

# Logs and temporary files
*.log
*.tmp

# OS files
.DS_Store
Thumbs.db




