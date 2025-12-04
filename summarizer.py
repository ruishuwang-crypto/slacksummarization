"""
Message summarization engine for Slack conversations.
"""
from typing import List, Dict
from collections import defaultdict
from datetime import datetime


class MessageSummarizer:
    """Analyzes and summarizes Slack messages."""
    
    def __init__(self):
        self.keywords_decisions = [
            'decided', 'decision', 'agree', 'approved', 'consensus',
            'resolved', 'confirmed', 'finalized', 'will do', 'let\'s go with'
        ]
        self.keywords_actions = [
            'todo', 'to do', 'action item', 'will', 'going to',
            'need to', 'should', 'must', 'task', 'assigned', 'responsible'
        ]
        self.keywords_questions = [
            '?', 'question', 'wondering', 'clarify', 'how do', 'what if',
            'when can', 'who will', 'why', 'unsure', 'confused'
        ]
    
    def summarize(
        self,
        messages: List[Dict],
        channel_name: str,
        time_range_hours: int
    ) -> Dict:
        """
        Generate a comprehensive summary of messages.
        
        Args:
            messages: List of Slack message objects
            channel_name: Name of the channel
            time_range_hours: Time range for the summary
        
        Returns:
            Dictionary containing summary data
        """
        if not messages:
            return {
                'channel_name': channel_name,
                'time_range_hours': time_range_hours,
                'message_count': 0,
                'summary': 'No messages found in the specified time range.'
            }
        
        # Sort messages by timestamp (oldest first)
        sorted_messages = sorted(messages, key=lambda m: float(m.get('ts', 0)))
        
        # Extract summary components
        participants = self._extract_participants(sorted_messages)
        decisions = self._extract_decisions(sorted_messages)
        action_items = self._extract_action_items(sorted_messages)
        questions = self._extract_questions(sorted_messages)
        topics = self._extract_topics(sorted_messages)
        thread_summaries = self._summarize_threads(sorted_messages)
        
        return {
            'channel_name': channel_name,
            'time_range_hours': time_range_hours,
            'message_count': len(sorted_messages),
            'participant_count': len(participants),
            'participants': participants,
            'topics': topics,
            'decisions': decisions,
            'action_items': action_items,
            'questions': questions,
            'thread_summaries': thread_summaries,
            'time_range': self._get_time_range(sorted_messages)
        }
    
    def _extract_participants(self, messages: List[Dict]) -> List[str]:
        """Extract unique participants from messages."""
        participants = set()
        for msg in messages:
            user = msg.get('user')
            if user:
                participants.add(user)
        return sorted(list(participants))
    
    def _extract_decisions(self, messages: List[Dict]) -> List[Dict]:
        """Extract messages that appear to contain decisions."""
        decisions = []
        for msg in messages:
            text = msg.get('text', '').lower()
            if any(keyword in text for keyword in self.keywords_decisions):
                decisions.append({
                    'text': msg.get('text', ''),
                    'user': msg.get('user', 'Unknown'),
                    'timestamp': self._format_timestamp(msg.get('ts'))
                })
        return decisions
    
    def _extract_action_items(self, messages: List[Dict]) -> List[Dict]:
        """Extract messages that appear to contain action items."""
        action_items = []
        for msg in messages:
            text = msg.get('text', '').lower()
            if any(keyword in text for keyword in self.keywords_actions):
                action_items.append({
                    'text': msg.get('text', ''),
                    'user': msg.get('user', 'Unknown'),
                    'timestamp': self._format_timestamp(msg.get('ts'))
                })
        return action_items
    
    def _extract_questions(self, messages: List[Dict]) -> List[Dict]:
        """Extract messages that appear to be questions."""
        questions = []
        for msg in messages:
            text = msg.get('text', '')
            text_lower = text.lower()
            if any(keyword in text_lower for keyword in self.keywords_questions):
                questions.append({
                    'text': text,
                    'user': msg.get('user', 'Unknown'),
                    'timestamp': self._format_timestamp(msg.get('ts'))
                })
        return questions
    
    def _extract_topics(self, messages: List[Dict]) -> List[str]:
        """Extract main topics discussed (simple word frequency approach)."""
        # Combine all message texts
        all_text = ' '.join([msg.get('text', '') for msg in messages])
        
        # Simple topic extraction: find common meaningful words
        words = all_text.lower().split()
        
        # Filter out common words and short words
        stop_words = {
            'the', 'is', 'at', 'which', 'on', 'a', 'an', 'as', 'are',
            'was', 'were', 'been', 'be', 'have', 'has', 'had', 'do',
            'does', 'did', 'will', 'would', 'should', 'could', 'may',
            'might', 'must', 'can', 'to', 'of', 'in', 'for', 'with',
            'and', 'or', 'but', 'not', 'this', 'that', 'it', 'by'
        }
        
        word_freq = defaultdict(int)
        for word in words:
            clean_word = ''.join(c for c in word if c.isalnum())
            if len(clean_word) > 3 and clean_word not in stop_words:
                word_freq[clean_word] += 1
        
        # Return top 10 topics
        sorted_topics = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        return [topic for topic, _ in sorted_topics[:10]]
    
    def _summarize_threads(self, messages: List[Dict]) -> List[Dict]:
        """Summarize message threads (messages with replies)."""
        threads = []
        for msg in messages:
            if msg.get('reply_count', 0) > 0:
                threads.append({
                    'starter': msg.get('text', '')[:100] + '...' if len(msg.get('text', '')) > 100 else msg.get('text', ''),
                    'user': msg.get('user', 'Unknown'),
                    'reply_count': msg.get('reply_count', 0),
                    'timestamp': self._format_timestamp(msg.get('ts'))
                })
        return threads
    
    def _get_time_range(self, messages: List[Dict]) -> Dict:
        """Get the actual time range of messages."""
        if not messages:
            return {'start': None, 'end': None}
        
        timestamps = [float(msg.get('ts', 0)) for msg in messages if msg.get('ts')]
        if not timestamps:
            return {'start': None, 'end': None}
        
        return {
            'start': self._format_timestamp(str(min(timestamps))),
            'end': self._format_timestamp(str(max(timestamps)))
        }
    
    def _format_timestamp(self, ts: str) -> str:
        """Format Slack timestamp to readable date/time."""
        try:
            timestamp = float(ts)
            dt = datetime.fromtimestamp(timestamp)
            return dt.strftime('%Y-%m-%d %H:%M:%S')
        except (ValueError, TypeError):
            return 'Unknown'
    
    def format_summary(self, summary: Dict, user_lookup: callable = None) -> str:
        """
        Format summary data into a readable text report.
        
        Args:
            summary: Summary dictionary from summarize()
            user_lookup: Optional function to convert user IDs to names
        
        Returns:
            Formatted string report
        """
        output = []
        output.append("=" * 80)
        output.append(f"SLACK CHANNEL SUMMARY: #{summary['channel_name']}")
        output.append("=" * 80)
        output.append("")
        
        output.append(f"Time Range: Last {summary['time_range_hours']} hours")
        if summary['time_range']['start']:
            output.append(f"From: {summary['time_range']['start']}")
            output.append(f"To:   {summary['time_range']['end']}")
        output.append("")
        
        output.append(f"Total Messages: {summary['message_count']}")
        output.append(f"Participants: {summary['participant_count']}")
        output.append("")
        
        # Topics
        if summary['topics']:
            output.append("-" * 80)
            output.append("KEY TOPICS DISCUSSED:")
            output.append("-" * 80)
            output.append(", ".join(summary['topics']))
            output.append("")
        
        # Decisions
        if summary['decisions']:
            output.append("-" * 80)
            output.append(f"DECISIONS MADE ({len(summary['decisions'])}):")
            output.append("-" * 80)
            for i, decision in enumerate(summary['decisions'][:10], 1):
                user = user_lookup(decision['user']) if user_lookup else decision['user']
                output.append(f"{i}. [{decision['timestamp']}] @{user}:")
                output.append(f"   {decision['text'][:200]}")
                output.append("")
        
        # Action Items
        if summary['action_items']:
            output.append("-" * 80)
            output.append(f"ACTION ITEMS ({len(summary['action_items'])}):")
            output.append("-" * 80)
            for i, action in enumerate(summary['action_items'][:10], 1):
                user = user_lookup(action['user']) if user_lookup else action['user']
                output.append(f"{i}. [{action['timestamp']}] @{user}:")
                output.append(f"   {action['text'][:200]}")
                output.append("")
        
        # Questions
        if summary['questions']:
            output.append("-" * 80)
            output.append(f"QUESTIONS RAISED ({len(summary['questions'])}):")
            output.append("-" * 80)
            for i, question in enumerate(summary['questions'][:10], 1):
                user = user_lookup(question['user']) if user_lookup else question['user']
                output.append(f"{i}. [{question['timestamp']}] @{user}:")
                output.append(f"   {question['text'][:200]}")
                output.append("")
        
        # Active Threads
        if summary['thread_summaries']:
            output.append("-" * 80)
            output.append(f"ACTIVE THREADS ({len(summary['thread_summaries'])}):")
            output.append("-" * 80)
            for i, thread in enumerate(summary['thread_summaries'][:10], 1):
                user = user_lookup(thread['user']) if user_lookup else thread['user']
                output.append(f"{i}. [{thread['timestamp']}] @{user} ({thread['reply_count']} replies):")
                output.append(f"   {thread['starter']}")
                output.append("")
        
        output.append("=" * 80)
        output.append("END OF SUMMARY")
        output.append("=" * 80)
        
        return "\n".join(output)
