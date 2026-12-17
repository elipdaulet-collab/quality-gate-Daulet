
import ast
import json
import sys
from pathlib import Path

student_Daulet_gh_tag = "Elib_Daulet_GH"
student_Daulet_check_id = "GH_2026_DAULET"

source = Path("app.py").read_text(encoding="utf-8")
tree = ast.parse(source)

findings = []


def add_issue(category, node, message):
    findings.append({
        "category": category,
        "line": node.lineno,
        "message": message
    })


for node in ast.walk(tree):

    # Dangerous functions
    if isinstance(node, ast.Call):
        if isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec"):
                add_issue(
                    "VULNERABILITY", node,
                    "Dangerous function call"
                )

    # Hardcoded secrets
    if isinstance(node, ast.Assign):
        for target in node.targets:
            if isinstance(target, ast.Name):
                if target.id in (
                    "API_KEY", "PASSWORD", "SECRET"
                ):
                    if isinstance(node.value, ast.Constant):
                        if isinstance(node.value.value, str):
                            if node.value.value:
                                add_issue(
                                    "VULNERABILITY", node,
                                    "Hardcoded secret"
                                )

    # Division by zero
    if isinstance(node, ast.BinOp):
        if isinstance(node.op, ast.Div):
            if isinstance(node.right, ast.Constant):
                if node.right.value == 0:
                    add_issue(
                        "BUG", node,
                        "Division by zero"
                    )

    # Empty exception handler
    if isinstance(node, ast.ExceptHandler):
        if all(isinstance(x, ast.Pass) for x in node.body):
            add_issue(
                "CODE_SMELL", node,
                "Empty exception handler"
            )

    # Duplicate logic
    if isinstance(node, ast.If):
        if len(node.body) == 1 and len(node.orelse) == 1:
            if ast.dump(node.body[0]) == ast.dump(node.orelse[0]):
                add_issue(
                    "CODE_SMELL", node,
                    "Duplicate conditional logic"
                )

    # Unused variables
    if isinstance(node, ast.FunctionDef):
        assigned = {
            x.id: x
            for x in ast.walk(node)
            if isinstance(x, ast.Name)
            and isinstance(x.ctx, ast.Store)
        }

        used = {
            x.id
            for x in ast.walk(node)
            if isinstance(x, ast.Name)
            and isinstance(x.ctx, ast.Load)
        }

        for name, item in assigned.items():
            if name not in used:
                add_issue(
                    "CODE_SMELL", item,
                    f"Unused variable: {name}"
                )


bugs = sum(
    x["category"] == "BUG" for x in findings
)

vulnerabilities = sum(
    x["category"] == "VULNERABILITY" for x in findings
)

code_smells = sum(
    x["category"] == "CODE_SMELL" for x in findings
)

passed = (
    bugs == 0
    and vulnerabilities == 0
    and code_smells <= 2
)

quality_gate = "PASSED" if passed else "FAILED"

report = {
    "student": student_Daulet_gh_tag,
    "check_id": student_Daulet_check_id,
    "bugs": bugs,
    "vulnerabilities": vulnerabilities,
    "code_smells": code_smells,
    "quality_gate": quality_gate,
    "findings": findings
}

print("=" * 50)
print("GITHUB CODE QUALITY AUDIT")
print("Student:", student_Daulet_gh_tag)
print("Check ID:", student_Daulet_check_id)
print("=" * 50)

for issue in findings:
    print(
        f"[{issue['category']}] "
        f"Line {issue['line']}: "
        f"{issue['message']}"
    )

print("Bugs:", bugs)
print("Vulnerabilities:", vulnerabilities)
print("Code Smells:", code_smells)
print("QUALITY GATE:", quality_gate)

Path("Daulet_quality_report.json").write_text(
    json.dumps(report, indent=4),
    encoding="utf-8"
)

sys.exit(0 if passed else 1)
