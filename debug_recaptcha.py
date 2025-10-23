#!/usr/bin/env python3
"""
Debug script to specifically test reCAPTCHA + vote button clicking
"""

from vote_bot import VoteBot
from selenium.webdriver.common.by import By
import time

def debug_recaptcha_vote():
    """Debug the reCAPTCHA and vote button clicking process"""
    bot = VoteBot()
    
    try:
        bot.setup_driver()
        bot.open_page()
        
        print("🎯 Starting reCAPTCHA + Vote button debug test...")
        
        # Click the initial vote button to open dialog
        print("\n1. Clicking initial vote button...")
        if bot.click_vote_button():
            print("✅ Initial vote button clicked successfully")
        else:
            print("❌ Failed to click initial vote button")
            return
        
        time.sleep(3)
        
        # Check what's in the dialog before reCAPTCHA
        print("\n2. Checking dialog content before reCAPTCHA...")
        try:
            all_elements = bot.driver.find_elements(By.XPATH, "//div[contains(@class, 'modal') or contains(@class, 'popup')]//*")
            print(f"Total elements in dialog: {len(all_elements)}")
            
            # Look specifically for buttons
            buttons = bot.driver.find_elements(By.XPATH, "//div[contains(@class, 'modal') or contains(@class, 'popup')]//button")
            print(f"Buttons in dialog: {len(buttons)}")
            
            for i, btn in enumerate(buttons):
                if btn.is_displayed():
                    print(f"  Button {i+1}: '{btn.text}' (class: {btn.get_attribute('class')})")
        except Exception as e:
            print(f"Error checking dialog: {e}")
        
        # Handle terms checkbox
        print("\n3. Handling terms checkbox...")
        try:
            checkbox = bot.driver.find_element(By.XPATH, "//input[@type='checkbox']")
            if not checkbox.is_selected():
                checkbox.click()
                print("✅ Terms checkbox clicked")
            else:
                print("✅ Terms checkbox already selected")
        except:
            print("⚠️  No terms checkbox found")
        
        # Wait for user to solve reCAPTCHA
        print("\n4. Please solve reCAPTCHA manually...")
        input("Press Enter after solving reCAPTCHA...")
        
        # Wait and check dialog content after reCAPTCHA
        print("\n5. Checking dialog content after reCAPTCHA...")
        time.sleep(3)
        
        try:
            buttons = bot.driver.find_elements(By.XPATH, "//div[contains(@class, 'modal') or contains(@class, 'popup')]//button")
            print(f"Buttons in dialog after reCAPTCHA: {len(buttons)}")
            
            for i, btn in enumerate(buttons):
                if btn.is_displayed():
                    text = btn.text.strip()
                    cls = btn.get_attribute('class')
                    enabled = btn.is_enabled()
                    onclick = btn.get_attribute('onclick')
                    
                    print(f"\n  Button {i+1}:")
                    print(f"    Text: '{text}'")
                    print(f"    Class: '{cls}'")
                    print(f"    Enabled: {enabled}")
                    print(f"    OnClick: '{onclick}'")
                    
                    # Try to identify the vote button
                    if enabled and text and 'vote' in text.lower():
                        print(f"    🎯 This looks like the VOTE button!")
                        
                        try_click = input(f"    Try clicking this button? (y/n): ").lower().strip()
                        if try_click == 'y':
                            try:
                                btn.click()
                                print(f"    ✅ Button clicked successfully!")
                                time.sleep(3)
                                break
                            except Exception as e:
                                print(f"    ❌ Regular click failed: {e}")
                                try:
                                    bot.driver.execute_script("arguments[0].click();", btn)
                                    print(f"    ✅ JavaScript click successful!")
                                    time.sleep(3)
                                    break
                                except Exception as e2:
                                    print(f"    ❌ JavaScript click failed: {e2}")
        
        except Exception as e:
            print(f"Error checking post-reCAPTCHA dialog: {e}")
        
        print("\n6. Keeping browser open for manual inspection...")
        input("Press Enter to close browser...")
        
    except Exception as e:
        print(f"❌ Debug test error: {e}")
    finally:
        if bot.driver:
            bot.driver.quit()

if __name__ == "__main__":
    debug_recaptcha_vote()
