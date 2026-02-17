"""Message data model for conversation analysis."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal, Optional, Dict, Any


@dataclass
class Message:
    """
    A single message in a human-AI conversation.

    This is the fundamental unit of analysis. Every message in a conversation
    is normalized to this model for consistent processing.

    Attributes:
        id: Unique identifier for this message
        conversation_id: ID of the parent conversation
        timestamp: When this message was created
        role: Who sent this message ("user" or "assistant")
        content: The text content of the message
        metadata: Additional platform-specific metadata
    """
    id: str
    conversation_id: str
    timestamp: datetime
    role: Literal["user", "assistant"]
    content: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        preview = (self.content[:50] + "...") if len(self.content) > 50 else self.content
        return f"Message(id={self.id!r}, role={self.role!r}, content={preview!r})"

    @property
    def word_count(self) -> int:
        """Return the word count of the message content."""
        return len(self.content.split()) if self.content else 0

    @property
    def character_count(self) -> int:
        """Return the character count of the message content."""
        return len(self.content) if self.content else 0