import json
from pathlib import Path

def test_initial_project_templates_statuses_have_is_archived():
    p = Path("taiga/projects/fixtures/initial_project_templates.json")
    data = json.loads(p.read_text(encoding="utf-8"))

    for obj in data:
        fields = obj.get("fields", {})

        for key in ("epic_statuses", "task_statuses", "issue_statuses"):
            statuses = fields.get(key)
            if not statuses:
                continue

            for st in statuses:
                assert "is_archived" in st
                assert isinstance(st["is_archived"], bool)
