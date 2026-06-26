from core.cortex import Cortex

brain = Cortex()

examples = [
    "Help me plan today",
    "Remember that I love fashion",
    "Open my email",
    "Give me a new design idea",
    "Explain artificial intelligence"
]

for request in examples:
    result = brain.analyze_request(request)

    print("=" * 50)
    print("Request :", request)
    print("Module  :", result["module"])
    print("Intent  :", result["intent"])