from taiga.projects.models import EpicStatus, IssueStatus, TaskStatus

import pytest
pytestmark = pytest.mark.django_db

def _field_default(model, field_name: str):
    return model._meta.get_field(field_name).default

@pytest.mark.parametrize(
    "model",
    [EpicStatus, IssueStatus, TaskStatus],
)

def test_is_archived_field_default_false(model):
    assert _field_default(model, "is_archived") is False