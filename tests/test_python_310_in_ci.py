from src.ci_matrix import read_github_actions_versions, read_tox_versions


def test_python_310_present_in_ci_configs():
    # This test explicitly fails when Python 3.10 is missing from CI configs.
    assert "3.10" in read_tox_versions()
    assert "3.10" in read_github_actions_versions()
