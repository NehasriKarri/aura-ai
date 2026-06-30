"""
Personal Cognitive Model

Transforms stored facts into
structured understanding.
"""


class PersonalCognitiveModel:

    def __init__(self):

        self.profile = {}
        self.identity = {}
        self.goals = {}
        self.projects = {}
        self.interests = {}
        self.preferences = {}
        self.skills = {}
        self.habits = {}
        self.current_state = {}
        self.growth = {}

    def learn_from_memory(self, facts):

        # Dream → Goals
        if "dream" in facts:

            self.goals["dream"] = {
                "value": facts["dream"],
                "confidence": 1.0
            }

        # Favorite Color → Preferences
        if "favorite_color" in facts:

            self.preferences["favorite_color"] = {
                "value": facts["favorite_color"],
                "confidence": 1.0
            }

    def snapshot(self):

        return {
            "profile": self.profile,
            "identity": self.identity,
            "goals": self.goals,
            "projects": self.projects,
            "interests": self.interests,
            "preferences": self.preferences,
            "skills": self.skills,
            "habits": self.habits,
            "current_state": self.current_state,
            "growth": self.growth
        }