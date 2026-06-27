"""
Conversation Manager

Responsible for managing
the conversation between
the user and AURA.
"""

from app.aura import Aura
from memory.memory_engine import MemoryEngine


class ConversationManager:

    def __init__(self):

        self.aura = Aura()
        self.memory = MemoryEngine()

    def greet(self):

        print("\n==============================")
        print("AURA v0.1")
        print("==============================")
        print("Welcome back.\n")

    def ask(self):

        print("What would you like to accomplish today?\n")

    def suggest(self):

        facts = self.memory.get_all_facts()

        print("Suggestion:")

        if "dream" in facts:

            print(f"Continue working toward your dream: {facts['dream']}.\n")

        else:

            print("Continue building Project AURA.\n")

    def start(self):

        self.greet()

        self.ask()

        self.suggest()

        while True:

            request = input("You: ")

            if request.lower() == "exit":
                break

            self.aura.process(request)