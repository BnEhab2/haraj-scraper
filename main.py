from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import csv
import os
TARGET_ADS_WITH_PHONES = 50
MAX_ATTEMPTS = 50
OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUTPUT_DIR, exist_ok=True)
CSV_FILE = os.path.join(OUTPUT_DIR, 'haraj_data.csv')
chrome_options = Options()
chrome_options.add_argument("--disable-notifications")
chrome_options.add_argument("--disable-popup-blocking")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_argument("--start-maximized")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option('useAutomationExtension', False)
driver = webdriver.Chrome(options=chrome_options)
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => false});")
wait = WebDriverWait(driver, 20)
print(" Logging in to Haraj...")
try:
    driver.get("https://haraj.com.sa")
    print(" Haraj opened")
    login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div[3]/div/div[2]/button[1]")))
    login_btn.click()
    print(" Login button clicked")
    username_field = wait.until(EC.presence_of_element_located((By.XPATH, "//*[@id='username']")))
    username_field.clear()
    username_field.send_keys("ahmed mahdy393")
    print(" Username entered")
    next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[.//span[text()='التالي']]")))
    next_btn.click()
    print(" Next button clicked")
    password_field = wait.until(EC.presence_of_element_located((By.XPATH, "//*[@id='password']")))
    password_field.clear()
    password_field.send_keys("Mahdy@123321")
    print(" Password entered")
    submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='modal-test']/div/div/div/form/button")))
    submit_btn.click()
    print(" Login submitted")
    time.sleep(5)
    print(" Login successful")
except Exception as e:
    print(f" Login failed: {e}")
    driver.quit()
    exit()
print(" Navigating to Food category...")
try:
    food_category_selectors = [
        "/html/body/div[4]/div/div[2]/div[2]/div[1]/div[13]/a",
        "//a[contains(text(), 'أطعمة')]",
        "//a[contains(text(), 'Food')]",
        "//a[contains(text(), 'طعام')]",
        "//div[contains(@class, 'category')]//a[contains(text(), 'أطعمة')]",
        "//div[contains(@class, 'category')]//a[contains(text(), 'Food')]"
    ]
    food_category = None
    for selector in food_category_selectors:
        try:
            food_category = wait.until(EC.element_to_be_clickable((By.XPATH, selector)))
            print(f" Found Food category using: {selector}")
            break
        except:
            continue
    if not food_category:
        print(" Could not find Food category")
        print(" Let's try to find all available categories...")
        try:
            all_categories = driver.find_elements(By.XPATH, "//a[contains(@class, 'category') or contains(@href, '/category')]")
            print(f"Found {len(all_categories)} categories:")
            for i, cat in enumerate(all_categories[:10]):
                try:
                    text = cat.text.strip()
                    if text:
                        print(f"  {i+1}. {text}")
                except:
                    print(f"  {i+1}. [Could not read text]")
        except:
            print("Could not list categories")
        print(" Please check if the Food category exists on the page on the page")
        driver.quit()
        exit()
    food_category.click()
    print(" Food category selected")
    time.sleep(3)
    try:
        page_title = driver.title
        page_url = driver.current_url
        print(f" Current page: {page_title}")
        print(f" Current URL: {page_url}")
        category_indicators = [
            "//h1[contains(text(), 'أطعمة')]",
            "//h1[contains(text(), 'Food')]",
            "//div[contains(text(), 'أطعمة')]",
            "//div[contains(text(), 'Food')]",
            "//span[contains(text(), 'أطعمة')]",
            "//span[contains(text(), 'Food')]"
        ]
        category_found = False
        for indicator in category_indicators:
            try:
                element = driver.find_element(By.XPATH, indicator)
                print(f" Confirmed we're in Food category: {element.text}")
                category_found = True
                break
            except:
                continue
        if not category_found:
            print(" Warning: Could not confirm we're in Food category")
            print(" Continuing anyway, but please verify manually...")
    except Exception as e:
        print(f" Could not verify category: {e}")
except Exception as e:
    print(f" Failed to select category: {e}")
    driver.quit()
    exit()
