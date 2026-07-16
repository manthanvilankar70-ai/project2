# Rule-Based Expert System using Forward Chaining

# -------------------------
# Rule Base
# -------------------------

rules = [
    {
        "if": ["fever", "cough"],
        "then": "flu"
    },
    {
        "if": ["flu", "body_pain"],
        "then": "high_flu"
    },
    {
        "if": ["high_flu"],
        "then": "visit_doctor"
    },
    {
        "if": ["fever", "rash"],
        "then": "measles"
    },
    {
        "if": ["measles"],
        "then": "isolate_patient"
    }
]

# -------------------------
# Forward Chaining
# -------------------------

def forward_chaining(facts):
    inferred = set(facts)
    steps = []

    changed = True

    while changed:
        changed = False

        for rule in rules:

            if all(condition in inferred for condition in rule["if"]):

                if rule["then"] not in inferred:
                    inferred.add(rule["then"])
                    changed = True

                    steps.append(
                        f"Rule Fired: IF {rule['if']} THEN {rule['then']}"
                    )

    return inferred, steps


# -------------------------
# User Input
# -------------------------

print("Rule-Based Expert System")
print("-" * 35)
print("Available Symptoms:")
print("fever")
print("cough")
print("body_pain")
print("rash")
print()

user_input = input("Enter symptoms (comma separated): ")

facts = [x.strip().lower() for x in user_input.split(",")]

results, log = forward_chaining(facts)

print("\nInference Steps")
print("-" * 35)

for step in log:
    print(step)

print("\nFinal Facts")
print("-" * 35)

for fact in sorted(results):
    print("-", fact)