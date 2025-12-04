#!/usr/bin/env python3
"""
Test script for the summarizer module.
Can be run without Slack API access to verify the summarization logic.
"""
from summarizer import MessageSummarizer
from datetime import datetime


def create_mock_messages():
    """Create mock Slack messages for testing."""
    base_time = datetime.now().timestamp()
    
    messages = [
        {
            'ts': str(base_time - 3600),
            'user': 'U123456',
            'text': 'We need to decide on the database migration strategy. What do you all think?'
        },
        {
            'ts': str(base_time - 3500),
            'user': 'U234567',
            'text': 'I think we should go with the blue-green deployment approach.'
        },
        {
            'ts': str(base_time - 3400),
            'user': 'U345678',
            'text': 'Agreed! That decision makes sense for our use case.'
        },
        {
            'ts': str(base_time - 3200),
            'user': 'U456789',
            'text': 'I will update the documentation by end of day. Task assigned to me.'
        },
        {
            'ts': str(base_time - 3000),
            'user': 'U567890',
            'text': 'How do we handle backwards compatibility? This is a question we need to address.'
        },
        {
            'ts': str(base_time - 2800),
            'user': 'U123456',
            'text': 'We decided to use PostgreSQL for the new feature.',
            'reply_count': 5
        },
        {
            'ts': str(base_time - 2600),
            'user': 'U234567',
            'text': 'I need to review the pull request before deployment tomorrow.'
        },
        {
            'ts': str(base_time - 2400),
            'user': 'U345678',
            'text': 'Can someone clarify the requirements? I\'m confused about the API design.'
        },
        {
            'ts': str(base_time - 2200),
            'user': 'U456789',
            'text': 'We should schedule a meeting to discuss the roadmap.'
        },
        {
            'ts': str(base_time - 2000),
            'user': 'U567890',
            'text': 'The consensus is to proceed with the current approach.',
            'reply_count': 3
        },
    ]
    
    return messages


def test_summarizer():
    """Test the summarization functionality."""
    print("Testing Slack Summarization Logic")
    print("=" * 80)
    print()
    
    # Create mock messages
    messages = create_mock_messages()
    print(f"Created {len(messages)} mock messages")
    
    # Initialize summarizer
    summarizer = MessageSummarizer()
    print("Initialized MessageSummarizer")
    print()
    
    # Generate summary
    print("Generating summary...")
    summary = summarizer.summarize(
        messages=messages,
        channel_name="test-channel",
        time_range_hours=24
    )
    
    # Verify summary structure
    print("\n✓ Summary generated successfully")
    print(f"  - Message count: {summary['message_count']}")
    print(f"  - Participants: {summary['participant_count']}")
    print(f"  - Decisions found: {len(summary['decisions'])}")
    print(f"  - Action items found: {len(summary['action_items'])}")
    print(f"  - Questions found: {len(summary['questions'])}")
    print(f"  - Active threads: {len(summary['thread_summaries'])}")
    print(f"  - Topics identified: {len(summary['topics'])}")
    print()
    
    # Format and display summary
    print("Formatted Summary:")
    print("-" * 80)
    formatted = summarizer.format_summary(summary)
    print(formatted)
    
    # Verify expected results
    assert summary['message_count'] == 10, "Expected 10 messages"
    assert summary['participant_count'] == 5, "Expected 5 participants"
    assert len(summary['decisions']) >= 2, "Expected at least 2 decisions"
    assert len(summary['action_items']) >= 2, "Expected at least 2 action items"
    assert len(summary['questions']) >= 2, "Expected at least 2 questions"
    assert len(summary['thread_summaries']) == 2, "Expected 2 threads"
    
    print("\n" + "=" * 80)
    print("✓ All tests passed!")
    print("=" * 80)


if __name__ == "__main__":
    try:
        test_summarizer()
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        exit(1)
