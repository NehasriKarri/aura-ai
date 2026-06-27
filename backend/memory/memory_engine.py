"""
Memory Engine

Responsible for storing and retrieving
persistent user memory.
"""

import json
from pathlib import Path


class MemoryEngine:

    def __init__(self):

        # Path to the JSON memory file
        self.memory_file = (
            Path(__file__).parent
            / "data"
            / "user_memory.json"
        )

    def load(self):
        """
        Load memory from disk.
        """

        with open(self.memory_file, "r") as file:
            return json.load(file)

    def save(self, memory):
        """
        Save memory to disk.
        """

        with open(self.memory_file, "w") as file:
            json.dump(memory, file, indent=4)

    def remember_fact(self, key, value):
        """
        Store a simple fact.
        """

        memory = self.load()

        memory["facts"][key] = value

        self.save(memory)

    def recall_fact(self, key):
        """
        Retrieve a fact.
        """

        memory = self.load()

        return memory["facts"].get(key)

    def get_all_facts(self):
        """
        Return all stored facts.
        """

        memory = self.load()

        return memory["facts"]
   