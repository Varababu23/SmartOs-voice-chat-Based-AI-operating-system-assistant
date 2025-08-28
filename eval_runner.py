import json
from src.nlu import parse_command
from src.automation import execute_action

with open('test_cases.json') as f:
    tests = json.load(f)

results = []
for test in tests:
    intent = parse_command(test["command"])
    response = execute_action(intent)
    results.append({
        "test_name": test["test_name"],
        "status": "pass" if "not understood" not in response else "fail",
        "response": response
    })

with open('../logs/results_log.json', 'w') as f:
    json.dump(results, f, indent=2)
