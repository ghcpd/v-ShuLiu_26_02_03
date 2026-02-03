from src.ci_matrix import SUPPORTED_PYTHONS, current_ci_versions, read_github_actions_versions, read_tox_versions


def test_supported_list_includes_python_310():
    # Guardrail: the code declares support for Python 3.10.
    assert "3.10" in SUPPORTED_PYTHONS


def test_ci_config_matches_supported_versions():
    # This is the main red-light test in the baseline.
    # It compares the versions declared in code with those implied by
    # the CI configuration files (GitHub Actions + tox).
    supported = set(SUPPORTED_PYTHONS)
    ci_versions = current_ci_versions()

    # In the initial baseline state, this assertion is expected to fail
    # because the CI configuration has not yet been fully updated to
    # include Python 3.10 everywhere it should be.
    assert ci_versions == supported


def test_helpers_can_read_configs():
    # Sanity checks that the helper functions work and return
    # non-empty lists in the baseline.
    gha_versions = read_github_actions_versions()
    tox_versions = read_tox_versions()

    assert gha_versions
    assert tox_versions


def test_python_310_in_tox_config():
    # Explicit check that Python 3.10 is present in tox.ini
    tox_versions = read_tox_versions()
    assert "3.10" in tox_versions


def test_python_310_in_github_actions():
    # Explicit check that Python 3.10 is present in GitHub Actions workflow
    gha_versions = read_github_actions_versions()
    assert "3.10" in gha_versions
