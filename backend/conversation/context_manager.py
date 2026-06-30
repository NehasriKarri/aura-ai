"""
Context Manager

Responsible for managing the
current conversation context.

This is short-term memory.

Unlike the Memory Engine,
it only remembers the current
conversation.
"""


class ContextManager:

    def __init__(self, max_messages=10):

        self.max_messages = max_messages
        self.history = []

    def add_message(self, role, content):

        self.history.append({
            "role": role,
            "content": content
        })

        if len(self.history) > self.max_messages:
            self.history.pop(0)

    def get_history(self):

        return self.history

    def clear(self):

        self.history = []

    def latest(self):

        if not self.history:
            return None

        return self.history[-1]