# Nordhain telemetry gateway (demo)

> Nordhain Systems AG is a fictional company. This repository supports a GitHub Actions demo.

A small Python service that tracks devices and firmware versions per product line. It uses the platform team's golden path from [nordhain-platform-workflows](https://github.com/obranies/nordhain-platform-workflows):

- `.github/workflows/ci.yml` calls the reusable build, test and CodeQL scan workflow on every push and pull request.
- `.github/workflows/release.yml` calls the reusable attested release workflow on every `v*` tag.

## Demo helpers

| Script | Purpose |
|---|---|
| `demo/new-demo-pr.sh` | Creates a fresh pull request from tag `demo-start` that introduces a new feature with a security flaw |
| `demo/close-demo-prs.sh` | Closes all demo pull requests after a rehearsal |

## Verify a release

```bash
gh attestation verify oci://ghcr.io/obranies/nordhain-telemetry-gateway:v1.0.0 \
  --owner obranies \
  --signer-workflow obranies/nordhain-platform-workflows/.github/workflows/release-attested.yml
```
