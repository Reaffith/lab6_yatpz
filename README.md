# MyProject

Simple Python calculator project used to demonstrate CI/CD pipeline with GitHub Actions, SonarCloud, Cloc, flake8, and Black.

## Structure

```
/project_root
├── .github/workflows/ci.yml
├── src/
│   ├── __init__.py
│   └── calculator.py
├── tests/
│   ├── __init__.py
│   └── test_calculator.py
├── requirements.txt
├── sonar-project.properties
├── setup.py
└── README.md
```

## CI/CD Pipeline

The pipeline runs on every pull request to `develop` and includes:
- **Build & Test** — install dependencies, run pytest with coverage
- **Code Review Check** — verify PR has at least one approved review
- **Cloc** — count lines of code
- **SonarCloud** — static code analysis
- **flake8** — linting via Reviewdog
- **Black** — formatting check via Reviewdog
