# Playwright Web Automation – Assignment Project

This repository contains a **Python-based web automation testing framework** built using **Playwright + Pytest**, following the **Page Object Model (POM)** design pattern.

The framework is designed to demonstrate **real-world QA automation practices**, focusing on clean structure, reusability, and scalability.

---

## 📂 Project Structure

Assignment/
│
├── locators/ # Centralized element locators (selectors)
│
├── pages/ # Page Object classes (page actions & behaviors)
│
├── tests/ # Test cases written using Pytest
│
├── reports/ # Test execution reports (HTML)
│
├── .idea/ # IDE configuration (optional, not required for execution)
│
├── pytest.ini # Pytest configuration (markers, settings)
│
└── requirements.txt # Python dependencies

---

## 🧠 Framework Overview

- **Playwright** – Fast, reliable browser automation
- **Pytest** – Test runner and assertion framework
- **Page Object Model (POM)** – Clear separation of test logic and UI actions
- **Locator abstraction** – Improves maintainability and readability
- **HTML reports** – Easy visibility of test execution results

---

## ⚙️ Prerequisites

- Python **3.9 or higher**
- pip
- Virtual environment (recommended)

---

## 🚀 Setup & Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd Assignment
2️⃣ Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate      # macOS / Linux
.venv\Scripts\activate         # Windows
3️⃣ Install dependencies
pip install -r requirements.txt
4️⃣ Install Playwright browsers
playwright install
▶️ Test Execution
Run all tests
pytest
Run tests with HTML report
pytest --html=reports/report.html --self-contained-html
📊 Reports
Test reports are generated inside the reports/ directory
Open report.html in a browser to view execution results
✅ Key Highlights
Clean and scalable automation framework
Industry-standard POM architecture
Easy to extend with new pages and tests
Ready for CI/CD integration
Suitable for real project and interview demonstration
🔮 Future Enhancements
GitHub Actions CI integration
Environment-based configuration (QA / Staging / Prod)
Parallel test execution
Dockerized test runs
👤 Author
Aditya
Senior QA / SDET
Focused on building scalable, maintainable automation frameworks using modern tools.
📌 Note
This project was created as part of an automation assignment and reflects best practices used in real-world QA automation projects.

---

### ✅ What this README achieves
- ✔ Professional
- ✔ Interview-ready
- ✔ LinkedIn-showcase friendly
- ✔ Clear for reviewers & teammates

If you want next:
- Add **GitHub Actions CI**
- Add **badges** (build, Playwright, Python)
- Make a **short LinkedIn post** explaining this project

Just say the word 👍
