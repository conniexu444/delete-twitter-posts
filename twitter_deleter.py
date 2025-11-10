#!/usr/bin/env python3
"""
Twitter Post Deletion Service
A service to unfavorite and delete all your Twitter posts.
"""

import tweepy
import os
import sys
import time
from typing import Optional
from dotenv import load_dotenv


class TwitterDeleter:
    """Handles authentication and deletion operations for Twitter/X."""

    def __init__(self, api_key: str, api_secret: str, access_token: str,
                 access_token_secret: str, bearer_token: Optional[str] = None):
        """
        Initialize the TwitterDeleter with API credentials.

        Args:
            api_key: Twitter API Key
            api_secret: Twitter API Secret
            access_token: Twitter Access Token
            access_token_secret: Twitter Access Token Secret
            bearer_token: Optional Bearer Token for API v2
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.access_token = access_token
        self.access_token_secret = access_token_secret
        self.bearer_token = bearer_token

        # Authenticate with Twitter API v1.1 (for legacy endpoints)
        auth = tweepy.OAuthHandler(api_key, api_secret)
        auth.set_access_token(access_token, access_token_secret)
        self.api_v1 = tweepy.API(auth, wait_on_rate_limit=True)

        # Authenticate with Twitter API v2
        self.client = tweepy.Client(
            bearer_token=bearer_token,
            consumer_key=api_key,
            consumer_secret=api_secret,
            access_token=access_token,
            access_token_secret=access_token_secret,
            wait_on_rate_limit=True
        )

        # Verify credentials
        try:
            self.user = self.api_v1.verify_credentials()
            print(f"✓ Authenticated as: @{self.user.screen_name}")
        except Exception as e:
            raise Exception(f"Authentication failed: {str(e)}")

    def unfavorite_all_tweets(self, dry_run: bool = False) -> int:
        """
        Unfavorite all liked tweets.

        Args:
            dry_run: If True, only count tweets without unfavoriting

        Returns:
            Number of tweets unfavorited
        """
        print("\n🔍 Fetching liked tweets...")
        count = 0

        try:
            for tweet in tweepy.Cursor(self.api_v1.get_favorites,
                                       screen_name=self.user.screen_name,
                                       count=200).items():
                count += 1

                if dry_run:
                    print(f"[DRY RUN] Would unfavorite tweet {tweet.id}: {tweet.text[:50]}...")
                else:
                    try:
                        self.api_v1.destroy_favorite(tweet.id)
                        print(f"✓ Unfavorited tweet {tweet.id}: {tweet.text[:50]}...")
                        time.sleep(0.5)  # Rate limiting precaution
                    except tweepy.TweepyException as e:
                        print(f"✗ Error unfavoriting tweet {tweet.id}: {str(e)}")
                        continue

        except tweepy.TweepyException as e:
            print(f"Error fetching favorites: {str(e)}")

        action = "Would unfavorite" if dry_run else "Unfavorited"
        print(f"\n✓ {action} {count} tweets")
        return count

    def delete_all_tweets(self, dry_run: bool = False) -> int:
        """
        Delete all tweets from the authenticated user's timeline.

        Args:
            dry_run: If True, only count tweets without deleting

        Returns:
            Number of tweets deleted
        """
        print("\n🔍 Fetching your tweets...")
        count = 0

        try:
            for tweet in tweepy.Cursor(self.api_v1.user_timeline,
                                       screen_name=self.user.screen_name,
                                       count=200,
                                       include_rts=True).items():
                count += 1

                if dry_run:
                    print(f"[DRY RUN] Would delete tweet {tweet.id}: {tweet.text[:50]}...")
                else:
                    try:
                        self.api_v1.destroy_status(tweet.id)
                        print(f"✓ Deleted tweet {tweet.id}: {tweet.text[:50]}...")
                        time.sleep(0.5)  # Rate limiting precaution
                    except tweepy.TweepyException as e:
                        print(f"✗ Error deleting tweet {tweet.id}: {str(e)}")
                        continue

        except tweepy.TweepyException as e:
            print(f"Error fetching tweets: {str(e)}")

        action = "Would delete" if dry_run else "Deleted"
        print(f"\n✓ {action} {count} tweets")
        return count

    def get_user_stats(self) -> dict:
        """Get statistics about the user's account."""
        return {
            'username': self.user.screen_name,
            'name': self.user.name,
            'tweets_count': self.user.statuses_count,
            'favorites_count': self.user.favourites_count,
            'followers_count': self.user.followers_count,
            'following_count': self.user.friends_count,
        }


