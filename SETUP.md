# Setup Guide: Getting Twitter API Credentials

This guide will walk you through obtaining the necessary Twitter API credentials.

## Step-by-Step Instructions

### 1. Create a Twitter Developer Account

1. Go to [Twitter Developer Portal](https://developer.twitter.com/en/portal/dashboard)
2. Sign in with your Twitter account
3. If you haven't already, apply for a developer account
   - Select your use case (you can choose "Hobbyist" → "Exploring the API")
   - Fill out the required information
   - Accept the terms and conditions
   - Wait for approval (usually instant for basic access)

### 2. Create a New App

1. Once approved, go to the [Developer Portal Dashboard](https://developer.twitter.com/en/portal/dashboard)
2. Click on **"Projects & Apps"** in the left sidebar
3. Click **"+ Create App"** or **"+ New Project"**
4. Follow the wizard:
   - **Project Name**: Choose a name (e.g., "Twitter Cleanup")
   - **Use Case**: Select "Making a bot" or "Exploring the API"
   - **Project Description**: Describe your project (e.g., "Personal tool to clean up my Twitter account")
   - **App Name**: Choose a unique name for your app

### 3. Set App Permissions

**IMPORTANT**: You must set the app to have **Read and Write** permissions!

1. In your app's dashboard, click on the **"Settings"** tab
2. Scroll down to **"App permissions"**
3. Click **"Edit"**
4. Select **"Read and Write"** (NOT just "Read")
5. Click **"Save"**

### 4. Generate API Keys

1. Go to the **"Keys and tokens"** tab
2. You'll see several sections:

#### API Key and Secret (Consumer Keys)
- Click **"Regenerate"** if keys are not visible
- Copy and save these:
  - **API Key** → This is your `TWITTER_API_KEY`
  - **API Key Secret** → This is your `TWITTER_API_SECRET`

#### Access Token and Secret
- Scroll down to "Authentication Tokens"
- Click **"Generate"** under "Access Token and Secret"
- **IMPORTANT**: Make sure it says "Created with Read and Write permissions"
- Copy and save these:
  - **Access Token** → This is your `TWITTER_ACCESS_TOKEN`
  - **Access Token Secret** → This is your `TWITTER_ACCESS_TOKEN_SECRET`

#### Bearer Token (Optional but Recommended)
- This should be visible in the "Bearer Token" section
- Click **"Regenerate"** if not visible
- Copy this → This is your `TWITTER_BEARER_TOKEN`

### 5. Add Credentials to .env File

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Open `.env` in a text editor and fill in your credentials:
   ```env
   TWITTER_API_KEY=your_api_key_here
   TWITTER_API_SECRET=your_api_secret_here
   TWITTER_ACCESS_TOKEN=your_access_token_here
   TWITTER_ACCESS_TOKEN_SECRET=your_access_token_secret_here
   TWITTER_BEARER_TOKEN=your_bearer_token_here
   ```

3. Save the file

### 6. Verify Setup

Run the script to verify your credentials:
```bash
python twitter_deleter.py
```

If authentication succeeds, you'll see:
```
✓ Authenticated as: @your_username
```

## Common Issues

### "Authentication failed" Error
- Double-check all credentials are correctly copied
- Ensure there are no extra spaces or quotes around the values
- Verify your app has "Read and Write" permissions

### "Read-only permissions" Error
- Your app doesn't have Write permissions
- Go to app Settings → App permissions → Change to "Read and Write"
- **IMPORTANT**: After changing permissions, you must regenerate your Access Token and Secret!

### "App does not have the required permissions"
- Regenerate your Access Token and Secret after setting Read and Write permissions
- Make sure you're using the newly generated tokens

## Security Reminders

- Never share your API keys or tokens
- Never commit your `.env` file to git (it's already in `.gitignore`)
- If you accidentally expose your keys, regenerate them immediately
- These credentials give full access to your Twitter account

## Rate Limits

Twitter API has rate limits:
- **User Timeline**: 900 requests per 15 minutes (≈180,000 tweets per 15 min)
- **Favorites List**: 75 requests per 15 minutes (≈15,000 favorites per 15 min)
- **Delete Tweet**: 300 requests per 15 minutes
- **Unfavorite**: 1,000 requests per 24 hours

The service automatically handles rate limits by waiting when limits are hit.

## Additional Resources

- [Twitter API Documentation](https://developer.twitter.com/en/docs)
- [Tweepy Documentation](https://docs.tweepy.org/)
- [Twitter Developer Portal](https://developer.twitter.com/en/portal/dashboard)
