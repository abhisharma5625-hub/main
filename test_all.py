from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

URL = "http://localhost:8000"

driver = webdriver.Chrome()
driver.maximize_window()
driver.get(URL)

print("\n🚀 Starting Automatic Website Button/Link Testing...\n")
time.sleep(2)

# Collect all clickable elements
clickable_selectors = [
    (By.TAG_NAME, "a"),       # all <a> links
    (By.TAG_NAME, "button"),  # all <button> buttons
    (By.CSS_SELECTOR, "[role='button']"),  # clickable items with role
    (By.CSS_SELECTOR, "input[type='submit']"),
    (By.CSS_SELECTOR, "input[type='button']")
]

tested = []

for by, selector in clickable_selectors:
    elements = driver.find_elements(by, selector)

    for i in range(len(elements)):
        try:
            driver.get(URL)
            time.sleep(1)

            elements = driver.find_elements(by, selector)
            element = elements[i]

            # Scroll into view
            driver.execute_script("arguments[0].scrollIntoView(true);", element)
            time.sleep(0.5)

            text = element.text.strip()
            if text == "":
                text = element.get_attribute("outerHTML")[:30]

            print(f"🟡 Testing: {text}")

            element.click()
            time.sleep(2)

            print(f"✅ PASS: Click successful → {text}\n")
            tested.append(text)

        except Exception as e:
            print(f"❌ FAIL: Could not click → {text}")
            print(f"   Reason: {e}\n")

print("--------------------------------------------------")
print("✔ Testing Completed")
print(f"✔ Total Buttons/Links Tested: {len(tested)}")
print("✔ Browser Closing in 2 seconds...")
print("--------------------------------------------------")

time.sleep(2)
driver.quit()
