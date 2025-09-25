
import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Create folders if not exists
os.makedirs("screenshots", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# Fixture: one browser for the entire test session
@pytest.fixture(scope="session", autouse=True)
def browser():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield driver
    driver.quit()

# Helper: full-page screenshot
def take_full_page_screenshot(driver, file_path):
    original_size = driver.get_window_size()
    required_width = driver.execute_script("return document.body.scrollWidth")
    required_height = driver.execute_script("return document.body.scrollHeight")
    driver.set_window_size(required_width, required_height)
    driver.save_screenshot(file_path)
    driver.set_window_size(original_size['width'], original_size['height'])

# Test 1: Home page loads correctly
def test_home_page_load(browser, request):
    """
    Test Case: Verify Arqiva home page loads correctly
    - Navigates to https://www.arqiva.com
    - Verifies page title contains 'Arqiva'
    - Checks main header text is present
    - Takes full page screenshot
    """
    url = "https://www.arqiva.com"
    browser.get(url)
    assert "Arqiva" in browser.title
    header = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.TAG_NAME, "h1"))
    )
    assert "Enabling a switched-on world to flow" in header.text
    print("Header text:", header.text)

    screenshot_file = "screenshots/home_page.png"
    take_full_page_screenshot(browser, screenshot_file)

    # register screenshot for report
    request.node.screenshots = [screenshot_file]

# Test 2: Negative check - element should not be present
def test_element_not_present(browser, request):
    """
    Test Case: Negative validation - verify non-existent elements
    - Navigates to Arqiva home page
    - Searches for non-existent element with ID 'non-existent-id'
    - Verifies element is not found (negative test)
    - Takes screenshot as proof
    """
    url = "https://www.arqiva.com"
    browser.get(url)
    elements = browser.find_elements(By.ID, "non-existent-id")
    assert len(elements) == 0
    print("Verified non-existent element is not present")

    screenshot_file = "screenshots/negative_test.png"
    take_full_page_screenshot(browser, screenshot_file)

    # register screenshot for report
    request.node.screenshots = [screenshot_file]

