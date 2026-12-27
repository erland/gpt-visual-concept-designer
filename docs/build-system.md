# Byggsystem

Projektlokala originalfiler från GPT Byggaren 1.7.1 bygger sex distributioner och projekt-ZIP. Projektets VERSION är separat från byggmotorns version.

```bash
export PYTHONDONTWRITEBYTECODE=1
python3 scripts/lint_gpt_project.py --project-root .
python3 scripts/validate_generated_delivery.py --project-root . --require-current-targets
python3 scripts/build_distributions.py --project-root .
python3 scripts/validate_distributions.py --project-root .
python3 scripts/validate_generated_delivery.py --project-root . --require-current-targets --dist-dir dist
python3 scripts/verify_distribution_outputs.py --project-root . --version "$(cat VERSION)"
(cd dist && sha256sum -c SHA256SUMS.txt)
```

GitHub Actions kör motsvarande gates och använder releasetaggens version vid publicering. Inget projektspecifikt Engine-paket behövs.
