# semgrep-ctf-owasp2025

[![CI](https://github.com/Kairin666/semgrep-ctf-owasp2025/actions/workflows/ci.yml/badge.svg)](https://github.com/Kairin666/semgrep-ctf-owasp2025/actions/workflows/ci.yml)
[![OWASP: 2025](https://img.shields.io/badge/OWASP-Top%2010%3A2025-0f766e.svg)](docs/REMEDIATION.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Curated, low-noise **Semgrep rules** aligned with **OWASP Top 10:2025**, paired with `bad` vs `good` regression fixtures and a concise remediation guide.

[中文文档](README.zh-CN.md)

## Quickstart

```bash
# Run the full rulepack against your codebase
semgrep --config rules/ ./src

# Validate rule metadata & CWE/OWASP tags locally (zero deps)
python scripts/validate_rules.py
```

## Coverage (17 Rules)

- `rules/a01_access_ssrf.yml` — SSRF (Python/JS/TS) & Path Traversal
- `rules/a02_a03_a04_config_supply_crypto.yml` — Debug/CORS, Unpinned `pip`, Weak Hash & PRNG
- `rules/a05_injection.yml` — SQLi, SSTI, Command Injection (Python/Go), `eval` (JS/TS)
- `rules/a07_a08_a10_auth_integrity_errors.yml` — JWT verification bypass, `pickle`, `yaml.load`, bare `except: pass`

See [docs/REMEDIATION.md](docs/REMEDIATION.md) for side-by-side fixes.

## License

MIT — see [LICENSE](LICENSE).