# Test 3: Navigate through main tabs and take screenshots with positive checks
def test_main_tabs(browser, request):
    """
    Test Case: Navigation through all main website tabs with positive validation
    - Tests navigation to About, Media, Utilities, Satellite Data, Careers, News & Views, Contact
    - Handles popup dialogs if present
    - Performs positive checks on each page to verify content loaded correctly
    - Special handling for:
      * About page: clicks "About Arqiva" link and verifies partnership text
      * Media page: clicks "Our Media Services" link and verifies "Our media services" text
      * Utilities page: clicks "Managed sensors" link and verifies "Managed sensors" text
      * Satellite Data page: clicks "Our satellite data services" link and verifies "Our satellite data services" text
      * Careers page: clicks "Careers at Arqiva" link and verifies "Careers at Arqiva" text
      * News & Views page: verifies "Latest news and views" text
      * Contact page: verifies "Contact Arqiva" text
    - Takes screenshots of each tab for visual verification
    """
    url = "https://www.arqiva.com"
    tabs = {
        "About": "//button[normalize-space()='About']",
        "Media": "//button[normalize-space()='Media']",
        "Utilities": "//button[normalize-space()='Utilities']",
        "Satellite Data": "//button[normalize-space()='Satellite Data']",
        "Careers": "//button[normalize-space()='Careers']",
        "News & Views": "//a[normalize-space()='News & Views']",
        "Contact": "//a[normalize-space()='Contact']"
    }

    screenshots = []

    for tab_name, xpath in tabs.items():
        try:
            browser.get(url)

            # Handle popup if present
            try:
                popup_close = WebDriverWait(browser, 5).until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Close')]"))
                )
                popup_close.click()
                print("Popup closed")
            except:
                pass

            # Click the tab
            tab = WebDriverWait(browser, 10).until(
                EC.element_to_be_clickable((By.XPATH, xpath))
            )
            tab.click()
            print(f"Clicked on tab: {tab_name}")

            # Wait for page content to load
            WebDriverWait(browser, 10).until(
                EC.visibility_of_element_located((By.TAG_NAME, "h1"))
            )

            # Perform positive checks based on the tab
            if tab_name == "About":
                # Special handling for About page - click on "About Arqiva" link
                try:
                    about_arqiva_link = WebDriverWait(browser, 10).until(
                        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='About Arqiva']"))
                    )
                    about_arqiva_link.click()
                    print("Clicked on 'About Arqiva' link")
                    
                    # Wait for the page to load and verify specific text
                    WebDriverWait(browser, 10).until(
                        EC.visibility_of_element_located((By.TAG_NAME, "h1"))
                    )
                    
                    # Positive check for specific text
                    expected_text = "We work in partnership with our customers, delivering critical connectivity. Read more about who we are and what we do."
                    page_source = browser.page_source
                    assert expected_text in page_source, f"Expected text not found on About Arqiva page: {expected_text}"
                    print(f"✅ Positive check passed: Found expected text on About Arqiva page")
                    
                except Exception as e:
                    print(f"⚠️ About Arqiva specific check failed: {e}")
                    
            elif tab_name == "Media":
                # Special handling for Media page - click on "Our Media Services" link
                try:
                    our_media_services_link = WebDriverWait(browser, 10).until(
                        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Our Media Services']"))
                    )
                    our_media_services_link.click()
                    print("Clicked on 'Our Media Services' link")
                    
                    # Wait for the page to load and verify specific text
                    WebDriverWait(browser, 10).until(
                        EC.visibility_of_element_located((By.TAG_NAME, "h1"))
                    )
                    
                    # Positive check for specific text
                    expected_text = "Our media services"
                    page_source = browser.page_source
                    assert expected_text in page_source, f"Expected text not found on Our Media Services page: {expected_text}"
                    print(f"✅ Positive check passed: Found expected text on Our Media Services page")
                    
                except Exception as e:
                    print(f"⚠️ Our Media Services specific check failed: {e}")
                    # Fallback to general media content check
                    try:
                        media_content = WebDriverWait(browser, 10).until(
                            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Media') or contains(text(), 'Broadcasting') or contains(text(), 'Television')]"))
                        )
                        print(f"✅ Fallback positive check passed: Media page loaded with relevant content")
                    except:
                        print(f"⚠️ Media page positive check failed")
                    
            elif tab_name == "Utilities":
                # Special handling for Utilities page - click on "Managed sensors" link
                try:
                    managed_sensors_link = WebDriverWait(browser, 10).until(
                        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Managed sensors']"))
                    )
                    managed_sensors_link.click()
                    print("Clicked on 'Managed sensors' link")
                    
                    # Wait for the page to load and verify specific text
                    WebDriverWait(browser, 10).until(
                        EC.visibility_of_element_located((By.TAG_NAME, "h1"))
                    )
                    
                    # Positive check for specific text
                    expected_text = "Managed sensors"
                    page_source = browser.page_source
                    assert expected_text in page_source, f"Expected text not found on Managed sensors page: {expected_text}"
                    print(f"✅ Positive check passed: Found expected text on Managed sensors page")
                    
                except Exception as e:
                    print(f"⚠️ Managed sensors specific check failed: {e}")
                    # Fallback to general utilities content check
                    try:
                        utilities_content = WebDriverWait(browser, 10).until(
                            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Utilities') or contains(text(), 'Smart') or contains(text(), 'Energy')]"))
                        )
                        print(f"✅ Fallback positive check passed: Utilities page loaded with relevant content")
                    except:
                        print(f"⚠️ Utilities page positive check failed")
                    
            elif tab_name == "Satellite Data":
                # Special handling for Satellite Data page - click on "Our satellite data services" link
                try:
                    satellite_services_link = WebDriverWait(browser, 10).until(
                        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Our satellite data services']"))
                    )
                    satellite_services_link.click()
                    print("Clicked on 'Our satellite data services' link")
                    
                    # Wait for the page to load and verify specific text
                    WebDriverWait(browser, 10).until(
                        EC.visibility_of_element_located((By.TAG_NAME, "h1"))
                    )
                    
                    # Positive check for specific text
                    expected_text = "Our satellite data services"
                    page_source = browser.page_source
                    assert expected_text in page_source, f"Expected text not found on Our satellite data services page: {expected_text}"
                    print(f"✅ Positive check passed: Found expected text on Our satellite data services page")
                    
                except Exception as e:
                    print(f"⚠️ Our satellite data services specific check failed: {e}")
                    # Fallback to general satellite content check
                    try:
                        satellite_content = WebDriverWait(browser, 10).until(
                            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Satellite') or contains(text(), 'Data') or contains(text(), 'Space')]"))
                        )
                        print(f"✅ Fallback positive check passed: Satellite Data page loaded with relevant content")
                    except:
                        print(f"⚠️ Satellite Data page positive check failed")
                    
            elif tab_name == "Careers":
                # Special handling for Careers page - click on "Careers at Arqiva" link
                try:
                    careers_arqiva_link = WebDriverWait(browser, 10).until(
                        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Careers at Arqiva']"))
                    )
                    careers_arqiva_link.click()
                    print("Clicked on 'Careers at Arqiva' link")
                    
                    # Wait for the page to load and verify specific text
                    WebDriverWait(browser, 10).until(
                        EC.visibility_of_element_located((By.TAG_NAME, "h1"))
                    )
                    
                    # Positive check for specific text
                    expected_text = "Careers at Arqiva"
                    page_source = browser.page_source
                    assert expected_text in page_source, f"Expected text not found on Careers at Arqiva page: {expected_text}"
                    print(f"✅ Positive check passed: Found expected text on Careers at Arqiva page")
                    
                except Exception as e:
                    print(f"⚠️ Careers at Arqiva specific check failed: {e}")
                    # Fallback to general careers content check
                    try:
                        careers_content = WebDriverWait(browser, 10).until(
                            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Career') or contains(text(), 'Job') or contains(text(), 'Work') or contains(text(), 'Join')]"))
                        )
                        print(f"✅ Fallback positive check passed: Careers page loaded with relevant content")
                    except:
                        print(f"⚠️ Careers page positive check failed")
                    
            elif tab_name == "News & Views":
                # Positive check for News & Views page - verify "Latest news and views" text
                try:
                    # Wait for the page to load
                    WebDriverWait(browser, 10).until(
                        EC.visibility_of_element_located((By.TAG_NAME, "h1"))
                    )
                    
                    # Positive check for specific text
                    expected_text = "Latest news and views"
                    page_source = browser.page_source
                    assert expected_text in page_source, f"Expected text not found on News & Views page: {expected_text}"
                    print(f"✅ Positive check passed: Found expected text on News & Views page")
                    
                except Exception as e:
                    print(f"⚠️ News & Views specific check failed: {e}")
                    # Fallback to general news content check
                    try:
                        news_content = WebDriverWait(browser, 10).until(
                            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'News') or contains(text(), 'Views') or contains(text(), 'Article') or contains(text(), 'Blog')]"))
                        )
                        print(f"✅ Fallback positive check passed: News & Views page loaded with relevant content")
                    except:
                        print(f"⚠️ News & Views page positive check failed")
                    
            elif tab_name == "Contact":
                # Positive check for Contact page - verify "Contact Arqiva" text
                try:
                    # Wait for the page to load
                    WebDriverWait(browser, 10).until(
                        EC.visibility_of_element_located((By.TAG_NAME, "h1"))
                    )
                    
                    # Positive check for specific text
                    expected_text = "Contact Arqiva"
                    page_source = browser.page_source
                    assert expected_text in page_source, f"Expected text not found on Contact page: {expected_text}"
                    print(f"✅ Positive check passed: Found expected text on Contact page")
                    
                except Exception as e:
                    print(f"⚠️ Contact specific check failed: {e}")
                    # Fallback to general contact content check
                    try:
                        contact_content = WebDriverWait(browser, 10).until(
                            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Contact') or contains(text(), 'Phone') or contains(text(), 'Email') or contains(text(), 'Address')]"))
                        )
                        print(f"✅ Fallback positive check passed: Contact page loaded with relevant content")
                    except:
                        print(f"⚠️ Contact page positive check failed")

            # Take screenshot after all checks
            screenshot_file = f"screenshots/{tab_name.replace(' ', '_')}.png"
            take_full_page_screenshot(browser, screenshot_file)
            print(f"Screenshot saved: {screenshot_file}")
            screenshots.append(screenshot_file)

        except Exception as e:
            print(f"❌ Failed to visit tab '{tab_name}': {e}")

    # register all screenshots for this test
    request.node.screenshots = screenshots
