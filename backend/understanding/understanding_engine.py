"""
Understanding Engine

The Understanding Engine is responsible for
interpreting the user's message before it reaches
other parts of AURA.

For now, it simply packages the message.
In future milestones, it will detect:

- Intent
- Emotion
- Long-term importance
- User state
- Memory candidates
"""


class UnderstandingEngine:

    def __init__(self):
        pass

    def analyze(self, message):

        return {
            "original_message": message,
            "intent": None,
            "emotion": None,
            "importance": None,
            "should_remember": False
        }