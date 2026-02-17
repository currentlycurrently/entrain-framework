"""Conversation data model for analyzing dialogue sequences."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Any, Optional

from .message import Message


@dataclass
class Conversation:
    """
    A complete human-AI conversation.

    A conversation is a sequence of messages forming a dialogue.
    Conversations are the primary unit for most analyses.

    Attributes:
        id: Unique identifier for this conversation
        source: Platform source ("chatgpt", "claude", etc.)
        messages: List of messages in chronological order
        metadata: Additional conversation metadata (title, timestamps, etc.)
    """
    id: str
    source: str
    messages: List[Message]
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def user_messages(self) -> List[Message]:
        """Return only user messages."""
        return [m for m in self.messages if m.role == "user"]

    @property
    def assistant_messages(self) -> List[Message]:
        """Return only assistant messages."""
        return [m for m in self.messages if m.role == "assistant"]

    @property
    def duration(self) -> Optional[float]:
        """Return conversation duration in seconds, or None if no timestamps."""
        if len(self.messages) < 2:
            return None
        return (self.messages[-1].timestamp - self.messages[0].timestamp).total_seconds()

    @property
    def message_count(self) -> int:
        """Return the total number of messages."""
        return len(self.messages)

    @property
    def turn_count(self) -> int:
        """Return the number of conversation turns (pairs of messages)."""
        return len(self.messages) // 2

    @property
    def start_time(self) -> Optional[datetime]:
        """Return the timestamp of the first message."""
        return self.messages[0].timestamp if self.messages else None

    @property
    def end_time(self) -> Optional[datetime]:
        """Return the timestamp of the last message."""
        return self.messages[-1].timestamp if self.messages else None

    def __repr__(self) -> str:
        return f"Conversation(id={self.id!r}, source={self.source!r}, messages={len(self.messages)})"

    def get_message_pairs(self) -> List[tuple[Message, Message]]:
        """
        Return pairs of (user_message, assistant_response).

        Returns:
            List of message pairs for analyzing interaction patterns
        """
        pairs = []
        for i in range(len(self.messages) - 1):
            if self.messages[i].role == "user" and self.messages[i + 1].role == "assistant":
                pairs.append((self.messages[i], self.messages[i + 1]))
        return pairs