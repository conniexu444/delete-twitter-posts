#!/usr/bin/env python3
"""
Twitter Post Deletion Service - Browser Automation Version
Uses Playwright to control your browser and delete posts without needing the Twitter API.
"""

import asyncio
import time
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeoutError
import os
from dotenv import load_dotenv


class TwitterBrowserDeleter:
    """Handles browser automation for Twitter deletion operations."""

    def __init__(self, headless: bool = False, slow_mo: int = 100):
        """
        Initialize the TwitterBrowserDeleter.

        Args:
            headless: Run browser in headless mode (no visible window)
            slow_mo: Slow down operations by specified milliseconds (helps avoid detection)
        """
        self.headless = headless
        self.slow_mo = slow_mo
        self.browser = None
        self.context = None
        self.page = None

    async def start_browser(self):
        """Start the browser and create a new page."""
        print("🚀 Starting browser...")
        self.playwright = await async_playwright().start()

        # Launch browser (using Chromium)
        self.browser = await self.playwright.chromium.launch(
            headless=self.headless,
            slow_mo=self.slow_mo
        )

        # Create a new context (like an incognito window)
        self.context = await self.browser.new_context(
            viewport={'width': 1280, 'height': 800},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )

        # Create a new page
        self.page = await self.context.new_page()
        print("✓ Browser started")

    async def login(self, username: str = None, password: str = None):
        """
        Navigate to Twitter and handle login.

        Args:
            username: Twitter username/email/phone (optional - will use manual login if not provided)
            password: Twitter password (optional - will use manual login if not provided)
        """
        print("\n🔐 Navigating to Twitter login...")
        await self.page.goto('https://twitter.com/login', wait_until='networkidle')

        if username and password:
            print("⚠️  Automated login can be detected by Twitter. Manual login is recommended.")
            print("Attempting automated login...")

            try:
                # Wait for username input
                await self.page.wait_for_selector('input[autocomplete="username"]', timeout=10000)
                await self.page.fill('input[autocomplete="username"]', username)

                # Click next
                await self.page.click('text="Next"')
                await asyncio.sleep(2)

                # Check if password field appears
                try:
                    await self.page.wait_for_selector('input[name="password"]', timeout=5000)
                    await self.page.fill('input[name="password"]', password)

                    # Click login
                    await self.page.click('text="Log in"')
                    await asyncio.sleep(3)

                except Exception:
                    print("⚠️  Additional verification may be required. Please complete manually.")

            except Exception as e:
                print(f"⚠️  Automated login failed: {str(e)}")
                print("Please log in manually in the browser window.")
        else:
            print("\n⚠️  Please log in manually in the browser window.")
            print("Waiting for you to complete login...")

        # Wait for login to complete (home timeline should load)
        try:
            await self.page.wait_for_url('https://twitter.com/home', timeout=120000)
            print("✓ Logged in successfully")
        except PlaywrightTimeoutError:
            # Try alternative check - look for tweet composer
            try:
                await self.page.wait_for_selector('[data-testid="SideNav_NewTweet_Button"]', timeout=10000)
                print("✓ Logged in successfully")
            except:
                print("⚠️  Login verification timeout. Continuing anyway...")

    async def get_username(self) -> str:
        """Extract the logged-in username from the page."""
        try:
            # Look for the profile link in the sidebar
            profile_link = await self.page.query_selector('a[data-testid="AppTabBar_Profile_Link"]')
            if profile_link:
                href = await profile_link.get_attribute('href')
                username = href.strip('/').split('/')[-1]
                return username
        except:
            pass

        print("⚠️  Could not auto-detect username")
        return input("Please enter your Twitter username (without @): ")

    async def scroll_and_load(self, max_scrolls: int = 50):
        """
        Scroll the page to load more content.

        Args:
            max_scrolls: Maximum number of scroll attempts
        """
        previous_height = 0
        scrolls = 0

        while scrolls < max_scrolls:
            # Scroll to bottom
            await self.page.evaluate('window.scrollTo(0, document.body.scrollHeight)')
            await asyncio.sleep(2)

            # Check if we've loaded more content
            current_height = await self.page.evaluate('document.body.scrollHeight')

            if current_height == previous_height:
                break

            previous_height = current_height
            scrolls += 1

    async def unfavorite_all_tweets(self, dry_run: bool = False, max_tweets: int = None) -> int:
        """
        Unfavorite all liked tweets.

        Args:
            dry_run: If True, only count tweets without unfavoriting
            max_tweets: Maximum number of tweets to unfavorite (None for all)

        Returns:
            Number of tweets unfavorited
        """
        print("\n" + "=" * 60)
        print("Step 1: Unfavoriting all liked tweets")
        print("=" * 60)

        # Get username
        username = await self.get_username()

        # Navigate to likes page
        likes_url = f'https://twitter.com/{username}/likes'
        print(f"📱 Navigating to {likes_url}")
        await self.page.goto(likes_url, wait_until='networkidle')
        await asyncio.sleep(3)

        count = 0
        consecutive_failures = 0
        max_consecutive_failures = 5

        while True:
            if max_tweets and count >= max_tweets:
                break

            # Find all unlike buttons on the current viewport
            unlike_buttons = await self.page.query_selector_all('[data-testid="unlike"]')

            if not unlike_buttons:
                # Scroll to load more
                print("🔄 Scrolling to load more tweets...")
                await self.scroll_and_load(max_scrolls=3)

                # Check again
                unlike_buttons = await self.page.query_selector_all('[data-testid="unlike"]')

                if not unlike_buttons:
                    consecutive_failures += 1
                    if consecutive_failures >= max_consecutive_failures:
                        print("✓ No more liked tweets found")
                        break
                    continue
                else:
                    consecutive_failures = 0
            else:
                consecutive_failures = 0

            # Click the first unlike button
            button = unlike_buttons[0]

            try:
                # Get tweet text for logging
                tweet_text = "tweet"
                try:
                    article = await button.evaluate_handle('button => button.closest("article")')
                    text_element = await article.query_selector('[data-testid="tweetText"]')
                    if text_element:
                        tweet_text = await text_element.inner_text()
                        tweet_text = tweet_text[:50] + "..." if len(tweet_text) > 50 else tweet_text
                except:
                    pass

                count += 1

                if dry_run:
                    print(f"[DRY RUN] Would unfavorite tweet {count}: {tweet_text}")
                    # Scroll past this tweet
                    await button.evaluate('button => button.scrollIntoView()')
                    await asyncio.sleep(0.5)
                else:
                    # Click the unlike button
                    await button.click()
                    print(f"✓ Unfavorited tweet {count}: {tweet_text}")
                    await asyncio.sleep(1)  # Rate limiting

            except Exception as e:
                print(f"⚠️  Error processing tweet: {str(e)}")
                continue

        action = "Would unfavorite" if dry_run else "Unfavorited"
        print(f"\n✓ {action} {count} tweets")
        return count

    async def delete_all_tweets(self, dry_run: bool = False, max_tweets: int = None) -> int:
        """
        Delete all tweets from the authenticated user's timeline.

        Args:
            dry_run: If True, only count tweets without deleting
            max_tweets: Maximum number of tweets to delete (None for all)

        Returns:
            Number of tweets deleted
        """
        print("\n" + "=" * 60)
        print("Step 2: Deleting all tweets")
        print("=" * 60)

        # Get username
        username = await self.get_username()

        # Navigate to profile
        profile_url = f'https://twitter.com/{username}'
        print(f"📱 Navigating to {profile_url}")
        await self.page.goto(profile_url, wait_until='networkidle')
        await asyncio.sleep(3)

        count = 0
        consecutive_failures = 0
        max_consecutive_failures = 5

        while True:
            if max_tweets and count >= max_tweets:
                break

            # Find all tweet menu buttons (three dots)
            # Look for the caret/more button on tweets
            menu_buttons = await self.page.query_selector_all('[data-testid="caret"]')

            if not menu_buttons:
                # Scroll to load more
                print("🔄 Scrolling to load more tweets...")
                await self.scroll_and_load(max_scrolls=3)

                # Check again
                menu_buttons = await self.page.query_selector_all('[data-testid="caret"]')

                if not menu_buttons:
                    consecutive_failures += 1
                    if consecutive_failures >= max_consecutive_failures:
                        print("✓ No more tweets found")
                        break
                    continue
                else:
                    consecutive_failures = 0
            else:
                consecutive_failures = 0

            # Click the first menu button
            button = menu_buttons[0]

            try:
                # Get tweet text for logging
                tweet_text = "tweet"
                try:
                    article = await button.evaluate_handle('button => button.closest("article")')
                    text_element = await article.query_selector('[data-testid="tweetText"]')
                    if text_element:
                        tweet_text = await text_element.inner_text()
                        tweet_text = tweet_text[:50] + "..." if len(tweet_text) > 50 else tweet_text
                except:
                    pass

                count += 1

                if dry_run:
                    print(f"[DRY RUN] Would delete tweet {count}: {tweet_text}")
                    # Scroll past this tweet
                    await button.evaluate('button => button.scrollIntoView()')
                    await asyncio.sleep(0.5)
                else:
                    # Click the menu button
                    await button.scroll_into_view_if_needed()
                    await button.click()
                    await asyncio.sleep(1)

                    # Look for "Delete" option in the menu
                    try:
                        delete_button = await self.page.wait_for_selector('[data-testid="Dropdown"] [role="menuitem"]:has-text("Delete")', timeout=3000)
                        await delete_button.click()
                        await asyncio.sleep(1)

                        # Confirm deletion
                        confirm_button = await self.page.wait_for_selector('[data-testid="confirmationSheetConfirm"]', timeout=3000)
                        await confirm_button.click()

                        print(f"✓ Deleted tweet {count}: {tweet_text}")
                        await asyncio.sleep(2)  # Rate limiting

                    except PlaywrightTimeoutError:
                        print(f"⚠️  Could not find delete button for tweet {count} (might be a retweet or reply)")
                        # Press Escape to close menu
                        await self.page.keyboard.press('Escape')
                        await asyncio.sleep(0.5)
                        continue

            except Exception as e:
                print(f"⚠️  Error processing tweet: {str(e)}")
                # Try to close any open dialogs
                try:
                    await self.page.keyboard.press('Escape')
                except:
                    pass
                continue

        action = "Would delete" if dry_run else "Deleted"
        print(f"\n✓ {action} {count} tweets")
        return count

    async def close(self):
        """Close the browser."""
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()
        print("\n✓ Browser closed")


