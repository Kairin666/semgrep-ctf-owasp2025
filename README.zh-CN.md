# semgrep-ctf-owasp2025（中文文档）

对齐 **OWASP Top 10:2025** 的精简低误报 **Semgrep 规则集**，附带正反回归夹具与 [快速修复指引](docs/REMEDIATION.md)。

[English README](README.md)

```bash
semgrep --config rules/ ./src
python scripts/validate_rules.py
```

覆盖 A01（SSRF / 路径遍历）、A02（调试模式 / CORS）、A03（供应链依赖固定）、A04（弱哈希 / 弱随机）、A05（SQLi / SSTI / 命令注入）、A07（JWT 验签绕过）、A08（pickle / yaml 反序列化）、A10（静默异常吞没），共 17 条规则。

## 开源许可

MIT
