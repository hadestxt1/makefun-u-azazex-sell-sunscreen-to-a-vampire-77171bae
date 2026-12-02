from pathlib import Path

PITCH = (
    "Dawn joggers carry the healthiest blood in town, but one sunburn "
    "would mark you for eight centuries. SPF 50 lets you hunt the "
    "sunrise and keep your skin — and your breakfast."
)

problems = []
if not PITCH.strip():
    problems.append("pitch is only whitespace")
if "\n" in PITCH or "\r" in PITCH:
    problems.append("pitch is not a single line")
if not 1 <= len(PITCH) <= 199:
    problems.append("pitch length outside the 1..199 gate")
if problems:
    raise SystemExit("refusing to write: " + "; ".join(problems))

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(PITCH, encoding="utf-8")
