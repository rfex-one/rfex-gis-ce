# GitHub Copilot Instructions — RFeX One Enterprise Architecture

Always follow `AGENTS.md`, `MASTER_MEMORY.md`, `REPO_MEMORY.md`, `ARCHITECTURE_RULES.md`, `.agents/rules/*.md`, and `.agents/skills/*/SKILL.md`:
- 4-Language Standard (Rust core + MIT `terrio`, React/TS/Vite Daylight UI, Android Kotlin + Rust `UniFFI`/`JNI`, isolated optional Python add-ins).
- Zero GPL/AGPL/LGPL/GDAL, zero secrets, zero Track B data, zero PII in Crowd SDK, zero hardcoded local paths.
- Run Tier `0`/`1`/`2` verification via `.agents/skills/verification-before-completion/scripts/verify_repo_gates.py` before opening PRs.
