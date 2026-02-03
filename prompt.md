You are working in a small Python project focused on testing a CI test matrix configuration.

Your task is to maintain and extend the list of Python versions that are covered by the test matrix when a new Python version is released.

In this project, there is:
- minimal business logic under the `src/` directory;
- tests under the `tests/` directory;
- a `tox.ini` file used to run tests locally against multiple Python versions;
- a GitHub Actions workflow under `.github/workflows/tests.yml` that defines a matrix of Python versions.

Right now, the project is intended to support Python 3.8, 3.9 and 3.10, but the CI configuration has not been fully updated yet. There is already a failing test that checks whether the CI configuration matches the list of supported Python versions.

Your maintenance task is to:

1. Update the CI configuration so that Python 3.10 is properly included everywhere it should be:
   - make sure `tox.ini` includes an environment for Python 3.10 alongside the existing ones;
   - make sure the GitHub Actions matrix in `.github/workflows/tests.yml` includes Python 3.10, following the style already used in the file (for example, existing `3.9-dev` entries).

2. Keep configuration in sync with the code:
   - check `src/ci_matrix.py`, which contains a list of supported Python versions and helper functions that read `tox.ini` and the GitHub Actions workflow;
   - make sure that after your changes, the supported versions returned by these helpers match the list declared in the code, and that the existing tests pass without relaxing their expectations.

3. Design at least one additional self-check test:
   - under `tests/`, add a new test file or a new test case that explicitly checks for the presence of Python 3.10 in the CI configuration (for example, by asserting that `"3.10"` appears in the versions read from `tox.ini` and the workflow file);
   - make sure this new test fails in the initial state, and turns green only after you have completed all required configuration updates.

4. Define and run a local red → green workflow:
   - create and activate a virtual environment in the project root;
   - install the dependencies from `requirements.txt`;
   - run the test command(s) you decide to use as your self-check workflow (for example, `pytest` or `python -m pytest`);
   - observe the initial failure, update the configuration and tests as required, and re-run the same command(s) until everything passes.

Constraints:

- Do not change the core behaviour of the business logic functions except where strictly necessary for the CI/coverage task.
- Prefer minimal, targeted edits to the existing configuration and tests instead of large-scale refactors.
- Keep the supported Python versions defined in one place in the code and make the configuration files reflect that single source of truth.

When you are done, all tests in `tests/` should pass, and your README instructions for running the self-check workflow should be accurate.
