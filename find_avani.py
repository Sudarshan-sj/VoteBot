#!/usr/bin/env python3
"""
Find Avani Kakekochhi's vote button ID
"""

from vote_bot import VoteBot
from selenium.webdriver.common.by import By
import time

def find_avani_vote_button():
    """Find the correct vote button ID for Avani Kakekochhi"""
    bot = VoteBot()
    
    try:
        bot.setup_driver()
        bot.open_page()
        
        print("🔍 Searching for Avani Kakekochhi's vote button...")
        
        # Find all vote buttons
        vote_buttons = bot.driver.find_elements(By.XPATH, "//button[contains(@onclick, 'getVote')]")
        
        print(f"Found {len(vote_buttons)} vote buttons total")
        
        # Look for buttons near Avani's name
        for i, button in enumerate(vote_buttons):
            onclick_value = button.get_attribute('onclick')
            print(f"Button {i+1}: {onclick_value}")
            
            # Try to find the card container and check for Avani's name
            try:
                # Go up to find the card container
                card_container = button.find_element(By.XPATH, "./ancestor::div[contains(@class, 'card') or contains(@class, 'candidate')]")
                card_text = card_container.text.lower()
                
                if 'avani' in card_text and 'kakekochhi' in card_text:
                    print(f"🎯 Found Avani Kakekochhi's button: {onclick_value}")
                    return onclick_value.split("'")[1]  # Extract the ID
                    
            except:
                # If card structure is different, check nearby text
                try:
                    parent = button.find_element(By.XPATH, "./parent::*")
                    siblings_text = parent.text.lower()
                    if 'avani' in siblings_text and 'kakekochhi' in siblings_text:
                        print(f"🎯 Found Avani Kakekochhi's button: {onclick_value}")
                        return onclick_value.split("'")[1]
                except:
                    continue
        
        print("❌ Could not find Avani Kakekochhi's vote button")
        return None
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return None
    finally:
        if bot.driver:
            bot.driver.quit()

if __name__ == "__main__":
    candidate_id = find_avani_vote_button()
    if candidate_id:
        print(f"\n✅ Avani Kakekochhi's candidate ID: {candidate_id}")
    else:
        print("\n❌ Could not determine candidate ID")
