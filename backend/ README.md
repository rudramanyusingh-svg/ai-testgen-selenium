# AI TestGen Selenium POC

Python backend + Selenium-based test generation framework, designed to work nicely with **Cursor AI** as your IDE/AI partner.

## 1. Prerequisites (Mac)

- Python 3.10+ (`python3 --version`)
- pip (Python package manager)
- Google Chrome (or Chromium) installed
- Internet access for installing Selenium & dependencies

Selenium 4 uses **Selenium Manager**, so you **do not** need to manually install ChromeDriver.

## 2. Setup

From the project root:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate  # on macOS / Linux
pip install -r requirements.txt
