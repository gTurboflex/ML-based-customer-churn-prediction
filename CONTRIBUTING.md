# Contribution & Cross-Platform Workflow (ChurnSight ML)

Use your own student GitHub account and an identifiable commit author:
- `gTurboflex` — **Yessentemirov Yergun** (`SE-2418`, macOS & Windows)
- `ynagi-1` — **Sailaubek Zhangir** (`SE-2429`, Windows)

Do not share accounts, rewrite shared `main` history without agreement, or commit secrets/API keys.

## Standard Workflow

1. Create or pick an assigned task in YouTrack with clear acceptance criteria.
2. Create a feature branch from `main` referencing the task ID (for example: `feat/CS-12-fastapi-predict-endpoint`).
3. Keep commits focused and descriptive, including relevant tests and documentation updates.
4. Run `python scripts/check_materials.py` (and `pytest` once tests are added) before opening a Pull Request.
5. Open a PR using `.github/pull_request_template.md`, linking the YouTrack task.
6. Request a substantive review from the other team member before merging to `main`.

## macOS ↔ Windows Compatibility Rules

- **Line endings:** `.gitattributes` enforces `LF` for all code, Markdown, HTML, JSON, and Jupyter notebooks. Do not disable it.
- **Paths & encoding:** Use `pathlib.Path` for all filesystem operations and always pass `encoding="utf-8"` when reading or writing text files in Python.
- **Secrets & datasets:** Never commit `.env`, API keys (`GEMINI_API_KEY`), raw Kaggle CSV dumps, or local SQLite runtime databases. Use `.env.example` for configuration templates.
- **Model & metric honesty:** Never report unverified or synthetic metrics as empirical benchmark results. All claimed scores in code, UI, and thesis text must trace back to reproducible runs.
