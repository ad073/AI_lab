from itertools import product

# Implication operator
def implies(a, b):
    return (not a) or b


# Knowledge Base:
# Q -> P
# P -> NOT Q
# Q OR R

def knowledge_base(P, Q, R):
    sentence1 = implies(Q, P)
    sentence2 = implies(P, not Q)
    sentence3 = Q or R

    return sentence1 and sentence2 and sentence3


# Check propositional entailment
def entails(query):
    symbols = [False, True]

    for P, Q, R in product(symbols, repeat=3):

        if knowledge_base(P, Q, R):

            if not query(P, Q, R):
                return False

    return True


# Main program
print("PROPOSITIONAL LOGIC")
print("TRUTH TABLE ENUMERATION")
print("---------------------------------------------")

print("P Q R | Q->P | P->NOT Q | Q OR R | KB")
print("---------------------------------------------")

for P, Q, R in product([False, True], repeat=3):

    s1 = implies(Q, P)
    s2 = implies(P, not Q)
    s3 = Q or R

    kb = knowledge_base(P, Q, R)

    values = [P, Q, R, s1, s2, s3, kb]

    print(" ".join("T" if v else "F" for v in values[:3]),
          "|", "T" if s1 else "F",
          "    |", "T" if s2 else "F",
          "      |", "T" if s3 else "F",
          "   |", "T" if kb else "F")


print("\nENTAILMENT RESULTS")
print("---------------------------------------------")

# Query 1: KB entails R
result1 = entails(lambda P, Q, R: R)

# Query 2: KB entails R -> P
result2 = entails(lambda P, Q, R: implies(R, P))

# Query 3: KB entails Q -> R
result3 = entails(lambda P, Q, R: implies(Q, R))

print("1. KB entails R:", result1)
print("2. KB entails R -> P:", result2)
print("3. KB entails Q -> R:", result3)
