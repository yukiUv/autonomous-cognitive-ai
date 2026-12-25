from cognitive_core.engine import CognitiveEngine


engine = CognitiveEngine()

def run_test(name, test_function):
    try:
        test_function()
        print(f[PASS] {name})