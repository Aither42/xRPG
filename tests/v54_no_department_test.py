
from pathlib import Path

root = Path(__file__).resolve().parents[1]
app = (root / "app.py").read_text(encoding="utf-8")
engine = (root / "game" / "engine.py").read_text(encoding="utf-8")

assert "你要進入哪個部門" not in app
assert "department_key" not in engine
assert "department_name" not in engine
assert "DEPARTMENTS" not in engine
assert "**個性：**" not in app
assert "**成長背景：**" not in app
assert "**想要的事：**" not in app
assert "**最怕的事：**" not in app
assert "**軟肋：**" not in app

print("department mechanic removed; personality configuration is hidden from UI")
