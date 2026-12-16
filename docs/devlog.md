# Dev Log

## Day 

**Goal:**

**Done:**

**Learned:**

**Broke / stuck:**


**Next:**

## Day 

**Goal:**

**Done:**

**Learned:**

**Broke / stuck:**


**Next:**

## Day 

**Goal:**

**Done:**

**Learned:**

**Broke / stuck:**


**Next:**

## Day 2 - 16 Dec 2026

**Goal:**Read text from pdf usingPyMuPdf

**Done:**

**Learned:**

**Broke / stuck:**


**Next:**


## Day 1 - 12 Dec 2026

**Goal:** Set up the repo, the Codespace, and a clean Python environment for the AI Resume Interviewer project.

**Done:**
- Created the GitHub repo with a README and a Python `.gitignore`
- Opened a GitHub Codespace so nothing is installed on my laptop
- Explored the terminal with `pwd`, `ls`, `ls -a`, `git status`
- Checked the available Python versions (3.14 default, 3.12 on the system)
- Created a virtual environment (`.venv`) with Python 3.12
- Installed PyMuPDF and saved packages to `requirements.txt`
- Made my first commits and pushed to GitHub
- Added `*.pdf`, `uploads/` and `chroma_db/` to `.gitignore`

**Learned:**
- A virtual environment keeps each project's dependencies separate, so one project's packages don't conflict with another's.
- `.venv` is ignored by Git because it is large and can be rebuilt. `requirements.txt` is tracked because it lists the packages, so anyone who clones the repo can run `pip install -r requirements.txt`.
- `.venv` holds the installed packages, while `.env` holds secrets like my API key. Git ignores `.env` so the key is never uploaded to GitHub.
- A commit is a snapshot of my project saved in my Codespace. `git push` uploads those commits to GitHub, which is how my new files appeared in the repository.

**Broke / stuck:**
- `python -m venv` failed with an `ensurepip` error. The system Python was missing the `python3.12-venv` package. Fixed it by installing it with `apt`.
- Python 3.14 is the Codespace default, but it is too new for some ML libraries, so I built the environment from 3.12.

**Next:** Write `app/extract.py` to read text from a PDF resume with PyMuPDF.