def load_credentials_from_env() -> dict:
    """Load Twitter credentials from .env file."""
    load_dotenv()

    credentials = {
        'api_key': os.getenv('TWITTER_API_KEY'),
        'api_secret': os.getenv('TWITTER_API_SECRET'),
        'access_token': os.getenv('TWITTER_ACCESS_TOKEN'),
        'access_token_secret': os.getenv('TWITTER_ACCESS_TOKEN_SECRET'),
        'bearer_token': os.getenv('TWITTER_BEARER_TOKEN'),
    }

    # Check if all required credentials are present
    missing = [k for k, v in credentials.items() if not v and k != 'bearer_token']
    if missing:
        raise ValueError(f"Missing required credentials: {', '.join(missing)}")

    return credentials


def main():
    """Main CLI interface."""
    print("=" * 60)
    print("Twitter/X Post Deletion Service")
    print("=" * 60)

    # Load credentials
    try:
        credentials = load_credentials_from_env()
    except ValueError as e:
        print(f"\n✗ Error: {str(e)}")
        print("\nPlease create a .env file with your Twitter API credentials.")
        print("See .env.example for the required format.")
        sys.exit(1)

    # Initialize deleter
    try:
        deleter = TwitterDeleter(**credentials)
    except Exception as e:
        print(f"\n✗ {str(e)}")
        sys.exit(1)

    # Display account stats
    stats = deleter.get_user_stats()
    print(f"\nAccount: @{stats['username']} ({stats['name']})")
    print(f"Tweets: {stats['tweets_count']}")
    print(f"Likes: {stats['favorites_count']}")
    print(f"Followers: {stats['followers_count']}")
    print(f"Following: {stats['following_count']}")

    # Confirm action
    print("\n⚠️  WARNING: This will permanently delete all your tweets and unfavorite all liked tweets!")
    print("=" * 60)
    response = input("\nDo you want to proceed? Type 'yes' to continue: ")

    if response.lower() != 'yes':
        print("\n✓ Operation cancelled.")
        sys.exit(0)

    # Ask about dry run
    dry_run_response = input("\nDo you want to do a dry run first? Type 'yes' for dry run: ")
    dry_run = dry_run_response.lower() == 'yes'

    if dry_run:
        print("\n📋 Running in DRY RUN mode (no actual changes will be made)")

    # Unfavorite all tweets
    print("\n" + "=" * 60)
    print("Step 1: Unfavoriting all liked tweets")
    print("=" * 60)
    unfavorited_count = deleter.unfavorite_all_tweets(dry_run=dry_run)

    # Delete all tweets
    print("\n" + "=" * 60)
    print("Step 2: Deleting all tweets")
    print("=" * 60)
    deleted_count = deleter.delete_all_tweets(dry_run=dry_run)

    # Summary
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    if dry_run:
        print(f"Would unfavorite: {unfavorited_count} tweets")
        print(f"Would delete: {deleted_count} tweets")
        print("\nTo actually perform these actions, run again and select 'no' for dry run.")
    else:
        print(f"✓ Unfavorited: {unfavorited_count} tweets")
        print(f"✓ Deleted: {deleted_count} tweets")
        print("\n✓ All done! Your Twitter account has been cleaned.")


if __name__ == "__main__":
    main()
