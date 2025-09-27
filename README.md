# Arqiva UI Testing Framework

## 📋 Project Overview

A comprehensive UI testing framework for the Arqiva website (www.arqiva.com) using Python, Selenium, and pytest. This framework provides automated testing with detailed reporting, screenshot capture, and professional HTML reports.

## 🎯 Requirements Fulfilled

✅ **UI Testing**: Automated testing framework for www.arqiva.com  
✅ **Language**: Python with Selenium WebDriver  
✅ **Detailed README**: Complete setup and execution instructions  
✅ **Test Coverage**: Home page load, negative testing, navigation tabs, content validation  
✅ **Screenshots**: Full-page screenshots for each test scenario  
✅ **Professional Reporting**: HTML reports with visual verification

## 🚀 Features

- **Comprehensive Test Coverage**: 3 main test suites covering all requirements
- **Visual Verification**: Full-page screenshots for each test scenario
- **Professional HTML Reports**: Detailed reports with embedded screenshots
- **Robust Error Handling**: Graceful failure handling with fallback checks
- **Cross-browser Support**: Chrome WebDriver with automatic driver management
- **Responsive Design**: Tests work across different screen sizes

## 📦 Prerequisites

- **Python 3.8+** (Recommended: Python 3.9 or higher)
- **Git** (for cloning the repository)
- **Chrome Browser** (for Selenium WebDriver)

## 🛠️ Quick Start

### 1. Clone and Setup

```bash
# Clone the repository
git clone <your-repository-url>
cd ui-testing-arqiva

# Create and activate virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

# Run with HTML report

pytest --html=reports/report.html --self-contained-html


### 3. View Results

```bash
# Open HTML report (Windows)
start reports\report.html

# Open HTML report (macOS)
open reports/report.html

# Run with verbose output

pytest -v

# Run specific test file

pytest tests/test_arqiva_ui.py

# Run with minimal output

pytest --tb=short -q --html=reports/report.html --self-contained-html

````


# Open HTML report (Linux)
xdg-open reports/report.html
````

## 🧪 Test Structure

### Test Suites

#### 1. **test_home_page_load**

- Verifies home page loads correctly
- Checks page title contains "Arqiva"
- Validates main header text
- Takes full-page screenshot

#### 2. **test_element_not_present**

- Negative testing scenario
- Verifies non-existent elements are not present
- Demonstrates negative validation
- Takes screenshot as proof

#### 3. **test_main_tabs**

- Comprehensive navigation testing
- Tests all main website tabs with positive content validation:
  - **About**: Clicks "About Arqiva" → Verifies partnership text
  - **Media**: Clicks "Our Media Services" → Verifies "Our media services"
  - **Utilities**: Clicks "Managed sensors" → Verifies "Managed sensors"
  - **Satellite Data**: Clicks "Our satellite data services" → Verifies text
  - **Careers**: Clicks "Careers at Arqiva" → Verifies "Careers at Arqiva"
  - **News & Views**: Verifies "Latest news and views"
  - **Contact**: Verifies "Contact Arqiva"

## 📁 Project Structure

```
ui-testing-arqiva/
├── conftest.py                # Pytest configuration and hooks
├── requirements.txt           # Python dependencies
├── README.md                  # This documentation
├── tests/
│   └── test_arqiva_ui.py     # Main test file
├── reports/
│   └── report.html           # Generated HTML report
├── screenshots/              # Test screenshots
│   ├── home_page.png
│   ├── negative_test.png
│   ├── About.png
│   ├── Media.png
│   ├── Utilities.png
│   ├── Satellite_Data.png
│   ├── Careers.png
│   ├── News_&_Views.png
│   └── Contact.png
└── venv/                     # Virtual environment
```

## 📋 Dependencies

The project uses the following key packages:

- **pytest**: Testing framework
- **selenium**: Web browser automation
- **pytest-html**: HTML report generation
- **webdriver-manager**: Automatic ChromeDriver management

See `requirements.txt` for the complete list of dependencies.

## 📊 Test Reports

### HTML Report Features

- **Professional Layout**: Clean, centered design with modern styling
- **Screenshot Integration**: All screenshots embedded in the report
- **Test Details**: Comprehensive test information and results
- **User Instructions**: Clear guidance on viewing the report
- **Responsive Design**: Works on different screen sizes

### Report Sections

1. **Summary**: Test execution overview
2. **Instructions**: User guidance for viewing reports
3. **Test Results**: Detailed test information with screenshots
4. **Screenshots**: Visual verification of each test scenario

## 🔧 Configuration

### Browser Configuration

- **Chrome WebDriver**: Automatic driver management via webdriver-manager
- **Window Size**: Maximized for full-page screenshots
- **Headless Mode**: Can be enabled by modifying `conftest.py`

### Test Configuration (`conftest.py`)

- **Screenshot Quality**: Full-page screenshots with proper sizing
- **Wait Times**: 10-second timeouts for element visibility
- **Error Handling**: Graceful failure with fallback checks
- **Report Styling**: Custom CSS for professional appearance

## 🐛 Troubleshooting

### Common Issues

#### 1. ChromeDriver Issues

```bash
# The webdriver-manager handles driver updates automatically
# Just ensure Chrome browser is updated
```

#### 2. Permission Errors

```bash
# Ensure proper permissions for screenshots directory
chmod 755 screenshots/
```

#### 3. Virtual Environment Issues

```bash
# Recreate virtual environment
rm -rf venv
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

#### 4. Test Failures

- Check internet connection
- Verify Arqiva website is accessible
- Review test logs for specific error messages

### Debug Mode

```bash
# Run tests with debug output
pytest -v -s --tb=long

# Run single test with debug
pytest tests/test_arqiva_ui.py::test_home_page_load -v -s
```

## 📈 Success Indicators

- ✅ **All tests passed**: Complete test suite execution
- ✅ **Screenshots captured**: Visual verification available
- ✅ **HTML report generated**: Professional reporting
- ✅ **Navigation verified**: All main tabs tested
- ✅ **Content validation**: Positive checks completed

## 🔄 Continuous Integration

### GitHub Actions Example

```yaml
name: UI Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      - name: Run tests
        run: |
          pytest --html=reports/report.html --self-contained-html
      - name: Upload reports
        uses: actions/upload-artifact@v2
        with:
          name: test-reports
          path: reports/
```

## 📞 Support

For issues or questions:

1. **Check Troubleshooting Section**: Common solutions provided
2. **Review Test Logs**: Detailed error information available
3. **Verify Setup**: Ensure all dependencies are correctly installed
4. **Test Environment**: Verify Chrome browser and internet connectivity

## 📄 License

This project is created for testing purposes. Please ensure compliance with Arqiva's terms of service when running automated tests against their website.

---

**Created by**: UI Testing Framework  
**Last Updated**: 2024  
**Version**: 1.0.0
