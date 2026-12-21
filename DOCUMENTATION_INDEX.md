# NEWT Documentation Index

**Michael L. McKnight (ML)**, ML Innovations Research Lab

This index lists the files that are actually in this repository.

> There is no `docs/` folder in this repository. The `docs/ARCHITECTURE.md`, `docs/FAQ.md`, and `docs/INSTALLATION.md` files named in earlier versions of this index were never uploaded, so they are not listed here.

---

## Files in this repository

| File | What it is |
|------|------------|
| [README.md](README.md) | Main project overview, quick start, features, usage examples, and project structure |
| [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md) | This index |
| [PROPOSAL.md](PROPOSAL.md) | Project proposal |
| [CHANGELOG.md](CHANGELOG.md) | Version history |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Contribution guidelines |
| [AUTHORS.md](AUTHORS.md) | Author and contributor credits |
| [LICENSE](LICENSE) | MIT License |
| [NEWT_ENGAGING.py](NEWT_ENGAGING.py) | The NEWT application (single Python file, including the embedded web UI) |
| [requirements.txt](requirements.txt) | Python dependencies |
| [tests/test_newt.py](tests/test_newt.py) | Test suite for the behavior that ships |
| [.github/workflows/ci.yml](.github/workflows/ci.yml) | GitHub Actions CI, which runs the test suite |
| .gitignore | Files Git ignores |

---

## Repository layout

```
NEWT/
├── README.md
├── DOCUMENTATION_INDEX.md
├── PROPOSAL.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── AUTHORS.md
├── LICENSE
├── NEWT_ENGAGING.py
├── requirements.txt
├── tests/
│   └── test_newt.py
└── .github/
    └── workflows/
        └── ci.yml
```

---

## Where to find things

- **Getting started and usage:** [README.md](README.md)
- **What this repository includes, and notes on earlier documentation claims:** the "What this repository includes" and "Project Structure" sections of [README.md](README.md)
- **Running the tests:** `python -m pytest -q` (see the Testing section of [README.md](README.md))
- **Project proposal:** [PROPOSAL.md](PROPOSAL.md)
- **Reporting a problem:** [GitHub Issues](https://github.com/ZodiacDog/NEWT/issues)

---

Created by **Michael L. McKnight (ML)**, ML Innovations Research Lab. Contributor: **Korg** (AI assistant, Grok Bot).
