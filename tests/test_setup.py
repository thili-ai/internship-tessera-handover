import pytest


def test_your_repository_is_set_up(request):
    root = request.config.rootpath
    if not (root / "instance.yaml").exists():
        pytest.skip("your documents are added during induction")
    instance = request.getfixturevalue("instance")
    assert any((root / "docs").rglob("*.md")) and {"retry_limit", "tax_owner", "ticket4_focus"} <= set(instance)
