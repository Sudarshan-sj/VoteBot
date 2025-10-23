#!/usr/bin/env python3
"""
Test script to run a single vote and see detailed logs
"""

from vote_bot import VoteBot

def test_single_vote():
    """Test a single vote with detailed logging"""
    bot = VoteBot()
    
    print("🧪 Testing single vote with detailed logging...")
    print("=" * 50)
    
    try:
        bot.setup_driver()
        bot.open_page()
        
        print("\n🎯 Starting single vote test...")
        
        # Run just one vote
        success = bot.vote_sequence(is_first_time=True)
        
        if success:
            print("✅ Single vote test completed successfully!")
        else:
            print("❌ Single vote test failed")
            
        print("\nKeeping browser open for 10 seconds for manual inspection...")
        import time
        time.sleep(10)
        
    except Exception as e:
        print(f"❌ Test error: {e}")
    finally:
        if bot.driver:
            bot.driver.quit()

if __name__ == "__main__":
    test_single_vote()
