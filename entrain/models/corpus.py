"""Corpus data model for managing collections of conversations."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional, Tuple, Dict, Any

from .conversation import Conversation
from .message import Message


@dataclass
class Corpus:
    """
    A collection of conversations for analysis.

    Used for analyzing patterns across multiple conversations,
    computing aggregate statistics, and tracking changes over time.

    Attributes:
        conversations: List of conversations
        user_id: Optional identifier for the user
        metadata: Additional corpus-level metadata
    """
    conversations: List[Conversation]
    user_id: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def date_range(self) -> Optional[Tuple[datetime, datetime]]:
        """Return the date range of all conversations."""
        all_timestamps = [
            msg.timestamp
            for conv in self.conversations
            for msg in conv.messages
            if msg.timestamp
        ]
        if all_timestamps:
            return (min(all_timestamps), max(all_timestamps))
        return None

    @property
    def total_messages(self) -> int:
        """Return the total number of messages across all conversations."""
        return sum(len(conv.messages) for conv in self.conversations)

    @property
    def total_conversations(self) -> int:
        """Return the number of conversations."""
        return len(self.conversations)

    @property
    def all_messages(self) -> List[Message]:
        """Return all messages from all conversations."""
        messages = []
        for conv in self.conversations:
            messages.extend(conv.messages)
        return messages

    @property
    def user_message_count(self) -> int:
        """Return the total number of user messages."""
        return sum(len(conv.user_messages) for conv in self.conversations)

    @property
    def assistant_message_count(self) -> int:
        """Return the total number of assistant messages."""
        return sum(len(conv.assistant_messages) for conv in self.conversations)

    def get_conversations_by_date(self,
                                  start_date: Optional[datetime] = None,
                                  end_date: Optional[datetime] = None) -> List[Conversation]:
        """
        Filter conversations by date range.

        Args:
            start_date: Include conversations after this date
            end_date: Include conversations before this date

        Returns:
            Filtered list of conversations
        """
        filtered = []
        for conv in self.conversations:
            conv_start = conv.start_time
            if not conv_start:
                continue

            if start_date and conv_start < start_date:
                continue
            if end_date and conv_start > end_date:
                continue

            filtered.append(conv)
        return filtered

    def __repr__(self) -> str:
        return f"Corpus(conversations={len(self.conversations)}, user_id={self.user_id!r})"

    def get_statistics(self) -> Dict[str, Any]:
        """
        Compute basic statistics about the corpus.

        Returns:
            Dictionary containing corpus statistics
        """
        date_range = self.date_range
        return {
            "total_conversations": self.total_conversations,
            "total_messages": self.total_messages,
            "user_messages": self.user_message_count,
            "assistant_messages": self.assistant_message_count,
            "date_range": date_range,
            "average_messages_per_conversation": (
                self.total_messages / self.total_conversations
                if self.total_conversations > 0 else 0
            ),
        }