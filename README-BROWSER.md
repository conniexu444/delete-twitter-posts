# Twitter/X Post Deletion Service - Browser Automation Version

A Python service that uses **browser automation** to clean up your Twitter/X account - **no API costs required!**

This version controls your actual browser (like Puppeteer) to:
- Unfavorite all liked tweets
- Delete all your tweets (including retweets)

## Why Browser Automation?

✅ **Free**: No Twitter API costs
✅ **Simple**: No need to apply for API access or manage tokens
✅ **Visual**: Watch the process happen in real-time (optional)
✅ **Reliable**: Works with your existing Twitter account

## Prerequisites

- **Python 3.7+** installed on your system
- A Twitter/X account with login credentials
- Chrome, Firefox, or another modern browser

## Installation

1. Install dependencies:
```bash
pip install -r requirements-browser.txt
```

2. Install Playwright browsers (only needed first time):
```bash
playwright install chromium
```

That's it! No API keys needed.

## Usage

Run the browser automation script:
```bash
python twitter_deleter_browser.py
```

### What Happens:

1. **Browser Launch**: The script opens a browser window
2. **Login**: You can log in manually (recommended) or provide credentials
3. **Confirmation**: The script asks for confirmation before proceeding
4. **Dry Run Option**: Test without making changes (recommended first time)
5. **Unfavorite Process**: The script navigates to your likes and unfavorites them
6. **Delete Process**: The script navigates to your tweets and deletes them
7. **Summary**: Shows how many tweets were processed

### Example Session

```
============================================================
Twitter/X Post Deletion Service - Browser Automation
============================================================

This version uses browser automation (no API costs!)

⚠️  Login Options:
1. Manual login (RECOMMENDED - safer and more reliable)
2. Automated login (may be detected by Twitter)

Choose option (1 or 2): 1

⚠️  WARNING: This will permanently delete all your tweets and unfavorite all liked tweets!
============================================================

Do you want to proceed? Type 'yes' to continue: yes

Do you want to do a dry run first? Type 'yes' for dry run: yes

📋 Running in DRY RUN mode (no actual changes will be made)

Run browser in headless mode (no window)? Type 'yes' for headless: no

🚀 Starting browser...
✓ Browser started

🔐 Navigating to Twitter login...

⚠️  Please log in manually in the browser window.
Waiting for you to complete login...

✓ Logged in successfully

============================================================
Step 1: Unfavoriting all liked tweets
============================================================
📱 Navigating to https://twitter.com/yourusername/likes
[DRY RUN] Would unfavorite tweet 1: This is a sample tweet...
[DRY RUN] Would unfavorite tweet 2: Another tweet...
...

✓ Would unfavorite 567 tweets

============================================================
Step 2: Deleting all tweets
============================================================
📱 Navigating to https://twitter.com/yourusername
[DRY RUN] Would delete tweet 1: My tweet text...
[DRY RUN] Would delete tweet 2: Another tweet...
...

✓ Would delete 1234 tweets

============================================================
Summary
============================================================
Would unfavorite: 567 tweets
Would delete: 1234 tweets

To actually perform these actions, run again and select 'no' for dry run.

Press Enter to close the browser...
```

## Features

### Manual Login (Recommended)
When you choose manual login:
- The browser window opens to Twitter's login page
- You log in yourself (safer, more reliable)
- The script waits until you're logged in
- Then proceeds with the deletion process

### Automated Login (Optional)
If you choose automated login:
- Provide your username and password
- The script attempts to log in automatically
- ⚠️ May trigger Twitter security checks
- Falls back to manual login if issues occur

### Dry Run Mode
Always recommended for first run:
- Shows what would be deleted without actually deleting
- Counts the number of tweets/likes
- Helps verify the script is working correctly

### Headless Mode
Run without a visible browser window:
- Useful for scheduled tasks
- Faster performance
- Can't watch the process visually

### Rate Limiting
The script includes built-in delays to:
- Avoid triggering Twitter's rate limits
- Appear more human-like
- Prevent account issues

## Command Line Options

