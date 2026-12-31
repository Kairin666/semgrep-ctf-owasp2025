<p align="center">
  <img src="assets/banner.svg" alt="semgrep-ctf-owasp2025 banner" width="100%">
</p>

<p align="center">
  <a href="https://github.com/Kairin666/semgrep-ctf-owasp2025/actions/workflows/ci.yml"><img src="https://github.com/Kairin666/semgrep-ctf-owasp2025/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/Kairin666/semgrep-ctf-owasp2025/releases/tag/v0.3.0"><img src="https://img.shields.io/badge/release-v0.3.0-b45309.svg" alt="Release"></a>
  <img src="https://img.shields.io/badge/OWASP-Top%2010%3A2025-0f766e.svg" alt="OWASP 2025">
  <img src="https://img.shields.io/badge/rules-35%20curated-2563eb.svg" alt="35 Rules">
  <img src="https://img.shields.io/badge/languages-7-4f46e5.svg" alt="7 Languages">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-slate.svg" alt="MIT"></a>
</p>

<p align="center">
  <b>35 curated, low-noise Semgrep rules covering ALL 10 OWASP Top 10:2025 categories across 7 languages & config formats.</b><br>
  <a href="README.zh-CN.md">简体中文</a> · <a href="docs/REMEDIATION.md">Remediation Guide</a> · <a href="ROADMAP.md">Roadmap</a> · <a href="CONTRIBUTING.md">Contributing</a>
</p>

---

## Why This Exists

Default giant rulepacks drown small teams and CTF audit runs in hundreds of noisy style warnings. `semgrep-ctf-owasp2025` focuses strictly on **high-signal, exploitable patterns** mapped directly to **OWASP Top 10:2025 (`A01–A10`)** and CWE IDs — paired with minimal `bad` vs `good` fixtures and concise remediation snippets.

## Architecture

```mermaid
flowchart LR
    A["Source Code / Dockerfile / HTML"] --> B["semgrep --config rules/"]
    B --> C["A01-A03: SSRF, Config, Supply Chain"]
    B --> D["A04-A06: Crypto, Injection, Design"]
    B --> E["A07-A10: Auth, Deserial, Logs, Errors"]
    C & D & E --> F["Actionable Findings + CWE/OWASP Tags"]
    F --> G["docs/REMEDIATION.md"]
```

## Quickstart

```bash
# Scan any project with the complete 35-rule OWASP 2025 pack
semgrep --config rules/ ./src

# Scan a single category pack
semgrep --config rules/a05_injection.yml ./src

# Run the zero-dependency metadata & CWE/OWASP validator
python scripts/validate_rules.py
```

## Full Coverage Matrix (35 Rules · A01–A10:2025)

| OWASP 2025 | Rule File(s) | Key Patterns Covered | Languages |
| :--- | :--- | :--- | :--- |
| **A01** Broken Access Control & SSRF | `a01_access_ssrf.yml`, `a01_a02_a03_extended.yml` | SSRF (`requests`/`fetch`/`axios`/`http.Get`), Path Traversal, Open Redirect | Python, Go, JS/TS |
| **A02** Security Misconfiguration | `a02_a03_a04_*`, `a01_a02_a03_extended.yml` | Flask `DEBUG`, wildcard CORS, `verify=False`, insecure cookies, `USER root` | Python, JS/TS, Dockerfile |
| **A03** Software Supply Chain | `a02_a03_a04_*`, `a01_a02_a03_extended.yml` | Unpinned `pip install`, `curl \| sh`, CDN scripts without SRI | Python, Dockerfile, HTML |
| **A04** Cryptographic Failures | `a02_a03_a04_*`, `a04_to_a10_extended.yml` | MD5/SHA-1, insecure `random`, AES-ECB, Go `InsecureSkipVerify` | Python, Go |
| **A05** Injection | `a05_injection.yml`, `a04_to_a10_extended.yml` | SQLi (Py/Go), SSTI, CMDi (`shell=True`/Go `exec`), `eval`, `innerHTML`, XXE | Python, Go, JS/TS |
| **A06** Insecure Design | `a04_to_a10_extended.yml` | Dynamic `eval()`/`exec()` boundary violations | Python |
| **A07** Authentication Failures | `a07_a08_a10_*`, `a04_to_a10_extended.yml` | JWT `verify_signature: False`, timing-unsafe secret comparisons | Python |
| **A08** Integrity & Deserialization | `a07_a08_a10_*`, `a04_to_a10_extended.yml` | `pickle`, `yaml.load`, `marshal.loads`, Java `ObjectInputStream` | Python, Java |
| **A09** Logging & Alerting | `a04_to_a10_extended.yml` | Secrets/passwords written directly to logs | Python |
| **A10** Exceptional Conditions | `a07_a08_a10_*`, `a04_to_a10_extended.yml` | Bare `except: pass`, raw traceback returned to clients | Python |

## GitHub Actions Integration

```yaml
- name: OWASP 2025 Semgrep Scan
  run: |
    pip install semgrep
    semgrep --config https://github.com/Kairin666/semgrep-ctf-owasp2025/raw/main/rules/ --error .
```

## Part of the Open Security & Agent Tooling Suite

**[trace-boundary-eval](https://github.com/Kairin666/trace-boundary-eval)** · **[ctf-compose-hardener](https://github.com/Kairin666/ctf-compose-hardener)** · **[sbom-license-gate](https://github.com/Kairin666/sbom-license-gate)** · **[ctf-workflow-spec](https://github.com/Kairin666/ctf-workflow-spec)** · **[semgrep-ctf-owasp2025](https://github.com/Kairin666/semgrep-ctf-owasp2025)** · **[redacted-secret-fixtures](https://github.com/Kairin666/redacted-secret-fixtures)**

## License

MIT — see [LICENSE](LICENSE).
