# Copyright (c) 2023-present Plane Software, Inc. and contributors
# SPDX-License-Identifier: AGPL-3.0-only
# See the LICENSE file for details.

import pytest

from plane.db.models import Issue, IssueVersion, Project, Workspace, State
from plane.utils.filters.filterset import IssueFilterSet


@pytest.fixture
def workspace(create_user):
    """Create a test workspace"""
    return Workspace.objects.create(
        name="Test Workspace",
        slug="test-workspace",
        owner=create_user,
    )


@pytest.fixture
def project(workspace, create_user):
    """Create a test project"""
    return Project.objects.create(
        name="Test Project",
        identifier="TP",
        workspace=workspace,
        created_by=create_user,
    )


@pytest.fixture
def state(project):
    """Create a test state"""
    return State.objects.create(
        name="Todo",
        project=project,
        group="backlog",
        default=True,
    )


@pytest.mark.unit
class TestIssueIsEscalatedField:
    """Test the is_escalated field on Issue model"""

    @pytest.mark.django_db
    def test_issue_default_is_escalated_false(self, workspace, project, state, create_user):
        """Test that newly created issues have is_escalated=False by default"""
        issue = Issue.objects.create(
            name="Test Issue",
            workspace=workspace,
            project=project,
            state=state,
            created_by=create_user,
        )

        assert issue.is_escalated is False

    @pytest.mark.django_db
    def test_issue_can_set_is_escalated_true(self, workspace, project, state, create_user):
        """Test that issues can have is_escalated=True"""
        issue = Issue.objects.create(
            name="Escalated Issue",
            workspace=workspace,
            project=project,
            state=state,
            created_by=create_user,
            is_escalated=True,
        )

        assert issue.is_escalated is True

    @pytest.mark.django_db
    def test_issue_can_update_is_escalated(self, workspace, project, state, create_user):
        """Test that is_escalated can be updated"""
        issue = Issue.objects.create(
            name="Test Issue",
            workspace=workspace,
            project=project,
            state=state,
            created_by=create_user,
        )

        assert issue.is_escalated is False

        issue.is_escalated = True
        issue.save()
        issue.refresh_from_db()

        assert issue.is_escalated is True

        issue.is_escalated = False
        issue.save()
        issue.refresh_from_db()

        assert issue.is_escalated is False


@pytest.mark.unit
class TestIssueVersionIsEscalatedField:
    """Test the is_escalated field on IssueVersion model"""

    @pytest.mark.django_db
    def test_issue_version_stores_is_escalated(self, workspace, project, state, create_user):
        """Test that IssueVersion stores is_escalated field"""
        issue = Issue.objects.create(
            name="Test Issue",
            workspace=workspace,
            project=project,
            state=state,
            created_by=create_user,
            is_escalated=True,
        )

        version = IssueVersion.objects.create(
            issue=issue,
            workspace=workspace,
            project=project,
            name=issue.name,
            is_escalated=issue.is_escalated,
        )

        assert version.is_escalated is True

    @pytest.mark.django_db
    def test_issue_version_default_is_escalated_false(self, workspace, project, state, create_user):
        """Test that IssueVersion has is_escalated=False by default"""
        issue = Issue.objects.create(
            name="Test Issue",
            workspace=workspace,
            project=project,
            state=state,
            created_by=create_user,
        )

        version = IssueVersion.objects.create(
            issue=issue,
            workspace=workspace,
            project=project,
            name=issue.name,
        )

        assert version.is_escalated is False


@pytest.mark.unit
class TestIssueIsEscalatedFilter:
    """Test filtering issues by is_escalated field"""

    @pytest.mark.django_db
    def test_filter_is_escalated_true(self, workspace, project, state, create_user):
        """Test filtering issues where is_escalated=True"""
        issue1 = Issue.objects.create(
            name="Escalated Issue",
            workspace=workspace,
            project=project,
            state=state,
            created_by=create_user,
            is_escalated=True,
        )
        issue2 = Issue.objects.create(
            name="Normal Issue",
            workspace=workspace,
            project=project,
            state=state,
            created_by=create_user,
            is_escalated=False,
        )

        filterset = IssueFilterSet(data={"is_escalated": "true"}, queryset=Issue.objects.all())
        filtered_issues = filterset.qs

        assert issue1 in filtered_issues
        assert issue2 not in filtered_issues

    @pytest.mark.django_db
    def test_filter_is_escalated_false(self, workspace, project, state, create_user):
        """Test filtering issues where is_escalated=False"""
        issue1 = Issue.objects.create(
            name="Escalated Issue",
            workspace=workspace,
            project=project,
            state=state,
            created_by=create_user,
            is_escalated=True,
        )
        issue2 = Issue.objects.create(
            name="Normal Issue",
            workspace=workspace,
            project=project,
            state=state,
            created_by=create_user,
            is_escalated=False,
        )

        filterset = IssueFilterSet(data={"is_escalated": "false"}, queryset=Issue.objects.all())
        filtered_issues = filterset.qs

        assert issue1 not in filtered_issues
        assert issue2 in filtered_issues

    @pytest.mark.django_db
    def test_filter_is_escalated_with_boolean_values(self, workspace, project, state, create_user):
        """Test filtering issues with boolean values (True/False)"""
        issue1 = Issue.objects.create(
            name="Escalated Issue",
            workspace=workspace,
            project=project,
            state=state,
            created_by=create_user,
            is_escalated=True,
        )
        issue2 = Issue.objects.create(
            name="Normal Issue",
            workspace=workspace,
            project=project,
            state=state,
            created_by=create_user,
            is_escalated=False,
        )

        filterset = IssueFilterSet(data={"is_escalated": True}, queryset=Issue.objects.all())
        filtered_issues = filterset.qs

        assert issue1 in filtered_issues
        assert issue2 not in filtered_issues

        filterset = IssueFilterSet(data={"is_escalated": False}, queryset=Issue.objects.all())
        filtered_issues = filterset.qs

        assert issue1 not in filtered_issues
        assert issue2 in filtered_issues