The script is interactive and will ask you for:
- Login method (manual or automated)
- Username/password (if automated)
- Confirmation to proceed
- Dry run preference
- Headless mode preference

## How It Works

The script uses Playwright to:

1. **Launch Browser**: Opens Chromium in automated mode
2. **Navigate to Twitter**: Goes to twitter.com
3. **Login**: Handles login (manual or automated)
4. **Navigate to Likes**: Goes to your likes page
5. **Scroll & Click**: Scrolls to load tweets, clicks "unlike" buttons
6. **Navigate to Profile**: Goes to your profile
7. **Find & Delete**: Finds tweet menus, clicks delete, confirms
8. **Repeat**: Continues until all tweets are processed

## Troubleshooting

### "Login failed" or security check
- Use manual login instead of automated
- Twitter may require 2FA or email verification
- Log in manually in the browser window

### Script can't find tweets
- Twitter's interface may have changed
- Scroll manually to verify tweets are loading
- Check your internet connection

### Process is slow
- This is normal! Browser automation is slower than API
- The script includes delays to avoid detection
- For 1000+ tweets, expect 30+ minutes

### Browser closes immediately
- Make sure you selected "no" for headless mode
- Check for error messages in the console
- Try running in non-headless mode first

### "Element not found" errors
- Twitter's HTML structure may have changed
- Create an issue on GitHub with the error details
- The script may need updates for new Twitter layouts

## Comparison: API vs Browser

| Feature | API Version | Browser Version |
|---------|-------------|-----------------|
| Cost | Paid ($100+/month) | Free |
| Speed | Fast | Slower |
| Setup | Complex (API keys) | Simple |
| Reliability | Very reliable | May break if Twitter changes UI |
| Detection Risk | None | Low (with delays) |
| Visual Feedback | Terminal only | Can watch in browser |

## Important Notes

⚠️ **Warning**: This action is **permanent** and **cannot be undone**!

- Deleted tweets cannot be recovered
- The script only processes tweets visible in your browser
- Very old tweets may not load automatically
- Twitter may have scrolling/loading limits
- Run in dry run mode first!

## Security

- Your credentials are never stored (if using automated login)
- The script runs locally on your machine
- No data is sent to third parties
- Browser session is isolated
- You can watch everything happening (non-headless mode)

## Performance Tips

- **Headless mode**: Faster but can't see progress
- **Visible mode**: Slower but you can watch it work
- **Internet speed**: Faster connection = faster loading
- **Tweet count**: 100 tweets ≈ 5 minutes, 1000 tweets ≈ 30-60 minutes

## Advanced Usage

### Running Programmatically

You can import and use the class in your own scripts:

```python
import asyncio
from twitter_deleter_browser import TwitterBrowserDeleter

async def cleanup_twitter():
    deleter = TwitterBrowserDeleter(headless=False, slow_mo=100)

    try:
        await deleter.start_browser()
        await deleter.login()  # Manual login

        # Unfavorite all
        await deleter.unfavorite_all_tweets(dry_run=False)

        # Delete all tweets
        await deleter.delete_all_tweets(dry_run=False)

    finally:
        await deleter.close()

asyncio.run(cleanup_twitter())
```

### Limiting Deletions

To delete only the first N tweets:

```python
# Delete only 100 tweets
await deleter.delete_all_tweets(dry_run=False, max_tweets=100)

# Unfavorite only 50 tweets
await deleter.unfavorite_all_tweets(dry_run=False, max_tweets=50)
```

## Technical Details

- Built with [Playwright](https://playwright.dev/python/) - modern browser automation
- Uses Chromium browser (can be changed to Firefox or WebKit)
- Implements smart scrolling to load all tweets
- Includes error handling and retry logic
- Uses CSS selectors based on Twitter's data-testid attributes

## License

This project is provided as-is for personal use.

## Disclaimer

This tool is for educational purposes. Use it responsibly and at your own risk. The authors are not responsible for any data loss or account issues resulting from the use of this tool. Always run in dry run mode first!

---

**Need help?** Check the main README.md or create an issue on GitHub.
