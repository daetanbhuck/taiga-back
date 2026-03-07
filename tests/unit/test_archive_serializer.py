import pytest

from taiga.projects.models import TaskStatus, EpicStatus, IssueStatus
from taiga.projects.serializers import (
    TaskStatusSerializer,
    EpicStatusSerializer,
    IssueStatusSerializer,
)

@pytest.mark.django_db
@pytest.mark.parametrize(
    "Model,Serializer",
    [
        (TaskStatus, TaskStatusSerializer),
        (EpicStatus, EpicStatusSerializer),
        (IssueStatus, IssueStatusSerializer),
    ],
)
def test_status_serializer_includes_is_archived(project, Model, Serializer):
    s = Model.objects.create(
        project=project,
        name="A",
        slug="a",
        order=1,
        is_closed=False,
        is_archived=True,
        color="#111111",
    )
    data = Serializer(s).data
    assert data["is_archived"] is True