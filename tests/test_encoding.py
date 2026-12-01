"""Guard the UTF-8 contract for Chinese assets on legacy Windows locales."""
import ast
from pathlib import Path


def test_text_file_operations_declare_encoding():
    root = Path(__file__).resolve().parents[1]
    for folder in ["scripts", "src/shared/scripts", "tests"]:
        for path in (root / folder).rglob("*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
                    continue
                if node.func.attr not in {"read_text", "write_text"}:
                    continue
                positional_encoding = 1 if node.func.attr == "read_text" else 2
                assert len(node.args) >= positional_encoding or any(
                    keyword.arg == "encoding" for keyword in node.keywords
                ), f"{path.relative_to(root)}:{node.lineno} uses the platform default encoding"
