

import os
import pytest
import base64
from pytest_html import extras

# make sure reports/screenshots folders exist
os.makedirs("screenshots", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# Hook to modify the HTML report structure
def pytest_html_report_title(report):
    report.title = "Arqiva UI Test Report"

def pytest_html_results_summary(prefix, summary, postfix):
    # Add custom instructions and button styling after the summary
    custom_content = """
    <div style='background-color: #e8f4f8; border: 2px solid #2E86AB; border-radius: 10px; padding: 25px; margin: 30px auto; max-width: 85%; text-align: center;'>
        <h3 style='color: #2E86AB; margin-top: 0; font-size: 22px;'>📋 Test Report Instructions</h3>
        <p style='color: #333; font-size: 18px; margin: 15px 0; line-height: 1.6;'>
            <strong>All test details and screenshots are displayed below.</strong><br>
            If any content appears collapsed, click on <strong>"Show all details"</strong> button above to view the complete report.
        </p>
        <p style='color: #666; font-size: 16px; font-style: italic; margin-bottom: 0;'>
            This report contains comprehensive UI test results with visual verification screenshots.
        </p>
    </div>
    
    <style>
        /* Enhanced button styling */
        #show_all_details, #hide_all_details {
            background: linear-gradient(135deg, #2E86AB, #A23B72) !important;
            color: white !important;
            border: none !important;
            padding: 12px 24px !important;
            font-size: 16px !important;
            font-weight: bold !important;
            border-radius: 8px !important;
            cursor: pointer !important;
            margin: 5px !important;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2) !important;
            transition: all 0.3s ease !important;
            text-transform: uppercase !important;
            letter-spacing: 1px !important;
        }
        
        #show_all_details:hover, #hide_all_details:hover {
            background: linear-gradient(135deg, #A23B72, #2E86AB) !important;
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 12px rgba(0,0,0,0.3) !important;
        }
        
        #show_all_details:active, #hide_all_details:active {
            transform: translateY(0) !important;
            box-shadow: 0 2px 4px rgba(0,0,0,0.2) !important;
        }
        
        /* Center the buttons */
        .results-table-header {
            text-align: center !important;
        }
    </style>
    """
    postfix.extend([custom_content])

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call":
        screenshots = getattr(item, "screenshots", [])
        if screenshots:
            extra = getattr(rep, "extras", [])
            
            # Add comprehensive CSS to override pytest-html defaults and improve styling
            css_styles = """
            <style>
                /* Hide all toggle buttons and ensure content is always visible */
                .collapsible-toggle, 
                button[onclick*="toggle"], 
                input[type="button"][onclick*="toggle"],
                .show-all,
                .hide-all { 
                    display: none !important; 
                    visibility: hidden !important;
                }
                
                /* Force all collapsible content to be visible */
                .collapsible, 
                .extras, 
                .extra,
                .result .extras,
                .result .collapsible { 
                    display: block !important; 
                    visibility: visible !important;
                    max-height: none !important;
                    overflow: visible !important;
                }
                
                /* Center all content and improve typography */
                body { 
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif !important; 
                    text-align: center !important;
                }
                
                .result { 
                    margin-bottom: 40px !important; 
                    text-align: center !important;
                }
                
                /* Remove any JavaScript that might hide content */
                script { display: none !important; }
                
                /* Center the main content */
                #results-table { text-align: center !important; }
                
                /* Override any inline styles that might interfere */
                * { text-align: center !important; }
            </style>
            
            <script>
                // JavaScript to remove toggle functionality after page load
                document.addEventListener('DOMContentLoaded', function() {
                    // Remove all toggle buttons
                    var toggles = document.querySelectorAll('.collapsible-toggle, button[onclick*="toggle"], input[onclick*="toggle"], .show-all, .hide-all');
                    toggles.forEach(function(toggle) {
                        toggle.style.display = 'none';
                        toggle.remove();
                    });
                    
                    // Force all collapsible content to be visible
                    var collapsibles = document.querySelectorAll('.collapsible, .extras, .extra');
                    collapsibles.forEach(function(elem) {
                        elem.style.display = 'block';
                        elem.style.visibility = 'visible';
                        elem.style.maxHeight = 'none';
                    });
                });
            </script>
            """
            extra.append(extras.html(css_styles))
            
            # Instructions will be added globally via pytest_html_report_title hook
            
            # Add a clear separator and test description with larger centered text
            test_name = item.name.replace("_", " ").title()
            test_description = f"""
            <div style='text-align: center; width: 100%; margin: 0 auto;'>
                <h2 style='color: #2E86AB; margin-top: 40px; margin-bottom: 20px; padding-top: 30px; font-size: 28px; font-weight: bold; text-align: center;'>
                    📋 {test_name}
                </h2>
            </div>
            """
            extra.append(extras.html(test_description))
            
            # Add screenshots section header with centered styling
            if len(screenshots) > 1:
                screenshots_header = f"""
                <div style='text-align: center; width: 100%; margin: 0 auto;'>
                    <h3 style='color: #A23B72; margin-top: 25px; margin-bottom: 20px; font-size: 22px; font-weight: bold; text-align: center;'>
                        📸 Screenshots ({len(screenshots)} images):
                    </h3>
                </div>
                """
            else:
                screenshots_header = f"""
                <div style='text-align: center; width: 100%; margin: 0 auto;'>
                    <h3 style='color: #A23B72; margin-top: 25px; margin-bottom: 20px; font-size: 22px; font-weight: bold; text-align: center;'>
                        📸 Screenshot:
                    </h3>
                </div>
                """
            extra.append(extras.html(screenshots_header))
            
            for i, path in enumerate(screenshots):
                if os.path.exists(path):
                    try:
                        # Add screenshot label with centered styling
                        screenshot_name = os.path.basename(path).replace("_", " ").replace(".png", "").title()
                        label = f"""
                        <div style='text-align: center; width: 100%; margin: 0 auto;'>
                            <p style='margin: 25px 0 10px 0; font-weight: bold; color: #333; font-size: 18px; text-align: center;'>
                                {i+1}. {screenshot_name}
                            </p>
                        </div>
                        """
                        extra.append(extras.html(label))
                        
                        # Add the screenshot with styling
                        with open(path, "rb") as f:
                            encoded = base64.b64encode(f.read()).decode("utf-8")
                        
                        # Wrap image in a centered container with increased size
                        img_html = f"""
                        <div style='width: 100%; text-align: center; margin: 0 auto;'>
                            <div style='display: inline-block; border: 2px solid #ddd; border-radius: 8px; padding: 20px; margin: 25px auto; background-color: #f9f9f9; text-align: center; max-width: 75%;'>
                                <img src='data:image/png;base64,{encoded}' 
                                     style='max-width: 65%; height: auto; border-radius: 4px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); display: block; margin: 0 auto;' 
                                     alt='{screenshot_name}' />
                            </div>
                        </div>
                        """
                        extra.append(extras.html(img_html))
                        
                    except Exception as e:
                        # Log error but don't break the test
                        error_msg = f"<p style='color: red;'>⚠️ Warning: Could not embed screenshot {path}: {e}</p>"
                        extra.append(extras.html(error_msg))
            
            # Add separator after each test
            separator = "<hr style='margin: 30px 0; border: none; height: 2px; background: linear-gradient(to right, #2E86AB, #A23B72);' />"
            extra.append(extras.html(separator))
            
            rep.extras = extra
