"""
Conversation Manager

Responsible for managing
the conversation between
the user and AURA.
"""

from app.aura import Aura
from conversation.dashboard import Dashboard


class ConversationManager:

    def __init__(self):

        self.aura = Aura()
        self.dashboard = Dashboard()

    def start(self):

        self.dashboard.display()

        print("What would you like to accomplish today?\n")

        while True:

            request = input("You: ")

            if request.lower() == "exit":
                break

            self.aura.process(request)