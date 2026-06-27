"""
AURA Dashboard

Responsible for displaying
the AURA home screen.
"""

from memory.memory_engine import MemoryEngine


class Dashboard:

    def __init__(self):

        self.memory = MemoryEngine()

    def display(self):

        facts = self.memory.get_all_facts()

        print("\n======================================")
        print("               AURA")
        print("======================================\n")

        print("Welcome back.\n")

        print("Today's Focus")
        print("--------------------------------------")

        if "dream" in facts:

            print(f"🎯 Dream")
            print(f"{facts['dream']}\n")

        else:

            print("🎯 No dream stored yet.\n")

        print("💡 Suggested Next Step")
        print("Continue building AURA.\n")

        print("--------------------------------------")