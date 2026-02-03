## Local setup and self-check workflow

1. Create and activate a virtual environment in this directory, for example on Windows:

	```powershell
	python -m venv .venv
	.venv\\Scripts\\activate
	```

2. Install dependencies:

	```bash
	pip install -r requirements.txt
	```

3. Run the tests:

	```bash
	pytest
	```

In the initial baseline state, at least one test related to the CI configuration is expected to fail (red) because the CI matrix does not yet fully cover all supported Python versions. After completing the maintenance task described in the prompt, the same command should pass (green).
