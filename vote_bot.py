#!/usr/bin/env python3
"""
Vote Bot for Miss Diva 2025
Automates the voting process on the Miss Diva 2025 webpage.
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


class VoteBot:
    def __init__(self):
        self.driver = None
        self.wait = None
        self.url = "https://www.livabybirlacellulose.com/consumer/liva-miss-diva-2025-candidates/beautyqueens"
        
    def setup_driver(self):
        """Set up Chrome driver with incognito mode"""
        chrome_options = Options()
        chrome_options.add_argument("--incognito")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        # chrome_options.add_argument("--headless")  # Uncomment for headless mode
        
        # Install and setup ChromeDriver
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        self.wait = WebDriverWait(self.driver, 10)  # Reduced from 15 seconds
        
    def open_page(self):
        """Open the Miss Diva 2025 voting page"""
        print(f"Opening page: {self.url}")
        self.driver.get(self.url)
        
        # Wait for page to load completely
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        
        # Additional wait for dynamic content
        print("Waiting for page to load completely...")
        time.sleep(1)  # Reduced to half: 2s → 1s
        
        # Check if page loaded successfully
        if "Miss Diva" in self.driver.title or "beautyqueens" in self.driver.current_url:
            print("✅ Page loaded successfully")
        else:
            print("⚠️  Page may not have loaded correctly")
            print(f"Current URL: {self.driver.current_url}")
            print(f"Page title: {self.driver.title}")
        
        # Dismiss any potential pop-ups or cookie banners
        self.dismiss_popups()
        
    def dismiss_popups(self):
        """Dismiss any popups, cookie banners, or overlays"""
        popup_selectors = [
            "//button[contains(text(), 'Accept')]",
            "//button[contains(text(), 'OK')]",
            "//button[contains(text(), 'Close')]",
            "//button[contains(@class, 'close')]",
            "//div[contains(@class, 'modal')]//button",
            "//div[contains(@class, 'popup')]//button",
            "//*[@aria-label='Close']",
            "//button[contains(@class, 'cookie')]"
        ]
        
        for selector in popup_selectors:
            try:
                popup_element = self.driver.find_element(By.XPATH, selector)
                if popup_element.is_displayed():
                    popup_element.click()
                    print(f"✅ Dismissed popup: {selector}")
                    time.sleep(0.5)  # Reduced to half: 1s → 0.5s
            except:
                continue
        
    def click_vote_button(self):
        """Click the Vote now button for Avani Kakekochhi (ID: 8)"""
        try:
            # Wait for page to fully load
            time.sleep(0.5)  # Reduced to half: 1s → 0.5s
            
            # Scroll to the vote button first - targeting Avani Kakekochhi's button
            vote_button = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "//button[@onclick=\"getVote('8')\"]"))
            )
            
            # Scroll the button into view
            self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", vote_button)
            time.sleep(0.5)  # Reduced to half: 1s → 0.5s
            
            # Try multiple approaches to click the button
            print("Clicking Vote now button for Avani Kakekochhi...")
            
            # Method 1: Wait for clickable and click
            try:
                clickable_button = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//button[@onclick=\"getVote('8')\"]"))
                )
                clickable_button.click()
                print("✅ Button clicked successfully (Method 1)")
                time.sleep(0.5)  # Reduced to half: 1s → 0.5s
                return True
            except Exception as e:
                print(f"Method 1 failed: {e}")
            
            # Method 2: JavaScript click
            try:
                self.driver.execute_script("arguments[0].click();", vote_button)
                print("✅ Button clicked successfully (Method 2 - JavaScript)")
                time.sleep(0.5)  # Reduced to half: 1s → 0.5s
                return True
            except Exception as e:
                print(f"Method 2 failed: {e}")
            
            # Method 3: Action chains click
            try:
                from selenium.webdriver.common.action_chains import ActionChains
                actions = ActionChains(self.driver)
                actions.move_to_element(vote_button).click().perform()
                print("✅ Button clicked successfully (Method 3 - Action Chains)")
                time.sleep(0.5)  # Reduced to half: 1s → 0.5s
                return True
            except Exception as e:
                print(f"Method 3 failed: {e}")
                
            return False
            
        except TimeoutException:
            print("❌ Vote button for Avani Kakekochhi not found or not clickable")
            return False
            
    def handle_first_time_dialog(self):
        """Handle the first-time dialog with terms and conditions"""
        try:
            print("Handling first-time dialog...")
            
            # Wait for the dialog to appear with multiple possible selectors
            time.sleep(1)  # Reduced to half: 2s → 1s
            
            dialog_selectors = [
                "//div[contains(@class, 'modal')]",
                "//div[contains(@class, 'dialog')]",
                "//div[contains(@class, 'popup')]",
                "//form[contains(@class, 'vote')]"
            ]
            
            dialog_found = False
            for selector in dialog_selectors:
                try:
                    dialog = self.driver.find_element(By.XPATH, selector)
                    if dialog.is_displayed():
                        print(f"✅ Dialog found: {selector}")
                        dialog_found = True
                        break
                except:
                    continue
            
            if not dialog_found:
                print("⚠️  No dialog found, proceeding anyway...")
                return True
            
            # Check for terms and conditions checkbox with multiple selectors
            checkbox_selectors = [
                "//input[@type='checkbox']",
                "//input[contains(@id, 'terms')]",
                "//input[contains(@name, 'terms')]",
                "//input[contains(@class, 'terms')]"
            ]
            
            checkbox_clicked = False
            for selector in checkbox_selectors:
                try:
                    terms_checkbox = self.driver.find_element(By.XPATH, selector)
                    if terms_checkbox.is_displayed() and not terms_checkbox.is_selected():
                        print(f"Clicking terms and conditions checkbox: {selector}")
                        # Try both click methods
                        try:
                            terms_checkbox.click()
                        except:
                            self.driver.execute_script("arguments[0].click();", terms_checkbox)
                        checkbox_clicked = True
                        time.sleep(0.5)  # Reduced to half: 1s → 0.5s
                        break
                except:
                    continue
            
            if checkbox_clicked:
                print("✅ Terms checkbox clicked")
            else:
                print("⚠️  No terms checkbox found or already selected")
            
            # Handle reCAPTCHA
            print("Looking for reCAPTCHA...")
            try:
                recaptcha_frame = self.driver.find_element(By.XPATH, "//iframe[contains(@src, 'recaptcha')]")
                print("🤖 reCAPTCHA found - waiting for you to solve it...")
                
                # Wait for reCAPTCHA to be completed by checking the checkbox
                recaptcha_completed = self.wait_for_recaptcha_completion()
                
                if recaptcha_completed:
                    print("✅ reCAPTCHA completed successfully!")
                    # Wait for reCAPTCHA to be processed
                    print("Waiting for reCAPTCHA verification to complete...")
                    time.sleep(1)  # Reduced to half: 2s → 1s
                else:
                    print("⚠️ reCAPTCHA timeout - proceeding anyway...")
                
            except NoSuchElementException:
                print("✅ No reCAPTCHA found or already solved")
            
            # Wait a bit more for any dynamic changes after reCAPTCHA
            time.sleep(0.5)  # Reduced to half: 1s → 0.5s
            
            # Click the Vote button in the dialog with multiple selectors
            vote_button_selectors = [
                "//button[contains(text(), 'Vote') and contains(@class, 'btn-primary')]",  # Most specific match
                "//button[text()='Vote']",  # Exact text match
                "//button[contains(text(), 'VOTE NOW')]",
                "//button[contains(text(), 'Vote Now')]", 
                "//button[contains(text(), 'Vote')]",
                "//button[contains(@class, 'btn-primary')]",  # Primary buttons are usually submit buttons
                "//button[contains(@class, 'lmd-btn')]",
                "//button[contains(@class, 'vote')]",
                "//input[@type='submit']",
                "//button[@type='submit']",
                "//button[contains(@id, 'vote')]",
                "//div[contains(@class, 'modal')]//button[contains(text(), 'Vote')]",
                "//div[contains(@class, 'popup')]//button[contains(text(), 'Vote')]"
            ]
            
            print("Looking for vote button in dialog after reCAPTCHA...")
            vote_button_found = False
            
            for selector in vote_button_selectors:
                try:
                    dialog_vote_buttons = self.driver.find_elements(By.XPATH, selector)
                    for button in dialog_vote_buttons:
                        if button.is_displayed() and button.is_enabled():
                            button_text = button.text.strip()
                            button_class = button.get_attribute('class')
                            print(f"Found button: '{button_text}' with selector: {selector}")
                            print(f"Button class: {button_class}")
                            
                            # Check if it's likely a vote button (be more flexible)
                            is_vote_button = False
                            
                            # Primary criteria - exact matches
                            if (button_text.lower() == 'vote' or 
                                button_text.lower() == 'vote now' or
                                button_text.lower() == 'submit'):
                                is_vote_button = True
                                
                            # Secondary criteria - class-based
                            elif ('btn-primary' in button_class.lower() and 
                                  'close' not in button_class.lower()):
                                is_vote_button = True
                                
                            # Tertiary criteria - text contains vote
                            elif (any(word in button_text.lower() for word in ['vote', 'submit', 'confirm']) and
                                  not any(word in button_class.lower() for word in ['close', 'cancel'])):
                                is_vote_button = True
                            
                            if is_vote_button:
                                
                                print(f"Attempting to click Vote button: '{button_text}'")
                                
                                # Try multiple click methods
                                click_success = False
                                
                                # Method 1: Regular click
                                try:
                                    button.click()
                                    click_success = True
                                    print("✅ Vote button clicked successfully (Regular click)")
                                except Exception as e:
                                    print(f"Regular click failed: {e}")
                                
                                # Method 2: JavaScript click
                                if not click_success:
                                    try:
                                        self.driver.execute_script("arguments[0].click();", button)
                                        click_success = True
                                        print("✅ Vote button clicked successfully (JavaScript click)")
                                    except Exception as e:
                                        print(f"JavaScript click failed: {e}")
                                
                                # Method 3: Action chains
                                if not click_success:
                                    try:
                                        from selenium.webdriver.common.action_chains import ActionChains
                                        actions = ActionChains(self.driver)
                                        actions.move_to_element(button).click().perform()
                                        click_success = True
                                        print("✅ Vote button clicked successfully (Action chains)")
                                    except Exception as e:
                                        print(f"Action chains click failed: {e}")
                                
                                if click_success:
                                    time.sleep(1)  # Reduced to half: 2s → 1s - Wait for response
                                    vote_button_found = True
                                    break
                                    
                except Exception as e:
                    print(f"Selector {selector} failed: {e}")
                    continue
                
                if vote_button_found:
                    break
            
            if vote_button_found:
                print("✅ Vote button clicked in dialog")
                return True
            
            # If specific vote button not found, debug what's available
            print("❌ No vote button found with text matching. Debugging available buttons...")
            try:
                all_buttons = self.driver.find_elements(By.XPATH, "//div[contains(@class, 'modal') or contains(@class, 'popup')]//button")
                print(f"Total buttons found in dialog: {len(all_buttons)}")
                
                for i, button in enumerate(all_buttons):
                    if button.is_displayed():
                        button_text = button.text.strip()
                        button_class = button.get_attribute('class')
                        button_id = button.get_attribute('id')
                        button_onclick = button.get_attribute('onclick')
                        is_enabled = button.is_enabled()
                        
                        print(f"Button {i+1}:")
                        print(f"  Text: '{button_text}'")
                        print(f"  Class: '{button_class}'")
                        print(f"  ID: '{button_id}'")
                        print(f"  OnClick: '{button_onclick}'")
                        print(f"  Enabled: {is_enabled}")
                        
                        # Try to click any button that looks like a vote button
                        if (is_enabled and 
                            not any(word in (button_text + button_class).lower() for word in ['close', 'cancel', 'x']) and
                            (button_text or 'btn' in button_class.lower())):
                            
                            print(f"  Attempting to click this button...")
                            try:
                                button.click()
                                time.sleep(0.5)  # Reduced to half: 1s → 0.5s
                                print(f"  ✅ Successfully clicked button: '{button_text}'")
                                return True
                            except Exception as e:
                                print(f"  ❌ Failed to click: {e}")
                                try:
                                    self.driver.execute_script("arguments[0].click();", button)
                                    time.sleep(0.5)  # Reduced to half: 1s → 0.5s
                                    print(f"  ✅ Successfully clicked with JavaScript: '{button_text}'")
                                    return True
                                except Exception as e2:
                                    print(f"  ❌ JavaScript click also failed: {e2}")
                        
            except Exception as e:
                print(f"Failed to debug dialog buttons: {e}")
            
            print("⚠️  No vote button found in dialog - continuing anyway")
            return True  # Continue even if we can't find the vote button
            
        except Exception as e:
            print(f"❌ First-time dialog handling failed: {e}")
            return False

    def wait_for_recaptcha_completion(self, timeout=60):
        """Wait for reCAPTCHA to be completed by checking if checkbox is checked"""
        try:
            print("⏳ Waiting for reCAPTCHA completion (automatic detection)...")
            print("   Please solve the reCAPTCHA - no need to press Enter!")
            
            start_time = time.time()
            
            while time.time() - start_time < timeout:
                try:
                    # Multiple selectors for reCAPTCHA checkbox/completion indicators
                    recaptcha_selectors = [
                        "//div[@class='recaptcha-checkbox-checkmark']",  # Standard reCAPTCHA checkbox
                        "//span[@aria-checked='true']",  # Checked state
                        "//div[contains(@class, 'recaptcha-checkbox-checked')]",  # Checked class
                        "//iframe[contains(@src, 'recaptcha')]/..//div[contains(@class, 'checked')]",  # Parent checked
                        "//div[@id='recaptcha-anchor'][contains(@class, 'recaptcha-checkbox-checked')]",  # Specific ID
                    ]
                    
                    # Also check for "I'm not a robot" completion
                    completion_indicators = [
                        "//*[contains(text(), \"I'm not a robot\")]/..//span[@aria-checked='true']",
                        "//div[contains(@class, 'recaptcha-checkbox-checkmark') and @style]",  # Visible checkmark
                        "//div[@class='recaptcha-checkbox-border'][contains(@style, 'display: none')]",  # Border hidden when checked
                    ]
                    
                    all_selectors = recaptcha_selectors + completion_indicators
                    
                    for selector in all_selectors:
                        try:
                            element = self.driver.find_element(By.XPATH, selector)
                            if element.is_displayed():
                                # Additional verification - check if the element indicates completion
                                aria_checked = element.get_attribute('aria-checked')
                                class_name = element.get_attribute('class')
                                
                                if (aria_checked == 'true' or 
                                    'checked' in class_name.lower() or
                                    'checkmark' in class_name.lower()):
                                    print(f"✅ reCAPTCHA checkbox detected as checked!")
                                    return True
                        except:
                            continue
                    
                    # Alternative method: Check for the presence of reCAPTCHA response token
                    try:
                        response_token = self.driver.execute_script(
                            "return document.getElementById('g-recaptcha-response') ? document.getElementById('g-recaptcha-response').value : null;"
                        )
                        if response_token and len(response_token) > 10:  # Valid token is usually long
                            print("✅ reCAPTCHA response token detected!")
                            return True
                    except:
                        pass
                    
                    # Show progress every 5 seconds
                    elapsed = time.time() - start_time
                    if elapsed > 0 and int(elapsed) % 5 == 0:
                        remaining = timeout - elapsed
                        print(f"   ⏱️  Still waiting for reCAPTCHA... ({remaining:.0f}s remaining)")
                    
                    time.sleep(1)  # Check every second
                    
                except Exception as e:
                    print(f"   Error checking reCAPTCHA status: {e}")
                    time.sleep(1)
                    continue
            
            print(f"⚠️ reCAPTCHA completion timeout after {timeout} seconds")
            return False
            
        except Exception as e:
            print(f"❌ reCAPTCHA completion check failed: {e}")
            return False
            
    def handle_thank_you_dialog(self):
        """Handle the 'Thank You for Voting!' dialog"""
        try:
            print("Looking for Thank You dialog...")
            
            # Wait a moment for the dialog to appear
            time.sleep(0.5)  # Reduced to half: 1s → 0.5s            # Multiple selectors for thank you messages
            thank_you_selectors = [
                "//*[contains(text(), 'Thank You for Voting')]",
                "//*[contains(text(), 'Thank you for voting')]",
                "//*[contains(text(), 'Thanks for voting')]",
                "//*[contains(text(), 'Vote successful')]",
                "//*[contains(text(), 'Success')]"
            ]
            
            thank_you_found = False
            for selector in thank_you_selectors:
                try:
                    thank_you_element = self.driver.find_element(By.XPATH, selector)
                    if thank_you_element.is_displayed():
                        print(f"✅ Thank You dialog found: {selector}")
                        thank_you_found = True
                        break
                except:
                    continue
            
            if not thank_you_found:
                print("⚠️  No Thank You dialog found, checking for other success indicators...")
                # Sometimes the dialog might not contain exact text
                time.sleep(0.5)  # Reduced to half: 1s → 0.5s
                return True
            
            # Look for close button with multiple selectors
            close_selectors = [
                "//button[contains(@class, 'close')]",
                "//button[contains(text(), 'Close')]",
                "//button[contains(text(), 'OK')]",
                "//button[contains(@class, 'btn-close')]",
                "//span[contains(@class, 'close')]",
                "//*[@aria-label='Close']",
                "//button[contains(@class, 'modal-close')]",
                "//div[contains(@class, 'modal')]//button",
                "//i[contains(@class, 'close')]"
            ]
            
            for selector in close_selectors:
                try:
                    close_button = self.driver.find_element(By.XPATH, selector)
                    if close_button.is_displayed():
                        print(f"Closing Thank You dialog: {selector}")
                        try:
                            close_button.click()
                        except:
                            self.driver.execute_script("arguments[0].click();", close_button)
                        time.sleep(0.5)  # Reduced to half: 1s → 0.5s
                        print("✅ Thank You dialog closed")
                        return True
                except:
                    continue
            
            # If no close button found, try pressing Escape key
            try:
                print("No close button found, trying Escape key...")
                from selenium.webdriver.common.keys import Keys
                self.driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)
                time.sleep(0.5)  # Reduced to half: 1s → 0.5s
                return True
            except:
                pass
            
            # Last resort: click outside the dialog
            print("Trying to click outside dialog...")
            self.driver.execute_script("document.body.click();")
            time.sleep(0.5)  # Reduced to half: 1s → 0.5s
            
            return True
            
        except Exception as e:
            print(f"❌ Thank You dialog handling failed: {e}")
            return True  # Continue anyway
            
    def debug_page_info(self):
        """Debug method to print page information"""
        print("\n🔍 Debug Information:")
        print(f"Current URL: {self.driver.current_url}")
        print(f"Page Title: {self.driver.title}")
        print(f"Target Candidate: Avani Kakekochhi (ID: 8)")
        
        # Check for vote buttons
        try:
            vote_buttons = self.driver.find_elements(By.XPATH, "//button[contains(@onclick, 'getVote')]")
            print(f"Vote buttons found: {len(vote_buttons)}")
            
            # Specifically look for Avani's button
            avani_button = None
            try:
                avani_button = self.driver.find_element(By.XPATH, "//button[@onclick=\"getVote('8')\"]")
                print(f"✅ Avani Kakekochhi's vote button found: {avani_button.get_attribute('onclick')}")
            except:
                print("❌ Avani Kakekochhi's vote button not found")
            
            for i, btn in enumerate(vote_buttons[:3]):  # Show first 3
                print(f"  Button {i+1}: {btn.get_attribute('onclick')}")
        except:
            print("No vote buttons found")
        
        # Check for modals/dialogs
        try:
            modals = self.driver.find_elements(By.XPATH, "//div[contains(@class, 'modal') or contains(@class, 'dialog')]")
            print(f"Modals/Dialogs found: {len(modals)}")
        except:
            print("No modals found")
        
        print("=" * 50)
            
    def vote_sequence(self, is_first_time=False):
        """Execute a single voting sequence"""
        try:
            # Add debug info
            self.debug_page_info()
            
            if not self.click_vote_button():
                print("❌ Failed to click vote button")
                return False
                
            if is_first_time:
                if not self.handle_first_time_dialog():
                    print("❌ Failed to handle first-time dialog")
                    return False
            
            if not self.handle_thank_you_dialog():
                print("❌ Failed to handle thank you dialog")
                return False
                
            return True
            
        except Exception as e:
            print(f"❌ Vote sequence error: {e}")
            return False
        
    def run_voting_bot(self, total_votes=10):
        """Run the complete voting bot for a single cycle"""
        try:
            self.setup_driver()
            self.open_page()
            
            print(f"Starting voting process for {total_votes} votes...")
            
            for vote_count in range(total_votes):
                print(f"\n--- Vote {vote_count + 1}/{total_votes} ---")
                
                is_first_time = (vote_count == 0)
                
                if self.vote_sequence(is_first_time):
                    print(f"Vote {vote_count + 1} completed successfully")
                else:
                    print(f"Vote {vote_count + 1} failed")
                    break
                
                # Wait between votes
                if vote_count < total_votes - 1:
                    print("Waiting 0.5 seconds before next vote...")  # Reduced to half: 1s → 0.5s
                    time.sleep(0.5)  # Reduced to half: 1s → 0.5s
            
            print(f"\nVoting cycle completed! Total votes cast: {vote_count + 1}")
            return vote_count + 1  # Return actual votes cast
            
        except Exception as e:
            print(f"An error occurred: {str(e)}")
            return 0  # Return 0 votes if failed
            
        finally:
            if self.driver:
                print("Closing browser...")
                time.sleep(1)  # Reduced to half: 2s → 1s - Give time to see the final result
                self.driver.quit()
                self.driver = None
                self.wait = None

    def run_multiple_cycles(self, cycles=1, votes_per_cycle=10):
        """Run multiple voting cycles, reopening browser between each cycle"""
        total_votes_cast = 0
        
        print(f"Starting {cycles} voting cycles with {votes_per_cycle} votes each...")
        print(f"Total votes to be cast: {cycles * votes_per_cycle}")
        print("=" * 60)
        
        for cycle in range(cycles):
            print(f"\n🔄 CYCLE {cycle + 1}/{cycles}")
            print("=" * 40)
            
            votes_in_cycle = self.run_voting_bot(votes_per_cycle)
            total_votes_cast += votes_in_cycle
            
            if cycle < cycles - 1:  # Not the last cycle
                print(f"\n✅ Cycle {cycle + 1} complete! Votes cast: {votes_in_cycle}")
                print(f"� Cumulative votes cast so far: {total_votes_cast}")
                print(f"�💤 Waiting 2 seconds before starting next cycle...")
                time.sleep(2)  # Brief pause between cycles
            else:
                print(f"\n🎉 All cycles complete!")
        
        print("=" * 60)
        print(f"🏆 FINAL RESULTS:")
        print(f"   Cycles completed: {cycles}")
        print(f"   Total votes cast: {total_votes_cast}")
        print(f"   Target votes: {cycles * votes_per_cycle}")
        success_rate = (total_votes_cast / (cycles * votes_per_cycle)) * 100 if cycles > 0 else 0
        print(f"   Success rate: {success_rate:.1f}%")
        print("=" * 60)
        
        # Additional prominent display of total votes
        print(f"\n🎯 VOTE SUMMARY FOR AVANI KAKEKOCHHI:")
        print(f"   ╔══════════════════════════════════════╗")
        print(f"   ║        TOTAL VOTES CAST: {total_votes_cast:<3}        ║")
        print(f"   ╚══════════════════════════════════════╝")
        
        if total_votes_cast >= cycles * votes_per_cycle:
            print(f"   🎉 SUCCESS! All {total_votes_cast} votes cast successfully!")
        elif total_votes_cast > 0:
            print(f"   ✅ PARTIAL SUCCESS! {total_votes_cast} out of {cycles * votes_per_cycle} votes cast")
        else:
            print(f"   ❌ NO VOTES CAST - Please check for errors")
        
        print(f"\n   Thank you for supporting Avani Kakekochhi! 💫")
        print("=" * 60)


def main():
    """Main function to run the vote bot for Avani Kakekochhi"""
    
    # Get number of cycles from user
    print("=" * 60)
    print("Miss Diva 2025 Vote Bot - Avani Kakekochhi")
    print("=" * 60)
    
    while True:
        try:
            cycles = int(input("How many voting cycles do you want to run? (Each cycle = 10 votes): "))
            if cycles > 0:
                break
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Please enter a valid number.")
    
    total_votes = cycles * 10
    
    print(f"Configuration:")
    print(f"  - Cycles: {cycles}")
    print(f"  - Votes per cycle: 10")
    print(f"  - Total votes: {total_votes}")
    print(f"  - Target: Avani Kakekochhi")
    print(f"  - Browser will restart after each cycle")
    print("Note: You may need to manually solve reCAPTCHA on the first vote of each cycle")
    print("=" * 60)
    
    # Confirm before starting
    confirm = input("Start voting process? (y/n): ").lower().strip()
    if confirm not in ['y', 'yes']:
        print("Voting cancelled.")
        return
    
    # Start the multi-cycle voting process
    bot = VoteBot()
    bot.run_multiple_cycles(cycles=cycles, votes_per_cycle=10)


if __name__ == "__main__":
    main()
