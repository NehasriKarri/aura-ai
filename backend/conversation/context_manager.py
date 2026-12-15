"""
Context Manager

Responsible for managing short-term
conversation context and building
working memory for AURA.
"""


class ContextManager:

    def __init__(self, max_messages=10):

        self.max_messages = max_messages
        self.history = []

    def add_message(self, role, content):

        self.history.append(
            {
                "role": role,
                "content": content
            }
        )

        if len(self.history) > self.max_messages:
            self.history.pop(0)

    def get_history(self):

        return self.history

    def get_recent_messages(self, limit=6):

        if not self.history:
            return []

        return self.history[-limit:]

    def build_working_memory(
        self,
        memories=None,
        pcm=None,
        recent_limit=6
    ):

        memories = memories or {}
        pcm = pcm or {}

        working_memory = {
            "recent_conversation": self.get_recent_messages(
                recent_limit
            ),
            "relevant_memories": memories,
            "goals": pcm.get("goals", {}),
            "projects": pcm.get("projects", {}),
            "interests": pcm.get("interests", {}),
            "preferences": pcm.get("preferences", {}),
            "current_state": pcm.get(
                "current_state",
                {}
            )
        }

        return working_memory

    def clear(self):

        self.history = []

    def latest(self):

        if not self.history:
            return None

        return self.history[-1]