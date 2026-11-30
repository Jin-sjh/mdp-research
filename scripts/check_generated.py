"""CI: git diff alone misses new/untracked generated files."""
import subprocess

result = subprocess.run(["git", "status", "--porcelain", "--", "skills/"],
                        check=True, capture_output=True, text=True)
if result.stdout.strip():
    raise SystemExit("Generated skills differ from the recorded source snapshot:\n" + result.stdout)
print("Generated skills match the recorded snapshot")
