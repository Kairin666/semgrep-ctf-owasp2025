# OWASP Top 10:2025 Quick Remediation Guide

| Category | Core Risk | Preferred Fix |
| :--- | :--- | :--- |
| **A01:2025** | Broken Access Control & SSRF | Server-side ownership checks; HTTPS scheme + hostname allowlist + block non-global IPs |
| **A02:2025** | Misconfiguration & Exposed Secrets | Disable `DEBUG` in prod; restrict CORS; load secrets from env / secret manager |
| **A03:2025** | Software Supply Chain Failures | Pin exact versions + hashes; audit transitive packages; maintain CycloneDX/SPDX SBOM |
| **A04:2025** | Cryptographic Failures | Argon2id/scrypt for passwords; AES-GCM/ChaCha20-Poly1305; `secrets` module for tokens |
| **A05:2025** | Injection (SQLi, CMDi, SSTI) | Parameterized queries; `shell=False` arg arrays; never render untrusted input as template source |
| **A07:2025** | Authentication Failures | Pin allowed JWT algorithms; always verify signature, issuer, audience, and expiry |
| **A08:2025** | Integrity & Insecure Deserialization | Replace `pickle` with JSON; use `yaml.safe_load()`; verify HMAC/signatures across boundaries |
| **A10:2025** | Mishandling Exceptional Conditions | Catch specific exceptions, log securely, and fail closed |