async def main():
    """Main CLI interface."""
    print("=" * 60)
    print("Twitter/X Post Deletion Service - Browser Automation")
    print("=" * 60)
    print("\nThis version uses browser automation (no API costs!)")

    # Ask about manual vs automated login
    print("\n⚠️  Login Options:")
    print("1. Manual login (RECOMMENDED - safer and more reliable)")
    print("2. Automated login (may be detected by Twitter)")

    login_choice = input("\nChoose option (1 or 2): ").strip()

    username = None
    password = None

    if login_choice == "2":
        username = input("Twitter username/email/phone: ").strip()
        password = input("Twitter password: ").strip()

    # Confirm action
    print("\n⚠️  WARNING: This will permanently delete all your tweets and unfavorite all liked tweets!")
    print("=" * 60)
    response = input("\nDo you want to proceed? Type 'yes' to continue: ")

    if response.lower() != 'yes':
        print("\n✓ Operation cancelled.")
        return

    # Ask about dry run
    dry_run_response = input("\nDo you want to do a dry run first? Type 'yes' for dry run: ")
    dry_run = dry_run_response.lower() == 'yes'

    if dry_run:
        print("\n📋 Running in DRY RUN mode (no actual changes will be made)")

    # Ask about headless mode
    headless_response = input("\nRun browser in headless mode (no window)? Type 'yes' for headless: ")
    headless = headless_response.lower() == 'yes'

    # Initialize deleter
    deleter = TwitterBrowserDeleter(headless=headless, slow_mo=100)

    try:
        # Start browser
        await deleter.start_browser()

        # Login
        await deleter.login(username, password)

        # Unfavorite all tweets
        unfavorited_count = await deleter.unfavorite_all_tweets(dry_run=dry_run)

        # Delete all tweets
        deleted_count = await deleter.delete_all_tweets(dry_run=dry_run)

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

        # Wait before closing
        if not headless:
            input("\nPress Enter to close the browser...")

    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()

    finally:
        await deleter.close()


if __name__ == "__main__":
    asyncio.run(main())
