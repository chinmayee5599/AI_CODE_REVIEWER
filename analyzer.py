import ast


def analyze_code(code):

    try:
        tree = ast.parse(code)

    except:
        return {"error": True}

    functions = 0
    loops = 0
    conditions = 0
    nested = 0
    depth = 0
    warnings = []

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):
            functions += 1

        elif isinstance(node, (ast.For, ast.While)):
            loops += 1

        elif isinstance(node, ast.If):
            conditions += 1

        if isinstance(
            node,
            (
                ast.If,
                ast.For,
                ast.While
            )
        ):
            depth += 1

    nested = depth

    if "password=" in code:
        warnings.append(
            "🔐 Hardcoded password"
        )

    if "eval(" in code:
        warnings.append(
            "⚠ Avoid eval()"
        )

    if "except:" in code:
        warnings.append(
            "🚨 Empty exception"
        )

    complexity = (
        functions
        + loops
        + conditions
        + nested
    )

    return {
        "lines": len(code.splitlines()),
        "functions": functions,
        "loops": loops,
        "conditions": conditions,
        "complexity": complexity,
        "warnings": warnings
    }