def calculate_score(f):

    score = 100

    score -= min(
        f["complexity"] * 3,
        40
    )

    score -= min(
        f["lines"] // 20 * 5,
        20
    )

    score -= len(
        f["warnings"]
    ) * 10

    return max(score, 0)