# Slack Summarization Agent

A Python-based agent that connects to Slack workspaces, retrieves messages from specified channels, and generates concise summaries highlighting key discussion points, decisions, action items, and questions.

## Features

- 🔐 **Secure Authentication**: Uses Slack Bot Token for API access
- 📊 **Intelligent Summarization**: Extracts key topics, decisions, action items, and questions
- ⏱️ **Configurable Time Ranges**: Retrieve messages from custom time periods
- 🔄 **Multi-Channel Support**: Process multiple channels in a single run
- 🛡️ **Robust Error Handling**: Handles authentication failures, rate limits, and network issues
- 📝 **Readable Output**: Generates well-formatted summaries with timestamps and user attribution

## Prerequisites

- Python 3.7 or higher
- A Slack workspace with admin access to create a bot
- Slack Bot Token with appropriate permissions

## Installation

1. **Clone the repository** (or navigate to the project directory):
   ```bash
   cd /path/to/slacksummarization
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**:
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and fill in your configuration:
   ```
   SLACK_BOT_TOKEN=xoxb-your-actual-token-here
   SLACK_CHANNELS=general,random
   TIME_RANGE_HOURS=24
   MAX_MESSAGES=1000
   ```

## Slack Bot Setup

To use this agent, you need to create a Slack Bot and obtain a Bot Token:

### 1. Create a Slack App

1. Go to [Slack API Apps](https://api.slack.com/apps)
2. Click **"Create New App"**
3. Choose **"From scratch"**
4. Enter an **App Name** (e.g., "Summarization Bot")
5. Select your **workspace**
6. Click **"Create App"**

### 2. Configure Bot Permissions

1. In your app settings, navigate to **"OAuth & Permissions"**
2. Scroll to **"Scopes"** → **"Bot Token Scopes"**
3. Add the following OAuth scopes:
   - `channels:history` - View messages in public channels
   - `channels:read` - View basic information about public channels
   - `groups:history` - View messages in private channels (if needed)
   - `groups:read` - View basic information about private channels (if needed)
   - `users:read` - View people in the workspace

### 3. Install Bot to Workspace

1. Scroll to the top of the **"OAuth & Permissions"** page
2. Click **"Install to Workspace"**
3. Review permissions and click **"Allow"**
4. Copy the **"Bot User OAuth Token"** (starts with `xoxb-`)
5. Add this token to your `.env` file as `SLACK_BOT_TOKEN`

### 4. Add Bot to Channels

The bot needs to be invited to channels before it can read messages:

1. Open Slack and go to the channel you want to summarize
2. Type `/invite @YourBotName` (replace with your bot's name)
3. Press Enter

Repeat for all channels you want to monitor.

## Configuration

Edit the `.env` file to customize the agent's behavior:

| Variable | Description | Example |
|----------|-------------|---------|
| `SLACK_BOT_TOKEN` | Your Slack Bot User OAuth Token | `xoxb-1234...` |
| `SLACK_CHANNELS` | Comma-separated list of channel names or IDs | `general,random` |
| `TIME_RANGE_HOURS` | Number of hours to look back for messages | `24` |
| `MAX_MESSAGES` | Maximum messages to retrieve per channel | `1000` |

## Usage

### Basic Usage

Run the agent with your configured settings:

```bash
python agent.py
```

### Example Output

```
Initializing Slack Summarization Agent...
Testing Slack API connection...
✓ Successfully connected to Slack

Processing 2 channel(s)...
Time range: Last 24 hours
Max messages per channel: 1000

Processing channel: general
  Retrieving messages from #general...
  Retrieved 45 message(s)
  Generating summary...

================================================================================
SLACK CHANNEL SUMMARY: #general
================================================================================

Time Range: Last 24 hours
From: 2024-01-15 09:00:00
To:   2024-01-16 09:00:00

Total Messages: 45
Participants: 8

--------------------------------------------------------------------------------
KEY TOPICS DISCUSSED:
--------------------------------------------------------------------------------
project, release, deployment, testing, feature, backend

--------------------------------------------------------------------------------
DECISIONS MADE (3):
--------------------------------------------------------------------------------
1. [2024-01-15 14:30:22] @john.doe:
   We've decided to go with option B for the database migration

2. [2024-01-15 16:45:10] @jane.smith:
   Approved the new feature for release next week

--------------------------------------------------------------------------------
ACTION ITEMS (5):
--------------------------------------------------------------------------------
1. [2024-01-15 15:20:30] @alice:
   I will update the documentation by end of day

2. [2024-01-15 17:00:00] @bob:
   Need to review the pull request before deployment

...
```

## Architecture

The agent consists of several modular components:

- **`agent.py`**: Main entry point and orchestration logic
- **`config.py`**: Configuration management and validation
- **`slack_client.py`**: Slack API client wrapper with error handling
- **`summarizer.py`**: Message analysis and summarization engine

## Error Handling

The agent handles various error scenarios:

- **Authentication Failures**: Validates token on startup
- **API Rate Limits**: Implements exponential backoff and retry logic
- **Network Issues**: Graceful error messages and recovery
- **Invalid Channels**: Warns about inaccessible channels and continues
- **Missing Configuration**: Validates all required settings before running

## Troubleshooting

### "Authentication failed" error

- Verify your `SLACK_BOT_TOKEN` is correct and starts with `xoxb-`
- Check that your Slack app is installed to the workspace
- Ensure the token hasn't been revoked

### "Channel not found" error

- Verify channel names are correct (without `#` prefix)
- For private channels, ensure your bot has access
- Try using the channel ID instead of the name

### "Rate limited" message

- The agent automatically handles rate limits with backoff
- If persistent, reduce `MAX_MESSAGES` or increase time between runs

### No messages retrieved

- Ensure the bot has been invited to the channel (`/invite @BotName`)
- Check that messages exist in the specified time range
- Verify the bot has the required OAuth scopes

## Development

### Running Tests

```bash
# Install dev dependencies
pip install pytest

# Run tests (when implemented)
pytest
```

### Code Structure

```
slacksummarization/
├── agent.py           # Main application entry point
├── config.py          # Configuration management
├── slack_client.py    # Slack API wrapper
├── summarizer.py      # Summarization logic
├── requirements.txt   # Python dependencies
├── .env.example       # Example configuration
└── README.md          # This file
```

## Security Best Practices

- ⚠️ **Never commit `.env` file** or hardcode tokens
- 🔒 Store the Slack Bot Token securely
- 🔐 Use environment variables or secret management systems
- 👥 Limit bot permissions to only required scopes
- 🔄 Rotate tokens periodically

## Limitations

- Only retrieves messages the bot has access to
- Summarization is keyword-based (not AI-powered)
- Thread replies require additional API calls (not fully implemented)
- Media attachments are not analyzed

## Future Enhancements

Potential improvements for future versions:

- AI-powered summarization using LLMs
- Export summaries to files (JSON, Markdown, HTML)
- Scheduled automatic summaries
- Sentiment analysis
- Integration with other tools (Jira, GitHub, etc.)
- Web dashboard for viewing summaries

## License

See repository license for details.

## Support

For issues or questions, please open an issue in the repository.