"""
AURA Core Application

Connects the Conversation Layer,
Understanding Engine,
Reasoning Engine,
Personal Cognitive Model,
Cortex,
Skill Manager,
Memory,
Registry,
and AI Provider.
"""

from core.cortex import Cortex
from core.registry import ModuleRegistry
from core.intent_extractor import IntentExtractor

from memory.memory_engine import MemoryEngine
from pcm.personal_cognitive_model import PersonalCognitiveModel

from providers.mock_provider import MockProvider

from understanding.understanding_engine import UnderstandingEngine
from thinking.thinking_engine import ReasoningEngine

from skills.skill_manager import SkillManager


class Aura:

    def __init__(self):

        self.cortex = Cortex()
        self.registry = ModuleRegistry()
        self.provider = MockProvider()

        self.memory = MemoryEngine()
        self.pcm = PersonalCognitiveModel()

        self.intent_extractor = IntentExtractor()

        self.understanding = UnderstandingEngine()
        self.reasoning = ReasoningEngine()

        self.skill_manager = SkillManager()

    def process(self, request):

        # ----------------------------
        # Understanding
        # ----------------------------

        understanding = self.understanding.analyze(request)

        print("\n========== UNDERSTANDING ==========")
        print(understanding)

        # ----------------------------
        # Reasoning
        # ----------------------------

        reasoning = self.reasoning.reason(understanding)

        print("\n========== REASONING ==========")
        print(reasoning)

        # ----------------------------
        # Cortex
        # ----------------------------

        decision = self.cortex.decide(understanding)

        print("\n========== CORTEX ==========")
        print(decision)

        # ----------------------------
        # Skill Manager
        # ----------------------------

        self.skill_manager.execute(decision)

        # ----------------------------
        # Store Memory
        # ----------------------------

        if decision["intent"] == "store_memory":

            fact = self.intent_extractor.extract_memory_fact(request)

            if fact:

                self.memory.remember_fact(
                    fact["key"],
                    fact["value"]
                )

                facts = self.memory.get_all_facts()

                self.pcm.learn_from_memory(facts)

                print("\n========== PCM ==========")
                print(self.pcm.snapshot())

                print("\n========== AURA ==========")
                print(
                    f"I'll remember that your {fact['key'].replace('_', ' ')} is {fact['value']}."
                )

                return

        # ----------------------------
        # Recall Memory
        # ----------------------------

        if decision["intent"] == "recall_memory":

            facts = self.memory.get_all_facts()

            self.pcm.learn_from_memory(facts)

            print("\n========== PCM ==========")
            print(self.pcm.snapshot())

            print("\n========== AURA ==========\n")

            if not facts:

                print("I don't remember anything yet.")

            else:

                print("Here's what I currently remember:\n")

                for key, value in facts.items():

                    print(
                        f"• {key.replace('_', ' ').title()}: {value}"
                    )

            return

        # ----------------------------
        # Default AI
        # ----------------------------

        print("\n========== AI ==========")

        response = self.provider.generate(request)

        print(response)