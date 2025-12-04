#!/bin/bash
# Quick start script for Slack Summarization Agent

set -e

echo "Slack Summarization Agent"
echo "========================="
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found!"
    echo "Creating .env from .env.example..."
    cp .env.example .env
    echo ""
    echo "Please edit .env and add your Slack Bot Token:"
    echo "  nano .env"
    echo ""
    echo "Then run this script again."
    exit 1
fi

# Check if dependencies are installed
if ! python3 -c "import slack_sdk" 2>/dev/null; then
    echo "Installing dependencies..."
    python3 -m pip install -r requirements.txt
    echo ""
fi

# Run the agent
echo "Starting agent..."
echo ""
python3 agent.py
