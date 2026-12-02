
# WEEK 8 - FIRST ORDER LOGIC
# Forward Chaining
# Problem: Prove that Robert is a Criminal

# Knowledge Base: Initial Facts
facts = {
    ("American", "Robert"),
    ("Owns", "A", "T1"),
    ("Missile", "T1"),
    ("Enemy", "A", "America")
}

# Rules
rules = [
    # Missiles are weapons
    ([("Missile", "?x")],
     ("Weapon", "?x")),

    # Enemy of America is hostile
    ([("Enemy", "?x", "America")],
     ("Hostile", "?x")),

    # All missiles owned by A were sold by Robert
    ([("Missile", "?x"), ("Owns", "A", "?x")],
     ("Sells", "Robert", "?x", "A")),

    # An American selling weapons to a hostile nation is criminal
    ([("American", "?p"),
      ("Weapon", "?q"),
      ("Sells", "?p", "?q", "?r"),
      ("Hostile", "?r")],
     ("Criminal", "?p"))
]


# Match a rule condition with a fact
def match(pattern, fact, substitution):
    if pattern[0] != fact[0] or len(pattern) != len(fact):
        return None

    new_sub = substitution.copy()

    for p, f in zip(pattern[1:], fact[1:]):
        if p.startswith("?"):
            if p in new_sub and new_sub[p] != f:
                return None
            new_sub[p] = f
        elif p != f:
            return None

    return new_sub


# Find all possible substitutions for rule conditions
def find_matches(conditions, knowledge, substitution=None):
    if substitution is None:
        substitution = {}

    if not conditions:
        return [substitution]

    results = []
    first = conditions[0]

    for fact in knowledge:
        new_sub = match(first, fact, substitution)

        if new_sub is not None:
            results.extend(
                find_matches(conditions[1:], knowledge, new_sub)
            )

    return results


# Apply substitutions to a conclusion
def apply_substitution(conclusion, substitution):
    return tuple(
        substitution.get(item, item) if item.startswith("?") else item
        for item in conclusion
    )


# Forward Chaining Algorithm
def forward_chaining(knowledge, rules, goal):
    print("\n--- FORWARD CHAINING STARTED ---")

    iteration = 1

    while True:
        new_facts = set()

        print(f"\nIteration {iteration}")

        for conditions, conclusion in rules:
            substitutions = find_matches(conditions, knowledge)

            for sub in substitutions:
                inferred = apply_substitution(conclusion, sub)

                if inferred not in knowledge:
                    new_facts.add(inferred)
                    print("Inferred:", inferred)

        if goal in knowledge or goal in new_facts:
            print("\nGOAL PROVED:", goal)
            return True

        if not new_facts:
            break

        knowledge.update(new_facts)
        iteration += 1

    print("\nGoal could not be proved.")
    return False


# Display initial knowledge base
print("INITIAL KNOWLEDGE BASE:")

for fact in sorted(facts):
    print(fact)

# Query to prove
goal = ("Criminal", "Robert")

# Run forward chaining
result = forward_chaining(facts, rules, goal)

print("\nFINAL RESULT:")

if result:
    print("Robert is a CRIMINAL.")
else:
    print("Robert is NOT PROVED to be a criminal.")

print("\n1WA24CS316 - TRIPTI KUMARI")
