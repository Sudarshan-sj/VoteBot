#!/usr/bin/env python3
"""
Detailed search for all candidates and their vote button IDs
"""

from vote_bot import VoteBot
from selenium.webdriver.common.by import By
import time

def list_all_candidates():
    """List all candidates and their vote button IDs"""
    bot = VoteBot()
    
    try:
        bot.setup_driver()
        bot.open_page()
        
        print("🔍 Listing all candidates and their vote button IDs...")
        
        # Find all vote buttons
        vote_buttons = bot.driver.find_elements(By.XPATH, "//button[contains(@onclick, 'getVote')]")
        
        print(f"Found {len(vote_buttons)} vote buttons total\n")
        
        candidates_found = []
        
        for i, button in enumerate(vote_buttons):
            onclick_value = button.get_attribute('onclick')
            candidate_id = onclick_value.split("'")[1] if onclick_value else "Unknown"
            
            # Try to find candidate name in the same card/container
            candidate_name = "Unknown"
            try:
                # Look for heading elements that might contain the name
                card_container = button.find_element(By.XPATH, "./ancestor::*[contains(@class, 'card') or contains(@class, 'col') or contains(@class, 'candidate')]")
                
                # Try different selectors for the name
                name_selectors = [
                    ".//h3", ".//h4", ".//h5", 
                    ".//*[contains(@class, 'name')]",
                    ".//*[contains(@class, 'title')]"
                ]
                
                for selector in name_selectors:
                    try:
                        name_element = card_container.find_element(By.XPATH, selector)
                        if name_element.text.strip():
                            candidate_name = name_element.text.strip()
                            break
                    except:
                        continue
                
                # If no name found, get all text and try to extract
                if candidate_name == "Unknown":
                    card_text = card_container.text.strip()
                    lines = [line.strip() for line in card_text.split('\n') if line.strip()]
                    # Usually the name is one of the first few lines
                    for line in lines[:5]:
                        if line and not line.upper() == line and len(line.split()) >= 2:
                            candidate_name = line
                            break
                            
            except Exception as e:
                print(f"Error finding name for button {i+1}: {e}")
            
            candidates_found.append({
                'id': candidate_id,
                'name': candidate_name,
                'button_index': i+1
            })
            
            print(f"Button {i+1}: ID='{candidate_id}' | Name='{candidate_name}'")
        
        print(f"\n🎯 Looking specifically for Avani Kakekochhi...")
        
        avani_candidates = [c for c in candidates_found if 'avani' in c['name'].lower() and 'kakekochhi' in c['name'].lower()]
        
        if avani_candidates:
            for candidate in avani_candidates:
                print(f"✅ Found Avani Kakekochhi: ID='{candidate['id']}' | Name='{candidate['name']}'")
        else:
            print("❌ Avani Kakekochhi not found in candidate list")
            print("\nAll candidates found:")
            for c in candidates_found:
                print(f"  - {c['name']} (ID: {c['id']})")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if bot.driver:
            bot.driver.quit()

if __name__ == "__main__":
    list_all_candidates()
