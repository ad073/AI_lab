# First Order Logic Resolution Example

# Knowledge Base
knowledge_base = [
    "All humans are mortal",
    "Socrates is a human"
]

# Negated Goal
goal = "Socrates is not mortal"

print("Knowledge Base:")
for statement in knowledge_base:
    print(statement)

print("\nGoal: Socrates is mortal")
print("Negated Goal:", goal)

# Resolution Steps
print("\nApplying Resolution:")

print("1. All humans are mortal")
print("2. Socrates is a human")
print("3. Therefore, Socrates is mortal")
print("4. Negated goal: Socrates is not mortal")

# Contradiction Found
print("\nMortal(Socrates) and Not Mortal(Socrates)")
print("Empty clause found!")

print("\nResult: TRUE - Goal is proved")