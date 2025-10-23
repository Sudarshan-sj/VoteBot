# Miss Diva 2025 Vote Bot

This bot automates the voting process on the Miss Diva 2025 webpage for a specific candidate.

## Features

- Opens the voting page in incognito mode
- Handles the first-time dialog with terms and conditions
- Manages reCAPTCHA (may require manual intervention)
- Automatically closes "Thank You" dialogs
- Repeats the voting process for a specified number of times
- Includes error handling and recovery

## Requirements

- Python 3.7+
- Chrome browser installed
- Internet connection

## Installation

1. Install the required packages:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install selenium webdriver-manager
```

## Usage

Run the bot:
```bash
python vote_bot.py
```

The bot will:
1. Open Chrome in incognito mode
2. Navigate to the Miss Diva 2025 voting page
3. Click the "Vote now" button for candidate ID '8'
4. Handle the first-time dialog (terms & conditions, reCAPTCHA)
5. Close thank you dialogs
6. Repeat the process 9 more times (10 total votes)

## Important Notes

### reCAPTCHA Handling
- The bot will detect reCAPTCHA and pause for manual solving
- When prompted, solve the reCAPTCHA manually and press Enter to continue

### Customization
You can modify the following in `vote_bot.py`:
- `total_votes`: Change the number of votes to cast
- Candidate ID: Change `getVote('8')` to vote for a different candidate
- Wait times: Adjust `time.sleep()` values for different timing

### Error Handling
The bot includes error handling for:
- Missing elements
- Timeouts
- Dialog detection failures

## Troubleshooting

1. **Chrome driver issues**: The bot automatically downloads the correct ChromeDriver
2. **Element not found**: The webpage structure might have changed
3. **reCAPTCHA blocking**: Solve manually when prompted
4. **Rate limiting**: The bot includes delays between votes

## Legal Disclaimer

This bot is for educational purposes. Make sure you comply with the website's terms of service and voting rules. Use responsibly and respect rate limits.

## Structure

```
VoteBot/
├── vote_bot.py          # Main bot script
├── requirements.txt     # Python dependencies
└── README.md           # This file
```
