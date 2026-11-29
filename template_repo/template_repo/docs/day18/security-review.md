# Day 18 — Container Security Review

## Deployment

- Final image: fde-service:day18-final-candidate
- Docker container: running and healthy
- HTTP readiness: 200
- HTTPS readiness: 200
- Rollback to original image: verified
- Final image restoration: verified

## Previous Trivy scan

- Image scanned: fde-service:day18-cpu-patched
- HIGH findings: 58
- CRITICAL findings: 0
- Debian HIGH findings: 53
- Python HIGH findings: 5

These results are from the previously scanned patched image,
not a new scan of the final release candidate.

## Findings requiring investigation

- Review Debian vulnerabilities and available fixes.
- Reconcile Python package findings with installed package versions.
- Confirm whether Trivy findings apply to the runtime environment.
- Rescan the final release image.
- Record accepted risks and remediation decisions.

## Production approval

Status: PENDING

The image passed functional deployment checks, but unresolved
security findings must be assessed before production approval.

## Final image scan — 29 November 2026

Image: fde-service:day18-final-candidate

Trivy results:
- HIGH: 58
- CRITICAL: 0
- Debian HIGH: 53
- Python HIGH: 5

Report: docs/day18/trivy-final.json

## Python vulnerability investigation

Runtime package verification:

- msgpack: not installed in /app/.venv
- setuptools: 84.2.1
- urllib3: 2.8.0

Trivy-reported package versions:

- msgpack 1.1.2
- setuptools 70.3.0
- urllib3 2.7.0

The reported versions differ from the application's runtime
environment. Findings may originate from other image locations
or software inventory metadata.

Further investigation is required before marking these findings
as false positives or resolved.

## Remaining security work

- Identify the source paths of the five Python findings.
- Investigate the 53 Debian HIGH findings.
- Apply available security fixes.
- Rescan and review residual risks.

Production approval: PENDING.