time.sleep(2)
print(" Selecting area: Looking for Jeddah...")
try:
    area_dropdown = None
    dropdown_selectors = [
        '//button[@aria-haspopup="listbox" and contains(., "كل المناطق")]',
        '//button[contains(text(), "المنطقة")]',
        '//div[contains(@class, "dropdown") or contains(@class, "select")]//button',
        '//button[contains(@class, "dropdown") or contains(@class, "select")]'
    ]
    for selector in dropdown_selectors:
        try:
            area_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, selector)))
            print(f" Found area dropdown using: {selector}")
            break
        except:
            continue
    if not area_dropdown:
        print(" Could not find area dropdown")
        driver.quit()
        exit()
    area_dropdown.click()
    print(" Area dropdown opened")
    time.sleep(3)
    jeddah_found = False
    try:
        jeddah_element = driver.find_element(By.XPATH, '//*[contains(text(), "جدة") or contains(text(), "جده")]')
        jeddah_element.click()
        print(" Found Jeddah by direct text search")
        jeddah_found = True
    except:
        pass
    if not jeddah_found:
        try:
            all_elements = driver.find_elements(By.XPATH, '//*[contains(text(), "جدة") or contains(text(), "جده")]')
            for element in all_elements:
                try:
                    element.click()
                    print(" Found and clicked Jeddah option")
                    jeddah_found = True
                    break
                except:
                    continue
        except:
            pass
    if not jeddah_found:
        try:
            jeddah_elements = driver.find_elements(By.XPATH, '//*[contains(text(), "جد")]')
            for element in jeddah_elements:
                text = element.text.strip()
                if "جدة" in text or "جده" in text:
                    element.click()
                    print(f" Found Jeddah by partial search: {text}")
                    jeddah_found = True
                    break
        except:
            pass
    if not jeddah_found:
        print(" Listing all available options for debugging:")
        try:
            all_options = driver.find_elements(By.XPATH, '//div[@role="option"] | //*[contains(@class, "option")] | //*[contains(@class, "item")]')
            for i, option in enumerate(all_options[:15]):
                try:
                    text = option.text.strip()
                    if text:
                        print(f"  {i+1}. {text}")
                        if "جدة" in text or "جده" in text:
                            option.click()
                            print(f" Found Jeddah in option {i+1}: {text}")
                            jeddah_found = True
                            break
                except:
                    continue
        except:
            pass
    if not jeddah_found:
        print(" Could not find Jeddah option")
        print(" Suggestions:")
        print("  1. Check if the website structure changed")
        print("  2. Verify Jeddah is listed on the site")
        print("  3. Try running the script again")
        driver.quit()
        exit()
    time.sleep(3)
    filtered_url = driver.current_url
    print(f" Filtered URL after selection: {filtered_url}")
except Exception as e:
    print(f" Failed to select Jeddah: {e}")
    driver.quit()
    exit()
with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["Item Title", "Seller Name", "Phone Number", "Ad URL"])
    writer.writeheader()
