"""
Slack API client for retrieving messages from channels.
"""
import time
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError


class SlackClient:
    """Handles Slack API interactions."""
    
    def __init__(self, token: str):
        self.client = WebClient(token=token)
        self._channel_cache = {}
    
    def test_connection(self) -> tuple[bool, Optional[str]]:
        """
        Test the Slack API connection and authentication.
        
        Returns:
            tuple: (success: bool, error_message: Optional[str])
        """
        try:
            response = self.client.auth_test()
            if response["ok"]:
                return True, None
            return False, "Authentication failed"
        except SlackApiError as e:
            return False, f"Slack API Error: {e.response['error']}"
        except Exception as e:
            return False, f"Connection error: {str(e)}"
    
    def get_channel_id(self, channel_name_or_id: str) -> Optional[str]:
        """
        Get channel ID from channel name or validate channel ID.
        
        Args:
            channel_name_or_id: Channel name (without #) or channel ID
        
        Returns:
            Channel ID if found, None otherwise
        """
        # If it looks like a channel ID, validate it
        if channel_name_or_id.startswith('C') and len(channel_name_or_id) == 11:
            return channel_name_or_id
        
        # Check cache first
        if channel_name_or_id in self._channel_cache:
            return self._channel_cache[channel_name_or_id]
        
        # Search for channel by name
        try:
            response = self.client.conversations_list(
                types="public_channel,private_channel",
                limit=1000
            )
            
            for channel in response["channels"]:
                if channel["name"] == channel_name_or_id.lstrip('#'):
                    channel_id = channel["id"]
                    self._channel_cache[channel_name_or_id] = channel_id
                    return channel_id
            
            return None
        except SlackApiError as e:
            print(f"Error fetching channels: {e.response['error']}")
            return None
    
    def get_messages(
        self,
        channel_id: str,
        hours_back: int = 24,
        max_messages: int = 1000
    ) -> tuple[List[Dict], Optional[str]]:
        """
        Retrieve messages from a Slack channel within a time range.
        
        Args:
            channel_id: The Slack channel ID
            hours_back: Number of hours to look back
            max_messages: Maximum number of messages to retrieve
        
        Returns:
            tuple: (messages: List[Dict], error_message: Optional[str])
        """
        messages = []
        oldest_timestamp = (datetime.now() - timedelta(hours=hours_back)).timestamp()
        
        try:
            cursor = None
            while len(messages) < max_messages:
                # Handle rate limiting with exponential backoff
                try:
                    response = self.client.conversations_history(
                        channel=channel_id,
                        oldest=str(oldest_timestamp),
                        limit=min(200, max_messages - len(messages)),
                        cursor=cursor
                    )
                except SlackApiError as e:
                    if e.response["error"] == "ratelimited":
                        retry_after = int(e.response.get("headers", {}).get("Retry-After", 60))
                        print(f"Rate limited. Waiting {retry_after} seconds...")
                        time.sleep(retry_after)
                        continue
                    else:
                        return messages, f"Slack API Error: {e.response['error']}"
                
                if not response["ok"]:
                    return messages, f"Failed to retrieve messages: {response.get('error', 'Unknown error')}"
                
                messages.extend(response["messages"])
                
                # Check if there are more messages
                if not response.get("has_more", False):
                    break
                
                cursor = response.get("response_metadata", {}).get("next_cursor")
                if not cursor:
                    break
                
                # Small delay to avoid rate limiting
                time.sleep(0.5)
            
            return messages, None
        
        except Exception as e:
            return messages, f"Error retrieving messages: {str(e)}"
    
    def get_user_info(self, user_id: str) -> Optional[str]:
        """
        Get user display name from user ID.
        
        Args:
            user_id: Slack user ID
        
        Returns:
            User display name or None if not found
        """
        try:
            response = self.client.users_info(user=user_id)
            if response["ok"]:
                user = response["user"]
                return user.get("profile", {}).get("display_name") or user.get("real_name") or user.get("name")
            return None
        except SlackApiError:
            return None
    
    def get_channel_name(self, channel_id: str) -> Optional[str]:
        """
        Get channel name from channel ID.
        
        Args:
            channel_id: Slack channel ID
        
        Returns:
            Channel name or None if not found
        """
        try:
            response = self.client.conversations_info(channel=channel_id)
            if response["ok"]:
                return response["channel"]["name"]
            return None
        except SlackApiError:
            return None
