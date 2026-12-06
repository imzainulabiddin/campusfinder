from pathlib import Path

dirs = ["campusfinder/repositories", "campusfinder/services",
        "tests", "scripts", "docs", ".github/workflows"]

pkg = ["__init__", "__main__", "cli", "config", "db", "models", "exceptions",
       "security", "session", "events", "matching", "claim_states", "validators"]
repos = ["__init__", "user_repo", "item_repo", "claim_repo", "notification_repo"]
services = ["__init__", "auth_service", "item_service", "match_service",
            "claim_service", "notification_service"]

files = [f"campusfinder/{n}.py" for n in pkg]
files += [f"campusfinder/repositories/{n}.py" for n in repos]
files += [f"campusfinder/services/{n}.py" for n in services]
files += ["tests/conftest.py", "scripts/seed_admin.py",
          "scripts/seed_demo_data.py", "docs/SRS.md", "README.md"]

for d in dirs:
    Path(d).mkdir(parents=True, exist_ok=True)
for f in files:
    p = Path(f)
    if not p.exists():
        p.write_text(f'"""{p.stem} module."""\n' if p.suffix == ".py" else "")