print(f" Starting to collect data - Need {TARGET_ADS_WITH_PHONES} ads with valid phone numbers...")
collected = 0
failed = 0
attempts = 0
current_ad_index = 1
ad_index = 1
while collected < TARGET_ADS_WITH_PHONES and attempts < MAX_ATTEMPTS:
    attempts += 1
    print(f"\n{'='*60}")
    print(f" Processing Ad #{current_ad_index} (Attempt #{attempts})...")
    print(f" Progress: {collected}/{TARGET_ADS_WITH_PHONES} collected, {failed} failed")
    print(f" Target: {TARGET_ADS_WITH_PHONES} ads with phones")
    print(f"⏱ Attempts remaining: {MAX_ATTEMPTS - attempts}")
    print(f" Looking for ads in current page...")
    print(f"{'='*60}")
    item_title = "Unknown"
    seller_name = "Unknown"
    phone_number = "Unknown"
    ad_url = "Unknown"
    try:
        driver.get(filtered_url)
        time.sleep(4)
        try:
            category_check_selectors = [
                "//h1[contains(text(), 'أطعمة')]",
                "//h1[contains(text(), 'Food')]",
                "//div[contains(text(), 'أطعمة')]",
                "//div[contains(text(), 'Food')]",
                "//span[contains(text(), 'أطعمة')]",
                "//span[contains(text(), 'Food')]",
                "//a[contains(text(), 'أطعمة')]",
                "//a[contains(text(), 'Food')]"
            ]
            category_still_valid = False
            for selector in category_check_selectors:
                try:
                    element = driver.find_element(By.XPATH, selector)
                    print(f" Still in Food category: {element.text[:30]}...")
                    category_still_valid = True
                    break
                except:
                    continue
            if not category_still_valid:
                print(" Warning: Could not confirm we're still in Food category")
                print(" Reloading the filtered URL to ensure correct category...")
                driver.get(filtered_url)
                time.sleep(3)
        except Exception as e:
            print(f" Could not verify category: {e}")
        ad_found = False
        print(" Looking for ads using exact XPath pattern...")
        all_ads = []
        for i in range(1, 30):
            if i == 6:
                continue
            try:
                ad_xpath = f"/html/body/div[4]/div/div[2]/div[4]/div[{i}]/div[1]"
                ad_element = driver.find_element(By.XPATH, ad_xpath)
                if ad_element.is_displayed():
                    all_ads.append(ad_element)
                    print(f" Found ad #{len(all_ads)} at position {i}")
            except:
                continue
        if all_ads:
            print(f" Found {len(all_ads)} ads using exact pattern")
        else:
            print(" No ads found with exact pattern")
            print(" Trying alternative pattern without div[1]...")
            for i in range(1, 30):
                if i == 6:
                    continue
                try:
                    alt_ad_xpath = f"/html/body/div[4]/div/div[2]/div[4]/div[{i}]"
                    alt_ad_element = driver.find_element(By.XPATH, alt_ad_xpath)
                    if alt_ad_element.is_displayed():
                        all_ads.append(alt_ad_element)
                        print(f" Found ad #{len(all_ads)} at position {i} (alternative)")
                except:
                    continue
        if not all_ads:
            print(" No ads found with any pattern")
            print(" Let's check what's on the page...")
            try:
                main_content = driver.find_elements(By.XPATH, "/html/body/div[4]/div/div[2]/div[4]/div")
                print(f"Found {len(main_content)} divs in main content area:")
                for i, div in enumerate(main_content[:15]):
                    try:
                        text = div.text.strip()[:50]
                        if text:
                            print(f"  Div {i+1}: '{text}...'")
                    except:
                        print(f"  Div {i+1}: [Could not read text]")
            except:
                print("Could not analyze page structure")
            current_ad_index += 1
            continue
        if current_ad_index <= len(all_ads):
            try:
                target_ad = all_ads[current_ad_index - 1]
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", target_ad)
                time.sleep(2)
                click_success = False
                try:
                    link_elements = target_ad.find_elements(By.XPATH, ".//a")
                    if link_elements:
                        link_elements[0].click()
                        click_success = True
                        print(f" Ad #{current_ad_index} clicked via link")
                except:
                    pass
                if not click_success:
                    try:
                        target_ad.click()
                        click_success = True
                        print(f" Ad #{current_ad_index} clicked directly")
                    except:
                        pass
                if not click_success:
                    try:
                        driver.execute_script("arguments[0].click();", target_ad)
                        click_success = True
                        print(f" Ad #{current_ad_index} clicked with JavaScript")
                    except:
                        pass
                if not click_success:
                    try:
                        clickable_elements = target_ad.find_elements(By.XPATH, ".//*[self::a or self::button or self::div[@onclick]]")
                        if clickable_elements:
                            clickable_elements[0].click()
                            click_success = True
                            print(f" Ad #{current_ad_index} clicked via clickable element")
                    except:
                        pass
                if not click_success:
                    try:
                        parent_element = target_ad.find_element(By.XPATH, "..")
                        parent_element.click()
                        click_success = True
                        print(f" Ad #{current_ad_index} clicked via parent element")
                    except:
                        pass
                if click_success:
                    print(f" Ad #{current_ad_index} opened (found {len(all_ads)} total ads)")
                    ad_found = True
                else:
                    print(f" Could not click ad #{current_ad_index} - trying next ad")
                    try:
                        ad_link = target_ad.find_element(By.XPATH, ".//a")
                        ad_url = ad_link.get_attribute('href')
                        if ad_url:
                            print(f" Found ad URL: {ad_url}")
                            driver.get(ad_url)
                            print(f" Navigated to ad #{current_ad_index} via URL")
                            ad_found = True
                        else:
                            current_ad_index += 1
                            continue
                    except:
                        current_ad_index += 1
                        continue
            except Exception as e:
                print(f" Could not click ad #{current_ad_index}: {e}")
                current_ad_index += 1
                continue
        else:
            print(f" Ad #{current_ad_index} not found (only {len(all_ads)} ads available)")
            try:
                exact_ad_xpath = f"/html/body/div[4]/div/div[2]/div[4]/div[{current_ad_index}]/div[1]"
                exact_ad = driver.find_element(By.XPATH, exact_ad_xpath)
                if exact_ad.is_displayed():
                    print(f" Found ad #{current_ad_index} using exact XPath")
                    all_ads.append(exact_ad)
                else:
                    current_ad_index += 1
                    continue
            except:
                current_ad_index += 1
                continue
        if not ad_found:
            print(f" Could not find Ad #{current_ad_index}")
            if current_ad_index > len(all_ads) + 2:
                print(" Seems like end of page - trying to load more ads...")
                try:
                    load_more_selectors = [
                        "/html/body/div[4]/div/div[2]/div[4]/div[19]/button",
                        "//button[contains(text(), 'مشاهدة المزيد')]",
                        "//button[contains(text(), 'عرض المزيد')]",
                        "//button[contains(text(), 'Show More')]",
                        "//button[contains(text(), 'Load More')]",
                        "//*[contains(text(), 'مشاهدة المزيد')]",
                        "//*[contains(text(), 'عرض المزيد')]"
                    ]
                    load_more_clicked = False
                    for selector in load_more_selectors:
                        try:
                            load_btn = driver.find_element(By.XPATH, selector)
                            if load_btn.is_displayed() and load_btn.is_enabled():
                                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", load_btn)
                                time.sleep(1)
                                load_btn.click()
                                print(f" Load more button clicked: {selector}")
                                time.sleep(3)
                                load_more_clicked = True
                                current_ad_index = 1
                                break
                        except:
                            continue
                    if not load_more_clicked:
                        print(" No load more button found - checking for ads after button...")
                        try:
                            ad_after_button = driver.find_element(By.XPATH, "/html/body/div[4]/div/div[2]/div[4]/div[19]/div[1]")
                            if ad_after_button.is_displayed():
                                print(" Found ad after load more button")
                                all_ads.append(ad_after_button)
                                current_ad_index = len(all_ads)
                                continue
                        except:
                            try:
                                ad_before_button = driver.find_element(By.XPATH, "/html/body/div[4]/div/div[2]/div[4]/div[18]/div[1]")
                                if ad_before_button.is_displayed():
                                    print(" Found ad before load more button")
                                    all_ads.append(ad_before_button)
                                    current_ad_index = len(all_ads)
                                    continue
                            except:
                                print(" No ads found after or before load more button - moving to next page")
                                current_ad_index = 21
                                continue
                except Exception as e:
                    print(f" Error trying to load more: {e}")
                    current_ad_index = 21
                    continue
            else:
                print(f"   Moving to next ad (current: {current_ad_index})")
                current_ad_index += 1
                continue
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
        ad_url = driver.current_url
        try:
            title_element = wait.until(EC.visibility_of_element_located((By.XPATH, "/html/body/div[4]/div[1]/div[2]/div[1]/div/div[1]/h1")))
            item_title = title_element.text.strip()
            print(f" Title: {item_title}")
        except Exception:
            print(" Title not found")
            item_title = "Unknown"
        try:
            seller_element = wait.until(EC.visibility_of_element_located((By.XPATH, "/html/body/div[4]/div[1]/div[2]/div[1]/div/div[2]/span/div[2]/a")))
            seller_name = seller_element.text.strip()
            print(f" Seller: {seller_name}")
        except Exception:
            print(" Seller name not found")
            seller_name = "Unknown"
        if item_title == "Unknown" and seller_name == "Unknown":
            print(" No title and seller name found - skipping contact search")
            current_ad_index += 1
            failed += 1
            continue
        elif item_title == "Unknown" or seller_name == "Unknown":
            print(" Missing title or seller name - but will try to get contact")
        contact_clicked = False
        contact_selectors = [
            "/html/body/div[4]/div[1]/div[2]/div[2]/div[2]/button",
            "//button[contains(text(), 'تواصل')]",
            "//button[contains(text(), 'عرض التواصل')]",
            "//button[contains(text(), 'Show Contact')]",
            "//button[contains(text(), 'التواصل')]",
            "//button[contains(text(), 'Contact')]",
            "//button[contains(@class, 'contact') or contains(@class, 'phone')]",
            "//a[contains(@href, 'tel:')]",
            "//button[contains(., 'رقم')]",
            "//div[contains(@class, 'contact')]//button",
            "//button[contains(., 'اتصل')]",
            "//*[contains(text(), 'تواصل')]",
            "//button[contains(., 'تواصل')]",
            "//a[contains(text(), 'تواصل')]",
            "//div[contains(text(), 'تواصل')]"
        ]
        for i, selector in enumerate(contact_selectors):
            try:
                print(f" Trying contact button selector {i+1}: {selector}")
                contact_btn = wait.until(EC.element_to_be_clickable((By.XPATH, selector)))
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", contact_btn)
                time.sleep(1)
                try:
                    contact_btn.click()
                    print(f" Contact button clicked successfully using selector {i+1}")
                    contact_clicked = True
                    break
                except:
                    try:
                        driver.execute_script("arguments[0].click();", contact_btn)
                        print(f" Contact button clicked (JS) using selector {i+1}")
                        contact_clicked = True
                        break
                    except:
                        continue
            except Exception as e:
                print(f" Selector {i+1} failed: {str(e)[:50]}...")
                continue
        if not contact_clicked:
            print(" All contact button selectors failed")
            print(" Debugging: Let's see what buttons are available...")
            try:
                all_buttons = driver.find_elements(By.TAG_NAME, "button")
                print(f"Found {len(all_buttons)} buttons on page:")
                for i, btn in enumerate(all_buttons[:15]):
                    try:
                        text = btn.text.strip()
                        if text:
                            print(f"  Button {i+1}: '{text}'")
                            if "تواصل" in text:
                                print(f"     Contact button: - trying to click it...")
                                try:
                                    btn.click()
                                    print(f"     Successfully clicked button with contact text")
                                    contact_clicked = True
                                    break
                                except Exception as click_error:
                                    print(f"     Failed to click: {click_error}")
                    except:
                        print(f"  Button {i+1}: [Could not read text]")
                if not contact_clicked:
                    print(" Looking for any clickable element with contact text...")
                    all_elements = driver.find_elements(By.XPATH, "//*[contains(text(), 'تواصل')]")
                    for i, elem in enumerate(all_elements[:10]):
                        try:
                            text = elem.text.strip()
                            print(f"  Element {i+1} with contact text: '{text}'")
                            if elem.is_enabled() and elem.is_displayed():
                                try:
                                    elem.click()
                                    print(f"     Successfully clicked element with contact text")
                                    contact_clicked = True
                                    break
                                except Exception as click_error:
                                    print(f"     Failed to click: {click_error}")
                        except:
                            continue
            except Exception as debug_error:
                print(f"Could not debug buttons: {debug_error}")
            phone_number = "Not Found"
            failed += 1
            print(f"⏭ Skipped Ad #{ad_index}: Could not open contact.")
            continue
        time.sleep(3)
        phone_number = "Not Found"
        def clean_phone_number(digits):
            if not digits or len(digits) < 9:
                return "Invalid Format"
            digits = ''.join(filter(str.isdigit, digits))
            if digits.startswith('9665') and len(digits) == 12:
                return '05' + digits[4:]
            elif digits.startswith('966') and len(digits) == 12:
                return '05' + digits[3:]
            elif digits.startswith('05') and len(digits) == 10:
                return digits
            elif digits.startswith('5') and len(digits) == 9:
                return '0' + digits
            elif digits.startswith('+9665') and len(digits) == 13:
                return '05' + digits[4:]
            elif len(digits) == 10 and digits.startswith('0'):
                return digits
            else:
                return "Invalid Format"
        try:
            phone_links = driver.find_elements(By.XPATH, '//a[contains(@href, "tel:")]')
            for link in phone_links:
                try:
                    href = link.get_attribute('href')
                    if href and 'tel:' in href:
                        phone_from_href = href.replace('tel:', '').replace('+', '').replace('-', '').replace(' ', '')
                        if phone_from_href:
                            phone_number = clean_phone_number(phone_from_href)
                            if phone_number != "Invalid Format":
                                print(f" Found phone from href: {phone_number}")
                                break
                except:
                    continue
        except:
            pass
        if phone_number == "Not Found" or phone_number == "Invalid Format":
            try:
                phone_divs = driver.find_elements(By.XPATH, '//a[contains(@href, "tel:")]//div[@dir="ltr"]')
                for div in phone_divs:
                    try:
                        raw_phone = div.text.strip()
                        if raw_phone and "غير متاح" not in raw_phone and "غير متوفر" not in raw_phone:
                            phone_number = clean_phone_number(raw_phone)
                            if phone_number != "Invalid Format":
                                print(f" Found phone from text: {phone_number}")
                                break
                    except:
                        continue
            except:
                pass
        if phone_number == "Not Found" or phone_number == "Invalid Format":
            try:
                page_text = driver.page_source
                import re
                phone_patterns = [
                    r'05\d{8}',
                    r'5\d{8}',
                    r'9665\d{8}',
                    r'\+9665\d{8}',
                    r'966\d{9}',
                    r'\+966\d{9}'
                ]
                for pattern in phone_patterns:
                    matches = re.findall(pattern, page_text)
                    if matches:
                        phone_number = clean_phone_number(matches[0])
                        if phone_number != "Invalid Format":
                            print(f" Found phone using pattern: {phone_number}")
                            break
            except:
                pass
        if phone_number == "Not Found" or phone_number == "Invalid Format":
            try:
                phone_selectors = [
                    '//span[contains(@class, "phone")]',
                    '//div[contains(@class, "phone")]',
                    '//span[contains(text(), "05")]',
                    '//div[contains(text(), "05")]',
                    '//*[contains(@class, "contact")]//*[contains(text(), "05")]',
                    '//*[contains(@class, "phone")]//*[contains(text(), "05")]'
                ]
                for selector in phone_selectors:
                    try:
                        elements = driver.find_elements(By.XPATH, selector)
                        for element in elements:
                            text = element.text.strip()
                            if text and any(char.isdigit() for char in text):
                                phone_number = clean_phone_number(text)
                                if phone_number != "Invalid Format":
                                    print(f" Found phone using selector: {phone_number}")
                                    break
                        if phone_number != "Not Found" and phone_number != "Invalid Format":
                            break
                    except:
                        continue
            except:
                pass
        if phone_number == "Not Found" or phone_number == "Invalid Format":
            print(" Debugging: Looking for phone number elements...")
            try:
                potential_phones = driver.find_elements(By.XPATH, '//*[contains(text(), "05") or contains(text(), "5")]')
                print(f"Found {len(potential_phones)} potential phone elements:")
                for i, elem in enumerate(potential_phones[:5]):
                    try:
                        text = elem.text.strip()
                        if text and len(text) > 5:
                            print(f"  Element {i+1}: '{text[:50]}...'")
                            phone_number = clean_phone_number(text)
                            if phone_number != "Invalid Format":
                                print(f" Found valid phone: {phone_number}")
                                break
                    except:
                        continue
            except:
                print("Could not debug phone elements")
        valid_phone = phone_number not in ["Not Found", "Not Available", "Invalid Format", "Unknown"]
        if valid_phone:
            try:
                with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as f:
                    writer = csv.DictWriter(f, fieldnames=["Item Title", "Seller Name", "Phone Number", "Ad URL"])
                    writer.writerow({
                        "Item Title": item_title,
                        "Seller Name": seller_name,
                        "Phone Number": phone_number,
                        "Ad URL": ad_url
                    })
                print(f" Saved: {item_title[:35]}... | {phone_number}")
                collected += 1
                print(f" SUCCESS! Now have {collected}/{TARGET_ADS_WITH_PHONES} ads with phones")
            except Exception as e:
                print(f" Failed to save to CSV: {e}")
                failed += 1
        else:
            print(f"⏭ Skipped Ad #{current_ad_index}: No valid phone number ({phone_number})")
            failed += 1
    except Exception as e:
        print(f" Failed to process Ad #{current_ad_index}: {str(e)}")
        failed += 1
    current_ad_index += 1
    if current_ad_index > 20:
        print(" Moving to next page...")
        try:
            next_page_selectors = [
                "//button[contains(text(), 'مشاهدة المزيد')]",
                "//button[contains(text(), 'Show More')]",
                "//button[contains(text(), 'عرض المزيد')]",
                "//button[contains(text(), 'Load More')]",
                "//a[contains(text(), 'التالي')]",
                "//a[contains(text(), 'Next')]",
                "//button[contains(@class, 'load-more')]",
                "//button[contains(@class, 'show-more')]",
                "//*[contains(text(), 'مشاهدة المزيد')]",
                "//*[contains(text(), 'عرض المزيد')]"
            ]
            next_page_clicked = False
            for i, selector in enumerate(next_page_selectors):
                try:
                    print(f" Trying next page selector {i+1}: {selector}")
                    next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, selector)))
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", next_btn)
                    time.sleep(2)
                    try:
                        next_btn.click()
                        print(f" Next page button clicked successfully using selector {i+1}")
                        next_page_clicked = True
                        break
                    except:
                        try:
                            driver.execute_script("arguments[0].click();", next_btn)
                            print(f" Next page button clicked (JS) using selector {i+1}")
                            next_page_clicked = True
                            break
                        except:
                            continue
                except Exception as e:
                    print(f" Next page selector {i+1} failed: {str(e)[:50]}...")
                    continue
            if next_page_clicked:
                print("⏳ Waiting for new ads to load...")
                time.sleep(5)
                current_ad_index = 1
                print(" Reset to first ad on new page")
            else:
                print(" Could not find next page button - listing available buttons...")
                try:
                    all_buttons = driver.find_elements(By.TAG_NAME, "button")
                    print(f"Found {len(all_buttons)} buttons on page:")
                    for i, btn in enumerate(all_buttons[:10]):
                        try:
                            text = btn.text.strip()
                            if text:
                                print(f"  Button {i+1}: '{text}'")
                        except:
                            print(f"  Button {i+1}: [Could not read text]")
                except:
                    print("Could not list buttons")
                try:
                    pagination_selectors = [
                        "//a[contains(@href, 'page=')]",
                        "//a[contains(text(), '2')]",
                        "//a[contains(text(), 'التالي')]",
                        "//a[contains(text(), 'Next')]"
                    ]
                    for selector in pagination_selectors:
                        try:
                            next_link = driver.find_element(By.XPATH, selector)
                            next_link.click()
                            print(" Clicked pagination link")
                            time.sleep(3)
                            current_ad_index = 1
                            break
                        except:
                            continue
                except:
                    print(" No pagination found - stopping search")
                    break
        except Exception as e:
            print(f" Error navigating to next page: {e}")
            break
print(f"\n{'='*50}")
print(f" MISSION COMPLETED!")
print(f"{'='*50}")
if collected >= TARGET_ADS_WITH_PHONES:
    print(f" SUCCESS: Found {collected} ads with valid phone numbers!")
    print(f" Target achieved: {TARGET_ADS_WITH_PHONES} ads with phones")
else:
    print(f" PARTIAL SUCCESS: Found {collected} ads with phones (target was {TARGET_ADS_WITH_PHONES})")
    print(f" Reached maximum attempts ({MAX_ATTEMPTS})")
print(f" Statistics:")
print(f"   • Ads with phones: {collected}")
print(f"   • Failed/Skipped: {failed}")
print(f"   • Total attempts: {attempts}")
print(f" Data saved to: {CSV_FILE}")
print(f"{'='*50}")
print(" Keeping browser open...")
time.sleep(10)
driver.quit()
print(" Browser closed. Script finished.")
