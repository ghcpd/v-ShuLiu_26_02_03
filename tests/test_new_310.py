def test_310_in_ci_files():
    from src.ci_matrix import read_github_actions_versions, read_tox_versions
    assert "3.10" in read_github_actions_versions()
    assert "3.10" in read_tox_versions()
