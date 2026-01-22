# UI Automation Testing Project (Selenium + PyTest)
### Project Overview

This project is a UI automation testing framework developed as part of a QA / Software Testing assignment.
It demonstrates automated functional and smoke testing of multiple real-world web applications using Selenium WebDriver, PyTest, and the Page Object Model (POM) design pattern.

The framework is designed to be scalable, configurable, and extensible, allowing multiple websites to be tested within a single project without creating separate test suites per site.

### Tested Websites

The following websites are covered by automated tests in this project:

1. AutomationExercise
https://automationexercise.com

   - Registration flow

   - Product search

   - Add to cart

   - Checkout (smoke)

2. ParaBank
https://parabank.parasoft.com

    - User registration
    - Login flow
    - Fund transfer

Some sites were intentionally excluded or partially implemented due to strong validation rules or unstable demo data.

### Project Structure
```
project-root/
│
├── pages/                     # Page Object Models
│   ├── automationexercise/
│   ├── parabank/
│   └── phptravels/
│
├── sites/                     # Test files grouped by site
│   ├── automationexercise/
│   ├── parabank/
│   └── phptravels/
│
├── utils/                     # Helpers and utilities
│   ├── ui_helpers.py           # waits, retries, scrolling, popups
│   ├── logger_config.py        # logging setup
│   └── config_loader.py        # site configuration
│
├── reports/
│   ├── html/                  # pytest-html reports
│   ├── screenshots/           # failure screenshots
│   └── logs/                  # execution logs
│
├── test_cases/                # Test case documentation
├── bugs/                      # Bug reports
│
├── conftest.py                # PyTest fixtures (browser, config)
├── pytest.ini                 # PyTest configuration & markers
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```
### Technologies Used

- Python 3.12
- Selenium WebDriver
- PyTest
- pytest-html (HTML reports)
- Chrome & Firefox browsers
- Page Object Model (POM)
- Explicit waits & retry mechanisms
- Logging & screenshots on failure

### Supported Browsers
Google Chrome

Mozilla Firefox

Browser selection can be controlled via configuration or command-line parameters.

### How to Run the Tests
1. Install dependencies
```bash
pip install -r requirements.txt
```
2️. Run all tests
```bash
pytest
```

3. Run tests for a specific site
```bash
pytest -m automationexercise
pytest -m parabank
pytest -m phptravels
```
4️. Run tests in a specific browser
```bash
pytest --browser=chrome
pytest --browser=firefox
```
5️. Generate HTML report
```bash
pytest --html=reports/html/report.html --self-contained-html
```
### Reports & Logs

HTML reports are generated in:
```
reports/html/
```

Screenshots are automatically saved on test failure:
```
reports/screenshots/
```

Execution logs are written to:
```
reports/logs/
```

Each failed test includes:

- Screenshot
- Stack trace
- Logged steps
- 
### Test Cases

All implemented tests have corresponding documented test cases written in English and stored in the test_cases/ directory.

Each test case includes:

- ID
- Title
- Preconditions
- Steps
- Expected result

### Bug Reports

Confirmed bugs discovered during test development are documented in the bugs/ directory using a standard bug report template:

- Bug ID
- Summary
- Priority
- Environment
- Steps to reproduce
- Actual result
- Expected result
- Attachments

### Known Limitations

Some demo websites contain dynamic UI elements (hover-based buttons, popups, ads).

Certain actions require scrolling or hover simulation to be automation-accessible.

Some flows (e.g., checkout) may require login and are treated as smoke checks only.

### Assignment Compliance

This project fulfills the assignment requirements by:

- Using Selenium + PyTest
- Applying Page Object Model
- Testing at least one site in depth
- Supporting multiple browsers
- Generating reports and logs
- Providing test cases and bug reports
- Being runnable via documented instructions

### Author

Student: Timur Kasymbekov SE-2303
Discipline: Software Engineering / Quality Assurance and Testing
Project Type: Educational / Assignment