"""
Claude export format parser.

Parses Claude conversation exports into Entrain data model.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any, List, Dict, Optional

from ..models import Conversation, Corpus, Message
from .base import BaseParser


class ClaudeParser(BaseParser):
    """
    Parser for Claude conversation export formats.

    Supports multiple Claude export formats:
    - JSON files with conversations array
    - Simple message array format from browser extensions
    """

    @property
    def source_name(self) -> str:
        return "claude"

    def can_parse(self, path: Path | str) -> bool:
        """
        Check if this is a Claude export file.

        Accepts JSON files with Claude conversation structure.
        """
        path = Path(path)
        if not path.exists():
            return False

        # Check JSON files
        if path.suffix == ".json":
            try:
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    # Try to detect Claude format by looking for common fields
                    return self._is_claude_format(data)
            except (json.JSONDecodeError, UnicodeDecodeError, PermissionError):
                return False

        return False

    def _is_claude_format(self, data: Any) -> bool:
        """
        Heuristically detect if JSON data is a Claude export.

        Looks for common Claude-specific patterns:
        - Message structure with 'role' and 'content'
        - Conversation array with Claude-specific fields
        """
        if isinstance(data, list):
            # Check if it's an array of messages or conversations
            if data and isinstance(data[0], dict):
                # Check for message structure
                first_item = data[0]
                if "role" in first_item and ("content" in first_item or "text" in first_item):
                    return True
                # Check for conversation structure
                if "messages" in first_item or "conversation" in first_item:
                    return True

        if isinstance(data, dict):
            # Check for wrapped conversation data
            if "conversations" in data or "messages" in data:
                return True

        return False

    def parse(self, path: Path) -> Corpus:
        """
        Parse Claude export into Corpus.

        Args:
            path: Path to JSON file

        Returns:
            Corpus with parsed conversations

        Raises:
            ValueError: If format is invalid
            FileNotFoundError: If path doesn't exist
        """
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"Export file not found: {path}")

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        conversations = []

        # Handle different data structures
        if isinstance(data, list):
            # Check if it's a list of messages (single conversation)
            if data and isinstance(data[0], dict) and "role" in data[0]:
                conversation = self._parse_message_array(data, path.stem)
                if conversation:
                    conversations.append(conversation)
            # Check if it's a list of conversations
            elif data and isinstance(data[0], dict) and ("messages" in data[0] or "conversation" in data[0]):
                for conv_data in data:
                    conversation = self._parse_conversation_object(conv_data)
                    if conversation:
                        conversations.append(conversation)

        elif isinstance(data, dict):
            # Handle wrapped data structures
            if "conversations" in data:
                for conv_data in data["conversations"]:
                    conversation = self._parse_conversation_object(conv_data)
                    if conversation:
                        conversations.append(conversation)
            elif "messages" in data:
                conversation = self._parse_message_array(data["messages"], path.stem)
                if conversation:
                    conversations.append(conversation)

        return Corpus(conversations=conversations)

    def _parse_message_array(self, messages: List[dict], conv_id: str = "claude_export") -> Optional[Conversation]:
        """Parse a simple array of messages into a Conversation."""
        parsed_messages = []

        for idx, msg_data in enumerate(messages):
            role = msg_data.get("role", "")
            content = msg_data.get("content") or msg_data.get("text", "")

            # Skip invalid messages
            if not role or not content:
                continue

            # Skip system messages
            if role not in ("user", "assistant", "human"):
                continue

            # Normalize role names
            if role == "human":
                role = "user"

            # Try to get timestamp
            timestamp = None
            if "timestamp" in msg_data:
                timestamp = self._parse_timestamp(msg_data["timestamp"])
            elif "created_at" in msg_data:
                timestamp = self._parse_timestamp(msg_data["created_at"])
            else:
                timestamp = datetime.now()

            message = Message(
                id=f"{conv_id}_{idx}",
                conversation_id=conv_id,
                timestamp=timestamp,
                role=role,
                content=content,
                metadata={}
            )
            parsed_messages.append(message)

        if parsed_messages:
            return Conversation(
                id=conv_id,
                source=self.source_name,
                messages=parsed_messages,
                metadata={}
            )
        return None

    def _parse_conversation_object(self, conv_data: dict) -> Optional[Conversation]:
        """Parse a conversation object with metadata."""
        conv_id = conv_data.get("id", conv_data.get("conversation_id", "claude_conv"))
        title = conv_data.get("title", conv_data.get("name", "Untitled"))

        # Get messages array
        messages_data = conv_data.get("messages", conv_data.get("conversation", []))

        if not messages_data:
            return None

        # Parse messages
        conversation = self._parse_message_array(messages_data, conv_id)

        if conversation:
            conversation.metadata["title"] = title
            if "created_at" in conv_data:
                conversation.metadata["created_at"] = conv_data["created_at"]
            if "updated_at" in conv_data:
                conversation.metadata["updated_at"] = conv_data["updated_at"]

        return conversation

    def _parse_timestamp(self, timestamp_value: Any) -> datetime:
        """Parse various timestamp formats."""
        if isinstance(timestamp_value, (int, float)):
            # Unix timestamp
            try:
                return datetime.fromtimestamp(timestamp_value)
            except (ValueError, OSError):
                return datetime.now()
        elif isinstance(timestamp_value, str):
            # ISO format or other string formats
            try:
                return datetime.fromisoformat(timestamp_value.replace("Z", "+00:00"))
            except ValueError:
                try:
                    return datetime.strptime(timestamp_value, "%Y-%m-%d %H:%M:%S")
                except ValueError:
                    return datetime.now()
        return datetime.now()