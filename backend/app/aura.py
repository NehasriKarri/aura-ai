"""
AURA Core Application

Connects the Conversation Layer,
Understanding Engine,
Reasoning Engine,
Personal Cognitive Model,
Context Manager,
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

from providers.gemini_provider import GeminiProvider

from understanding.understanding_engine import UnderstandingEngine
from thinking.thinking_engine import ReasoningEngine

from skills.skill_manager import SkillManager

from conversation.context_manager import ContextManager


class Aura:

    def __init__(self):

        self.cortex = Cortex()
        self.registry = ModuleRegistry()

        # AI Provider
        self.provider = GeminiProvider()

        # Memory
        self.memory = MemoryEngine()
        self.pcm = PersonalCognitiveModel()
        self.context = ContextManager()

        # NLP
        self.intent_extractor = IntentExtractor()
        self.understanding = UnderstandingEngine()
        self.reasoning = ReasoningEngine()

        # Skills
        self.skill_manager = SkillManager()

    def process(self, request):

        # ----------------------------
        # Save User Message
        # ----------------------------

        self.context.add_message("user", request)

        # ----------------------------
        # Understanding
        # ----------------------------

        understanding = self.understanding.analyze(request)

        print("\n========== UNDERSTANDING ==========")
        print(understanding)

        # ----------------------------
        # Continue Conversation
        # ----------------------------

        if understanding["intent"] == "continue_context":

            history = self.context.get_history()

            print("\n========== CONTEXT ==========")

            if len(history) <= 1:

                response = (
                    "There isn't enough conversation to continue yet."
                )

            else:

                previous = history[-2]

                response = (
                    "Continuing from your previous message:\n\n"
                    f"{previous['content']}"
                )

            self.context.add_message("assistant", response)

            print(response)

            return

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

                response = (
                    f"I'll remember that your "
                    f"{fact['key'].replace('_', ' ')} "
                    f"is {fact['value']}."
                )

                self.context.add_message("assistant", response)

                print("\n========== PCM ==========")
                print(self.pcm.snapshot())

                print("\n========== AURA ==========")
                print(response)

                return

        # ----------------------------
        # Recall Memory
        # ----------------------------

        if decision["intent"] == "recall_memory":

            facts = self.memory.get_all_facts()

            self.pcm.learn_from_memory(facts)

            print("\n========== PCM ==========")
            print(self.pcm.snapshot())

            response = "Here's what I currently remember:"

            self.context.add_message("assistant", response)

            print("\n========== AURA ==========\n")
            print(response)
            print()

            if not facts:

                print("I don't remember anything yet.")

            else:

                for key, value in facts.items():

                    print(
                        f"• {key.replace('_', ' ').title()}: {value}"
                    )

            return

        # ----------------------------
        # Gemini Chat
        # ----------------------------

        messages = self.context.get_history()

        response = self.provider.chat(
            messages=messages,
            system_prompt="""
You are AURA.

You are an intelligent, warm, supportive personal AI assistant.

Remember the recent conversation and answer naturally.

Never mention that you are Gemini.
"""
        )

        self.context.add_message("assistant", response)

        print("\n========== AI ==========")
        print(response)