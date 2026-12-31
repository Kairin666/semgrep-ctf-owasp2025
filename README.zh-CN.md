<p align="center">
  <img src="assets/banner.svg" alt="semgrep-ctf-owasp2025" width="100%">
</p>

# semgrep-ctf-owasp2025（简体中文文档）

完整覆盖 **OWASP Top 10:2025 全部 10 大类（`A01–A10`）** 的 **35 条低误报 Semgrep 规则集**，跨 Python / Go / JS / TS / Java / Dockerfile / HTML，附带正反回归夹具与 [快速修复指引](docs/REMEDIATION.md)。

[English README](README.md) · [修复指南](docs/REMEDIATION.md) · [路线图](ROADMAP.md) · [贡献指南](CONTRIBUTING.md)

## 快速使用

```bash
# 运行全部 35 条规则
semgrep --config rules/ ./src

# 本地零依赖校验所有规则元数据与 OWASP/CWE 标签
python scripts/validate_rules.py
```

每条规则均标注 `owasp`（`A01:2025`–`A10:2025`）与 `cwe` 编号，可直接接入 CI 或代码审计工作台。

## 开源许可

MIT
