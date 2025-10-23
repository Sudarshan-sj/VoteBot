#!/usr/bin/env python3
"""
Simple launcher for the Miss Diva 2025 Vote Bot
"""

from vote_bot import VoteBot


def main():
    print("🤖 Miss Diva 2025 Vote Bot Launcher - Avani Kakekochhi")
    print("=" * 60)
    
    try:
        # Get number of cycles from user
        while True:
            try:
                cycles = int(input("How many voting cycles? (Each cycle = 10 votes): "))
                if cycles > 0:
                    break
                else:
                    print("Please enter a positive number.")
            except ValueError:
                print("Please enter a valid number.")
        
        total_votes = cycles * 10
        
        print(f"\n📊 Configuration:")
        print(f"   • Cycles: {cycles}")
        print(f"   • Votes per cycle: 10")
        print(f"   • Total votes: {total_votes}")
        print(f"   • Target: Avani Kakekochhi (Candidate ID '8')")
        print(f"   • Browser: Chrome (Incognito mode)")
        print(f"   • Browser restarts after each cycle")
        
        print(f"\n⚠️  Important Notes:")
        print(f"   • You may need to solve reCAPTCHA on first vote of each cycle")
        print(f"   • Each cycle requires accepting terms & conditions")
        print(f"   • Browser will reopen automatically between cycles")
        
        # Confirm before starting
        confirm = input(f"\n🚀 Start {cycles} voting cycles for Avani Kakekochhi? (y/n): ").lower().strip()
        if confirm not in ['y', 'yes']:
            print("❌ Voting cancelled.")
            return
        
        print(f"\n🚀 Starting multi-cycle vote bot...")
        bot = VoteBot()
        bot.run_multiple_cycles(cycles=cycles, votes_per_cycle=10)
        
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled by user (Ctrl+C).")
    except Exception as e:
        print(f"❌ An error occurred: {str(e)}")


if __name__ == "__main__":
    main()
