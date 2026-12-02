def alpha_beta(node, depth, alpha, beta, maximizing):

    # If leaf node, return its value
    if depth == 0:
        return node

    if maximizing:
        value = float('-inf')

        for child in node:
            result = alpha_beta(child, depth - 1,
                                alpha, beta, False)

            value = max(value, result)
            alpha = max(alpha, value)

            # Pruning condition
            if alpha >= beta:
                break

        return value

    else:
        value = float('inf')

        for child in node:
            result = alpha_beta(child, depth - 1,
                                alpha, beta, True)

            value = min(value, result)
            beta = min(beta, value)

            # Pruning condition
            if alpha >= beta:
                break

        return value


# Game tree
tree = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]]
]

# Start Alpha-Beta Pruning
result = alpha_beta(tree, 3,
                    float('-inf'),
                    float('inf'),
                    True)

print("Optimal value at Root:", result)
