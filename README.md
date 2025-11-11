# Twitter/X Post Deletion Service

A Python service that allows you to clean up your Twitter/X account by:
- Unfavoriting all liked tweets
- Deleting all your tweets (including retweets)

## 🚀 Two Versions Available

### 1. Browser Automation Version (RECOMMENDED - FREE!)
**File**: `twitter_deleter_browser.py`

✅ **No API costs** - completely free
✅ **No API setup** - just run and log in
✅ **Visual feedback** - watch it work
❌ Slower than API
❌ May break if Twitter changes their UI

**Perfect for**: One-time cleanup, personal use, avoiding API costs

[📖 Browser Version Documentation](README-BROWSER.md)

### 2. API Version
**File**: `twitter_deleter.py`

✅ Fast and reliable
✅ Stable (won't break with UI changes)
❌ **Requires paid Twitter API access** ($100+/month)
❌ Complex setup with API keys

**Perfect for**: Automated/scheduled deletions, high-volume accounts

[📖 API Version Documentation](SETUP.md)

## Quick Start (Browser Version - No API Needed!)

```bash
# Install dependencies
pip install -r requirements-browser.txt

# Install browser
playwright install chromium

# Run the script
python twitter_deleter_browser.py
```

That's it! The browser will open and guide you through the process.

---

# API Version Documentation

> ⚠️ **Note**: The API version requires a paid Twitter API subscription ($100+/month). If you don't have API access, use the browser version above.

## Features

- **Safe Authentication**: Uses Twitter's official API with OAuth
- **Dry Run Mode**: Test the service without making any changes
- **Rate Limit Handling**: Automatically handles Twitter API rate limits
- **Progress Tracking**: Shows real-time progress as tweets are processed
- **Error Handling**: Continues operation even if individual tweets fail

## Prerequisites

Before using this service, you need to:

1. **Get Twitter API Credentials**:
   - Go to [Twitter Developer Portal](https://developer.twitter.com/en/portal/dashboard)
   - Create a new app or use an existing one
   - Generate API keys and access tokens
   - You'll need:
     - API Key (Consumer Key)
     - API Secret (Consumer Secret)
     - Access Token
     - Access Token Secret
     - Bearer Token (optional but recommended)

2. **Required Permissions**:
   - Your Twitter app must have **Read and Write** permissions
   - If you only have Read permissions, you won't be able to delete tweets

3. **Python 3.7+** installed on your system

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd delete-twitter-posts
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your credentials:
```bash
cp .env.example .env
```

4. Edit the `.env` file and add your Twitter API credentials:
```env
TWITTER_API_KEY=your_api_key_here
TWITTER_API_SECRET=your_api_secret_here
TWITTER_ACCESS_TOKEN=your_access_token_here
TWITTER_ACCESS_TOKEN_SECRET=your_access_token_secret_here
TWITTER_BEARER_TOKEN=your_bearer_token_here
```

## Usage

Run the service:
```bash
python twitter_deleter.py
```

The service will:
1. Authenticate with your Twitter account
2. Display your account statistics
3. Ask for confirmation before proceeding
4. Offer a dry run option (recommended first time)
5. Unfavorite all liked tweets
6. Delete all your tweets
7. Display a summary of actions taken

### Dry Run (Recommended First)

On your first run, select "yes" when asked about dry run mode. This will show you what would be deleted without actually deleting anything.

### Example Session

```
============================================================
Twitter/X Post Deletion Service
============================================================
✓ Authenticated as: @your_username

Account: @your_username (Your Name)
Tweets: 1234
Likes: 567
Followers: 100
Following: 150

⚠️  WARNING: This will permanently delete all your tweets and unfavorite all liked tweets!
============================================================

Do you want to proceed? Type 'yes' to continue: yes

Do you want to do a dry run first? Type 'yes' for dry run: yes

📋 Running in DRY RUN mode (no actual changes will be made)

============================================================
Step 1: Unfavoriting all liked tweets
============================================================
🔍 Fetching liked tweets...
[DRY RUN] Would unfavorite tweet 123456: This is a sample tweet...

✓ Would unfavorite 567 tweets

============================================================
Step 2: Deleting all tweets
============================================================
🔍 Fetching your tweets...
[DRY RUN] Would delete tweet 789012: Another sample tweet...

✓ Would delete 1234 tweets

============================================================
Summary
============================================================
Would unfavorite: 567 tweets
Would delete: 1234 tweets

To actually perform these actions, run again and select 'no' for dry run.
```

## Important Notes

⚠️ **Warning**: This action is **permanent** and **cannot be undone**!

- Deleted tweets cannot be recovered
- The service processes all tweets it can access through the API
- Very old tweets might not be accessible through the API
- Rate limits may cause the process to take some time for accounts with many tweets
- The service will automatically wait when rate limits are hit

## Security

- Your credentials are stored in `.env` file which is ignored by git
- Never commit your `.env` file to version control
- Never share your API credentials with anyone
- The service only performs read and delete operations on your own account

## Troubleshooting

### Authentication Errors
- Verify your credentials are correct in `.env`
- Ensure your Twitter app has Read and Write permissions
- Regenerate your access tokens if needed

### Rate Limit Errors
- The service automatically waits when rate limits are hit
- For very large accounts, the process may take several hours

### Tweets Not Deleting
- Check that your app has Write permissions
- Some tweets may be protected or have restrictions
- Very old tweets might not be accessible

## Technical Details

- Built with [Tweepy](https://www.tweepy.org/) - Python library for Twitter API
- Uses Twitter API v1.1 for legacy endpoints (favorites, timeline)
- Uses Twitter API v2 for modern features
- Implements exponential backoff for rate limiting
- Processes tweets in batches of 200

## License

This project is provided as-is for personal use.

## Disclaimer

This tool is for educational purposes. Use it responsibly and at your own risk. The authors are not responsible for any data loss or account issues resulting from the use of this tool.
