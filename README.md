# Arqiva UI Testing Framework

## 📋 Project Overview

This project provides a comprehensive UI testing framework for the Arqiva website (www.arqiva.com) using Python, Selenium, and pytest. The framework includes automated tests that verify website functionality, navigation, and content validation with detailed reporting and screenshot capture.

## 🎯 Requirements Fulfilled

This project addresses the following requirements:

1. **UI Testing**: Automated testing framework for www.arqiva.com
2. **Language**: Python with Selenium WebDriver
3. **Detailed README**: Complete setup and execution instructions
4. **Test Coverage**:
   - Home page load verification
   - Negative testing (element not present)
   - Main navigation tabs testing
   - Positive content validation for each page
5. **Screenshots**: Full-page screenshots for each test scenario
6. **Professional Reporting**: HTML reports with visual verification

## 🚀 Features

- **Comprehensive Test Coverage**: 3 main test suites covering all requirements
- **Visual Verification**: Full-page screenshots for each test scenario
- **Professional HTML Reports**: Detailed reports with embedded screenshots
- **Robust Error Handling**: Graceful failure handling with fallback checks
- **Cross-browser Support**: Chrome WebDriver with automatic driver management
- **Responsive Design**: Tests work across different screen sizes

## 📦 Prerequisites

Before setting up the project, ensure you have the following installed:

- **Python 3.8+** (Recommended: Python 3.9 or higher)
- **Git** (for cloning the repository)
- **Chrome Browser** (for Selenium WebDriver)

## 🛠️ Environment Setup

### Step 1: Clone the Repository

```bash
# Clone the repository
git clone <your-repository-url>
cd ui-testing-arqiva
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt
```

### Step 4: Verify Installation

```bash
# Check if all packages are installed correctly
pip list
```

## 📋 Dependencies

The project uses the following key packages:

- **pytest**: Testing framework
- **selenium**: Web browser automation
- **pytest-html**: HTML report generation
- **webdriver-manager**: Automatic ChromeDriver management

See `requirements.txt` for the complete list of dependencies.

## 🧪 Test Structure

### Test Files

```
tests/
└── test_arqiva_ui.py          # Main test file
```

### Test Suites

1. **test_home_page_load**:

   - Verifies home page loads correctly
   - Checks page title contains "Arqiva"
   - Validates main header text
   - Takes full-page screenshot

2. **test_element_not_present**:

   - Negative testing scenario
   - Verifies non-existent elements are not present
   - Demonstrates negative validation
   - Takes screenshot as proof

3. **test_main_tabs**:
   - Comprehensive navigation testing
   - Tests all main website tabs
   - Positive content validation for each page
   - Special handling for key pages:
     - About: Clicks "About Arqiva" → Verifies partnership text
     - Media: Clicks "Our Media Services" → Verifies "Our media services"
     - Utilities: Clicks "Managed sensors" → Verifies "Managed sensors"
     - Satellite Data: Clicks "Our satellite data services" → Verifies text
     - Careers: Clicks "Careers at Arqiva" → Verifies "Careers at Arqiva"
     - News & Views: Verifies "Latest news and views"
     - Contact: Verifies "Contact Arqiva"

## 🚀 Running Tests

# Activate virtual environment (macOS/Linux)

source venv/bin/activate

# Upgrade pip

pip install --upgrade pip

# Install dependencies (force reinstall to avoid conflicts)

pip install -r requirements.txt --force-reinstall

### Basic Test Execution

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test
pytest tests/test_arqiva_ui.py::test_home_page_load -v
```

### Generate HTML Report

```bash
# Run tests with HTML report
pytest --html=reports/report.html --self-contained-html

# Run with reduced output and HTML report
pytest --tb=short -q --html=reports/report.html --self-contained-html
```

### Advanced Options

```bash
# Run with specific markers (if defined)
pytest -m smoke

# Run with parallel execution (if pytest-xdist is installed)
pytest -n auto

# Run with coverage report
pytest --cov=tests
```

## 📊 Test Reports

### HTML Report Features

- **Professional Layout**: Clean, centered design with modern styling
- **Screenshot Integration**: All screenshots embedded in the report
- **Test Details**: Comprehensive test information and results
- **User Instructions**: Clear guidance on viewing the report
- **Responsive Design**: Works on different screen sizes

### Report Location

```
reports/
└── report.html                 # Generated HTML report
```

### Screenshots

```
screenshots/
├── home_page.png              # Home page screenshot
├── negative_test.png          # Negative test screenshot
├── About.png                  # About page screenshot
├── Media.png                  # Media page screenshot
├── Utilities.png              # Utilities page screenshot
├── Satellite_Data.png         # Satellite Data screenshot
├── Careers.png                # Careers page screenshot
├── News_&_Views.png           # News & Views screenshot
└── Contact.png                # Contact page screenshot
```

## 🔧 Configuration

### Browser Configuration

The tests use Chrome WebDriver with the following settings:

- **Headless Mode**: Can be enabled by modifying `conftest.py`
- **Window Size**: Maximized for full-page screenshots
- **Automatic Driver Management**: Uses webdriver-manager for ChromeDriver

### Test Configuration

Key configuration options in `conftest.py`:

- **Screenshot Quality**: Full-page screenshots with proper sizing
- **Wait Times**: 10-second timeouts for element visibility
- **Error Handling**: Graceful failure with fallback checks
- **Report Styling**: Custom CSS for professional appearance

## 📁 Project Structure

```
ui-testing-arqiva/
├── conftest.py                 # Pytest configuration and hooks
├── requirements.txt            # Python dependencies
├── README.md                   # This documentation
├── tests/
│   └── test_arqiva_ui.py       # Main test file
├── reports/
│   └── report.html             # Generated HTML report
├── screenshots/                # Test screenshots
│   ├── home_page.png
│   ├── negative_test.png
│   ├── About.png
│   ├── Media.png
│   ├── Utilities.png
│   ├── Satellite_Data.png
│   ├── Careers.png
│   ├── News_&_Views.png
│   └── Contact.png
└── venv/                       # Virtual environment (created during setup)
```

## 🐛 Troubleshooting

### Common Issues

1. **ChromeDriver Issues**:

   ```bash
   # Update Chrome browser
   # The webdriver-manager will handle driver updates automatically
   ```

2. **Permission Errors**:

   ```bash
   # Ensure proper permissions for screenshots directory
   chmod 755 screenshots/
   ```

3. **Virtual Environment Issues**:

   ```bash
   # Recreate virtual environment
   rm -rf venv
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Test Failures**:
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

## 📈 Test Results Interpretation

### Success Indicators

- ✅ **All tests passed**: Complete test suite execution
- ✅ **Screenshots captured**: Visual verification available
- ✅ **HTML report generated**: Professional reporting
- ✅ **Navigation verified**: All main tabs tested
- ✅ **Content validation**: Positive checks completed

### Report Sections

1. **Summary**: Test execution overview
2. **Instructions**: User guidance for viewing reports
3. **Test Results**: Detailed test information with screenshots
4. **Screenshots**: Visual verification of each test scenario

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

## 🎯 Deliverables Summary

✅ **Repository**: Complete project with documentation  
✅ **Documentation**: Comprehensive README with setup instructions  
✅ **Test Reports**: Professional HTML reports with screenshots  
✅ **Test Coverage**: All required scenarios implemented  
✅ **Visual Verification**: Screenshots for each test scenario  
✅ **Professional Quality**: Production-ready testing framework

---

**Created by**: UI Testing Framework  
**Last Updated**: 2024  
**Version**: 1.0.0
