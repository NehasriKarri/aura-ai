from memory.memory_engine import MemoryEngine


memory = MemoryEngine()

memory.remember_fact(
    "dream",
    "Build the world's best personal AI."
)

print("\nStored!\n")

print(memory.recall_fact("dream"))

print("\nAll Facts:")
print(memory.list_facts())