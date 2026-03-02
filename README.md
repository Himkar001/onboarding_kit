# New Developer Onboarding Kit

This project provides an automated onboarding script for new developers to verify
their local development environment. The script checks system requirements, validates
dependencies, and generates a detailed setup report.

The project is divided into two parts:
- **Part A**: Core onboarding checks
- **Part B**: Advanced features (stretch problem)

---

## Project Structure
ONBOARD/
│
├── onboarding_env/ # Python virtual environment
├── onboard.py # Onboarding verification script
├── requirements.txt # Environment dependencies
├── setup_report.txt # Generated onboarding report
└── README.md # Project documentation

---

## Part A: Core Onboarding Script

### Features Implemented
- Creates and runs inside a virtual environment (`onboarding_env`)
- Verifies Python version (requires Python ≥ 3.10)
- Detects whether a virtual environment is active
- Checks installation of required packages:
  - pylint
  - black
  - numpy
  - requests
- Tests internet connectivity using the `requests` library
- Lists all installed packages and their versions
- Generates a PASS/FAIL summary report
- Saves the report to `setup_report.txt`
- Ensures the script:
  - Is Black formatted
  - Passes Pylint with a score ≥ 8/10

### How to Run (Part A)

```powershell
onboarding_env\Scripts\Activate.ps1
python onboard.py

# Part B: Advanced Features (Stretch Problem)

## Additional Enhancements

- **Command-line arguments using `argparse`**

### `--verbose` flag
- Displays detailed output  
- Shows timing information for each check  

### `--fix` flag
- Attempts to automatically install missing packages  

- **Disk Space Validation**
  - Uses `shutil.disk_usage()`  
  - Warns if available disk space is less than **1 GB**

- **Performance Measurement**
  - Uses the `time` module  
  - Tracks execution time for each check  
  - Reports total runtime of the script  

---

## How to Run (Part B)

```bash
python onboard.py --verbose
python onboard.py --fix
python onboard.py --verbose --fix

All dependencies are installed inside the virtual environment and captured using:

pip freeze > requirements.txt

Output
After execution, the script generates:

Console output with PASS / FAIL status

A detailed report saved as:

setup_report.txt

# Part C & Part D — Interview Ready and AI-Augmented Tasks

---

## Part C: Interview Ready (20%)

### Q1. Conceptual — Python Virtual Environments

A Python virtual environment is an isolated workspace that contains its own Python interpreter and installed libraries, separate from the system-wide Python setup. Developers use virtual environments to avoid dependency conflicts between projects and to ensure consistent and reproducible environments. Without virtual environments, installing or upgrading packages for one project can break others. A real-world analogy is having separate kitchens for different cuisines, where each kitchen has its own ingredients and tools.

---

### Q2. Coding — Fixing and Improving Code

#### Issues in the Original Code
1. Multiple imports on a single line (PEP8 violation).
2. Unused imports (`os`, `json`).
3. Incorrect indentation causing runtime errors.
4. Function name not following snake_case convention.
5. Unused variable causing linting warnings.

#### Corrected Code (Pylint ≥ 8/10)

```python
"""
Check whether the current Python version meets the minimum requirement.
"""

import sys


def check_version() -> str:
    """Check if Python version is 3.11 or higher."""
    version = sys.version_info

    if version.major >= 3 and version.minor >= 11:
        return "Good"

    return "Bad"


def main() -> None:
    """Main execution function."""
    result = check_version()
    print("Version status:", result)


if __name__ == "__main__":
    main()
Q3. Debug / Analyze — ModuleNotFoundError: numpy

Possible causes and diagnostic commands:

Package installed in a different environment

python -m pip show numpy

Virtual environment not activated

where python   # Windows
which python   # macOS/Linux

Multiple Python versions installed

python --version
pip --version
Part D: AI-Augmented Task (10%)
Exact Prompt Used

Generate a beginner-friendly .pylintrc configuration file for a small Python AI/ML project.
The project uses virtual environments, basic scripts, and standard libraries.
The configuration should enforce good coding practices without being overly strict.
Avoid rules that are too advanced or noisy for beginners, allow reasonable line length,
and include comments explaining key sections of the config.

AI-Generated .pylintrc
[MASTER]
ignore=onboarding_env
jobs=1

[MESSAGES CONTROL]
disable=
    C0114,
    C0116,
    R0903,
    R0913,
    W0703

[FORMAT]
max-line-length=100

[BASIC]
good-names=i,j,k,df,x,y,v

[DESIGN]
max-args=6
max-locals=15
max-returns=6
max-branches=12
max-statements=50

[SIMILARITIES]
min-similarity-lines=4

[REPORTS]
reports=no

[TYPECHECK]
ignored-modules=numpy,requests
Pylint Test Command
pylint --rcfile=.pylintrc onboard.py

Critical Evaluation

The AI-generated .pylintrc configuration is well suited for a beginner-friendly AI/ML project. It disables overly strict rules such as mandatory docstrings for every function and class, which can overwhelm beginners early on. The relaxed line-length limit and ignoring the virtual environment directory align well with practical development workflows.The configuration maintains important design constraints, such as limits on arguments, branches, and statements, encouraging readable and maintainable code without being excessively restrictive. Ignoring common AI/ML libraries like NumPy and Requests helps reduce false positives during static analysis.
However, some rules may be slightly too lenient in the long term. Disabling warnings for broad exception handling could reduce awareness of poor error-handling practices. As developers gain experience, re-enabling stricter exception rules and function-level docstrings would improve overall code quality.Overall, the AI provided a strong baseline configuration that balances usability and discipline, making it suitable for beginner developers while allowing room for future refinement.