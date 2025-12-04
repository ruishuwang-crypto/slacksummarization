#!/usr/bin/env python3
"""
Configuration validation utility.
Run this to check if your .env file is properly configured.
"""
import os
import sys


def validate_env_file():
    """Validate that .env file exists and is properly configured."""
    print("Slack Summarization Agent - Configuration Validator")
    print("=" * 60)
    print()
    
    # Check if .env exists
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        print()
        print("Please create a .env file based on .env.example:")
        print("  cp .env.example .env")
        print()
        return False
    
    print("✓ .env file found")
    print()
    
    # Load and validate configuration
    from config import Config
    
    try:
        config = Config()
        errors = config.validate()
        
        if errors:
            print("❌ Configuration errors found:")
            print()
            for error in errors:
                print(f"  - {error}")
            print()
            print("Please update your .env file to fix these issues.")
            return False
        
        # Display configuration (without showing token)
        print("✓ Configuration is valid!")
        print()
        print("Current settings:")
        print("-" * 60)
        
        token = config.slack_bot_token
        if token:
            masked_token = token[:10] + "..." + token[-4:] if len(token) > 14 else "***"
        else:
            masked_token = "(not set)"
        
        print(f"  Slack Bot Token: {masked_token}")
        print(f"  Channels: {', '.join(config.channels)}")
        print(f"  Time Range: {config.time_range_hours} hours")
        print(f"  Max Messages: {config.max_messages}")
        print("-" * 60)
        print()
        
        print("You're ready to run the agent!")
        print("Run: python3 agent.py")
        print()
        
        return True
        
    except Exception as e:
        print(f"❌ Error loading configuration: {e}")
        return False


def main():
    """Main entry point."""
    try:
        success = validate_env_file()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
