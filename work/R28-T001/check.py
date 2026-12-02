from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "10_Day_Loops" / "10_loops.md"
WORK = ROOT / "work" / "R28-T001"

content = PAGE.read_text()

heading = "#### Example: Generating all possible sentences"
assert heading in content, "Example missing from Markdown."

section = content.split(heading, 1)[1].split("### For Else", 1)[0]
match = re.search(r"```python\s*\n(.*?)\n```", section, re.S)
assert match, "Could not extract actual Python example."

code = match.group(1).strip() + "\n"
(WORK / "extracted.py").write_text(code)

expected = (WORK / "expected.txt").read_text()

result = subprocess.run(
    [sys.executable, "-c", code],
    input=(WORK / "input.txt").read_text(),
    capture_output=True,
    text=True
)

(WORK / "actual.txt").write_text(result.stdout)

assert result.returncode == 0, result.stderr
assert result.stdout == expected, (
    f"Expected:\n{expected}\nActual:\n{result.stdout}"
)
assert len(result.stdout.splitlines()) == 8

print("PASS: Example executed.")
print("PASS: Expected output matched.")
print("PASS: All 8 combinations generated.")
