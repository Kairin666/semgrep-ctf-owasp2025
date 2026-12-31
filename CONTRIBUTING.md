# Contributing to semgrep-ctf-owasp2025

Thank you for helping improve `semgrep-ctf-owasp2025`!

## Local Setup

```bash
git clone https://github.com/Kairin666/semgrep-ctf-owasp2025.git
cd semgrep-ctf-owasp2025
```

## Guidelines

1. Keep runtime dependencies at **zero** unless discussed in an issue first.
2. Every bug fix or new rule/metric must include unit tests or regression fixtures.
3. Never commit real credentials, private logs, or unverified third-party assets.
4. Keep PRs focused, with clear before/after CLI output in the description.

## Running Checks

`python scripts/validate_rules.py`
