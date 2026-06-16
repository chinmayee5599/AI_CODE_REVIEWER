def generate_review(f, score):

    r = []

    if score > 90:
        r.append(
            "🟢 Excellent readability"
        )

    elif score > 70:
        r.append(
            "🟡 Good structure"
        )

    else:
        r.append(
            "🔴 Refactor recommended"
        )

    if f["functions"] < 2:
        r.append(
            "🧩 Create reusable functions"
        )

    if f["complexity"] > 8:
        r.append(
            "⚡ Reduce complexity"
        )

    r += f["warnings"]

    return r