"""
Skill Manager

The Skill Manager is responsible for
executing the correct skill chosen by
the Cortex.
"""


class SkillManager:

    def __init__(self):
        pass

    def execute(self, decision):

        module = decision["module"]

        print("\n========== SKILL MANAGER ==========")
        print(f"Selected Skill: {module}")

        return module