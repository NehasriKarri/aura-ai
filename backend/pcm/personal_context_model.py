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

        for key, value in facts.items():

            normalized_key = key.lower().strip()

            # ----------------------------
            # Goals
            # ----------------------------

            if (
                normalized_key == "dream"
                or normalized_key.startswith("goal_")
                or normalized_key.endswith("_goal")
            ):

                self.goals[normalized_key] = {
                    "value": value,
                    "confidence": 1.0
                }

            # ----------------------------
            # Projects
            # ----------------------------

            elif (
                normalized_key == "current_project"
                or normalized_key.startswith("project_")
            ):

                self.projects[normalized_key] = {
                    "value": value,
                    "confidence": 1.0
                }

            # ----------------------------
            # Interests
            # ----------------------------

            elif (
                normalized_key == "favorite_genre"
                or normalized_key.startswith("interest_")
                or "genre" in normalized_key
                or "book" in normalized_key
            ):

                self.interests[normalized_key] = {
                    "value": value,
                    "confidence": 1.0,
                    "status": "active"
                }

            # ----------------------------
            # Preferences
            # ----------------------------

            elif (
                normalized_key.startswith("favorite_")
                or normalized_key.startswith("preferred_")
                or normalized_key.startswith("preference_")
            ):

                self.preferences[normalized_key] = {
                    "value": value,
                    "confidence": 1.0
                }

            # ----------------------------
            # Skills
            # ----------------------------

            elif normalized_key.startswith("skill_"):

                self.skills[normalized_key] = {
                    "value": value,
                    "confidence": 1.0
                }

            # ----------------------------
            # Habits
            # ----------------------------

            elif normalized_key.startswith("habit_"):

                self.habits[normalized_key] = {
                    "value": value,
                    "confidence": 1.0
                }

            # ----------------------------
            # Current State
            # ----------------------------

            elif normalized_key.startswith("state_"):

                self.current_state[normalized_key] = {
                    "value": value,
                    "confidence": 1.0
                }

            # ----------------------------
            # Profile
            # ----------------------------

            elif normalized_key in {
                "name",
                "age",
                "occupation",
                "location",
                "language"
            }:

                self.profile[normalized_key] = {
                    "value": value,
                    "confidence": 1.0
                }

            # ----------------------------
            # Identity
            # ----------------------------

            elif normalized_key.startswith("identity_"):

                self.identity[normalized_key] = {
                    "value": value,
                    "confidence": 1.0
                }

            # ----------------------------
            # Growth
            # ----------------------------

            else:

                self.growth[normalized_key] = {
                    "value": value,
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
