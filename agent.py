#!/usr/bin/env python3
"""
Slack Summarization Agent

Main entry point for the Slack summarization agent.
Retrieves messages from specified channels and generates summaries.
"""
import sys
from config import Config
from slack_client import SlackClient
from summarizer import MessageSummarizer


class SlackSummarizationAgent:
    """Main agent class that orchestrates the summarization process."""
    
    def __init__(self, config: Config):
        self.config = config
        self.slack_client = None
        self.summarizer = MessageSummarizer()
    
    def initialize(self) -> bool:
        """
        Initialize the agent and test Slack connection.
        
        Returns:
            True if initialization successful, False otherwise
        """
        print("Initializing Slack Summarization Agent...")
        
        # Validate configuration
        errors = self.config.validate()
        if errors:
            print("\nConfiguration errors:")
            for error in errors:
                print(f"  - {error}")
            return False
        
        # Initialize Slack client
        self.slack_client = SlackClient(self.config.slack_bot_token)
        
        # Test connection
        print("Testing Slack API connection...")
        success, error = self.slack_client.test_connection()
        if not success:
            print(f"\nFailed to connect to Slack: {error}")
            return False
        
        print("✓ Successfully connected to Slack")
        return True
    
    def run(self) -> int:
        """
        Run the summarization agent.
        
        Returns:
            Exit code (0 for success, non-zero for failure)
        """
        if not self.initialize():
            return 1
        
        print(f"\nProcessing {len(self.config.channels)} channel(s)...")
        print(f"Time range: Last {self.config.time_range_hours} hours")
        print(f"Max messages per channel: {self.config.max_messages}\n")
        
        # Process each channel
        for channel_name_or_id in self.config.channels:
            if not self._process_channel(channel_name_or_id):
                print(f"Warning: Failed to process channel '{channel_name_or_id}'\n")
        
        print("\nSummarization complete!")
        return 0
    
    def _process_channel(self, channel_name_or_id: str) -> bool:
        """
        Process a single channel and generate summary.
        
        Args:
            channel_name_or_id: Channel name or ID
        
        Returns:
            True if successful, False otherwise
        """
        print(f"Processing channel: {channel_name_or_id}")
        
        # Get channel ID
        channel_id = self.slack_client.get_channel_id(channel_name_or_id)
        if not channel_id:
            print(f"  Error: Channel '{channel_name_or_id}' not found or not accessible")
            return False
        
        # Get channel name for display
        channel_name = self.slack_client.get_channel_name(channel_id)
        if not channel_name:
            channel_name = channel_name_or_id
        
        # Retrieve messages
        print(f"  Retrieving messages from #{channel_name}...")
        messages, error = self.slack_client.get_messages(
            channel_id,
            self.config.time_range_hours,
            self.config.max_messages
        )
        
        if error:
            print(f"  Error retrieving messages: {error}")
            return False
        
        print(f"  Retrieved {len(messages)} message(s)")
        
        if not messages:
            print(f"  No messages found in the last {self.config.time_range_hours} hours")
            print()
            return True
        
        # Generate summary
        print(f"  Generating summary...")
        summary = self.summarizer.summarize(
            messages,
            channel_name,
            self.config.time_range_hours
        )
        
        # Format and display summary
        formatted_summary = self.summarizer.format_summary(
            summary,
            user_lookup=self.slack_client.get_user_info
        )
        
        print()
        print(formatted_summary)
        print()
        
        return True


def main():
    """Main entry point."""
    try:
        config = Config()
        agent = SlackSummarizationAgent(config)
        exit_code = agent.run()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Exiting...")
        sys.exit(130)
    except Exception as e:
        print(f"\nUnexpected error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
