"""
Configuration management for the Slack Summarization Agent.
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Configuration class for Slack Summarization Agent."""
    
    def __init__(self):
        self.slack_bot_token = os.getenv('SLACK_BOT_TOKEN')
        self.channels = self._parse_channels(os.getenv('SLACK_CHANNELS', ''))
        self.time_range_hours = int(os.getenv('TIME_RANGE_HOURS', '24'))
        self.max_messages = int(os.getenv('MAX_MESSAGES', '1000'))
    
    def _parse_channels(self, channels_str):
        """Parse comma-separated channel list."""
        if not channels_str:
            return []
        return [ch.strip() for ch in channels_str.split(',') if ch.strip()]
    
    def validate(self):
        """Validate configuration settings."""
        errors = []
        
        if not self.slack_bot_token:
            errors.append("SLACK_BOT_TOKEN is required")
        
        if not self.channels:
            errors.append("SLACK_CHANNELS must contain at least one channel")
        
        if self.time_range_hours <= 0:
            errors.append("TIME_RANGE_HOURS must be greater than 0")
        
        if self.max_messages <= 0:
            errors.append("MAX_MESSAGES must be greater than 0")
        
        return errors
