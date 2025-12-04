# Quick Start Guide

Get up and running with the Slack Summarization Agent in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Create Slack Bot

1. Go to https://api.slack.com/apps
2. Click "Create New App" → "From scratch"
3. Name it (e.g., "Summary Bot") and select your workspace
4. Click "Create App"

## Step 3: Configure Bot Permissions

1. Go to "OAuth & Permissions" in the left sidebar
2. Scroll to "Bot Token Scopes"
3. Add these scopes:
   - `channels:history`
   - `channels:read`
   - `users:read`
4. Scroll up and click "Install to Workspace"
5. Click "Allow"
6. Copy the "Bot User OAuth Token" (starts with `xoxb-`)

## Step 4: Configure the Agent

```bash
# Copy the example config
cp .env.example .env

# Edit the config (use your preferred editor)
nano .env
```

Add your token and configure channels:
```
SLACK_BOT_TOKEN=xoxb-your-actual-token-here
SLACK_CHANNELS=general,random
TIME_RANGE_HOURS=24
MAX_MESSAGES=1000
```

## Step 5: Invite Bot to Channels

In each channel you want to summarize:
```
/invite @YourBotName
```

## Step 6: Run the Agent

```bash
# Validate configuration first (optional)
python3 validate_config.py

# Run the agent
python3 agent.py
```

Or use the convenience script:
```bash
./run.sh
```

## Troubleshooting

**"Authentication failed"**
- Double-check your token starts with `xoxb-`
- Make sure you copied the entire token

**"Channel not found"**
- Verify the channel name is correct (no # symbol)
- Make sure you invited the bot: `/invite @BotName`

**"Module not found"**
- Install dependencies: `pip install -r requirements.txt`

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [example_output.txt](example_output.txt) to see what to expect
- Run the test suite: `python3 test_summarizer.py`

## Common Use Cases

### Daily standup summary
```bash
# Set to last 24 hours in .env
TIME_RANGE_HOURS=24
python3 agent.py
```

### Weekly team sync
```bash
# Set to last 7 days
TIME_RANGE_HOURS=168
python3 agent.py
```

### Specific channel deep dive
```bash
# Edit .env to focus on one channel
SLACK_CHANNELS=engineering
python3 agent.py
```

## Getting Help

- Review error messages carefully - they're designed to be helpful
- Check the [README.md](README.md) for detailed troubleshooting
- Ensure all OAuth scopes are correctly configured
- Verify the bot is invited to the channels

Happy summarizing! 🎉
