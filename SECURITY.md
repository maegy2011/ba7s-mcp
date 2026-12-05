# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| master (latest) | ✅ |

We maintain a single rolling `master` branch. Always use the latest commit.

## Reporting a Vulnerability

**Do NOT open a public issue for security vulnerabilities.**

Instead:

1. Go to the [Security tab](https://github.com/maegy2011/ba7s-mcp/security/advisories/new)
2. Click **"Report a vulnerability"** (private advisory)
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

### What to Report

- **In scope:** credential leakage (proxy passwords in logs/cache), code injection via query params, dependency vulnerabilities with working exploit
- **Out of scope:** upstream provider blocking (DDG 403, YouTube bot checks) — these are provider-side, not our bug

### Response

- Acknowledgment within **48 hours**
- Fix or mitigation plan within **7 days** for confirmed issues
- Credit in release notes (unless you prefer anonymity)

## Data Handling

This project **never** sends your queries anywhere except the search providers you choose (DDG, YouTube) or your configured proxy. Cache is in-memory only — nothing is written to disk or transmitted.
